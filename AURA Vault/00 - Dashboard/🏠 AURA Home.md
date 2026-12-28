---
tags: [dashboard, moc, aura]
created: 2026-03-29
updated: 2026-12-28
status: active
---
# 🏠 AURA — Home

> **AURA — Autonomous Unified Robotic Adaptive**
> *AURA (Autonomous Unified Robotic Adaptive): AI-Based Autonomous Wall Painting Robot Integrating Deep Learning Segmentation, Color Recommendation, and Adaptive Spray Control*
> Bachelor of Science in Computer Engineering — School of Engineering and Architecture
> **Holy Angel University**, Angeles City, Pampanga, Philippines
> Researchers: **Manabat, Kurt Robyn A.** · David, Reymon Jr G. · Usi, Lester
> Concept Paper submitted: **29 March 2026**

---

---

## 📊 Status Panel

| Field | Value |
|---|---|
| **Current Phase** | Phase 2 — Gantry Build. Dual-X sync test passed with no load; serial controller written, firmware for it not yet (2026-12-28). Y rail not yet placed |
| **AI Status** | ✅ 1,000-image retrain done (2026-10-03) — mAP@0.50 **0.665**, precision **0.773**, recall **0.586** on a 101-image test set; the 300-image model scores 0.454 / 0.691 / 0.428 on those same images. The earlier 0.780 was a different 29-image test set — don't compare across test sets. Details: [[🔮 Segmentation Model]] |
| **Software Status** | ✅ Model behind local Flask API; desktop app delivered (2026-10, [[📋 Master Task Tracker]] Phase 7). `serial_ctrl.py` written and tested against a fake Arduino (2026-12-28), not yet on hardware |
| **Hardware Status** | 🔧 Wheels on base; X rails cut to 3.75 ft (~1143 mm), Y rail to 8 ft 2 in (~2489 mm). Dual-X motors reported in sync 2026-11-22; sync test of both X rails passed with no load 2026-12-28. Y rail not yet placed (2026-12-28). Sprayer procured, untested. No limit switches yet; X switches planned 2026-12-28. See [[🔧 Assembly Log]] |
| **Open Decision** | None on the bridge: G-code is translated in `serial_ctrl.py` (decided 2026-12-28). See [[🖥️ Serial Communication Protocol]] |
| **Next Milestone** | Arduino sketch for `MOVE`/`SPRAY` → first run on hardware; X limit switches once bought |
| **Budget Cap** | PHP 35,000 |
| **Budget Committed** | ~PHP 6,300 (pre-build) — update after hardware purchases confirmed |
| **Budget Remaining** | ~PHP 28,700 |
| **Defense Target** | Final defense January 2027 |
| **Lead Researcher** | Manabat, Kurt Robyn A. |

---

## 🗺️ Navigation (Map of Content)

- **Project Management** — [[📋 Master Task Tracker]] · [[📅 Timeline & Milestones]] · [[💰 Budget Tracker]] · [[⚠️ Risk Register]]
- **Research** — [[📚 Literature Review Master]] · [[🔍 Research Gaps & Justification]]
- **System Design** — [[🏗️ System Architecture Overview]] · [[⚙️ Mechanical Design]] · [[🔌 Electronics & Wiring]] · [[🧠 AI & Software Design]] · [[💧 Spray System Design]]
- **AI & Code** — [[🔮 Segmentation Model]] · [[🎨 Color Recommendation Module]] · [[🔌 Backend API & Web Integration]] · [[🖥️ Serial Communication Protocol]] · [[📐 Path Planning & G-code Generation]]
- **Hardware & Build** — [[🛒 Bill of Materials]] · [[🔧 Assembly Log]] · [[🧪 Calibration & Testing Log]]
- **Thesis Paper** — [[📝 Chapter 1 - Introduction]] · [[📝 Chapter 2 - Review of Related Literature]] · [[📝 Chapter 3 - Methodology]] · [[📝 Chapter 4 - Results]] · [[📝 Chapter 5 - Discussion]] · [[📝 Writing Notes & Advisor Feedback]]
- **Defense Prep** — [[🎤 Defense Script & Talking Points]] · [[❓ Anticipated Panel Questions & Answers]] · [[📊 Presentation Outline]]
- **Meetings** — [[📓 Meeting Log Template]]

---

## 🎯 Today's Focus (2026-12-28)

- [x] Sync test of both X rails — passed with no load 2026-12-28; repeat with Y mounted ([[🧪 Calibration & Testing Log]] §6)
- [x] X travel limit set to 900 mm (free stroke not measured)
- [ ] Add limit switches on X — waiting on parts (none in hand)
- [x] G-code bridge decided and `backend/serial_ctrl.py` written (fake-Arduino tests pass)
- [x] Arduino sketch that accepts its commands (tested in simulation)
- [ ] First run of it on the real rails

