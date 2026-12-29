---
tags: [hardware, build, log]
created: 2026-03-29
updated: 2026-12-28
status: active
---
# 🔧 Assembly Log

> [!info] One entry per build session. Photograph everything (evidence for Chapter 4 + defense). Related: [[⚙️ Mechanical Design]] · [[🔌 Electronics & Wiring]] · [[🧪 Calibration & Testing Log]].

## 2026-03-29 — Planning Phase Complete
**What was done:** Concept paper submitted. Finalized architecture (IPO), hardware stack, and budget. Locked key decisions: dual-X NEMA 23, TB6600 drivers, Arduino Mega + RAMPS, laptop-side AI.
**Issues encountered:** None (design phase).
**How resolved:** —
**Next steps:** Finalize BOM suppliers; place procurement wave 1 (frame, motors, drivers, controller) in May.
**Photos/evidence:** Concept paper PDF in project files.

---

## 2026-07-30 — All Parts Procured; Build Phase Starting
**What was done:** All components for the gantry system have been purchased. Procurement is complete. Team is transitioning from planning/AI work into physical build.
**Issues encountered:** Open design decision — **V-slot rail configuration for the bottom axis**: debating whether to use **two V-slot rails** (one on each side of the bottom) or **one rail** (center). Trade-offs under consideration:
- **Two rails (dual bottom):** More stable, better load distribution, reduces racking risk on the bottom axis — but adds cost and complexity in alignment.
- **One rail (single bottom):** Simpler, cheaper, less alignment work — but higher racking risk if the load isn't centered.
**How resolved:** **Decided 2026-08-04 — dual V-slot rails** on the bottom axis, for load distribution/racking resistance over the simpler single-rail option (see [[⚙️ Mechanical Design]]).
**Next steps:**
  - Begin gantry frame assembly once all remaining parts (incl. any rail-specific hardware still incoming) have arrived
  - Document frame assembly with photos for Chapter 4 evidence
**Photos/evidence:** Pending — will photograph build sessions.

---

## 2026-08-03 — First Power-On + Motor Test
**What was done:** Standalone bench test of one NEMA23 + TB6600 + Arduino Mega 2560 on a breadboard. Established and verified full signal chain: Arduino → TB6600 → NEMA23. Motor confirmed spinning smoothly in both directions under software control.

**Hardware used:** Arduino Mega 2560, TB6600 stepper driver, NEMA23 motor (with timing pulley installed), 24V 30A PSU, breadboard.

**Wiring (TB6600 signal side → Arduino):**
- PUL− / DIR− / ENA− → shared GND rail → Arduino GND
- PUL+ → Arduino pin 3
- DIR+ → Arduino pin 4
- ENA+ → Arduino pin 5

**Driver settings:** Current = 3A (matched to NEMA23 spec). Microstepping = all DIP switches OFF → 32 microsteps / 6400 pulses per revolution.

**Issues encountered:**
1. Motor did nothing on first power-on despite correct PUL/DIR wiring.
2. Root cause: TB6600 ENA pin is **active-low** on this unit. Tying ENA+ to 5V was actively disabling the driver, not enabling it.

**How resolved:**
1. Disconnected ENA entirely — motor began spinning immediately (TB6600 defaults to enabled when ENA is floating).
2. Rewired ENA+ to Arduino pin 5 for software control. Code pulls ENA LOW to enable, HIGH to disable (de-energizes coils during idle to reduce heat).

**Test code behavior:** Motor spins 6400 steps CW → 1s pause → 6400 steps CCW → 1s pause → de-energizes for 2s → repeats. Running smoothly.

**Next steps:**
- Test second NEMA23 + TB6600 unit the same way
- Wire both X motors directly to the Mega (X-left 3/4/5, X-right 6/7/8) once the gantry frame is assembled — **not** to a RAMPS board, which is no longer in the build
- Confirm both X drivers step from one routine before belting up; a desync here is R-02
- Verify direction convention matches intended X/Y axis orientation on the wall, and invert X-right DIR if the motors face opposite ways

