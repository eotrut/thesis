---
tags: [project-management, tasks, tracker]
created: 2026-03-29
updated: 2026-12-28
status: active
---
# 📋 Master Task Tracker

> [!info] How to use
> Tasks are grouped by phase. Check items as you complete them. Home dashboard pulls from this note via Dataview. Related: [[📅 Timeline & Milestones]] · [[⚠️ Risk Register]].

## Phase 0 — Planning & Concept Paper
- [x] Concept paper written and submitted (29/03/2026)
- [x] Literature review completed
- [x] System architecture (IPO) defined
- [x] Hardware components identified
- [x] Budget estimated
- [x] Research questions & objectives locked
- [x] Scope and delimitations defined

## Phase 1 — Hardware Procurement & Assembly
- [x] Source and purchase aluminum extrusion rails
- [x] Purchase Arduino Mega ~~+ RAMPS 1.4~~ — **RAMPS bought but not used** (₱380 sunk); the Mega is wired directly to the TB6600s, see [[🔌 Electronics & Wiring]]
- [x] Purchase NEMA 23 motors (×3) — **3 of 3 procured** (confirmed by Kurt 2026-10-02); two allocated to X (dual-X), one to Y
- [x] Purchase TB6600 drivers (×3) — **3 of 3 procured** (confirmed by Kurt 2026-10-02); third is for Y
- [x] Purchase GT2 belts, pulleys, bearings
- [x] Purchase 24V 30A PSU
- [x] Purchase spray nozzle / airbrush mechanism — **paint sprayer procured (confirmed 2026-11-22), not yet tested or mounted**
- [ ] Purchase pump and solenoid valve (tentative)
- [x] Assemble X-axis base rail — **done per Kurt 2026-11-22**; X rails cut by 9 in (belt too short), wheels fitted to the base platform; not yet photographed, see [[🔧 Assembly Log]]
- [ ] Assemble Y-axis vertical column — **rail cut by 10 in (9 ft → 8 ft 2 in) on 2026-11-22; not yet mounted; check bracket support** (being mounted as of 2026-12-13; not yet placed as of 2026-12-28)
- [x] Wire motors to drivers
- [x] Wire drivers directly to Arduino Mega (no RAMPS) — X-left on pins 3/4/5 bench tested 2026-08-03; X-right and Y pending
- [x] Test motor movement (no load) — single motor bench tested 2026-08-03 at 3A, 1/32 microstepping, ENA confirmed active-low
- [ ] Calibrate limit switches / homing — *X limit switches: none in hand as of 2026-12-28, to be bought*

## Phase 2 — Firmware & Motion Control
- [ ] Flash Arduino with **custom firmware** (not GRBL — no RAMPS/Marlin in the build). Must drive **both X drivers from one step routine** (R-02 mitigation) and parse the custom command set
- [x] Define G-code command set — `G0` rapid (dry), `G1` paint move, `M3`/`M5` spray on/off, absolute mm at 2 dp. Emitted by `events_to_gcode()`, documented in [[📐 Path Planning & G-code Generation]]. Still to add during tuning: `F` feed rate and a `G21`/`G90` preamble
- [x] **Decide the G-code bridge** — *2026-12-28: translate in `serial_ctrl.py`* ([[🖥️ Serial Communication Protocol]])
- [ ] Python serial controller (`backend/serial_ctrl.py`) — *written 2026-12-28; first run on the X rails the same day with `aura_motion.ino`* ([[📌 Read First - Serial Controller & G-code Bridge Reminder]])
- [ ] Add to the G-code emitter before it meets real hardware: `G28`/homing, `G21`/`G90` preamble, `F` feed rate, and the **+y-down → machine-frame Y flip** (wall space is top-left origin, +y down; see [[📐 Path Planning & G-code Generation]])
- [ ] Sync test of both X rails and measure free stroke (planned 2026-12-28) — [[🧪 Calibration & Testing Log]] §6. *2026-12-28: sync passed with no load; free stroke not yet measured; repeat sync with Y mounted.*
- [ ] Test XY movement to commanded coordinates
- [ ] Measure positional error (motion accuracy test)
- [ ] Tune stepper speed, acceleration, microstepping