### Earlier (2026-10-01)

- [x] Software sanity check for the prototype-defense demo recording — all 3 test scripts pass, server + 6 pages + 4 API endpoints verified. Full findings and integration gaps: [[🧭 Prototype Defense Readiness]]
- [x] Frame assembly (X / floor rails) logged — [[🔧 Assembly Log]]
- [ ] Record the website demo video (use real room photos, not `test_result_*.jpg`)
- [ ] Decide the G-code bridge, then build `serial_ctrl.py` against a fake serial port (no hardware needed)

### Earlier (2026-08-04)

- [x] 300-image fine-tune complete with recorded metrics (mAP@0.50 0.780) — [[🔮 Segmentation Model]]
- [x] Model deployed behind local Flask API; all website pages on live inference — [[🔌 Backend API & Web Integration]]
- [x] Colour recommendation implemented against the segmentation mask — [[🎨 Color Recommendation Module]]
- [x] Chapter 4 §4.2 populated with preliminary segmentation results
- [x] **Class names finalized** — `wall` and `non-paintable`, no further renaming for the next Roboflow export (substring-collision bug already fixed in the backend matcher — see [[🔮 Segmentation Model]])
- [x] **Bottom axis rail config decided — dual V-slot** (see [[⚙️ Mechanical Design]], [[🔧 Assembly Log]])
- [ ] Begin frame assembly once all remaining parts arrive

### Previously (2026-07-30)
- [x] First custom fine-tune run — instance segmentation confirmed working (~150 images)
- [x] Object detection annotation tried and ruled out (bounding boxes only, not masks)
- [x] All gantry parts procured

---

> [!danger] Critical Risks (see [[⚠️ Risk Register]])
> 1. **Spray timing / dripping** — synchronizing solenoid firing with gantry position is the hardest calibration problem; overspray and drip can ruin every output test.
> 2. **Gantry racking** — if the two X-axis NEMA 23 motors lose sync, the frame skews and positional accuracy collapses.
> 3. **Segmentation recall** — the 1,000-image retrain scores mAP@0.50 0.665 (target 0.70), recall 0.586 on a 101-image test set; the model still misses wall area.

---

## 🔒 Key Decisions Made