**Photos/evidence:** Pending.

---

## 2026-10-01 — Frame Assembly Started (X / floor rails)
**What was done:** Assembly of the **X-axis and floor rails** has begun. Per Kurt (2026-10-01) this is the **only hardware progress so far** — the Y column, carriage, belts, motor mounting, spray system and wiring into the frame have not started.
**Status check (2026-10-01):** This corrects the 2026-07-30 entry's "all parts procured". Actual state: **Y motor and driver outstanding** (borrowed/spare unit planned), **spray nozzle, pump and solenoid not bought**, limit switches/homing not calibrated. Only one NEMA23 + TB6600 has been bench-tested (2026-08-03).
**Issues encountered:** None logged yet.
**How resolved:** —
**Next steps:**
- Photograph the rails as built (square, dual-bottom V-slot per the 2026-08-04 decision) — nothing is photographed yet
- Measure real travel on the built rails and replace the provisional 50 mm homing margin (`AURA_TRAVEL_MARGIN_MM`)
- Mount both X motors/pulleys, then test the second NEMA23 + TB6600
**Photos/evidence:** Pending.

> [!note] Which rails exactly
> Kurt described the progress as "x/floor rails". The vault does not record which rails are fully built vs. in progress — fill that in when photographing.

---

## [Date] — Frame Assembly (X-axis)
**What was done:**
**Issues encountered:**
**How resolved:**
**Next steps:**
**Photos/evidence:**

---

## [Date] — Frame Assembly (Y-axis + carriage)
**What was done:**
**Issues encountered:**
**How resolved:**
**Next steps:**
**Photos/evidence:**

---

## [Date] — Wiring (motors → TB6600 drivers → Arduino Mega, direct)
**What was done:**
**Issues encountered:**
**How resolved:**
**Next steps:**
**Photos/evidence:**

---

## [Date] — Spray System Mounting
**What was done:**
**Issues encountered:**
**How resolved:**
**Next steps:**
**Photos/evidence:**

---

## 2026-10-02 — Procurement correction (motors and drivers)
**What was done:** Per Kurt (2026-10-02), **all 3 NEMA 23 motors and all 3 TB6600 drivers are procured.** This supersedes the 2026-10-01 status check above that listed the Y motor and driver as outstanding (and the borrowed/spare-unit plan). The third driver and the Y motor are not yet wired or bench-tested; only the first NEMA23 + TB6600 pair was tested (2026-08-03).
**Still outstanding:** spray nozzle, pump and solenoid (not bought); limit switches and homing not calibrated; wiring into the frame.
**Budget note:** Test paint (item 17) is now written as a tentative ~PHP 800 estimate in the [[💰 Budget Tracker]] and [[🛒 Bill of Materials]].
**Deck/paper follow-up:** Slide 18 (build status), slide 17 (budget), the script and the paper's build-status sentences were updated to match.

---

## 2026-11-22 — Status sync: rail cuts, wheels, sprayer, dual-X sync
**What was done (per Kurt, 2026-11-22):**
- **Wheels fitted to the base platform** (the gantry frame now rolls).
- **Paint sprayer procured — not yet tested or mounted.**
- **Dual X stepper motors running in sync** (listed as working; final sync checks continue during motion testing).
- **Y-axis column not yet mounted.**
- **Y rail cut by 10 in** (9 ft → 8 ft 2 in, 2743.2 → ~2489 mm). Reasons: at full 9 ft the column hit the ceiling when stood on the platform, and the bracket may not support a 9 ft column.
- **X rails cut by 9 in** (4.5 ft → 3.75 ft, 1371.6 → ~1143 mm). Reason: the GT2 belt was too short to leave enough allowance for smooth carriage travel. Cutting was chosen over buying a longer belt (weeks of shipping plus cost; the cutting tool is on hand). Justification: the base platform is now wheeled and the gantry is repositioned along the wall anyway (multi-position painting is the plan, see [[⚙️ Mechanical Design]]), so X rail length matters less.
**Issues encountered:** Belt too short for the original X length; Y column too tall for the room ceiling and a bracket-load worry at 9 ft.
**How resolved:** Both rails shortened (above).
**Software follow-up (not done):** the toolpath envelope still uses 1371.6 × 2743.2 mm less a 50 mm margin. It must be updated to the shortened rails and re-measured on the built frame. See [[📐 Path Planning & G-code Generation]] § Envelope Clipping.
**Next steps:** mount the Y-axis and check bracket support; limit switches + homing; test the sprayer; measure real travel on the cut rails.
**Photos/evidence:** Pending.

