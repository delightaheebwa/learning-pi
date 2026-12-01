#!/usr/bin/env python3
"""Learning-layer contract checks (offline, no pi).

Two jobs:
  1. Resources: the layer's own files exist and parse — APPEND_SYSTEM.md,
      .pi/settings.json, the eight prompt templates with their [[FLOW:...]]
      markers, the agent definitions, the five skills.
   2. Contract coverage: every invariant in contracts/learning-core.json has at
      least one passing test (by name substring), and every listed test name
      matches something. This keeps the contract registry and the tests from
      drifting apart.

Passing tests are collected from every test-output file given on the command
line: each `PASS <name>` line is a passing test. The deno gate suites and the
bridge unittest runner (`test/bridge/run_tests.py`) both emit that shape, so one
checker binds both corpora.

Usage:
    python3 test/contract/check_learning_layer.py LAYER_ROOT OUTPUT [OUTPUT ...]
"""
from __future__ import annotations

import json
import sys
from pathlib import Path

# prompt template -> expected [[FLOW:...]] marker (None = not a gated flow)
EXPECTED_PROMPTS = {
    "teach": "teach",
    "lesson": "teach",
    "continue": "resume",
    "pause": "resume",
    "review": "review",
    "ingest": "ingest",
    "solo": "solo",
    "read": "read",
    "critique": "critique",
    "audit": None,
}
EXPECTED_AGENTS = {
    "scout",
    "scout-audit",
    "clerk",
    "review-scout",
    "review-clerk",
    "fact-check",
    "quiz-audit",
    "grade-audit",
    "tutor-audit",
    "review-gate",
    "review-session-audit",
    "ui-audit",
    "naive-student",
    "graph-extract",
    "graph-audit",
}
EXPECTED_SKILLS = {"learning-system", "learning-teach", "learning-review", "learning-read", "learning-critique", "llm-wiki", "openui"}

FAILURES: list[str] = []
# Every resource-level `PASS` becomes part of the contract-coverage corpus, so
# a verifier-rule invariant can bind to a resource check as well as a behavior
# suite (the resource files carry the fixed verifier prompts).
RESOURCE_PASSES: list[str] = []


def ok(msg: str) -> None:
    RESOURCE_PASSES.append(msg)
    print(f"PASS {msg}")


def fail(msg: str) -> None:
    FAILURES.append(msg)
    print(f"FAIL {msg}")