1. **Dual X-axis NEMA 23 motors** to prevent gantry racking; single motor on Y-axis. *(Reaffirmed 2026-08-04.* All 3 motors and drivers now procured (2026-10-02); two are for X, one for Y. Lockstep is now enforced in firmware, not by a shield — see #3.*)*
2. **TB6600 drivers over A4988** — NEMA 23 draws up to ~4.5A, far beyond A4988's limit.
3. **Arduino Mega 2560 wired directly to the TB6600 drivers** *(corrected 2026-08-03 — RAMPS 1.4 is NOT in the build)*. The 24V/30A PSU feeds the drivers; the Mega carries STEP/DIR/ENABLE and endstops. **Consequence:** nothing mirrors the dual-X step signal in hardware any more, so the firmware must drive both X motors as one axis or decision #1 buys nothing. See [[🔌 Electronics & Wiring]].
4. **Laptop (RTX 3050) does all AI inference**; Arduino only executes motion + spray commands over USB serial (pyserial, 115200 baud). **Custom command set** (`MOVE`, `SPRAY ON/OFF`, `HOME`) — *not* GRBL/G-code, corrected 2026-08-03. Without Marlin or GRBL underneath there is no parser to inherit, so G-code would have to be written from scratch. `backend/toolpath_generator.py` still emits G-code and the bridge is an **open decision** — see [[🖥️ Serial Communication Protocol]].
5. **YOLOv8 (Ultralytics) instance segmentation** confirmed — object detection (bounding boxes) was tested and ruled out. Fine-tuning on Roboflow-labeled dataset via Kaggle Tesla T4 GPU. *(Supersedes earlier MobileNetV3 + DeepLabV3+ plan — see [[🔮 Segmentation Model]].)*
6. **OpenCV-based homography and scaling calibration** (physical corner markers) maps segmentation-mask pixel coordinates to real-world millimeter positions on the wall.
7. **Raster-scan (boustrophedon) toolpath planning** for reliability over optimality at prototype scale.
8. **Performance is benchmarked against recognized external standards**, not internal thresholds: ISO 9283:1998 (positional accuracy), COCO evaluation protocol (segmentation IoU/mAP), ASTM D823 (spray consistency/coverage uniformity), ISO/IEC 25010:2011 (color-recommendation quality), and IEEE 1872-2015 (system integration).
9. **Color reproduction accuracy (CIE ΔE\*) is explicitly out of scope.** AURA sprays pre-loaded paint and does not mix or synthesize color, so there is no mechanism to verify that the *applied* paint color matches the *recommended* color. Evaluation is limited to color **recommendation quality** (visual coherence/suitability, rated by human evaluators) — see [[🔍 Research Gaps & Justification]] and [[📝 Chapter 1 - Introduction]].
10. **Bottom V-slot rail config — DECIDED: dual rails.** *(Locked 2026-08-04.)* Two V-slot rails on the bottom axis, for load distribution/racking resistance, over the simpler single-rail option. Assembly begins once all parts (including any rail-specific hardware still incoming) have arrived — see [[⚙️ Mechanical Design]], [[🔧 Assembly Log]].
11. **Local Flask API is the integration layer** between the model and everything else. The website talks to `localhost:5000`; gantry control will attach to the same server rather than running as a separate script. Chosen over FastAPI because the MJPEG webcam stream is a blocking generator that Flask's threaded server handles without async ceremony. See [[🔌 Backend API & Web Integration]].
12. **No CDN dependencies anywhere in the demo UI.** The colour wheel is drawn on a canvas rather than loaded from a CDN, because a `<script src="https://…">` fails silently with no internet and the defense venue's connectivity cannot be assumed.
13. **Colour recommendation clusters the non-wall regions, not the whole image.** Whole-image clustering returns the wall's *current* paint as the dominant colour, so the module would harmonise against the colour being painted over. The segmentation mask is therefore load-bearing for colour recommendation, not just path planning — see [[🎨 Color Recommendation Module]].
14. **Colour harmony is computed in CIE LCh(ab), not HSV** *(2026-08-04)*. HSV hue encodes no model of human vision, so its +180° "complement" is often not the visual opposite and equal-V swatches look unequal in weight. LCh is perceptually uniform and separates lightness (L\*) from colourfulness (C\*), which lets the output be constrained to an interior-paint band without disturbing the hue relationship it was just given. Adds one dependency, `colour-science` — chosen over `cv2.cvtColor` because OpenCV's 8-bit Lab is rescaled and its numbers are not CIE units. See [[🎨 Color Recommendation Module]].
15. **Acronym corrected to "Autonomous Unified Robotic Adaptive"** *(2026-08-05)*. "AI-Based Autonomous Wall Painting Robot" was never a real acronym for AURA — its initials don't spell A-U-R-A. Reverted to a working acronym (echoing the project's original "Autonomous Unified Robotic Artist," letters-correct but vague), swapping the last word for "Adaptive." "AI-Based Autonomous Wall Painting Robot" is kept as the descriptive subtitle. See [[📝 Chapter 1 - Introduction]]. **Still needs to be manually pasted into the live Google Doc concept paper** — no Drive edit tool available to do that from here.
16. **Painting output quality is a purely quantitative criterion, not a human-rated one** *(2026-08-05)*. "Painting output quality" (Scope) and "painting accuracy" (RQ6/Objective 6) describe execution — did the gantry paint where and how it should — which is already captured by motion accuracy (ISO 9283), spray consistency, and coverage uniformity (both ASTM D823). Only color-recommendation quality needs subjective human judgment, so the Participants section (Methodology) is correctly scoped to color-recommendation evaluators only — no second evaluator group is needed. The Data Analysis paragraph's phrase "and overall painting output" (implying painting output also gets a user rating scale) should be cut or reworded to point at the quantitative metrics instead. See [[📝 Chapter 3 - Methodology]].

---

## ✅ Task Query (Dataview)

```dataview
TASK
FROM "01 - Project Management/📋 Master Task Tracker"
WHERE !completed
GROUP BY header
```

```dataview
TABLE status, file.mtime AS "Last Modified"
FROM "06 - Thesis Paper"
SORT file.name ASC
```

---

## 📝 Chapter Drafts Quick Links

- [[📝 Chapter 1 - Introduction]] — synced with finalized thesis text (2026-07-18)
- [[📝 Chapter 2 - Review of Related Literature]] — synced with expanded RRL (2026-07-18)
- [[📝 Chapter 3 - Methodology]] — synced with finalized Methods + external-standards evaluation (2026-07-18)
- [[📝 Chapter 4 - Results]] — pending testing (color-reproduction row removed)
- [[📝 Chapter 5 - Discussion]] — pending results

> [!tip]
> This vault is the single source of truth for AURA. Log every decision, test, and advisor note here. The full manuscript prose lives in `aura_thesis_rewrite.md` / the exported Word document — these notes track the *current decisions* that manuscript reflects.