---

## 2026-11-22 — X-axis dual-motor sync test logged
**What was done:** Wrote the test procedure (not yet run) for measuring the real X free stroke and checking that both X motors keep the plate level. Steps, formulas and blank result fields: [[🧪 Calibration & Testing Log#6. X-Axis Dual-Motor Sync Test|X-axis dual-motor sync test]].
**Next steps:** run it, then update `AURA_TRAVEL_X_MM` and `AURA_TRAVEL_MARGIN_MM` in `backend/toolpath_generator.py` before the pending toolpath commit. Repeat for Y once the Y-axis is mounted.

---

## 2026-12-13 — Status (per Kurt)
- Rail sizes unchanged since 2026-11-22.
- Y-axis still being mounted; real travel still being measured.
- Serial controller and G-code bridge still not built.

## 2026-12-28 — Sync test of both X rails (passed, no load)

**Wiring used** (Mega 2560 direct to the TB6600s): Motor 1 (top) PUL+ 3, DIR+ 4, ENA+ 5; Motor 2 (bottom) PUL+ 6, DIR+ 7, ENA+ 8. All PUL−/DIR−/ENA− to the breadboard blue rail, then one wire to Mega GND. Motor coil wires and 24 V stay off the breadboard.

**Drivers:** 3200 pulses/rev, 3 A (switches 3 and 5 ON, per Kurt) = **80 steps/mm**.

**Software**
- Arduino sketch: [[x_sync_jog.ino]] (Motor 2 direction inverted; ramp 300 → 100 µs, about 100 mm/s top).
- Laptop controller: `backend/tools/x_jog_controller.py` (start with `x_jog_controller.bat`): jog buttons, STOP, Back to marks, Release motors, Set 0, Save END POINT, Go to END POINT. Moves are logged to `x_jog_log.csv`.

**Results** (details: [[🧪 Calibration & Testing Log]] §6)
- Both plates move the same direction and ran even at about 100 mm/s, plates empty.
- End point saved at 900 mm from the pencil marks; plates land back on the marks.
- Tape read 99 cm on both, likely edge to opposite edge; minus the 9 cm plate width = 90 cm. Same-edge re-check not done.

**Decision:** X travel limit = **900 mm** (toolpath default changed). Free stroke not measured. Y rail not yet placed.

**Later the same day:** no limit switches in hand (to be bought), so work moved to the serial controller. `backend/serial_ctrl.py` translates the toolpath G-code into `MOVE`/`SPRAY` commands; tested against a fake Arduino only. Details: [[🖥️ Serial Communication Protocol]].

**Then:** [[aura_motion.ino]] written for those commands and tested in simulation.

**First hardware run** (about 17:46): `sample_stripes.gcode` sent from the laptop over COM4; Kurt reports it looks about right. Both plates ended exactly on the pencil marks. First time toolpath G-code has driven the motors.

**Next session:** buy 6 lever limit switches (4 to fit, 2 spare; raised from 4 on 2026-12-30; none in hand); check whether the spray relay switches on HIGH or LOW before wiring it to pin 12; test the sprayer on its own; push the local commits to GitHub.

**Later:** check camera-to-wall measurements against a tape-measured panel; place the Y rail, then repeat the sync test with it mounted.
