---
tags: [reminder, pinned, samples]
created: 2026-08-04
status: done
---
# 📌 Read First — Samples Capture Reminder

> [!success] DONE 2026-10-21 — Kurt checked the folder and confirmed
> 9 photos are in `samples/` (`wall_01`–`wall_09`), with measurements in `samples/wall_measurements.md`. Note kept for the record; no more reminders needed.

## What to do
Capture the `samples/` test image set for the backend:

1. **Take at least 8–12 photos of a wall that is NOT part of the Roboflow training dataset.** Any wall you haven't already used for annotation/training counts as "held-out."
2. **On that wall, mark all 4 corners with an X using masking tape** before photographing. Keep the X marks in frame in every shot.
3. **Save the photos into `samples/`** (see `samples/README.md`).

## Why
- The masking-tape X's are the physical corner-marker reference points for the OpenCV homography/scaling calibration (pixel → mm mapping) — see [[⚙️ Mechanical Design]] and [[📐 Path Planning & G-code Generation]].
- `backend/tools/test_toolpath.py` and `/api/toolpath` need real, uncalibrated-fallback-free photos to test against. Right now it falls back to `website/assets/` (already-annotated gallery exports) and prints a **NOT A PHOTOGRAPH** banner — which means toolpath/homography testing isn't running against real data yet.
- Keeping this wall **out of Roboflow training** matters: if it's in the training set, IoU/toolpath test results measure memorization, not generalization.

Full detail: [[🔌 Backend API & Web Integration]] → Known limits.

## Status
**Done 2026-10-21.** 9 held-out wall photos (confirmed not in Roboflow training) saved to `samples/` as `wall_01_front_normal.jpg` … `wall_09_steep_door.jpg`. Marker rectangle measured 4.5 ft × 9 ft (1371.6 × 2743.2 mm), recorded in `samples/wall_measurements.md`. Two photos were rejected (a corner hidden or cut off).

Open follow-up: the top-right tape sits on the aircon backplate, not the wall plane — move it to bare wall if re-shooting.
