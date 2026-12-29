---
tags: [defense, prototype, integration, readiness]
created: 2026-10-01
updated: 2026-10-01
status: active
---
# 🧭 Prototype Defense Readiness

> [!info] Related
> [[🔧 Assembly Log]] · [[📐 Path Planning & G-code Generation]] · [[🖥️ Serial Communication Protocol]] · [[📋 Master Task Tracker]] · [[📊 Progress Completion Tracker]]

**What the prototype defense needs (Kurt, 2026-10-01):** a system that is ready to be integrated with the hardware once the hardware is done. Hardware progress today is only the **X / floor rails** assembly. The demo is a **recorded video of the website**.

## Verdict (2026-10-01)
- **Software side: demo-ready.** Safe to record.
- **Integration: designed, not wired.** The AI → toolpath → G-code half is built and tested. The G-code → Arduino half does not exist yet.

## Sanity check run 2026-10-01
- `test_color_recommender.py` — 11/11 pass.
- `test_mask_correction.py` — all pass (MobileSAM engine, colour-wand fallback, input rejection; MobileSAM vs YOLO wall agree to within 0.11%).
- `test_toolpath.py` — runs clean (87 events, 176 G-code lines).
- Live server (`AURA_HOST=127.0.0.1`): `/api/status` (model loaded on cuda:0, RTX 3050, smart-select available, camera detected), `/api/segment` (~110 ms), `/api/toolpath` (success, 37 rows, 1.5% clipped), `/api/recommend-colors` all OK; `index`, `dashboard`, `camera-view`, `color-recommendation`, `results`, `about` + `nav.js`/`style.css` all HTTP 200.

## Recording checklist
- [ ] Use **real room photos**, not `website/assets/test_result_*.jpg` — those are annotated exports; the colour page samples the burnt-in annotation colour. `samples/` is still empty ([[📌 Read First - Samples Capture Reminder]]).
- [ ] Do **not** quote coverage / spray-efficiency figures (e.g. 96.5%) as system results — they were measured on those exports.
- [x] Retrain done 2026-10-03: mAP@0.50 0.665 (the 300-image model scores 0.454 on the same 101-image test set). Website results page still shows only the 300-image run — update in progress ([[🔮 Segmentation Model]]).
- [ ] Dashboard **Robot Status badge reads green "Ready"** whenever the model and camera are up (`backend/app.py` `/api/status`) — it does not reflect any gantry. Do not present it as robot connectivity; the card below it correctly says "Gantry control not yet connected". Candidate fix: relabel to "Pipeline Ready".
- [ ] Record on this laptop (has `best.pt` + `mobile_sam.pt`); close other webcam users (black-frame issue).
- [ ] `about.html` describes pyserial streaming and adaptive spray control as the architecture — fine as a design description, but don't click through implying it runs.

## Integration gaps (most blocking first)
1. **No firmware.** Only the single-motor bench sketch (2026-08-03). Needs: dual-X from one step routine (R-02), `HOME`, `MOVE`, `SPRAY`, limit switches, ok/error handshake.
2. **No serial controller.** `backend/serial_ctrl.py` does not exist; nothing in `backend/` talks serial.
3. **G-code bridge undecided.** Emitter outputs `G0/G1/M3/M5`; planned firmware takes `MOVE/SPRAY/HOME`. **Recommendation: translate in `serial_ctrl.py`** — keeps the tested emitter and the panel-friendly G-code artefact.
4. **Emitter gaps:** no `G28`, no `G21`/`G90`, no `F`; +y-down wall space needs a machine-frame Y flip and a defined home origin.
5. **Provisional / unvalidated:** 50 mm travel margin (unmeasured), 25 mm nozzle width (placeholder), homography never validated on a tape-measured panel (default is `uncalibrated_scale`).
6. **Not built:** PWM spray-duty command, load-cell paint-level alert, casters (panel recommendations).

Things that **are** ready to integrate: segmentation + mask correction, toolpath generation with obstacle subtraction, envelope clipping and soft-limit backstop, 160 steps/mm scaling maths ([[⚙️ Mechanical Design]]), `/api/toolpath` as the attachment point (gantry control is meant to attach to the same Flask server).

## Can be done without hardware
- Build `serial_ctrl.py` + the translation layer and test against a **fake serial port**.
- Add `G28`/preamble/`F`/Y-flip to the emitter, with tests.
- Validate the homography on a tape-measured wall (needs the `samples/` shoot, not the gantry).
- Fake-firmware echo test of the `ok`/timeout/retry/`SPRAY OFF`-on-failure logic.

## Open / to confirm
- Which rails are fully built vs. in progress, with photos ([[🔧 Assembly Log]]).
- Spend: ~PHP 3,640 vs ~6,300 appear in different notes — reconcile in [[💰 Budget Tracker]].
- Defense dates disagree: Home "Defense Target" and the Timeline header say Nov–Dec 2026, but the Timeline's milestone table puts Final Defense in Jan 2027 — pick one.
