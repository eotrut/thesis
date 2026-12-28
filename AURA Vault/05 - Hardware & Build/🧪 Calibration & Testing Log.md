---
tags: [hardware, testing, calibration, metrics]
created: 2026-03-29
status: active
---
# 🧪 Calibration & Testing Log

> [!info] Structured results feeding [[📝 Chapter 4 - Results]]. Metrics defined in [[📝 Chapter 3 - Methodology]]. Fill rows as tests run.

## 1. Motion Accuracy Tests
Commanded vs actual position; error in mm (target: minimize, define threshold e.g. ≤ 2 mm).

| Run | Commanded (X,Y) mm | Actual (X,Y) mm | Error X (mm) | Error Y (mm) | Notes |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |
| 4 | | | | | |
| 5 | | | | | |

## 1b. Camera → Wall Calibration (homography)

> [!info] Method in [[📐 Path Planning & G-code Generation]]. This is the one test that **can be run before the gantry exists** — it only needs a camera, a tape measure and a flat panel.

**Procedure**
1. Mark 4 corners on a flat test panel. Once the gantry is built these should be the corners of its **reachable envelope** — X = 4.5 ft / 1371.6 mm, Y = 9 ft / 2743.2 mm minus homing margin (see [[⚙️ Mechanical Design]]) — so the plan lands in the machine's own coordinate frame. Note: as of 2026-08-03, toolpath clipping is decided to clip against these **physical rail limits**, not the marker quad itself — see [[📐 Path Planning & G-code Generation]] § Envelope Clipping.
2. Measure their real positions with a tape. Record below.
3. Photograph as square-on as practical.
4. `camera-view.html` → **Toolpath** tab → *Pick corners* → click **top-left, top-right, bottom-right, bottom-left** in that order → enter envelope size → *Plan with these corners*.
5. Check the rectified background: **skew or stretch means a mis-clicked corner.**
6. Measure a few known features on the panel and compare against the millimetres the plan reports.

| Run | Envelope W×H (mm) | Camera angle (° off normal) | Feature measured | True (mm) | Reported (mm) | Error (mm) | Notes |
|---|---|---|---|---|---|---|---|
| 1 | | | | | | | |
| 2 | | | | | | | |
| 3 | | | | | | | |

> [!tip] Vary the camera angle deliberately across runs
> The point of the homography is that it should hold up off-axis. Shooting run 1 at ~0°, run 2 at ~15°, run 3 at ~30° turns this table into evidence for Chapter 4 rather than a single unrepeated measurement.

> [!warning] Lens distortion is not corrected
> A homography fixes perspective only. If error is near-zero at the markers but grows toward the mid-edges, that is barrel distortion and needs a separate intrinsic calibration (checkerboard → `cv2.undistort`) applied before the homography. Record whether the measured error justifies it.

> [!note] 2026-10-25 homography run on `samples/wall_01`–`wall_09` (provisional — true value still to be measured)
> **Setup:** 4 blue-tape corner markers, tape-measured 4.5 ft × 9 ft (1371.6 × 2743.2 mm), see `samples/wall_measurements.md`. Camera: iPhone 13 Pro Max rear, **0.5x ultra-wide** (used because the room is too small for 1x). Lens distortion was **not** separately corrected. Camera angles are visual estimates (front / mild / steep), not measured degrees.
> **Result so far:** all 9 photos solve and rectify to an upright rectangle; floor line stays straight and level. Feature check = distance from the bottom-marker line to the floor/wall edge. In 7 of 9 photos the homography reports **104–108 mm** (mean ~107 mm, spread ~4 mm) across front, mild and steep angles, so it is repeatable across viewpoints. Photos 03 and 05 are excluded for this feature because the bottom markers sit near the bottom edge of the frame and the image border was picked up instead of the floor edge.
> **Still missing:** the tape-measured true floor-to-marker height. Until then this shows consistency (precision), not accuracy. Fill rows 1–3 of the table above once measured.
> **Known caveats:** top-right marker sits on the aircon backplate (not on the wall plane); markers are blobs, not X's, so corner clicks carry about a pixel or two of error.

## 2. Spray Consistency Tests
Coverage and uniformity per burst/pass.

| Run | Feedrate | Flow setting | Coverage % | Uniformity (visual/pixel) | Notes |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

## 3. Segmentation Accuracy Tests
Per test image vs ground-truth mask.

| Image | Ground truth | Predicted | IoU | Pixel Acc | Notes |
|---|---|---|---|---|---|
| img_01 | | | | | |
| img_02 | | | | | |
| img_03 | | | | | |

## 4. Color Reproduction Tests
Recommended vs applied color (delta-E / RGB diff).

| Test | Recommended RGB | Applied RGB | ΔE | RGB diff | Notes |
|---|---|---|---|---|---|
| 1 | | | | | |
| 2 | | | | | |
| 3 | | | | | |

## 5. Overall Output Quality (per painted test)
Qualitative visual inspection (1–5): smoothness, alignment, finish.

| Test | Design | Smoothness (1-5) | Alignment (1-5) | Finish (1-5) | Overall (1-5) | Notes |
|---|---|---|---|---|---|---|
| 1 | | | | | | |
| 2 | | | | | | |
| 3 | | | | | | |

> [!tip] Record raw photos and CSV exports alongside each table for traceability in the defense.

---

## 6. X-Axis Dual-Motor Sync Test

> [!info] Procedure added 2026-11-22 — **not yet run.** Kurt fills the blank result fields. Do this before the Motion Accuracy runs in §1. Hardware context: [[⚙️ Mechanical Design]] § Travel Range and [[🔧 Assembly Log]] (2026-11-22).

