import QtQuick
import Quickshell
import Quickshell.Io
import qs.Commons
import qs.Ui

// Pi review status bar widget.
//
// Reads `pi-review-status --json`, which joins two signals:
//   - the reviews table (Learning System/Core/Attempts.json `next_review`), and
//   - today's Session note (`Session — ...Review — YYYY-MM-DD.md`).
//
// The widget shows all day, whenever the state is not "none":
//   done      -> "R✓"  green (a review note exists for today)
//   overdue   -> "R✗"  urgent/red (a review row's next_review is before today)
//   due       -> "R"   muted grey (a review row is due today, not done yet)
//   none      -> hidden (nothing due at all)
//
// Left click launches pi in the in-repo state tree; right/middle click
// refreshes.
BarWidget {
  id: root
  moduleName: "local.pi-review"

  property string reviewDate: ""
  property string reviewState: "none"
  property int dueCount: 0
  property int overdueCount: 0
  property string lastError: ""

  readonly property bool reviewDone: reviewState === "done"
  readonly property bool reviewMissed: reviewState === "overdue"
  readonly property bool reviewDue: reviewState === "due"
  readonly property bool reviewVisible: reviewState !== "none"

  readonly property string glyph: reviewDone ? "R✓" : (reviewMissed ? "R✗" : "R")

  readonly property string tooltip: {
    if (reviewDone) return "Review done — " + reviewDate
    if (reviewMissed) return overdueCount + " review" + (overdueCount === 1 ? "" : "s") + " overdue — click to start"
    if (reviewDue) return dueCount + " review" + (dueCount === 1 ? "" : "s") + " due today — click to start"
    return "Nothing due today"
  }

  readonly property string home: Quickshell.env("HOME") || ""
  readonly property string statusBin: home + "/.local/bin/pi-review-status"
  readonly property string learningRoot: Quickshell.env("LEARNING_SYSTEM_ROOT") || (home + "/learning-pi/state")
  readonly property string themeColorsPath: home + "/.local/state/omarchy/current/theme/colors.toml"

  // The theme's own green, so "done" reads as good in every palette. Falls
  // back to the terminal-bright green the stock themes use.
  property color themeGreen: "#98bb6c"
  readonly property color mutedColor: Color.muted
  readonly property color redColor: bar ? bar.urgent : Color.urgent

  readonly property color glyphColor: reviewDone ? themeGreen : (reviewMissed ? redColor : mutedColor)

  readonly property int refreshIntervalSec: {
    var value = parseInt(String(setting("refreshIntervalSec", 60)), 10)
    if (!isFinite(value)) value = 60
    return Math.max(30, Math.min(600, value))
  }

  visible: reviewVisible
  implicitWidth: button.implicitWidth
  implicitHeight: button.implicitHeight

  function refresh() {
    if (!statusProc.running) statusProc.running = true
  }

  function update(raw) {
    try {
      var data = JSON.parse(String(raw || "").trim())
      reviewDate = String(data.date || "")
      reviewState = String(data.state || "none")
      dueCount = parseInt(String(data.dueCount || 0), 10) || 0
      overdueCount = parseInt(String(data.overdueCount || 0), 10) || 0
      lastError = ""
    } catch (error) {
      lastError = "could not parse pi-review-status output"
    }
  }

  // Pull `bright_green` (then `green`/`color2`) out of the active theme.
  function applyThemeColors(raw) {
    var text = String(raw || "")
    var keys = ["bright_green", "green", "color2"]
    for (var i = 0; i < keys.length; i++) {
      var match = text.match(new RegExp("^\\s*" + keys[i] + "\\s*=\\s*[\"']?(#[0-9A-Fa-f]{6})", "m"))
      if (match) {
        themeGreen = match[1]
        return
      }
    }
  }

  function launchReview() {
    if (!root.bar) return
    var inner = "cd " + root.bar.shellQuote(root.learningRoot) + " && exec pi"
    root.bar.run("omarchy-launch-tui --app-id=org.learning-pi.review bash -lc " + root.bar.shellQuote(inner))
  }

  // Manual control for scripts/tests: `omarchy-shell local.pi-review refresh`.
  IpcHandler {
    target: "local.pi-review"

    function refresh(): void {
      root.broadcast("refresh")
    }

    function status(): string {
      return JSON.stringify({
        date: root.reviewDate,
        state: root.reviewState,
        done: root.reviewDone,
        due: root.reviewDue,
        overdue: root.reviewMissed,
        dueCount: root.dueCount,
        overdueCount: root.overdueCount,
        visible: root.reviewVisible,
        error: root.lastError
      })
    }
  }

  FileView {
    id: colorsFile
    path: root.themeColorsPath
    watchChanges: true
    printErrors: false
    onLoaded: root.applyThemeColors(text())
    onFileChanged: reload()
  }

  Timer {
    interval: root.refreshIntervalSec * 1000
    repeat: true
    running: true
    triggeredOnStart: true
    onTriggered: root.refresh()
  }

  Process {
    id: statusProc
    command: [root.statusBin, "--json"]
    onExited: function(exitCode) {
      if (exitCode !== 0) lastError = "pi-review-status exited " + exitCode
    }
    stdout: StdioCollector {
      waitForEnd: true
      onStreamFinished: root.update(text)
    }
    stderr: StdioCollector { waitForEnd: true }
  }

  WidgetButton {
    id: button
    anchors.fill: parent
    bar: root.bar
    text: root.glyph
    foreground: root.glyphColor
    active: root.reviewMissed
    activeColor: root.redColor
    tooltipText: root.tooltip
    fontSize: Style.font.caption
    horizontalMargin: 5
    fixedWidth: vertical ? -1 : Style.bar.statusSlot
    onPressed: function(buttonCode) {
      if (buttonCode === Qt.RightButton || buttonCode === Qt.MiddleButton) root.refresh()
      else root.launchReview()
    }
  }
}
