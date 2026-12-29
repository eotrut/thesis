---
tags: [defense, prototype, integration, readiness]
created: 2026-10-01
updated: 2026-12-30
status: active
---
# 🧭 Prototype Defense Readiness

> [!info] Related
> [[🔧 Assembly Log]] · [[🧪 Calibration & Testing Log]] · [[📐 Path Planning & G-code Generation]] · [[🖥️ Serial Communication Protocol]] · [[📋 Master Task Tracker]] · [[🎯 Prototype Defense - Panel Recommendations (Oct 2026)]]

> [!note] What this note covers now
> Written 2026-10-01 for the prototype defense, which has since been held; the panel asked for no hardware changes. Updated 2026-12-30 to show where the prototype stands for the **final defense (January 2027)**. The October version is summarised at the bottom.

## Verdict (2026-12-30)
- **Software: demo-ready.** All five panel requests are in the desktop app.
- **Laptop to motors: works on X only.** G-code sent from the laptop has moved both X rails, with no load and no paint.
- **Painting: not ready.** The Y rail is not placed, there are no limit switches, and the sprayer is untested. Nothing has been painted yet.

## What works

| Part | Status | Evidence |
|---|---|---|
| Wall detection (Run 3 model) | Working | mAP@0.50 **0.665** on 101 test images; the old model scores 0.454 on the same images ([[🔮 Segmentation Model]]) |
| Mask correction and smart select | Working | Test suite passes |
| Colour recommendation and templates | Working | Test suites pass; no evaluator test yet |
| Desktop app | Working from source | Redesigned 2026-12-29; **Take photo** added to Toolpath 2026-12-30, not yet tried with a real camera |
| Toolpath and G-code | Working | Obstacles subtracted, clipped to the robot's reach |
| `backend/serial_ctrl.py` | Built 2026-12-28 | Translates G-code to `MOVE` / `SPRAY`; tested against a fake Arduino, then on the X rails |
| `aura_motion.ino` | Built 2026-12-28, **X only** | Drives both X motors from one step routine |
| Dual-X sync | Passed, no load | Ran evenly to 900 mm; plates returned to the pencil marks |

**Checked 2026-12-30:** all 7 test suites pass (colour recommender, colour templates, credits, desktop shell, mask correction, toolpath, serial controller). These are software tests; no hardware was connected.

## What still blocks a painting demo (most blocking first)
1. **Y rail not placed.** `aura_motion.ino` reads Y but does not drive it. Once Y is mounted, the sketch needs Y motor control and the sync test must be repeated.
2. **No limit switches.** 4 lever switches still to buy. Until then `HOME` is refused and every run must start with the plates on the pencil marks.
3. **Sprayer untested and not mounted.** Test it on its own first. Check whether the relay switches on HIGH or LOW **before** wiring it to pin 12, or it could spray at the wrong time. The task tracker still lists the pump and solenoid valve as not bought (tentative).
4. **Real travel not measured.** X is set to 900 mm (800 mm paintable after margins), but the free stroke was not measured. Y uses the cut rail length (2489.2 mm), and the 50 mm margin is provisional.
5. **Nozzle width is a placeholder** (25 mm). Measure the real spray width and set `AURA_NOZZLE_WIDTH_MM`; it sets the row spacing.
6. **Photo-to-wall accuracy not proven.** 9 sample photos are done, and 7 of them agree on one distance to within about 4 mm (104–108 mm). That shows consistency, not accuracy: the true distance was never tape-measured.
7. **The app does not send to the robot.** G-code is downloaded, then sent with `serial_ctrl.py` from the command line.

> [!warning] Do not run a full wall plan with the sprayer connected yet
> The sketch answers "ok" to Y moves it does not make. Every row would be sprayed along the same line.

**Panel suggestions not built:** adjustable spray strength (PWM), low-paint alert (load cell), locking casters with leveling feet. The base does have wheels.

## Next steps

**Without the Y rail**
- [ ] Measure the true floor-to-marker height for the 2026-10-25 homography check ([[🧪 Calibration & Testing Log]] §1b)
- [ ] Measure the X free stroke
- [ ] Buy 4 lever limit switches
- [ ] Check the relay's ON level, then test the sprayer alone
- [ ] Try **Take photo** with the real camera and tape markers
- [ ] Test colour recommendations with at least 5 evaluators
- [ ] Merge the new app screens into `main` and rebuild `AURA.exe` (the current build still has the old screens)

**Once the Y rail is placed**
- [ ] Add Y to `aura_motion.ino`, then repeat the sync test
- [ ] Fit the limit switches and turn on homing
- [ ] Measure motion accuracy
- [ ] Full run without paint, then the first paint test

## Demo checklist
- [ ] Use the photos in `samples/`, not `website/assets/test_result_*.jpg` (those have results already drawn on them).
- [ ] Do **not** quote the old coverage or spray-efficiency figures (e.g. 96.5%); they came from those marked-up images.
- [ ] Do **not** compare mAP 0.780 (old model) with 0.665 (new model). They used different test sets; use 0.454 → 0.665.
- [ ] Use corner markers for any measurement shown. Without them the plan only assumes a 1 × 1 m wall.
- [ ] Run the app from source until `AURA.exe` is rebuilt.
- [ ] Say plainly that the robot runs on X only and has not painted. The Dashboard's **Robot** line reads "Not connected", which is correct: the app has no robot link.
- [ ] Close other programs using the webcam (black-frame issue).

## Open / to confirm
- **Build photos:** the Assembly Log still lists them as pending. They are evidence for Chapter 4.
- **Spending:** [[💰 Budget Tracker]] gives both ~PHP 3,640 and ~PHP 6,300. Pick one from the receipts.
- **Reminder note:** [[📌 Read First - Serial Controller & G-code Bridge Reminder]] is still marked open, though the controller is built and has run. Kurt to say if it can go.

## History: 2026-10-01 snapshot
Only the X / floor rails were being assembled, and the demo was a recorded video of the website. There was no firmware and no serial controller, and `samples/` was empty.

**Closed since then:**
- [x] Retrain (2026-10-03)
- [x] Sample wall photos (2026-10-21)
- [x] G-code bridge decided and built, including the Y flip (2026-12-28)
- [x] X firmware with `MOVE`, `SPRAY` and the ok/error replies (2026-12-28)
- [x] Defense date settled: January 2027