def check_resources(root: Path) -> None:
    if (root / ".pi" / "APPEND_SYSTEM.md").is_file():
        ok("resources: APPEND_SYSTEM.md present")
    else:
        fail("resources: .pi/APPEND_SYSTEM.md missing")

    settings_path = root / ".pi" / "settings.json"
    try:
        settings = json.loads(settings_path.read_text(encoding="utf-8"))
        ok("resources: .pi/settings.json parses")
        if "defaultModel" in settings and not isinstance(settings["defaultModel"], str):
            fail("resources: settings.defaultModel must be a string")
        if "subagents" in settings and not isinstance(settings["subagents"], dict):
            fail("resources: settings.subagents must be an object")
    except FileNotFoundError:
        fail("resources: .pi/settings.json missing")
    except json.JSONDecodeError as exc:
        fail(f"resources: .pi/settings.json invalid JSON: {exc}")

    for name, flow in EXPECTED_PROMPTS.items():
        p = root / ".pi" / "prompts" / f"{name}.md"
        if not p.is_file():
            fail(f"resources: prompt {name}.md missing")
            continue
        text = p.read_text(encoding="utf-8", errors="replace")
        if flow is None:
            ok(f"resources: prompt {name}.md present")
            continue
        import re

        m = re.search(r"\[\[FLOW:([a-z]+)\]\]", text)
        if not m:
            fail(f"resources: prompt {name}.md has no [[FLOW:...]] marker")
        elif m.group(1) != flow:
            fail(f"resources: prompt {name}.md FLOW is '{m.group(1)}', expected '{flow}'")
        else:
            ok(f"resources: prompt {name}.md carries [[FLOW:{flow}]]")

    agents = {p.stem for p in (root / ".pi" / "agents").glob("*.md")}
    missing = EXPECTED_AGENTS - agents
    if missing:
        fail(f"resources: agent definitions missing: {', '.join(sorted(missing))}")
    else:
        ok(f"resources: {len(EXPECTED_AGENTS)} agent definitions present")

    skills = {p.parent.name for p in (root / ".pi" / "skills").glob("*/SKILL.md")}
    missing = EXPECTED_SKILLS - skills
    if missing:
        fail(f"resources: skill files missing: {', '.join(sorted(missing))}")
    else:
        ok(f"resources: {len(EXPECTED_SKILLS)} skills present")

    # Regression guard: verifier/worker dispatches go through the `dispatch`
    # helper, whose `task` is the envelope OBJECT. pi-subagents' own `subagent`
    # tool requires `task` to be a JSON *string*; an object fails validation
    # with `task: must be string`, launches no child, and mints no receipt (the
    # 2026-09-26 and 2026-10-05 sessions dead-ended on exactly this). No
    # prompt/skill/APPEND_SYSTEM resource may spell a `subagent(` call — that
    # primes the model to emit the invalid string-escaped shape.
    import re

    dispatch_docs = [
        root / ".pi" / "APPEND_SYSTEM.md",
        *sorted((root / ".pi" / "skills").glob("*/SKILL.md")),
        *sorted((root / ".pi" / "prompts").glob("*.md")),
    ]
    subagent_call_re = re.compile(r"\bsubagent\s*\(\s*\{")
    offenders = [
        p.relative_to(root).as_posix()
        for p in dispatch_docs
        if p.is_file() and subagent_call_re.search(p.read_text(encoding="utf-8", errors="replace"))
    ]
    if offenders:
        fail(
            "resources: dispatch examples must use the `dispatch` helper (object `task`), "
            "never a `subagent(` call: " + ", ".join(offenders)
        )
    else:
        ok("resources: dispatch examples use the `dispatch` helper with an object `task`")

    # Regression guard: the model judge scores a PASS "none" (unsubstantiated)
    # when the verifier shows no evidence. Verifiers whose clean verdict is an
    # empty `issues:[]` must therefore emit a mandatory `evidence` list, or every
    # clean PASS dead-ends as *_STALE (the 2026-10-05 session looped on it).
    evidence_agents = ["quiz-audit", "tutor-audit", "review-gate", "review-session-audit", "scout-audit", "ui-audit"]
    missing_evidence = [
        name
        for name in evidence_agents
        if not re.search(r"\bevidence\b", (root / ".pi" / "agents" / f"{name}.md").read_text(encoding="utf-8", errors="replace"))
    ]
    if missing_evidence:
        fail(
            "resources: verifier agents with an empty-PASS contract must require an `evidence` "
            "list: " + ", ".join(missing_evidence)
        )
    else:
        ok(f"resources: {len(evidence_agents)} verifier agents require an `evidence` list")

    # --- Interrogation-layer resource contract -----------------------------
    # The stance and flow live in the prompt resources; the fixed verifier
    # prompts live in the agent files. These named checks bind the
    # interrogation invariants to the files that actually encode the behavior.
    agents_md = (root / ".pi" / "APPEND_SYSTEM.md").read_text(encoding="utf-8", errors="replace")
    stance_needles = (
        "sparring partner",
        "never teach a topic cold",
        "Closed-book spine check",
        "Triage",
        "Targeted attacks",
        "Predict-Before-Render",
        "naive-student",
    )
    missing_stance = [n for n in stance_needles if n.lower() not in agents_md.lower()]
    if missing_stance:
        fail(f"resources: APPEND_SYSTEM.md missing interrogation-stance rule(s): {missing_stance}")
    else:
        ok("resources: APPEND_SYSTEM.md encodes the interrogation stance (spine check, triage, attacks, clone, Predict-Before-Render)")

    teach_text = (root / ".pi" / "skills" / "learning-teach" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )
    teach_needles = (
        "Entry gate",
        "Closed-book spine check",
        "Triage",
        "Targeted attacks",
        "Model patch",
        "naive-student",
    )
    missing_teach = [n for n in teach_needles if n.lower() not in teach_text.lower()]
    if missing_teach:
        fail(f"resources: learning-teach/SKILL.md missing interrogation step(s): {missing_teach}")
    else:
        ok("resources: learning-teach runs entry gate -> spine check -> triage -> attacks -> model patch/clone")

    learned_needles = ("Bracket the edge", "dependency tree", "entailment check")
    missing_learned = [n for n in learned_needles if n.lower() not in teach_text.lower()]
    if missing_learned:
        fail(f"resources: learning-teach/SKILL.md missing LearnHarness-hybrid step(s): {missing_learned}")
    else:
        ok(
            "resources: learning-teach brackets the learner's edge before triage, orders attacks by "
            "dependency, and runs the graduation entailment check before clone"
        )

    stance_measure_needles = ("Bracket the edge", "one reasoning step per reveal")
    missing_stance_measure = [n for n in stance_measure_needles if n.lower() not in agents_md.lower()]
    if missing_stance_measure:
        fail(f"resources: APPEND_SYSTEM.md missing LearnHarness-hybrid rule(s): {missing_stance_measure}")
    else:
        ok("resources: APPEND_SYSTEM.md encodes bracket measurement and one reasoning step per reveal")

    for stale in ("probe → plan → teach", "Mini-checkpoint pause protocol", "elicit → attempt → state"):
        if stale.lower() in teach_text.lower():
            fail(f"resources: learning-teach/SKILL.md still carries the retired teacher-first flow ({stale!r})")
            break
    else:
        ok("resources: learning-teach no longer carries the retired teacher-first flow")

    fact_check_text = (root / ".pi" / "agents" / "fact-check.md").read_text(
        encoding="utf-8", errors="replace"
    )
    fact_needles = (
        "MODEL_GHOSTWRITING",
        "UNGROUNDED_HOLE",
        "LECTURE_SLIP",
        "SPOONFEEDING_DETECTED",
        "CUE_LEAKAGE",
        "VISUAL_PLAN_MISSING",
        "omitted_foundations",
    )
    missing_fact = [n for n in fact_needles if n not in fact_check_text]
    if missing_fact:
        fail(f"resources: fact-check.md missing interrogation audit rule(s): {missing_fact}")
    else:
        ok("resources: fact-check audits ghostwriting, ungrounded holes, lecture slips, spoonfeeding, cue leakage, and visual sufficiency")

    fact_step_needles = ("one reasoning step", "step` block")
    missing_fact_step = [n for n in fact_step_needles if n.lower() not in fact_check_text.lower()]
    if missing_fact_step:
        fail(f"resources: fact-check.md missing one-step autopsy rule(s): {missing_fact_step}")
    else:
        ok("resources: fact-check audits one-step autopsy patches")

    fact_order_needles = ("dependency ordering", "requires` are all `solid`")
    missing_fact_order = [n for n in fact_order_needles if n.lower() not in fact_check_text.lower()]
    if missing_fact_order:
        fail(f"resources: fact-check.md missing attack-ordering rule(s): {missing_fact_order}")
    else:
        ok("resources: fact-check audits dependency ordering")

    grade_text = (root / ".pi" / "agents" / "grade-audit.md").read_text(
        encoding="utf-8", errors="replace"
    )
    grade_needles = ("SHALLOW_PASS", "naive_student_receipt", "trace", "false confidence")
    missing_grade = [n for n in grade_needles if n.lower() not in grade_text.lower()]
    if missing_grade:
        fail(f"resources: grade-audit.md missing interrogation grading rule(s): {missing_grade}")
    else:
        ok("resources: grade-audit grades traces, shallow passes, false confidence, and the naive-student clone")

    grade_entail_needles = ("conceptual entailment", "one-step entailment")
    missing_grade_entail = [n for n in grade_entail_needles if n.lower() not in grade_text.lower()]
    if missing_grade_entail:
        fail(f"resources: grade-audit.md missing entailment rule(s): {missing_grade_entail}")
    else:
        ok("resources: grade-audit grades conceptual entailment without algebra")

    quiz_text = (root / ".pi" / "agents" / "quiz-audit.md").read_text(
        encoding="utf-8", errors="replace"
    )
    quiz_needles = ("MCQ legality", "Concept-label ban", "Qualitative-trace requirement")
    missing_quiz = [n for n in quiz_needles if n.lower() not in quiz_text.lower()]
    if missing_quiz:
        fail(f"resources: quiz-audit.md missing interrogation question rule(s): {missing_quiz}")
    else:
        ok("resources: quiz-audit enforces MCQ legality, the concept-label ban, and the qualitative-trace requirement")

    quiz_predict_needles = ("Prediction context", "untaught next step", "not a graded")
    missing_quiz_predict = [n for n in quiz_predict_needles if n.lower() not in quiz_text.lower()]
    if missing_quiz_predict:
        fail(f"resources: quiz-audit.md missing prediction-context rule(s): {missing_quiz_predict}")
    else:
        ok("resources: quiz-audit enforces predict context rules (open prediction about the untaught next step, no MCQ, no answer leak)")

    naive_path = root / ".pi" / "agents" / "naive-student.md"
    if not naive_path.is_file():
        fail("resources: naive-student.md missing")
    else:
        naive_text = naive_path.read_text(encoding="utf-8", errors="replace")
        naive_needles = ("NAIVE_STUDENT_RECEIPT", "task_succeeded", "learner_transcript", "read-only")
        missing_naive = [n for n in naive_needles if n.lower() not in naive_text.lower()]
        if missing_naive:
            fail(f"resources: naive-student.md missing clone-protocol field(s): {missing_naive}")
        else:
            ok("resources: naive-student runs the clone protocol and reports task_succeeded honestly")

    review_text = (root / ".pi" / "skills" / "learning-system" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )
    review_needles = ("no MCQs", "qualitative trace", "mandatory question pause", "naive-student")
    missing_review = [n for n in review_needles if n.lower() not in review_text.lower()]
    if missing_review:
        fail(f"resources: learning-system review flow missing interrogation rule(s): {missing_review}")
    else:
        ok("resources: review flow is unlabeled/trace-graded, has no MCQs, pauses for questions, and runs the clone")

    # --- Knowledge-graph resource contract --------------------------------
    # The graph's pedagogy lives in two agents (extraction + independent audit)
    # and its write discipline in the Clerk. These named checks bind the
    # G-graph-* invariants to the files that actually encode the behavior.
    extract_path = root / ".pi" / "agents" / "graph-extract.md"
    extract_needles = (
        "GRAPH_CANDIDATES",
        "subject-matter propositions only",
        "no learner state",
        "provenance",
        "entailment",
    )
    if not extract_path.is_file():
        fail("resources: graph-extract.md missing")
    else:
        extract_text = extract_path.read_text(encoding="utf-8", errors="replace")
        missing_extract = [n for n in extract_needles if n.lower() not in extract_text.lower()]
        if missing_extract:
            fail(f"resources: graph-extract.md missing graph rule(s): {missing_extract}")
        else:
            ok("resources: graph agents keep learner state out")

    concept_alias_needles = ("Active Concepts", "concept name", "aliases")
    missing_concept_alias = [n for n in concept_alias_needles if n.lower() not in extract_text.lower()]
    if missing_concept_alias:
        fail(f"resources: graph-extract missing concept-alias rule(s): {missing_concept_alias}")
    else:
        ok("resources: graph extraction aliases the concept name")

    audit_path = root / ".pi" / "agents" / "graph-audit.md"
    audit_needles = ("LEARNER_STATE_LEAK", "entailment", "BAD_LINK", "connection", "evidence", "PASS", "ISSUES")
    if not audit_path.is_file():
        fail("resources: graph-audit.md missing")
    else:
        audit_text = audit_path.read_text(encoding="utf-8", errors="replace")
        missing_audit = [n for n in audit_needles if n.lower() not in audit_text.lower()]
        if missing_audit:
            fail(f"resources: graph-audit.md missing audit rule(s): {missing_audit}")
        else:
            ok("resources: graph extraction is independently audited")

    clerk_text = (root / ".pi" / "agents" / "clerk.md").read_text(encoding="utf-8", errors="replace")
    single_writer_needles = ("graph.py merge", "never hand-edit", "CLERK_WRITES")
    missing_writer = [n for n in single_writer_needles if n.lower() not in clerk_text.lower()]
    if missing_writer:
        fail(f"resources: clerk.md missing graph single-writer rule(s): {missing_writer}")
    else:
        ok("resources: graph ledgers have a single writer")

    skill_text = (root / ".pi" / "skills" / "learning-system" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )
    graph_dispatch_needles = ("GATE:graph_audit", "graph-audit", "CLERK_WRITES.graph", "NO_GRAPH_AUDIT_PASS")
    missing_dispatch = [n for n in graph_dispatch_needles if n.lower() not in skill_text.lower()]
    if missing_dispatch:
        fail(f"resources: learning-system ingest flow missing graph-audit dispatch rule(s): {missing_dispatch}")
    else:
        ok("resources: the ingest flow dispatches the independent graph audit")

    ingest_prompt = (root / ".pi" / "prompts" / "ingest.md").read_text(encoding="utf-8", errors="replace")
    prompt_graph_needles = ("graph-audit", "CLERK_WRITES.graph", "NO_GRAPH_AUDIT_PASS")
    missing_prompt_graph = [n for n in prompt_graph_needles if n.lower() not in ingest_prompt.lower()]
    if missing_prompt_graph:
        fail(f"resources: /ingest prompt missing graph-audit gate rule(s): {missing_prompt_graph}")
    else:
        ok("resources: the /ingest prompt dispatches the independent graph audit")

    # --- Cross-session grounding resource contract -----------------------
    prior_stance_needles = ("prior_knowledge", "Cross-session attacks", "PRIOR_UNGROUNDED", "verbatim")
    missing_prior_stance = [n for n in prior_stance_needles if n.lower() not in agents_md.lower()]
    if missing_prior_stance:
        fail(f"resources: APPEND_SYSTEM.md missing cross-session attack rule(s): {missing_prior_stance}")
    else:
        ok("resources: the stance prefers cross-session attacks grounded in prior knowledge")

    prior_fact_needles = ("PRIOR_UNGROUNDED", "prior_knowledge", "verbatim", "chains")
    missing_prior_fact = [n for n in prior_fact_needles if n.lower() not in fact_check_text.lower()]
    if missing_prior_fact:
        fail(f"resources: fact-check.md missing prior-knowledge grounding rule(s): {missing_prior_fact}")
    else:
        ok("resources: fact-check enforces prior-knowledge grounding")

    scout_text = (root / ".pi" / "agents" / "scout.md").read_text(encoding="utf-8", errors="replace")
    review_scout_text = (root / ".pi" / "agents" / "review-scout.md").read_text(
        encoding="utf-8", errors="replace"
    )
    prior_source_needles = (
        "prior_knowledge", "node_mastery.py", "context", "prior_models", "chains", "PRIOR_BUDGET_OK",
    )
    missing_prior_source = [
        f"{name}: {needle}"
        for name, text in (("scout.md", scout_text), ("review-scout.md", review_scout_text))
        for needle in prior_source_needles
        if needle.lower() not in text.lower()
    ]
    if missing_prior_source:
        fail(f"resources: digests missing prior-knowledge harvest rule(s): {missing_prior_source}")
    else:
        ok("resources: scout and review-scout carry prior knowledge")

    budget_needles = ("node_mastery.py", "context", "budget", "PRIOR_BUDGET_OK")
    missing_budget = [
        f"{name}: {needle}"
        for name, text in (("scout.md", scout_text), ("review-scout.md", review_scout_text))
        for needle in budget_needles
        if needle.lower() not in text.lower()
    ]
    if missing_budget:
        fail(f"resources: digests missing the byte-budget rule(s): {missing_budget}")
    else:
        ok("resources: scouts generate prior knowledge under a byte budget")

    drill_files = [
        ("APPEND_SYSTEM.md", (root / ".pi" / "APPEND_SYSTEM.md").read_text(encoding="utf-8", errors="replace")),
        ("learning-teach/SKILL.md", (root / ".pi" / "skills" / "learning-teach" / "SKILL.md").read_text(encoding="utf-8", errors="replace")),
        ("fact-check.md", fact_check_text),
    ]
    drill_needles = ("drill", "drilldown", "prior_knowledge")
    missing_drill = [
        f"{name}: {needle}"
        for name, text in drill_files
        for needle in drill_needles
        if needle.lower() not in text.lower()
    ]
    if "DRILL_OVER_BUDGET".lower() not in fact_check_text.lower():
        missing_drill.append("fact-check.md: DRILL_OVER_BUDGET")
    if missing_drill:
        fail(f"resources: tutor missing the drill-down/cited-subset rule(s): {missing_drill}")
    else:
        ok("resources: the tutor drills omitted detail and cites a subset")

    teach_prior_text = (root / ".pi" / "skills" / "learning-teach" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )
    teach_prior_needles = ("prior_knowledge", "Cross-session clash", "prior model")
    missing_teach_prior = [n for n in teach_prior_needles if n.lower() not in teach_prior_text.lower()]
    if missing_teach_prior:
        fail(f"resources: learning-teach missing cross-session attack rule(s): {missing_teach_prior}")
    else:
        ok("resources: learning-teach threads prior knowledge into attacks")

    # --- Practice-doctrine resource contract -----------------------------
    ladder_needles = ("one rung per request", "statement repair is free", "R3 or above")
    missing_ladder = [n for n in ladder_needles if n.lower() not in agents_md.lower()]
    if not any(dash in agents_md for dash in ("R0–R5", "R0-R5")):
        missing_ladder.append("R0–R5")
    if missing_ladder:
        fail(f"resources: APPEND_SYSTEM.md missing hint-ladder rule(s): {missing_ladder}")
    else:
        ok("resources: the stuck ladder is a six-rung, one-rung-per-request ladder")

    teach_ladder_needles = ("one rung per request",)
    missing_teach_ladder = [n for n in teach_ladder_needles if n.lower() not in teach_text.lower()]
    if not any(dash in teach_text for dash in ("R0–R5", "R0-R5")):
        missing_teach_ladder.append("R0–R5")
    if missing_teach_ladder:
        fail(f"resources: learning-teach missing rung-ladder rule(s): {missing_teach_ladder}")
    else:
        ok("resources: learning-teach applies the rung ladder")

    miss_needles = ("miss_class", "cue", "discrimination", "execution", "careless", "structural")
    missing_miss = [n for n in miss_needles if n.lower() not in grade_text.lower()]
    if missing_miss:
        fail(f"resources: grade-audit missing miss-classification rule(s): {missing_miss}")
    else:
        ok("resources: grade-audit classifies practice misses")

    review_clerk_text = (root / ".pi" / "agents" / "review-clerk.md").read_text(
        encoding="utf-8", errors="replace"
    )
    clerk_miss_needles = ("[miss:", "miss_class")
    missing_clerk_miss = [n for n in clerk_miss_needles if n.lower() not in review_clerk_text.lower()]
    if missing_clerk_miss:
        fail(f"resources: review-clerk missing miss-prefix rule(s): {missing_clerk_miss}")
    else:
        ok("resources: review-clerk writes the miss-class prefix")

    review_session_text = (root / ".pi" / "agents" / "review-session-audit.md").read_text(
        encoding="utf-8", errors="replace"
    )
    session_miss_needles = ("[miss:", "miss_class")
    missing_session_miss = [n for n in session_miss_needles if n.lower() not in review_session_text.lower()]
    if missing_session_miss:
        fail(f"resources: review-session-audit missing miss-prefix check(s): {missing_session_miss}")
    else:
        ok("resources: review-session-audit checks the miss-class prefix")

    clerk_target_needles = ("[targets:", "never invent", "never substitute")
    missing_clerk_target = [n for n in clerk_target_needles if n.lower() not in review_clerk_text.lower()]
    if missing_clerk_target:
        fail(f"resources: review-clerk missing mistake-targets rule(s): {missing_clerk_target}")
    else:
        ok("resources: review-clerk writes the mistake-targets prefix")

    session_target_needles = ("[targets:", "Attempts.json", "deduplicated")
    missing_session_target = [n for n in session_target_needles if n.lower() not in review_session_text.lower()]
    if missing_session_target:
        fail(f"resources: review-session-audit missing mistake-targets check(s): {missing_session_target}")
    else:
        ok("resources: review-session-audit checks the mistake-targets prefix")

    practice_needles = ("inactive state", "decision point", "interleav", "85%")
    missing_practice = [n for n in practice_needles if n.lower() not in skill_text.lower()]
    if missing_practice:
        fail(f"resources: review flow missing practice-difficulty rule(s): {missing_practice}")
    else:
        ok("resources: review items retrieve from an inactive state")

    quiz_text = (root / ".pi" / "agents" / "quiz-audit.md").read_text(
        encoding="utf-8", errors="replace"
    )
    quiz_practice_needles = ("inactive-state retrieval", "decision point")
    missing_quiz_practice = [n for n in quiz_practice_needles if n.lower() not in quiz_text.lower()]
    if missing_quiz_practice:
        fail(f"resources: quiz-audit missing inactive-state rule(s): {missing_quiz_practice}")
    else:
        ok("resources: quiz-audit enforces inactive-state retrieval")

    # --- Repair-mode resource contract -------------------------------------
    # Teaching mode is a bounded repair: triggered only after self-repair fails,
    # one checked step at a time, closed by a graded fresh-surface pass. The gate
    # enforces the receipt; these checks bind the trigger/method to the prompts.
    repair_stance_needles = (
        "Repair mode",
        "NO_REPAIR_RECEIPT",
        "REPAIR_INCOMPLETE",
        "fresh-surface",
        "one motivated reasoning step",
        "REPAIR_MODE_SKIPPED",
    )
    missing_repair_stance = [n for n in repair_stance_needles if n.lower() not in agents_md.lower()]
    if missing_repair_stance:
        fail(f"resources: APPEND_SYSTEM.md missing repair-mode rule(s): {missing_repair_stance}")
    else:
        ok("resources: the stance encodes repair mode with one checked step")

    repair_trigger_needles = ("hint ladder", "REPAIR_MODE_SKIPPED", "self-repair attempt")
    missing_repair_trigger = [n for n in repair_trigger_needles if n.lower() not in agents_md.lower()]
    if missing_repair_trigger:
        fail(f"resources: APPEND_SYSTEM.md missing repair-trigger rule(s): {missing_repair_trigger}")
    else:
        ok("resources: the repair trigger follows the hint ladder")

    fact_repair_needles = ("REPAIR_MODE_SKIPPED", "one genuine self-repair attempt", "Socratic")
    missing_fact_repair = [n for n in fact_repair_needles if n.lower() not in fact_check_text.lower()]
    if missing_fact_repair:
        fail(f"resources: fact-check.md missing repair-trigger rule(s): {missing_fact_repair}")
    else:
        ok("resources: fact-check flags an attack that skips repair mode")

    fact_scope_needles = ("REPAIR_SCOPE_DRIFT", "MODEL_GHOSTWRITING", "fresh-surface")
    missing_fact_scope = [n for n in fact_scope_needles if n.lower() not in fact_check_text.lower()]
    if missing_fact_scope:
        fail(f"resources: fact-check.md missing repair-scope rule(s): {missing_fact_scope}")
    else:
        ok("resources: fact-check audits repair scope and keeps the learner's model")

    quiz_repair_needles = ("repair_gap", "fresh surface")
    missing_quiz_repair = [n for n in quiz_repair_needles if n.lower() not in quiz_text.lower()]
    if missing_quiz_repair:
        fail(f"resources: quiz-audit.md missing repair-check rule(s): {missing_quiz_repair}")
    else:
        ok("resources: quiz-audit audits repair fresh-surface checks")

    grade_repair_needles = ("repair_gap", "restate")
    missing_grade_repair = [n for n in grade_repair_needles if n.lower() not in grade_text.lower()]
    if missing_grade_repair:
        fail(f"resources: grade-audit.md missing repair-grade rule(s): {missing_grade_repair}")
    else:
        ok("resources: grade-audit grades the repair restatement")

    teach_repair_needles = ("Repair mode", "fresh-surface", "NO_REPAIR_RECEIPT")
    missing_teach_repair = [n for n in teach_repair_needles if n.lower() not in teach_text.lower()]
    if missing_teach_repair:
        fail(f"resources: learning-teach/SKILL.md missing repair-mode step(s): {missing_teach_repair}")
    else:
        ok("resources: learning-teach runs repair mode before the battery resumes")

    tutor_audit_text = (root / ".pi" / "agents" / "tutor-audit.md").read_text(
        encoding="utf-8", errors="replace"
    )
    tutor_repair_needles = ("Repair mode", "restatement", "repairs[]")
    missing_tutor_repair = [n for n in tutor_repair_needles if n.lower() not in tutor_audit_text.lower()]
    if missing_tutor_repair:
        fail(f"resources: tutor-audit.md missing repair-record rule(s): {missing_tutor_repair}")
    else:
        ok("resources: tutor-audit checks the repair records")

    # Negative pin (upstream parity): repair is unbounded, so no teaching
    # resource may carry a bounded-attempt or reveal-and-move-on rule.
    banned_repair_phrases = ("reveal and move on", "one bounded attempt", "if the repair attempt fails")
    repair_docs = [
        root / ".pi" / "APPEND_SYSTEM.md",
        *sorted((root / ".pi" / "skills").glob("*/SKILL.md")),
        *sorted((root / ".pi" / "agents").glob("*.md")),
        *sorted((root / ".pi" / "prompts").glob("*.md")),
    ]
    repair_offenders = [
        p.relative_to(root).as_posix()
        for p in repair_docs
        if p.is_file()
        and any(phrase in p.read_text(encoding="utf-8", errors="replace").lower() for phrase in banned_repair_phrases)
    ]
    if repair_offenders:
        fail(
            "resources: no teaching resource may bound or abandon a repair "
            f"(found {banned_repair_phrases} in {', '.join(repair_offenders)})"
        )
    else:
        ok("resources: no prompt bounds or abandons a repair")

    # --- Item-targets resource contract ----------------------------------
    target_sources = (
        ("quiz-audit.md", quiz_text, ("targets", "TARGETS_INVALID")),
        ("grade-audit.md", grade_text, ("targets",)),
        ("review-clerk.md", review_clerk_text, ("--targets",)),
        ("learning-system/SKILL.md", skill_text, ("targets",)),
        ("learning-teach/SKILL.md", teach_text, ("targets",)),
        ("APPEND_SYSTEM.md", agents_md, ("--targets",)),
    )
    missing_targets = [
        f"{name}: {needle}"
        for name, text, needles in target_sources
        for needle in needles
        if needle.lower() not in text.lower()
    ]
    if missing_targets:
        fail(f"resources: items missing graph-target rule(s): {missing_targets}")
    else:
        ok("resources: practice items carry graph targets")

    # Liveness half: a well-formed but stale graph id must be documented as
    # rejected at record time, not merely shape-checked.
    contract_path = root / "CONTRACT.md"
    contract_md = contract_path.read_text(encoding="utf-8", errors="replace") if contract_path.is_file() else ""
    liveness_sources = (
        ("CONTRACT.md", contract_md),
        ("review-clerk.md", review_clerk_text),
        ("learning-system/SKILL.md", skill_text),
        ("learning-teach/SKILL.md", teach_text),
        ("APPEND_SYSTEM.md", agents_md),
    )
    missing_liveness = [
        name
        for name, text in liveness_sources
        if "liveness-checked" not in text.lower()
        and "liveness-checks" not in text.lower()
    ]
    stale_caveat = "format-validated, not liveness-checked"
    if stale_caveat in contract_md.lower():
        missing_liveness.append("CONTRACT.md: stale caveat")
    if missing_liveness:
        fail(f"resources: targets missing liveness rule(s): {missing_liveness}")
    else:
        ok("resources: graph targets are liveness-checked at record time")

    # --- Reading-mode resource contract -----------------------------------
    # A Sung-style reading session is scoped, generates before feedback, and
    # diagnoses the learner's model without rewriting it. These checks bind the
    # R-* invariants to the prompt/skill/agent files that encode the behavior.
    read_skill_text = (root / ".pi" / "skills" / "learning-read" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )

    read_sections = ("1b.", "1c.", "1d.", "1e.")
    missing_read_sections = [n for n in read_sections if n.lower() not in fact_check_text.lower()]
    if missing_read_sections:
        fail(f"resources: fact-check.md missing reading-flow section(s): {missing_read_sections}")
    else:
        ok("resources: fact-check carries reading-flow sections 1b through 1e")

    read_brief_needles = ("BRIEF_UNGROUNDED", "read_source")
    missing_read_brief = [n for n in read_brief_needles if n.lower() not in fact_check_text.lower()]
    if missing_read_brief:
        fail(f"resources: fact-check.md missing reading-brief grounding rule(s): {missing_read_brief}")
    else:
        ok("resources: reading brief is anchored in the read_source text (BRIEF_UNGROUNDED)")

    read_no_teach_needles = ("BRIEF_TEACHES", "BRIEF_WITHOUT_SOURCE")
    missing_read_no_teach = [n for n in read_no_teach_needles if n.lower() not in fact_check_text.lower()]
    if missing_read_no_teach:
        fail(f"resources: fact-check.md missing reading-brief no-teaching rule(s): {missing_read_no_teach}")
    else:
        ok("resources: reading brief never teaches and never emits without a source (BRIEF_TEACHES, BRIEF_WITHOUT_SOURCE)")

    read_recall_needles = ("PREMATURE_FEEDBACK", "UNQUOTED_VERDICT", "MODEL_GHOSTWRITING", "overall confidence mark")
    missing_read_recall = [n for n in read_recall_needles if n.lower() not in fact_check_text.lower()]
    if missing_read_recall:
        fail(f"resources: fact-check.md missing free-recall feedback rule(s): {missing_read_recall}")
    else:
        ok("resources: free-recall check is generate-before-feedback (PREMATURE_FEEDBACK, UNQUOTED_VERDICT, MODEL_GHOSTWRITING, overall confidence mark)")

    read_diagnose_needles = ("UNQUOTED_DIAGNOSIS", "DIAGNOSIS_REWRITE", "PRIOR_UNGROUNDED", "read_model")
    missing_read_diagnose = [n for n in read_diagnose_needles if n.lower() not in fact_check_text.lower()]
    if missing_read_diagnose:
        fail(f"resources: fact-check.md missing model-diagnosis rule(s): {missing_read_diagnose}")
    else:
        ok("resources: model diagnosis quotes the learner and never rewrites (UNQUOTED_DIAGNOSIS, DIAGNOSIS_REWRITE, PRIOR_UNGROUNDED)")

    read_payload_needles = ("read_source", "read_recall", "read_model", "payload keys")
    missing_read_payload = [n for n in read_payload_needles if n.lower() not in fact_check_text.lower()]
    if missing_read_payload:
        fail(f"resources: fact-check.md missing reading-flow payload-key scope rule(s): {missing_read_payload}")
    else:
        ok("resources: reading-flow checks bind on the envelope payload keys")

    read_procedure_needles = ("### Session brief", "### Free recall", "### Model diagnosis", "### Retrieval sessions")
    missing_read_procedures = [n for n in read_procedure_needles if n.lower() not in read_skill_text.lower()]
    if missing_read_procedures:
        fail(f"resources: learning-read/SKILL.md missing reading procedure(s): {missing_read_procedures}")
    else:
        ok("resources: learning-read carries the four reading procedures")

    read_stance_needles = ("no triage table", "no attack battery", "no hint ladder", "no repair mode", "no graduation clones")
    missing_read_stance = [n for n in read_stance_needles if n.lower() not in read_skill_text.lower()]
    if missing_read_stance:
        fail(f"resources: learning-read/SKILL.md missing no-interrogation rule(s): {missing_read_stance}")
    else:
        ok("resources: the reading flow runs no triage, attacks, hint ladder, repair, or clones")

    # --- Critique-mode resource contract ----------------------------------
    # A critique session takes the learner's own model (explain) or a source
    # excerpt plus an interrogation (interrogate), returns one quoted diagnosis,
    # and never writes the next version. These checks bind the C-* invariants to
    # the prompt/skill/verifier files that encode the behavior.
    critique_skill_text = (root / ".pi" / "skills" / "learning-critique" / "SKILL.md").read_text(
        encoding="utf-8", errors="replace"
    )
    critique_prompt_text = (root / ".pi" / "prompts" / "critique.md").read_text(
        encoding="utf-8", errors="replace"
    )

    critique_prompt_needles = ("learning-critique", "diagnose, never rewrite", "critique_mode")
    missing_critique_prompt = [n for n in critique_prompt_needles if n.lower() not in critique_prompt_text.lower()]
    if missing_critique_prompt:
        fail(f"resources: critique.md missing route/verification rule(s): {missing_critique_prompt}")
    else:
        ok("resources: critique prompt routes to learning-critique with a verified diagnosis")

    critique_router_needles = ("[[FLOW:critique]]", "learning-critique", "diagnose-don't-rewrite")
    missing_critique_router = [n for n in critique_router_needles if n.lower() not in agents_md.lower()]
    if missing_critique_router:
        fail(f"resources: APPEND_SYSTEM.md missing critique route(s): {missing_critique_router}")
    else:
        ok("resources: the critique trigger routes to learning-critique")

    critique_verified_needles = ("1f.", "CRITIQUE_BEFORE_ARTIFACT", "CRITIQUE_OUT_OF_SHAPE", "critique_artifact", "critique_anchor", "critique_mode")
    missing_critique_verified = [n for n in critique_verified_needles if n.lower() not in fact_check_text.lower()]
    if missing_critique_verified:
        fail(f"resources: fact-check.md missing critique-verification rule(s): {missing_critique_verified}")
    else:
        missing_skill_bind = [
            n for n in ("fact-check", "critique_artifact", "critique_anchor", "critique_mode")
            if n.lower() not in critique_skill_text.lower()
        ]
        if missing_skill_bind:
            fail(f"resources: learning-critique/SKILL.md missing verification binding(s): {missing_skill_bind}")
        else:
            ok("resources: critique diagnosis is fact-check bound")

    critique_artifact_needles = ("Artifact first", "CRITIQUE_BEFORE_ARTIFACT", "critiques an empty page")
    missing_critique_artifact = [n for n in critique_artifact_needles if n.lower() not in critique_skill_text.lower()]
    if missing_critique_artifact:
        fail(f"resources: learning-critique/SKILL.md missing artifact-first rule(s): {missing_critique_artifact}")
    else:
        ok("resources: critique requires the learner artifact first")

    critique_ground_needles = ("UNQUOTED_DIAGNOSIS", "PRIOR_UNGROUNDED", "verbatim")
    missing_critique_ground = [
        f"{name}: {n}"
        for name, text in (("fact-check.md", fact_check_text), ("learning-critique/SKILL.md", critique_skill_text))
        for n in critique_ground_needles
        if n.lower() not in text.lower()
    ]
    if missing_critique_ground:
        fail(f"resources: critique grounding rule(s) missing: {missing_critique_ground}")
    else:
        ok("resources: critique diagnosis quotes the learner and the anchor")

    critique_rewrite_sources = (
        ("fact-check.md", fact_check_text, ("DIAGNOSIS_REWRITE",)),
        ("learning-critique/SKILL.md", critique_skill_text, ("DIAGNOSIS_REWRITE", "Diagnose, never rewrite")),
    )
    missing_critique_rewrite = [
        f"{name}: {n}"
        for name, text, needles in critique_rewrite_sources
        for n in needles
        if n.lower() not in text.lower()
    ]
    if missing_critique_rewrite:
        fail(f"resources: critique no-rewrite rule(s) missing: {missing_critique_rewrite}")
    else:
        ok("resources: critique never writes the corrected artifact")

    critique_capture_needles = (
        "## Model (v1)",
        "## Model (v2)",
        "## Interrogation (v1)",
        "## Revised interrogation (v2)",
        "## What I now think",
        "## My understanding",
        "clerk",
    )
    missing_critique_capture = [n for n in critique_capture_needles if n.lower() not in critique_skill_text.lower()]
    if missing_critique_capture:
        fail(f"resources: learning-critique/SKILL.md missing capture rule(s): {missing_critique_capture}")
    else:
        ok("resources: critique close captures v1, diagnosis, and v2 verbatim for both modes")

    critique_no_machinery_needles = ("no entry gate", "no triage table", "no attack battery", "no repair ladder", "no graduation clone", "no quiz batch")
    missing_critique_no_machinery = [n for n in critique_no_machinery_needles if n.lower() not in critique_skill_text.lower()]
    if missing_critique_no_machinery:
        fail(f"resources: learning-critique/SKILL.md missing no-machinery rule(s): {missing_critique_no_machinery}")
    else:
        ok("resources: the critique flow runs no triage, attacks, hint ladder, repair, quizzes, or clones")

    benchmark_fixed_sources = (
        (
            "review-clerk.md",
            review_clerk_text,
            ("any result advances the ladder one step", "1/7/30 dates", "after the third recorded shot", "[miss:"),
        ),
        (
            "learning-read/SKILL.md",
            read_skill_text,
            (
                "+1d / +1w / +1m dates are fixed",
                "a miss re-appears on the next non-benchmark day without resetting the clock",
                "third shot graduates",
                "ask the shot's five questions",
                "benchmark shot is the session's only batch",
            ),
        ),
    )
    missing_benchmark_fixed = [
        f"{name}: {needle}"
        for name, text, needles in benchmark_fixed_sources
        for needle in needles
        if needle.lower() not in text.lower()
    ]
    if missing_benchmark_fixed:
        fail(f"resources: benchmark fixed-shot rule(s) missing: {missing_benchmark_fixed}")
    else:
        ok("resources: benchmark shots are a fixed ladder with one attempt per shot and miss rows")

    benchmark_miss_sources = (
        (
            "review-session-audit.md",
            review_session_text,
            ("no new `Attempts.json` attempt", "no new ledger shot", "no ladder advance"),
        ),
        (
            "learning-read/SKILL.md",
            read_skill_text,
            ("benchmark_miss_questions", "no ladder advance"),
        ),
    )
    missing_benchmark_miss = [
        f"{name}: {needle}"
        for name, text, needles in benchmark_miss_sources
        for needle in needles
        if needle.lower() not in text.lower()
    ]
    if missing_benchmark_miss:
        fail(f"resources: benchmark miss re-ask rule(s) missing: {missing_benchmark_miss}")
    else:
        ok("resources: benchmark misses return as a re-ask without advancing the ladder")

    benchmark_iso_sources = (
        (
            "review-session-audit.md",
            review_session_text,
            ("fixed and result-agnostic", "applies to the other four types only", "never shortens, extends, or resets", "selects that shot band"),
        ),
        (
            "review-clerk.md",
            review_clerk_text,
            ("never recorded as five attempts", "not in `Attempts.json`", "never move the 1/7/30 dates"),
        ),
    )
    missing_benchmark_iso = [
        f"{name}: {needle}"
        for name, text, needles in benchmark_iso_sources
        for needle in needles
        if needle.lower() not in text.lower()
    ]
    if missing_benchmark_iso:
        fail(f"resources: benchmark isolation rule(s) missing: {missing_benchmark_iso}")
    else:
        ok("resources: benchmark scheduling is isolated from the other four types and each shot band is five questions")

    benchmark_report_sources = (
        (
            "review-session-audit.md",
            review_session_text,
            ("Benchmark score report arithmetic", "recompute", "Any mismatch is ISSUES"),
        ),
        (
            "review-clerk.md",
            review_clerk_text,
            ("Benchmark score report", "pass count / question count per level"),
        ),
    )
    missing_benchmark_report = [
        f"{name}: {needle}"
        for name, text, needles in benchmark_report_sources
        for needle in needles
        if needle.lower() not in text.lower()
    ]
    if missing_benchmark_report:
        fail(f"resources: benchmark score-report rule(s) missing: {missing_benchmark_report}")
    else:
        ok("resources: benchmark score report is recomputed from the ledger shot records")

    benchmark_branch_needles = ("follow the `learning-read` skill's Retrieval sessions procedure",)
    missing_benchmark_branch = [n for n in benchmark_branch_needles if n.lower() not in skill_text.lower()]
    if missing_benchmark_branch:
        fail(f"resources: learning-system/SKILL.md missing benchmark branch rule(s): {missing_benchmark_branch}")
    else:
        ok("resources: the review flow routes benchmark entries to the reading retrieval procedure")

    benchmark_surface_needles = (
        "is the session's only batch",
        "due mistakes and reviews wait for the next",
        "at most one benchmark session per review",
    )
    missing_benchmark_surface = [n for n in benchmark_surface_needles if n.lower() not in skill_text.lower()]
    if missing_benchmark_surface:
        fail(f"resources: learning-system/SKILL.md missing benchmark queue-surface rule(s): {missing_benchmark_surface}")
    else:
        ok("resources: a due benchmark session is the session's only batch")

    quiz_read_needles = ("Read-flow retrieval", "no free-recall dump precedes it", "rated confidence")
    missing_quiz_read = [n for n in quiz_read_needles if n.lower() not in quiz_text.lower()]
    if missing_quiz_read:
        fail(f"resources: quiz-audit.md missing read-flow retrieval rule(s): {missing_quiz_read}")
    else:
        ok("resources: quiz-audit enforces the read-flow retrieval order (rule 12)")

    benchmark_quiz_needles = (
        "exempt from rule 4's operational-coverage composition",
        "ledger questions are asked as written",
    )
    missing_benchmark_quiz = [n for n in benchmark_quiz_needles if n.lower() not in quiz_text.lower()]
    if missing_benchmark_quiz:
        fail(f"resources: quiz-audit.md missing benchmark-batch rule(s): {missing_benchmark_quiz}")
    else:
        ok("resources: benchmark batches are exempt from operational-coverage composition")