## Phase 3 — AI Model Development
- [x] Choose model architecture — **YOLOv8 segmentation** (transfer learning on COCO weights, confirmed with advisor; supersedes earlier MobileNet/DeepLab plan)
- [x] Roboflow: create Instance Segmentation project + lock class list (wall, door, window)
- [x] Roboflow: bootstrap dataset forked — "wall detection" by Meguro (Universe, 480 real photos, classes: wall/door/window/sign/other). Confirmed: annotations are already polygon masks despite Universe listing it as "Object Detection" (that label described the published demo model, not the underlying label data) — usable as-is, no re-annotation needed on this set
- [x] Roboflow: shoot 100–200+ custom photos with actual camera/tripod rig (varied lighting/angle/distance)
- [x] Roboflow: upload custom photos into the (forked) Instance Segmentation project
- [x] Roboflow: annotate custom photos as polygons (Smart Polygon / "Find Objects with AI" tool) — only obstacle classes (door/window/sign/other) strictly need tracing; wall = complement of those
- [x] Roboflow: split (70/20/10) + preprocess (resize 640×640) + augment (flip, ±10° rotation (corrected from ±15°, 2026-10-02), brightness/exposure, slight blur — no vertical flip)
- [x] Roboflow: generate dataset version
- [x] Roboflow: export as YOLOv8-seg format, save API snippet
- [x] Kaggle: create notebook, attach T4 GPU, pull dataset via Roboflow API snippet
- [x] Kaggle: test zero-shot YOLOv8 COCO weights on real wall photos first
- [x] Kaggle: fine-tune YOLOv8-seg (only if zero-shot insufficient)
- [x] Evaluate segmentation accuracy (IoU / pixel accuracy)
- [x] Download trained `.pt` weights to laptop
- [x] Integrate model inference into Python pipeline
- [x] Connect segmentation output to path planner — **done (2026-08-03)**, see [[📐 Path Planning & G-code Generation]]. Coordinate mapping (homography + uncalibrated fallback), raster toolpath generator with obstacle subtraction, G-code serialization, `/api/toolpath`, and a Toolpath tab on `camera-view.html` with click-to-pick corner calibration. Verified against `best.pt` on the test images; G-code is emitted but nothing sends it yet
- [ ] Validate the homography against a tape-measured test panel — **can be done now**, no gantry needed; table ready in [[🧪 Calibration & Testing Log]] §1b
- [x] Decide envelope-clipping behaviour — **clip, not reject** (2026-08-03). Implemented: clipped against the physical rails (1371.6 × 2743.2 mm less a 50 mm provisional homing margin), not the marker quad, with a soft-limit backstop at G-code emission. See [[📐 Path Planning & G-code Generation]] § Envelope Clipping
- [x] **Shoot real wall photos into `samples/`** — **done 2026-10-21**: 9 photos (front/mild/steep angles, mixed lighting), 4.5 ft × 9 ft marker rectangle, see `samples/wall_measurements.md`. Original note follows: — every coverage figure so far comes from annotated exports, not photographs. Highest priority is a wall with 4 tape-measured corner markers at ~0°/15°/30°: it unblocks [[🧪 Calibration & Testing Log]] §1b and yields real Chapter 4 data **with no gantry needed**. Hold this set out of Roboflow training
- [x] Develop color recommendation module (K-means + harmony rules) — parked, not current focus
- [ ] Test color recommendations with evaluators (qualitative, n≥5)

> [!info] 2026-10-01 — dataset
> Kurt confirmed the dataset is annotated to **1,000 images**. Retrain **done 2026-10-03** (mAP@0.50 0.665 on a 101-image test set vs 0.454 for the 300-image model on the same set) — see [[🔮 Segmentation Model]] Run 3 results.

## Phase 4 — System Integration

> [!info] Prototype-defense readiness (2026-10-01) — see [[🧭 Prototype Defense Readiness]] for what is and isn't integration-ready.
- [ ] Connect laptop AI pipeline to Arduino serial
- [ ] Synchronize spray on/off with gantry position
- [ ] Full dry-run test (no paint)
- [ ] First live paint test (single color, simple shape)
- [ ] Multi-color region test
- [ ] Simple mural design test
- [ ] Record all evaluation metrics

## Phase 5 — Thesis Writing & Defense
- [x] Complete Chapter 3 (Methodology)
- [ ] Complete Chapter 4 (Results) — after testing
- [ ] Complete Chapter 5 (Discussion)
- [ ] Compile full references in APA format
- [ ] Internal review / proofreading
- [x] Submit draft to adviser
- [x] Revise based on feedback
- [x] Prepare defense presentation
- [x] Conduct mock defense
- [x] Proposal defense (2026-08-08) — accepted, with six follow-up recommendations, see Phase 6 below
- [ ] Final defense

## Phase 6 — Post-Defense Enhancements (Panel Recommendations, 2026-08-08)
> Full context: [[🎯 Post-Defense Recommendations & Action Items]]

