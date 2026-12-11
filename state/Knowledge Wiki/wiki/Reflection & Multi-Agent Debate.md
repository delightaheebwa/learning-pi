<!-- provenance: status=synthesis | source=raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md ("LLMs for Agent Builders", Lecture 2, p. 8) | verified-by=— | date=2026-12-10 -->
# Reflection & Multi-Agent Debate

**Insight:** both techniques are ways of getting **a second pass** out of a model that cannot learn from its own weights at inference — reflection turns a *failure signal* into natural-language critique reused on the next attempt, and multi-agent debate turns *disagreement between copies* into a signal. Neither adds knowledge; both rearrange the information the model already had, which is exactly why the learner's own hedge on debate ("maybe not a performance boost") is the honest position.

## Reflection

The learner's chain (p. 8):

> "Reflection: agents reflect via natural language feedback (Shinn et al., 2013 [likely 2023]) Init → trajectory → Evaluation (Internal/External) → Reflection → Next trajectory."

- **The loop, in four moves.** Start from an initial attempt; run a trajectory; **evaluate** it; write the evaluation as *language*, not as a gradient; feed that language into the next trajectory. The critique is the update — verbal reinforcement instead of a weight update.
- **The evaluator is the load-bearing part**, and the note's own "(Internal / External)" split is the discriminator:
  - **Internal** = the model judges its own output (self-critique, a checklist, a second sample). Cheap, and it can only re-express what the model already believed.
  - **External** = something outside the model supplies the verdict (a unit test, a validator, a human, a task-specific reward). Grounded, and it costs a harness.
- So reflection is only as good as its evaluator. A reflection loop with an internal evaluator amplifies existing beliefs, right or wrong; with an external evaluator it behaves like a search guided by ground truth.
- ⚠️ **The date is the learner's, not verified.** The note reads "2013 [likely 2023]" — the transcriber's reading is 2023, and the reflection line of work is 2023-vintage. Treat the citation as 2023-pending.

## Multi-agent debate

> "Multi-agent debate to improve reasoning (Du et al 2023) → for a performance boost maybe not but better something like speculation [word uncertain]"

- The mechanism, as noted, is many copies arguing: each agent sees the others' answers and revises over rounds, and the final answer is aggregated (majority or consensus).
- **The learner's own qualifier is the most valuable thing on the page.** "For a performance boost maybe not" — debate is not reliably better than a strong single attempt at equal cost, because `n` agents × `r` rounds is `n·r` samples, and most of the gain can be recovered by just sampling `n·r` times and voting. The claim that survives is weaker and more interesting: debate buys **diversity of framing** ("something like speculation", the word is uncertain in the notes), not accuracy per token.
- The honest reading of the lecture note is therefore: *debate's value is speculative and cost-conditional*, and it should not be presented as a reliability technique without a comparison against an equal-budget baseline.

## Why these are agent-reliability questions, not model questions

- **Both are attempts to fix the same gap.** [[Capability-Reliability Gap]] separates capability (best attempt) from reliability (distribution of attempts); reflection and debate are *distribution* interventions — they re-run and re-score rather than improving a single forward pass.
- **Both live in the system layer**, per [[Agent Three Layers (system, data, evals)]]: they are architecture, and they only pay off if the eval layer can tell an improvement from a coincidence. A reflection loop with a broken evaluator optimises the wrong thing faster.
- **Both fail on the same input:** a model that is *confidently wrong for a reason*. Reflection with an internal evaluator will rationalise the error; debate among copies of one model converges on the shared error, because they share the training data that produced it. Diversity of *samples* is not diversity of *knowledge*.

## Failure regime

- **Single-shot, verifiable task with a working checker:** reflection adds a loop to a problem a retry already solves. Use the checker directly.
- **No ground-truth signal available:** both techniques collapse into self-agreement and can inflate confidence without changing correctness. This is the case to be most suspicious of, because the output *looks* more considered.
- **Cost-blind comparison:** any claimed debate/reflection gain must be measured against equal-budget resampling, or it is a statement about spending more compute.

## From the learner's notes (verbatim, 2026-12-10)

> - "Reflection: agents reflect via natural language feedback (Shinn et al., 2013 [likely 2023]) Init → trajectory → Evaluation (Internal/External) → Reflection → Next trajectory."
> - "Multi-agent debate to improve reasoning (Du et al 2023) → for a performance boost maybe not but better something like speculation [word uncertain]"

## Sources

- `raw/sources/2026-12-10 - handwritten-notes - aposd-ch1-transformers-llm-agent-builders.md`, p. 8. Both citations carry uncertainty markers in the source note; the "speculation" word is flagged as uncertain there and the learner's hedge is preserved above rather than resolved.
