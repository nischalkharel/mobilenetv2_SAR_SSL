# What the training windows actually contain, per region finder (2026-11-28)

## The puzzle

The brightness rule draws many small boxes on sea speckle and clutter: only about 7 % of its boxes sit on an annotated SARDet-100K object, against about 13 % for SARMAE attention and about 24 % for the DINOSAR gradient map. Yet object-window SSL on SARDet-100K gives nearly the same ATRNet-STAR accuracy at 1 % labels with all three finders (27.2 / 25.3 / 26.6), while random windows of matched size reach only 20.9 / 18.4 / 20.1. Why?

## What was measured

No training. `RegionSSL/window_content.py` rebuilds the real training dataset (`RegionViewDataset`, `rssl/region_data.py`) with each method's own config and replays the real sampling with the training seeds (0, 1, 2) for 2 epochs. That means the same 12 px minimum region size, the same 3 regions per image drawn with weight sqrt(box area), the same zoom ranges and the same 48 px smallest window. The script records every window training would cut and checks it against the annotations, which are read only for this check. Images: the first 300 SARDet-100K pool scenes. These are the only scenes for which all three finders' region files are on the PC. For each method that is 5,400 object-global windows (the 2 wide views per region) and 10,800 object-local windows (the 4 close-up views per region). An "oracle" reference uses the annotated boxes as regions; it was measured but never trained. As checks, I also ran the rule and its control on 1,500 random SARDet scenes, and all three finders on the 48 FAIR-CSAR tiles that every finder's local file covers. The whole run takes about 2 minutes.

Definitions:
- **Holds an object**: an annotated box centre is inside the window.
- **Centred on an object**: the window's own centre is inside an annotated box.
- **Bright structure**: at least 2 % of the window's pixels are above the image's own 99th percentile, i.e. at least twice the image-wide rate, which means a concentrated strong scatterer.
- **Near-empty**: under 0.2 % of pixels above the 99th percentile and under 5 % above the 90th.
- **Plain background**: no object and no bright structure.
- **Edge ratio / contrast**: the window's mean gradient magnitude divided by the image's, and the window's standard deviation divided by its mean (medians over windows).

## Results: SSL on SARDet-100K, first 300 scenes, object-global windows unless noted

| | brightness rule | random, rule sizes | SARMAE attention | random, SARMAE sizes | gradient map | random, gradient sizes | oracle (annotated boxes) |
|---|---|---|---|---|---|---|---|
| ATRNet-STAR accuracy, 1 % labels (n=3) | **27.2** | 20.9 | **25.3** | 18.4 | **26.6** | 20.1 | not run |
| finder boxes on an object, by count (the old 7 / 13 / 24 %) | 7.0 % | - | 13.0 % | - | 23.9 % | - | 100 % |
| ... by sampling weight, pooled over all boxes | 11.6 % | - | 18.8 % | - | 34.8 % | - | 100 % |
| **regions training actually draws that sit on an object** | **36.6 %** | 4.4 % | **17.6 %** | 3.9 % | **47.0 %** | 4.0 % | 100 % |
| windows that hold an object | 46.9 % | 25.6 % | 14.8 % | 3.9 % | 50.9 % | 13.2 % | 100 % |
| windows that hold >= 50 % of an object box | 46.0 % | 24.7 % | 11.9 % | 2.8 % | 49.0 % | 12.1 % | 100 % |
| windows centred on an object | 27.7 % | 4.5 % | 16.3 % | 4.1 % | 33.6 % | 4.2 % | 77.8 % |
| close-up (local) windows that hold an object | 29.8 % | 9.8 % | 8.5 % | 1.1 % | 31.5 % | 3.6 % | 78.0 % |
| windows with bright structure | 46.8 % | 11.3 % | 34.3 % | 11.6 % | 79.6 % | 14.1 % | 65.9 % |
| bright structure but no annotated object | 13.7 % | 6.8 % | 21.6 % | 9.2 % | 33.6 % | 8.4 % | 0 % |
| plain background (no object, no bright structure) | 39.4 % | 67.6 % | 63.6 % | 87.0 % | 15.6 % | 78.4 % | 0 % |
| near-empty windows | 9.1 % | 33.4 % | 23.8 % | 46.3 % | 2.1 % | 37.6 % | 5.2 % |
| edge ratio (median) | 1.14 | 0.98 | 1.04 | 0.92 | 1.46 | 0.95 | 1.26 |
| contrast (median) | 1.02 | 0.50 | 0.60 | 0.45 | 1.00 | 0.48 | 1.13 |
| window side, px: median (5th to 95th pct), mean | 103 (48-512), 152 | 96 (48-512), 176 | 48 (48-128), 61 | 48 (48-131), 62 | 110 (48-289), 133 | 89 (48-282), 120 | 134 (48-344), 153 |

