# omarchy/

Omarchy review integration: a `local.pi-review` bar widget, a desktop reminder,
and a systemd timer.

- To install, run `~/learning-pi/omarchy/install.sh`.
- The shared `bin/pi-review-status` reports review status. It joins the reviews
  table (`state/…/Core/Attempts.json` `next_review`) with today's Session note:
  `state` is `done` (note exists), `overdue` (a dated `next_review` is in the
  past), `due` (one is due today), or `none` (nothing due, widget hidden). It
  keeps `visible` (18:00–03:59) and `missed` (23:00+) for the reminder.
