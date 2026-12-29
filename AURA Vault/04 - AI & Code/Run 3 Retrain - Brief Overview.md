---
tags: [ai, segmentation, training, summary]
created: 2026-10-06
status: done
---
# Run 3 Retrain — Brief Overview (2026-10-06)

Full detail: [[🔮 Segmentation Model]] (Run 3 results section).

## What was done
- Retrained YOLOv8n-seg on the 1,000-image dataset: Roboflow `aura-thesis/wall-instance` **v4**, export `yolov8`, classes `wall` + `non-paintable`.
- Roboflow settings (same as Run 2): Auto-Orient, Fit (black edges) 640×640; flip horizontal, crop 0–15% zoom, rotation ±10°, brightness ±25%, exposure ±15%, blur ≤1px; 3 outputs per training example. Split 70/20/10 → 2,103 train / 200 valid / 101 test.
- Training: 100 epochs, patience 20, imgsz 640, batch 16, Kaggle T4. Scored on raw model output (brush/smart-select unused).

## Results (mask metrics)
- **Test, 101 images:** mAP@0.50 **0.665**, mAP@0.50-95 **0.452**, precision 0.773, recall 0.586.
- **Same 101 images, old 300-image model:** 0.454 / 0.286 / 0.691 / 0.428 → retrain is a clear improvement.
- Do NOT compare 0.780 (Run 2) to 0.665 directly: Run 2 was scored on a different, smaller 29-image test set.
- Per class (P/R): wall 0.830/0.511 (was 0.782/0.341); non-paintable 0.716/0.661 (was 0.600/0.515).
- Pixel-level wall check: IoU 0.777, 80% of true wall covered, 95% precision → the low instance recall is partly a measuring effect.
- Weak spots: white-on-white scenes, thin wall slivers, odd stock-photo surfaces.

## Model B (YOLOv8s-seg, 150 epochs, cos_lr)
- Test 0.657 / 0.446 / P 0.780 / R 0.603; val 0.690 / 0.492. A tie with the n model on test, ~2× slower (12.2 vs 6.0 ms on T4). Not deployed; kept as optional Run 4 candidate.

## Deployment
- New weights deployed as `website/model/best.pt`; old model kept as `best_300img.pt`. Backend must be restarted to load it.

## Lessons / pending
- Kaggle interactive sessions wipe `/kaggle/working` on reset (first weights were lost, retrain reproduced test metrics exactly). Use Save & Run All (Commit) and download `best.pt` immediately.
- Pending: update `website/results.html` to show both runs + why 0.665 < 0.780 (Claude Code prompt prepared; includes a second gallery from `v3_result_1–6.jpg`).
- Pending: `samples/` held-out wall capture. Rotate the Roboflow API key (it was pasted in chat); keep it in Kaggle Secrets.