def check_contract(root: Path, test_outputs: list[Path]) -> None:
    contract_path = root / "contracts" / "learning-core.json"
    try:
        contract = json.loads(contract_path.read_text(encoding="utf-8"))
    except FileNotFoundError:
        fail("contract: contracts/learning-core.json missing")
        return
    except json.JSONDecodeError as exc:
        fail(f"contract: learning-core.json invalid: {exc}")
        return

    passed: list[str] = list(RESOURCE_PASSES)
    for output in test_outputs:
        if output.is_file():
            for line in output.read_text(encoding="utf-8", errors="replace").splitlines():
                if line.startswith("PASS "):
                    passed.append(line[len("PASS ") :].strip())

    invariants = contract.get("invariants") or []
    for inv in invariants:
        iid = inv.get("id", "?")
        tests = inv.get("tests") or []
        matched = [t for t in tests if any(t in name for name in passed)]
        if not matched:
            fail(f"contract: {iid} has no passing test (expected one of: {tests})")
        else:
            ok(f"contract: {iid} covered by {len(matched)} test(s)")

        for t in tests:
            if not any(t in name for name in passed):
                fail(f"contract: {iid} lists test '{t}' but no PASS matched it")


def main() -> int:
    if len(sys.argv) < 3:
        print(
            "usage: check_learning_layer.py LAYER_ROOT OUTPUT [OUTPUT ...]",
            file=sys.stderr,
        )
        return 2
    root = Path(sys.argv[1]).resolve()
    test_outputs = [Path(arg) for arg in sys.argv[2:]]
    check_resources(root)
    check_contract(root, test_outputs)
    if FAILURES:
        print(f"\n{len(FAILURES)} learning-layer check(s) failed")
        return 1
    return 0


if __name__ == "__main__":
    raise SystemExit(main())