- [x] Color module: accept a second reference-image upload, blend its extracted seed with the room's own — **done 2026-08-08** (70/30 LCh blend, circular-mean hue), see [[🎨 Color Recommendation Module]] § As-built record
- [x] Color module: add demographic "for whom" category input with evidence-based LCh bias — **done 2026-08-08** (`CATEGORY_BIAS`, 7 categories, dropdown), see [[🎨 Color Recommendation Module]] and new RRL ([[📚 Literature Review Master]] Theme 7, [[📝 Chapter 2 - Review of Related Literature]] § 2.8b)
- [ ] Color module: eyeball the seven categories against **real** room photos and tune the bias constants — blocked on the `samples/` shoot; only synthetic frames tested so far
- [x] Camera view: add + erase mask-correction brush on Upload/Playback and Toolpath modes — **done 2026-08-15**, shared modal editor, one corrected mask per image carried across both views, see [[🔮 Segmentation Model]] § Manual Mask Correction (Brush Tool)
- [x] Backend: extend `/api/segment`/`/api/toolpath` with the mask-correction payload — **done 2026-08-15**, `mask_correction` op-list field applied in `backend/mask_correction.py`; also accepted on `/api/recommend-colors` (API only, no editor on that page yet), see [[🔌 Backend API & Web Integration]] § Manual mask correction
- [x] Camera view: ✨ smart select (click a region) alongside the brush — **done 2026-08-16**, MobileSAM via the already-pinned ultralytics + a colour-wand fallback, `POST /api/smart-select`, see [[🔮 Segmentation Model]] § Smart Select
- [x] ~~Copy `mobile_sam.pt` (38 MB) onto the demo machine~~ — **N/A, resolved 2026-08-16**: the demo machine *is* Kurt's current dev laptop (RTX 3050), where the file already lives from the smart-select build/validation. No separate copy step needed.
- [x] Add SAM / MobileSAM to the RRL (Theme 3) — **vault done 2026-08-16**, see [[📚 Literature Review Master]] Theme 3 and [[📝 Chapter 2 - Review of Related Literature]] §2.6; manuscript paste-in text (citation-verified) delivered to Kurt same day, see [[📝 Writing Notes & Advisor Feedback]] § 2026-08-16 — still pending paste into the live Google Doc
- [ ] Hardware: source and mount a load cell + HX711 under the paint reservoir, calibrate, wire a low-paint alert into `/api/status` — see [[💧 Spray System Design]]
- [ ] Hardware: source and mount locking swivel casters + leveling feet — see [[⚙️ Mechanical Design]]
- [ ] Firmware/protocol: add a PWM spray-duty command to the serial protocol and Arduino sketch — see [[💧 Spray System Design]], [[🖥️ Serial Communication Protocol]]
- [ ] **Software: update the toolpath envelope for the shortened rails** (X ~1143 mm, Y ~2489 mm, less margin) and re-measure real travel — added 2026-11-22, see [[⚙️ Mechanical Design]] § Travel Range
  - 2026-12-28: Kurt chose **900 mm** as the X travel limit (run unloaded, 0 = start marks). `TRAVEL_X_MM` in `backend/toolpath_generator.py` changed from 1143.0 to 900.0 (committed 2026-12-28); with the 50 mm margin the paintable width is 800 mm. Free stroke not measured.
  - 2026-12-29: desktop app now shows these numbers (Dashboard → Rig Setup) and draws the robot's reach on calibrated plans, see [[🎯 Prototype Defense - Panel Recommendations (Oct 2026)]] § Stage 6. Still open: measured X free stroke and real Y travel.
- [ ] Update Chapter 2 RRL in the actual manuscript — **citation-verified paste text delivered to Kurt 2026-08-16** (8 of 9 sources confirmed real via web search; Huang et al. 2009 flagged unverifiable), see [[📝 Chapter 2 - Review of Related Literature]] § 2.8b and [[📝 Writing Notes & Advisor Feedback]] § 2026-08-16 — still pending paste into the live Google Doc

## Phase 7 — Prototype Defense Panel Changes: Desktop App (2026-10)
> Full context: [[🎯 Prototype Defense - Panel Recommendations (Oct 2026)]] · hardware: no changes asked

- [x] Desktop app shell: Flask backend + pywebview window, Dashboard / Color Recommendation / Camera View only — **done 2026-10-14** (`f959858`)
- [x] Windows packages: CPU (hand out) + CUDA builds from one PyInstaller recipe; GPU if available, CPU fallback — **done 2026-10-14** (`dee9db1`), CPU 245 MB zipped, GPU 2.33 GB zipped
- [x] Color Recommendation: demographic templates (7 categories, research-supported palettes, credited Commons photos), alongside the camera scan — **done 2026-10-14** (`6f55029`)
- [x] Warm design-studio UI with bundled offline fonts (Fraunces + DM Sans) — **done 2026-10-15** (`daa1ed8`)
- [x] Licenses screen + `LICENSES.txt` in each build — **done 2026-10-15** (`40700ed`)
- [x] Repo licence AGPL-3.0, dataset credit, README updates, pushed and merged to `main` at `ae6b972` — **done 2026-10-15**
- [ ] Ask the adviser whether HAU has rules on who owns thesis software
- [ ] Rotate the Roboflow API key
- [ ] Test `AURA-CPU.zip` on a second laptop that has never had Python (also shows the SmartScreen warning)
- [ ] Thesis paper updates for the desktop app — list in [[📝 Writing Notes & Advisor Feedback]] under "2026-10-15"
- [ ] GitHub Release `v2.0-desktop` with `AURA-CPU.zip` — **draft created 2026-10-18, publishing on hold** (zip contains the trained model files; Kurt holding off). The GPU zip is over GitHub's 2 GB per-file limit, so it is not attached.