The 95 % intervals for the window shares are about +-4 points for the rule and the gradient map, and +-1 to 3 points for SARMAE and the controls (image-level; values in the JSON). With the rule on 1,500 random scenes beyond the first 300, the numbers agree: 37.4 % of drawn regions on an object, 50.5 % of windows hold an object, 47.3 % have bright structure, 7.5 % are near-empty. Its control gives 25.6 %, 11.4 % and 30.7 %.

**Why the count-based precision misleads.** 37 % of the rule's boxes come from the 10 % most crowded scenes (land clutter, speckle-rich frames). Each scene gets exactly 3 draws, however many boxes it has. In scenes with 16 or fewer usable boxes, the rule's first draw lands on an annotated object 64 % of the time. In the crowded half it lands on one 10 % of the time. The gradient map shows the same pattern (77 % vs 21 %), and SARMAE much less so (24 % vs 14 %). SARMAE's boxes are also tiny (median extent about 16 px), so most of its windows are pinned at the 48 px floor and rarely contain a whole object.

### FAIR-CSAR tiles (48 tiles only; wide intervals, +-6 to 11 points)

| | brightness rule | random, rule sizes | SARMAE | random, SARMAE sizes | gradient map | random, gradient sizes |
|---|---|---|---|---|---|---|
| ATRNet-STAR accuracy, 1 % labels (SSL on FAIR-CSAR, n=3) | 26.8 | 23.9 | 26.4 | 23.0 | 27.6 | 23.5 |
| windows that hold an object | 9.7 % | 8.2 % | 2.5 % | 1.9 % | 7.5 % | 3.4 % |
| windows with bright structure | 41.4 % | 42.8 % | 54.5 % | 37.6 % | 81.1 % | 38.8 % |
| near-empty windows | 5.0 % | 11.5 % | 8.6 % | 21.9 % | 0.0 % | 17.9 % |
| window side median, px | 98 | 154 | 48 | 48 | 71 | 73 |

FAIR-CSAR annotations are sparse: 79 % of these tiles have no annotated object at all. Here the finders barely raise the annotated-object share above random, yet they still beat their controls by about 3 points. The only measure that separates every finder from its control on both datasets is the near-empty share, which is 2 to 18 times lower for the finders.

Pictures (`RegionSSL/outputs/window_content/windows_*.png`) show 30 object-global windows per method (seed 0, epochs 0 to 4) on three SARDet scenes:
- **Ship at sea** (0000042, HRSID): the rule and the gradient map put all 30 windows on the ship, SARMAE 10, and the random controls 0 to 4.
- **Harbor** (0000110, HRSID): the rule and the gradient map crowd onto the bright port, while the controls spread over the town.
- **Airport** (0000312, SAR-AIRcraft): here every finder mostly boxes bright unannotated structures (lights, buildings, taxiway marks), and the large random windows "hold" more annotated aircraft than the finders do.

## What this says about the puzzle

1. **The rule is not the imprecise finder in what training sees.** In the regions training actually draws, the rule is on an object 37 % of the time and the gradient map 47 %, both far above SARMAE's 18 %. The 7 / 13 / 24 % figures count boxes, but training draws regions per image with area weighting. The rule's speckle boxes are numerous but small, and they are concentrated in a minority of crowded scenes, so they win few draws. On a ship-at-sea scene the ship is the largest bright region and gets almost every draw.
2. **Every finder differs from its random control in the same way.** Finder windows sit on a bright scatterer (34 to 80 % vs 11 to 14 %). They are rarely near-empty (2 to 24 % vs 33 to 46 %), they have 1.3 to 2 times the contrast, and they are centred on an object 4 to 8 times as often. The size-matched random windows show plain background in 68 to 87 % of cases, mostly open water or flat land.
3. **Among the finders, more object content does not buy more accuracy.** The object share ranges from 15 % (SARMAE) to 51 % (gradient map), and the bright share from 34 % to 80 %. Yet ATRNet accuracy stays within 2 points (25.3 to 27.2), which is inside run-to-run noise. SARMAE gains the same 6.9 points over its control as the rule (6.3) and the gradient map (6.5), with only a third of their object windows. The ordering is at least consistent: SARMAE has both the lowest object share and the lowest accuracy. But a 2-point gap with n=3 cannot be trusted.
4. **The best reading so far is a threshold effect.** Most of the gain comes from moving training windows off empty background and onto some compact bright scatterer, whether or not it is an annotated object. Precision beyond the level the rule already reaches seems to matter little for the vehicle-chip test. The FAIR-CSAR tiles point the same way: almost no annotated objects in any windows, but far fewer empty windows, and still about +3 points.

