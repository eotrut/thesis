# Roboflow Auto-Label Review — Session Notes

Project: `aura-thesis/wall-instance` (classes: `wall`, `non-paintable`). Nothing goes into the dataset until Kurt approves in the review job.

## Status (2026-11-27)
- **Batch 1:** 46 kept. 4 fixed images approved (job `qb93rtQlZmbABv4qCKPU`); 42 in job `2rlWPxP488MuXpK0n8kW` on the old v1 cleanup (zigzag risk). Open question: re-run them through v3?
- **Batch 1 image 3BNSt0:** lost a ~22% object shape in the earlier restore bug; Kurt to re-check before adding.
- **Batch 2:** 41 images in **"Batch 2 review v3 (41)"** (job `O2ALekh51EpWKwTi6bGO`), awaiting Kurt's review. ZTUs (ind_seBFstPpMI3jNkVlHPEL) bedsheet hand-fixed.
- **Screened out:** 78 images in batch "screened-out busy-rotated (71) - do not label" (busy, rotated, letterboxed, mostly non-paintable). Not deleted; not in dataset.
- **Remaining:** 110 images in batch "new-simple (281) - Auto Label" → batches 3 (50), 4 (50), 5 (10).

## Pipeline per batch (sam3-polygon, merge mode, run_nms=false, ≤10 prompts per pass)
1. floor, ceiling, door, window, curtain, bed, desk, table, chair, sofa @0.3
2. cabinet, shelf, monitor, pillow, plant, vase, lamp, mirror, painting, switch @0.3
3. outlet, picture frame, television, laptop, plug, light fixture, plant stand, marble block, pedestal, baseboard @0.3
4. fireplace, blinds, rug, air conditioner, ceiling fan, dark floor, blanket, stairs, radiator @0.3
5. furniture, nightstand, dresser, headboard, electric fan, towel, wardrobe, door, window, radiator @0.35
6. ceiling, white ceiling, floor @0.5
7. **New:** bedspread, bed sheet, comforter, duvet, mattress, bedding, crown molding, door frame, window frame, doorway @0.35
8. Cleanup v3 (`backend/tools/roboflow_autolabel_cleanup.py`) via `.bat`, then check overlays — especially beds — before handing off.

## Cleanup v3 changes
- Gaps inside an object's convex hull → object (HULL_MAX 1.8).
- Small gaps (<2% of image) bordered ≥75% by objects → objects.
- Gap pieces merge into the object they touch (no jagged separate pieces).
- Wall-reach cap tried and turned **off** (it turned white walls SAM missed into non-paintable).
- **Bug fixed:** `to_yolo` skipped multi-part shapes, so `--restore` silently dropped them (hit 29/41 batch-2 images). Batch 2 re-saved from originals + new shapes; coverage verified within 1%.

## Known weak spots
- Colored walls (green/grey) sometimes missed by the wall pass even though a single preview finds them; those images were screened out.
- White sheets against white walls can still be missed → check beds by eye.

## 2026-11-28
- **Batch 3:** 49 images in **"Batch 3 review (49)"** (job `n7jFIkP8scAAlDNt51cA`). ind_ZWN0ncdHeRexkfPp9X7V (outdoor porch, sky labeled wall) moved to screened-out (now 79).
- **Judgment call for Kurt:** ind_pbz4ssTKE4sYG (fireplace room): the paneled wall above the mantel is non-paintable; only ~20% wall.
- **More cleanup bugs fixed:**
  - Ring-shaped objects exported as solid blobs (YOLO has no holes) → `holefree()` cuts them. tr_eh3W2zb8pbn7 had 0% wall because of this.
  - Gap pieces built from outer outlines only → now keep holes (an alcove inside a shelf frame got covered).
  - `parse_shapes`/`polys` dropped MultiPolygons nested in GeometryCollections → now flattened recursively (cost up to ~6% coverage on restore).
  - Cleanup now logs `export_mismatch_pct` (exported polygons redrawn vs intended map); expect ≤~2%.
- Batch 2 re-checked: unaffected except KXgR4n (+1.7% wall), which was redone.
- **Remaining:** 60 images in "new-simple (281) - Auto Label" → batch 4 (50) + batch 5 (10).

## 2026-12-02
- Batches 2 (39), 3 (47), 4 (50) approved by Kurt and added to the dataset (train split).
- **Batch 5:** last 10 images in **"Batch 5 review (10)"** (job `9Gve8h3YQeYilXBy31sj`), awaiting review. All checks clean.
- After batch 5: generate a new version and retrain on Kaggle (read "Read First - Retrain Metrics Warning" first).
