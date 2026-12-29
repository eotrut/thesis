---
tags: [reminder, pinned, firmware, serial]
created: 2026-11-22
status: done
---
# 📌 Read First — Serial Controller & G-code Bridge Reminder

> [!success] DONE 2026-12-30 — confirmed by Kurt
> The bridge is built: `backend/serial_ctrl.py` translates G-code to `MOVE` / `SPRAY`, and it drove the X rails on 2026-12-28. Note kept for the record; no more reminders needed.
> **Still open, tracked elsewhere:** homing (needs limit switches) and driving the Y rail. See [[📋 Master Task Tracker]] and [[🧭 Prototype Defense Readiness]].

## What was not done (as of 2026-11-22)
1. **Decide the bridge:** translate G-code → the custom command set in `serial_ctrl.py`, or change the toolpath emitter to emit the custom commands. The Arduino does not parse G-code. See [[🖥️ Serial Communication Protocol]] and [[📐 Path Planning & G-code Generation]].
2. **Write `backend/serial_ctrl.py`** (does not exist in the repo). It can be built and tested against a fake serial port without the gantry.
3. Add to the emitter before it meets hardware: homing (`G28`), `G21`/`G90` preamble, `F` feed rate, and the +y-down → machine-frame Y flip.

## Why it matters
Nothing the laptop plans can reach the motors without it, so system integration, dry runs and paint tests are blocked. See [[📋 Master Task Tracker]] Phase 2 and the updated work plan (activity 9).

## Status
- 2026-11-22: not done.

- 2026-12-13: still not built.

- 2026-12-28: bridge decided (translate in `serial_ctrl.py`). `backend/serial_ctrl.py` written and tested against a fake Arduino. Still open: Arduino sketch for `MOVE`/`SPRAY`, and a first run on hardware.
- 2026-12-28 about 17:46: sketch written (`aura_motion.ino`) and first run on the rails looks about right (X only). Ask Kurt whether this reminder can be removed.
- 2026-12-30: closed by Kurt. Y flip is done in `serial_ctrl.py`; `G21`/`G90` are not needed (millimetres and absolute positions are assumed); speeds are fixed in `aura_motion.ino`.