## What this does not settle

- **It is correlational.** Object content, bright content and non-emptiness rise together in every finder, so these numbers cannot say which one causes the gain.
- **The controls' sizes are close but not exact.** The control draws sizes from the pooled, weighted size distribution of all boxes, while the finder draws per image. As a result, the rule's control has more whole-image windows (mean 176 vs 152 px) and the gradient map's control is about 20 % smaller (median 89 vs 110 px). The SARMAE control matches well. The window-size sweep bounds this: fixed windows from 32 to 512 px give 18.3 to 22.6, so size alone cannot make a 6-point gap. A size-and-placement interaction is not ruled out, though.
- **"No annotated object" does not mean "speckle".** SARDet-100K labels only six classes. Many "bright, no object" windows hold real unlabeled man-made structure, as the airport picture shows. ATRNet-STAR vehicles are bright compact scatterers on clutter, so such windows may teach useful features too.
- **Coverage is partial.** The SARMAE and gradient-map files cover only the first 300 SARDet scenes on this PC, so their controls' size distributions come from those 300 scenes. Their full-pool size quantiles in the summary JSONs are nearly identical. The 300 scenes are mostly MSAR, Shipdataset and SAR-AIRcraft. The rule's 1,500-scene check agrees with them, but the other finders were not checked beyond the 300. The FAIR-CSAR result rests on 48 tiles, with control sizes taken from those 48 tiles rather than the full file.
- **The thresholds are untuned.** The "bright structure" and "near-empty" thresholds were set once, relative to each image's own percentiles, and never adjusted.
- **This describes inputs, not learned features.** The accuracy differences among finders are within noise.

## Experiments that would settle it

1. **Oracle finder.** Use the annotated SARDet-100K boxes (train + val pool, used only to place windows) as the region file, with the same object-only recipe and 3 repetitions. If it lands near 27, object precision beyond the rule's level buys nothing. If it is clearly higher, precise finders still have room to help. The region file is built from annotations on the CPU in minutes; the SSL runs go on CRC.
2. **"Bright but not object" finder.** Keep only the rule's (or the gradient map's) regions whose centre lies outside every annotated box grown by 1.5 times, with everything else unchanged. If it stays near 26 to 27, the gain comes from bright scatterers in general. If it drops to about 21, it comes from objects.
3. **Non-empty random control, size-matched per image.** In each image, take the finder's own drawn region sizes and move them to random places. Redraw any window that is near-empty by the definition above. This tests whether avoiding empty background alone recovers the gain, and it also closes the size-match gap in the current controls.

## TL;DR

- **What we tested and why:** we replayed the real training-window sampling for each region finder and its random control on the same 300 SARDet-100K scenes, plus 48 FAIR-CSAR tiles, with no training. The goal was to see why a "sloppy" brightness rule ties two precise finders, while random windows of the same size do much worse.
- **What we found:** box counts mislead. Because training draws 3 regions per image weighted by area, the rule's windows land on a real object about as often as the gradient map's (37 % vs 47 % of drawn regions) and twice as often as SARMAE's (18 %). All three finders, unlike random windows, put their windows on bright scatterers and almost never on empty background (2 to 24 % near-empty vs 33 to 46 %). Object content varies threefold across finders while accuracy does not move beyond noise.
- **How good or bad for the story:** good. It turns the puzzle into a clear claim: the gain comes from getting SSL windows off empty background and onto compact bright scatterers, and a cheap brightness rule already does that. It also weakens "better finders are better" as a selling point.
- **What is next:** run the oracle finder and the "bright but not object" finder, plus a non-empty, per-image size-matched random control. Together they separate "objects" from "bright things" from "not empty".

Files: `RegionSSL/window_content.py`; outputs in `RegionSSL/outputs/window_content/` (`window_content_sardet300.json`, `window_content_sardet_rule_sample.json`, `window_content_fair48.json`, `windows_0000042_HRSID.png`, `windows_0000110_HRSID.png`, `windows_0000312_SAR-AIRcraft.png`).