> [!warning] No limit switches are installed
> Nothing stops the carriage except the commanded step count. If the plate is driven too far it hits a motor. Keep a hand on the power switch for every move, and limit moves by **step count, not time**. Do not send a HOME command or call `homeAxes()` from [[arduino_motion_handler.ino]] while the switches are missing: it steps until a limit switch reads LOW, so it would drive into the end of the rail.

> [!warning] Pre-test checks (added 2026-12-28)
> - **Do not upload the [[arduino_motion_handler.ino]] snippet as is.** It acts on `G28` (homing), which drives until a limit switch triggers, and no switches were installed as of 2026-11-22.
> - **Make the first move 10 mm (1,600 steps)** and confirm both ends move the same direction before the ±100 mm moves. The snippet's `XR_DIR_INVERT = true` is an assumption about how the motors face.
> - Measure both ends of the plate from the rail ends before and after each move; the two changes should match.

**Fixed values**
- Two NEMA 23 motors drive X in sync, one at each end of the plate.
- TB6600 drivers at 1/32 microstepping (6400 steps/rev), 3 A.
- GT2 belt, 20-tooth pulley = 40 mm per rev, so **160 steps/mm**.
- Rail cut to 3.75 ft (45 in = **1143.0 mm**). The software X envelope (`AURA_TRAVEL_X_MM` = 1143.0) is this bare rail length. The real stroke is shorter, because the carriage plate, motors, pulleys and brackets take up space at each end.

**Procedure**
1. **Measure the free stroke by hand.** Power off or disable the drivers so the carriage moves freely. Push the plate gently to each end until it is about to touch a motor, pulley or bracket, and mark the rail at the plate's edge. Measure between the marks = **free stroke (mm)**.
2. **Safe stroke = free stroke − 2 × 30 mm** (30 mm buffer at each end). Hold back more if a belt clamp or bolt head sticks out.
3. **Convert to steps: steps = mm × 160** (e.g. 1000 mm = 160,000 steps).
4. **Estimate the time (estimate only).** The [[arduino_motion_handler.ino]] snippet waits about 300 µs per step (plus two 5 µs pulse delays), roughly 20 mm/s, so 1000 mm takes about 50 s. **Record the actual step delay used in the test sketch**, because it may differ.
5. **Sync test.** Start with the carriage in the middle of the rail. Move ±100 mm first, then work up step by step to the full safe stroke. Keep a hand on the power switch.
6. **Send both X motors exactly the same step count.** Watch whether both ends of the plate stay level. If one motor loses steps, the plate skews and hits the motor on that side first.

| Distance | Steps (×160) | Time at ~20 mm/s |
|---|---|---|
| 100 mm | 16,000 | ≈ 5 s |
| 200 mm | 32,000 | ≈ 10 s |
| 500 mm | 80,000 | ≈ 25 s |
| 1000 mm | 160,000 | ≈ 50 s |

**Results** (fill in when run)

| Field | Result |
|---|---|
| Date | 2026-12-28 |
| Plate length (mm) | 90 (plate is 9 cm wide) |
| Free stroke (mm) | |
| End buffers used (mm, each side) | |
| Safe stroke (mm) | |
| Safe stroke in steps | |
| Step delay in the sketch (µs) | 600, then 300 (about 40 mm/s) from 16:51 (80 steps/mm; drivers at 3200 pulses/rev. Earlier runs on 2026-12-28 used 160 steps/mm, so their on-screen distances were half the real ones) |
| Measured speed (mm/s) | |
| Time for the full safe stroke (s) | |
| Did both ends stay level (Y/N, plus notes) | Y: **passed with no load (2026-12-28)**: both move the same direction, ran even at about 100 mm/s, out to the 900 mm end point (per Kurt). Full free stroke not run |
| Lost steps or skew seen | None: after trips to the end point and back, both plates land on their pencil marks (per Kurt, 17:11). Repeat once the Y-axis is mounted |
| Any contact with motors or brackets | |

> [!note] 2026-12-28: start and end points set
> Start = pencil marks (0). End point saved at **900.00 mm commanded** (16:49, `backend/tools/x_jog_log.csv`). This equals the sketch's 900 mm limit. Kurt confirmed 900 mm is where he wanted to stop. 16:54: sketch changed to ramp from 300 to 150 µs step delay (about 70 mm/s top) to go faster; not yet tested. 16:56: top step delay lowered to 100 µs (about 100 mm/s) on request. 17:00: Kurt reports it ran clean and pretty even, plates unloaded. 17:07: both X plates tape-measured at 99 cm for 900 mm commanded (10% over). Cause not yet known (measuring point, or travel per rev differs from 40 mm); STEPS_PER_MM left at 80 until a 100 mm check. 17:08: Kurt thinks he measured from one plate edge to the other; plate is 9 cm wide, so 99 - 9 = 90 cm, matching the 900 mm commanded. Same-edge re-measurement not yet done. Tape measurement on both rails not yet recorded.

> [!todo] Follow-up — required before the pending toolpath commit
> Once the safe stroke is measured, update `AURA_TRAVEL_X_MM` (and `AURA_TRAVEL_MARGIN_MM`, still a provisional 50 mm) in `backend/toolpath_generator.py` to the measured values. The same re-measurement applies to Y once the Y-axis is mounted. See [[📐 Path Planning & G-code Generation]] § Envelope Clipping.
>
> 2026-12-28: Kurt chose **900 mm** as the X travel limit (run unloaded, 0 = start marks). `TRAVEL_X_MM` in `backend/toolpath_generator.py` changed from 1143.0 to 900.0 (not committed); with the 50 mm margin the paintable width is 800 mm. Free stroke not measured.
