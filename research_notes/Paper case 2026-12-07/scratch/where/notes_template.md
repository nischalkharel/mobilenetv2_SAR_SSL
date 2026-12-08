# 2. Where crop placement helps, and whether "wasted crops" explains it

Written 2026-12-07 by the agent "where". Read-only analysis of the clean CropPlacement runs (36 SSL models, runs from 2026-12-03 on).
Helper scripts and their raw outputs are in `research_notes/Paper case 2026-12-07/scratch/where/` (common.py, pairs.py, dose.py,
spots.py, situ.py, situ2.py, barcount.py, altmetric.py, persource.py, extra.py, crosscheck.py, build.py, notes_template.md).
Every table below is printed by one of these scripts from the files named in "Sources"; no number was typed by hand into a table.

Conventions (same as the project pages): score = mean of the 3 repeats rounded to 1 decimal; "a vs b" = finder vs random crops
(plain DINO) with the same SSL images; x/3 = repeats (same split) in which the finder is higher. Labels: **MEASURED** = read or
computed from files; **INFERRED** = logic on measured facts; **SPECULATION** = a guess that the data do not test.

## Sources

- Fine-tuned scores: `tracker/data/classification.json` (ATRNet-STAR test, overall accuracy), `tracker/data/chips.json` and
  `tracker/data/fair_chips.json` (chip tests, mean per-class accuracy on the clean test chips), `tracker/data/detection.json` (mAP).
- Frozen probe: `CropPlacement/outputs/frozen_probe/frozen_probe.csv` (351 lines = 13 models x 3 tests x 3 label amounts x 3 repeats).
- Crop contents and spot coverage: `CropPlacement/outputs/measure/sardet.json`, `fair_tiles.json`, `atrnet.json` (seed 0, epoch 0,
  every picture of the pool; the ATRNet-STAR file covers the split-1 pool of 65,387 chips only).
- Situations: `CropPlacement/outputs/analysis/situations.json` (fine-tuned only). Vehicle box sizes:
  `Experiments/mobileNetv2_DINO_P4/outputs/compare/test_chips_cache.csv`.
- What frozen models respond to: `CropPlacement/outputs/analysis/looks_per_model.csv`, `looks.md`.

Checks done first (**MEASURED**, `scratch/where/crosscheck.py`): the "all test pictures" scores inside situations.json equal the
tracker scores for 382 of 382 runs present in both files (largest difference 0.010). 14 fine-tune runs are in the tracker but NOT in
situations.json: SARDet-100K chip test with SSL on ATRNet-STAR (brightness rule repeat 3 at 1 % and 3 %; SARMAE and DINOSAR map at
1 % and 3 %). So the situation split of that one pair is incomplete and is left out below. `CropPlacement/outputs/verify/report.md`
(2026-12-07 15:17) lists 36 of 36 SSL runs, 108 + 108 + 108 classification fine-tunes and 72 of 108 detection fine-tunes
(detection with SSL on ATRNet-STAR is not run), and no failed check.

The headline numbers in the brief are confirmed (**MEASURED**): frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness
rule vs random crops 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7 at 1 / 3 / 10 % labels (3/3 each); SSL on FAIR-CSAR 19.8 vs 17.6,
28.9 vs 25.9, 39.5 vs 36.2 (3/3 each); fine-tuned, SSL on SARDet-100K, 26.1 vs 23.3 at 1 % (3/3) and 73.9 vs 73.5 at 10 % (2/3).
One correction to "no gain when SSL is on ATRNet-STAR itself": fine-tuned at 1 % labels the brightness rule scores 35.7 vs 34.7
(3/3) and the DINOSAR map 35.7 vs 34.7 (3/3). That is a 1.0-point gain at 1 % only; at 3 % it is 56.5 vs 56.7 (1/3), at 10 % it is
77.4 vs 77.8 (0/3), and the frozen probe shows nothing (30.7 vs 30.3, 2/3; 43.0 vs 43.1, 1/3; 56.3 vs 56.5, 1/3).

---

## Short answers

1. **Where it helps (MEASURED).** Placing crops helps clearly in ONE kind of pair: SSL on a scene dataset (SARDet-100K or
   FAIR-CSAR), test on ATRNet-STAR vehicle chips. Frozen probe: 6 of 6 comparisons higher in 3/3 repeats, by 2.2 to 5.4 points
   (per-repeat differences from +2.0 to +5.8, never negative). Fine-tuned: higher in 3/3 at 1 % and 3 % labels in both scene pools
   (26.1 vs 23.3 and 48.7 vs 46.6 with SSL on SARDet-100K; 25.9 vs 24.1 and 47.8 vs 47.4 with SSL on FAIR-CSAR), gone at 10 %
   (73.9 vs 73.5, 2/3; 73.9 vs 74.4, 0/3).
2. **It is not "cross-dataset" in general (MEASURED).** The other cross-dataset pairs (SSL on SARDet-100K to the FAIR-CSAR chip
   test, SSL on FAIR-CSAR to the SARDet-100K chip test, SSL on ATRNet-STAR to either chip test) show no consistent gain in the
   headline metric, frozen or fine-tuned, and the frozen probe of SSL on FAIR-CSAR on the SARDet-100K chip test is LOWER with the
   brightness rule at 3 % (84.0 vs 85.7, 0/3) and 10 % (90.2 vs 91.4, 0/3). The honest wording is "scene pool to vehicle-chip
   recognition", shown on one target test from two independent scene pools.
3. **One same-dataset gain exists (MEASURED).** SARDet-100K detection with SSL on SARDet-100K: brightness rule 18.1 vs 17.6,
   23.3 vs 22.8, 30.3 vs 29.3 mAP at 1 / 3 / 10 % labels, 3/3 at each (9 of 9 repeats). Small (0.5 to 1.0 mAP), and not seen with
   SSL on FAIR-CSAR (17.3 vs 17.2, 1/3; 22.4 vs 22.7, 0/3; 30.2 vs 30.0, 3/3).
4. **"Wasted crops" fits the ATRNet-STAR gains well, with limits (MEASURED + INFERRED).** Over the 9 points (3 pools x 3 finders)
   the drop in plain-background small crops ranks the frozen gain with Spearman +0.87 at every label amount, and the two finders
   that produce the same crop contents (brightness rule and DINOSAR map) produce the same gain. But: the 9 points are really about
   5 distinct dose levels in 3 clusters; the measure does not say WHICH TEST benefits (the same SSL models show nothing on the chip
   tests); it fails inside SARDet-100K across sources (prediction P5 failed, rank agreement about zero); SARMAE breaks the order
   between pools and is negative on ATRNet-STAR; and the one low-waste pool is also the only same-dataset pool, so "little waste"
   and "same dataset" cannot be separated with the present runs.
5. **On the ATRNet-STAR test the gain is broad, not driven by a few vehicle types (MEASURED).** At 1 % labels it is 3/3 in 25 of 26
   condition groups (band, polarization, angle, direction, background, vehicle size) with SSL on SARDet-100K and 23 of 26 with SSL
   on FAIR-CSAR, never 0/3. Per vehicle type the gains do not repeat between the two scene pools (rank agreement +0.12, 0.00,
   +0.17 at 1 / 3 / 10 %), no type passes the strict bar at more than one label amount, and there is no relation to vehicle size.
6. **At 10 % labels, fine-tuned, placement gives nothing and is slightly lower in several pairs (MEASURED).** ATRNet-STAR test, SSL
   on FAIR-CSAR: 73.9 vs 74.4 (0/3); SSL on ATRNet-STAR: 77.4 vs 77.8 (0/3); all three finders are 0/3 in both of these pools.

---

## (d) Every pair, SSL pool to test: brightness rule vs random crops (plain DINO)

Each entry: brightness rule vs random crops (x/3). Tests use the project's headline metric. "Same dataset" = SSL images and test
come from the same dataset. **MEASURED** (`scratch/where/pairs.py`).

### Frozen probe

{{fz_bright}}

### Fine-tuned

{{ft_bright}}

### Tally (brightness rule vs random crops; 3 label amounts per pair)

{{tally}}

### For reference: the level of each test without SSL and with random crops

{{reference}}

### Reading of (d)

- **MEASURED.** Scene pool to ATRNet-STAR test: frozen 6 of 6 comparisons 3/3; fine-tuned 4 of 6 are 3/3 (both pools at 1 % and
  3 %), one mixed (SSL on SARDet-100K at 10 %, 73.9 vs 73.5, 2/3) and one 0/3 (SSL on FAIR-CSAR at 10 %, 73.9 vs 74.4).
- **MEASURED.** SSL on ATRNet-STAR to ATRNet-STAR test: frozen 0 of 3 are 3/3; fine-tuned 3/3 only at 1 % (35.7 vs 34.7), 0/3 at
  10 % (77.4 vs 77.8).
- **MEASURED.** The 18 chip-test comparisons (2 chip tests x 3 pools x 3 label amounts): frozen 0 are 3/3 higher and 4 are 3/3
  lower; fine-tuned 1 is 3/3 higher (SSL on ATRNet-STAR, FAIR-CSAR chip test, 10 %: 44.1 vs 42.1) and 3 are 3/3 lower. With pure
  coin-flip repeats one expects 18 / 8 = 2.25 in each direction, so this is what noise looks like, with a slight lean to "lower".
- **MEASURED.** Detection: with SSL on SARDet-100K all 3 label amounts are 3/3 higher; with SSL on FAIR-CSAR one is 3/3 higher,
  one 0/3, one mixed.
- **INFERRED.** The answer to "does it also hold when SSL is done on another dataset": it holds for both scene pools when the
  test is ATRNet-STAR, and it does not hold for any other pair in the headline metric. So the present evidence is one target
  test (ATRNet-STAR), two source pools, two evaluation modes. That is a real, repeatable effect, but it is narrower than
  "cross-dataset transfer".
- **MEASURED, a caution about the metric.** In the OTHER metric of the chip tests (overall accuracy instead of mean per-class
  accuracy), the FAIR-CSAR chip test with SSL on SARDet-100K, fine-tuned, is higher with the brightness rule: 46.1 vs 44.5 (2/3),
  53.5 vs 51.1 (3/3), 62.2 vs 60.9 (3/3), and with the DINOSAR map 46.7 vs 44.5, 52.9 vs 51.1, 62.9 vs 60.9 (3/3 each). The headline
  mean per-class accuracy of the same runs is flat (27.1 vs 26.9, 32.7 vs 32.6, 42.4 vs 42.3, 2/3 each), and the frozen probe in
  overall accuracy is flat too (45.6 vs 44.9, 2/3; 51.9 vs 51.9, 2/3; 56.0 vs 55.9, 1/3). The FAIR-CSAR test has 22 types, some
  with 31 to 99 test chips, so the two metrics weigh very different things. This is a post-hoc look at a second metric: treat it
  as a lead, not as a result (appendix A3).
- **MEASURED.** Noise level, to judge sizes (appendix A2): on the ATRNet-STAR test the 3 repeats of one model kind differ by a
  standard deviation of 0.1 to 1.0 points; on the two chip tests by 0.7 to 3.6 points (mean per-class accuracy, worst at 1 %
  labels). A 1-point effect cannot be seen on the chip tests with 3 repeats.

The same tables for SARMAE and the DINOSAR map are in appendix A1.

---

## (a) Dose-response: does the cut in wasted crops line up with the gain on the ATRNet-STAR test?

### What the small training crops show (percent of the 8 small crops per picture)

**MEASURED** (`scratch/where/dose.py` on `CropPlacement/outputs/measure/*.json`). Groups as in measure.py: center of the crop
inside a labeled box; at least half of a labeled box inside; a smaller piece; no labeled object but a bright cluster; plain background.

{{crop_content}}

### The 9 points

Dose = change in crop content caused by the finder. Gain = finder vs random crops on the ATRNet-STAR test.

{{dose_table}}

### Rank agreement

Spearman rank correlation between the crop measure and the raw mean gain. The p-values treat the 9 points as independent, which
they are not (see "Where it breaks", point 1), so read the correlations as a description, not as a test.

{{rank}}

### Order of the three finders inside each pool

{{within}}

### Gain per point of plain-background crops removed (frozen probe)

{{per_point}}

### Do the two scene pools end at the same level once crops are placed?

{{converge}}

### Reading of (a)

How well it fits:

- **MEASURED.** The drop in plain-background small crops ranks the frozen gain with Spearman +0.87 at 1 %, 3 % and 10 % labels
  (9 points), and +0.89 / +0.83 / +0.83 on the 6 scene-pool points alone. Fine-tuned: +0.80 / +0.73 / +0.80 (9 points) and
  +0.77 / +0.49 / +0.83 (6 points). Counting all 10 crops instead of the 8 small ones gives the same ranks.
- **MEASURED.** The alternative measure "object in the center or at least half an object" fits worse: +0.47 at each label amount
  for the frozen probe (9 points). The measure "object in the center" alone does not fit at all on 9 points (-0.13 / -0.23 / -0.23).
  Reason: on ATRNet-STAR the brightness rule raises "center or at least half" from 54.7 to 73.5 % (+18.8), more than on FAIR-CSAR
  (10.5 to 19.2 %, +8.7), yet the frozen gain is about zero with SSL on ATRNet-STAR (43.0 vs 43.1 at 3 %, 1/3) and 3.0 points with
  SSL on FAIR-CSAR (28.9 vs 25.9, 3/3). The same contrast was pre-registered for the fine-tuned score at 1 % labels: with SSL on
  ATRNet-STAR the brightness rule scores 35.7 vs 34.7 (3/3), a 1.0-point gain, so P1 (below 1.8) held and P1b (between 1.8 and
  2.8) failed.
- **MEASURED.** A useful internal check: the brightness rule and the DINOSAR map find spots differently (88.9 % vs 86.4 % of
  SARDet-100K pictures get a spot, 2.28 vs 1.50 spots per picture), but they end with nearly the same crop contents (plain
  background 7.3 vs 8.3 % on SARDet-100K, 16.4 vs 16.5 % on FAIR-CSAR) and nearly the same frozen scores (SSL on SARDet-100K
  19.3 / 28.6 / 39.1 vs 19.9 / 29.3 / 39.6; SSL on FAIR-CSAR 19.8 / 28.9 / 39.5 vs 19.4 / 29.0 / 39.6). SARMAE changes the crops
  much less (27.3 % and 29.7 % plain background left) and gains much less. **INFERRED:** what the crops show matters, not which
  finder made them.
- **MEASURED.** With random crops the two scene pools differ on the frozen ATRNet-STAR probe (SSL on FAIR-CSAR vs SSL on SARDet-100K:
  17.6 vs 16.2, 25.9 vs 23.5, 36.2 vs 33.7); with brightness-rule crops they are within 0.5 points (19.8 vs 19.3, 28.9 vs 28.6,
  39.5 vs 39.1). **INFERRED:** the pool that wastes more crops (SARDet-100K, 40.7 % vs 34.7 %) starts lower and gains more. Caution:
  after placement SARDet-100K has less waste left (7.3 % vs 16.4 %) but is not ahead, and the pools also differ in size
  (94,034 vs 19,036 pictures, equal training steps), so this is suggestive only.
- **MEASURED.** For the two finders that work (brightness rule, DINOSAR map) the frozen gain per point of plain background removed
  is close in both scene pools: 0.15 to 0.18 points per point at 3 % labels and 0.16 to 0.19 at 10 %.
- **MEASURED.** The models follow the same order in where they respond (`looks_per_model.csv`, 1000 ATRNet-STAR test chips): the
  change in the share of response inside the vehicle box ranks with the drop in plain background at Spearman +0.85 and with the
  frozen gain at 3 % labels at +0.77 (appendix A4).

Where it breaks:

1. **Only 9 points, and fewer independent ones (INFERRED).** Each pool has one set of 3 random-crop models that all three finders
   are compared with, and the brightness rule and DINOSAR map give almost identical crops in the scene pools. In effect there are
   about 5 dose levels in 3 clusters: SARDet-100K high (about 33), SARDet-100K with SARMAE (13.4), FAIR-CSAR high (about 18),
   FAIR-CSAR with SARMAE (5.0), ATRNet-STAR (8.5, 5.8, 0.7). A rank correlation of +0.87 on such points is encouraging, not proof.
   Also, the 6 scene-pool fine-tuned points at 1 % were known before the idea was written down
   (`CropPlacement/PREDICTIONS_2026-12-04.md`); only the 3 ATRNet-STAR points (P1, P2, P3) and all frozen-probe points came after.
2. **SARMAE flips between the scene pools (MEASURED).** SSL on SARDet-100K: 13.4 points of plain background removed, frozen
   16.5 vs 16.2 (2/3), 24.7 vs 23.5 (3/3), 34.5 vs 33.7 (3/3). SSL on FAIR-CSAR: only 5.0 points removed, yet 18.7 vs 17.6,
   27.2 vs 25.9, 37.7 vs 36.2 (3/3 each). Less dose, more gain: 0.02 to 0.09 points per point on SARDet-100K against 0.24 to 0.32 on
   FAIR-CSAR.
3. **SARMAE is negative on ATRNet-STAR (MEASURED).** With SSL on ATRNet-STAR, SARMAE removes 0.7 points of plain background and
   scores LOWER than random crops in every comparison: frozen 29.7 vs 30.3, 41.9 vs 43.1, 54.7 vs 56.5 (0/3 each); fine-tuned
   33.2 vs 34.7, 56.1 vs 56.7, 77.2 vs 77.8 (0/3 each). Prediction P3 (between -1.0 and +1.0 at 1 % fine-tuned) failed at -1.5.
   "Less waste" can explain a zero, not a loss. **INFERRED:** where the crops are moved TO matters as well; see (b): 58 % of
   SARMAE's spots on ATRNet-STAR chips are not on the vehicle.
4. **The low-waste pool is also the same-dataset pool (INFERRED).** ATRNet-STAR is the only pool with little waste (12.3 %), the
   only chip pool, and the only pool that is the test's own dataset. A straight line through the scene-pool points (0.15 to 0.19
   points per point) would predict about +1.3 to +1.6 for the brightness rule's 8.5 points on ATRNet-STAR at 3 % and 10 % labels;
   measured: 43.0 vs 43.1 (1/3) and 56.3 vs 56.5 (1/3). So either the relation has a threshold (below roughly 10 to 15 % waste
   nothing is left to gain), or same-dataset SSL already learns the vehicle and placement has nothing to add. The present runs
   cannot tell these apart.
5. **Fine-tuned at 10 % labels there is no gain to explain (MEASURED).** Brightness rule 73.9 vs 73.5 (2/3), 73.9 vs 74.4 (0/3),
   77.4 vs 77.8 (0/3) with SSL on SARDet-100K, FAIR-CSAR, ATRNet-STAR. The rank agreement at 10 % (+0.80) only orders
   "about zero" against "slightly negative".
6. **The dose does not predict which TEST gains (MEASURED).** The same SARDet-100K models whose crops lost 33.4 points of plain
   background show nothing on the SARDet-100K chip test (frozen 78.1 vs 78.3, 1/3; 87.1 vs 87.7, 1/3; 92.3 vs 92.8, 0/3) or the
   FAIR-CSAR chip test (frozen 24.0 vs 24.4, 1/3; 26.6 vs 26.8, 2/3; 34.0 vs 33.7, 2/3).
7. **Inside SARDet-100K the dose does not predict which SOURCE gains (MEASURED).** See (c): rank agreement between a source's drop
   in plain-background crops and its gain is +0.03 / +0.08 / -0.24 on the chip test and -0.13 / -0.27 / -0.52 in detection
   (9 sources). Prediction P5 failed: big-drop sources 95.6 vs 94.8 (3/3) against small-drop sources 91.4 vs 90.4 (2/3) at 1 %.
8. **"Fewer empty crops" and "more object crops" cannot be separated in the scene pools (INFERRED).** There both move together
   (SARDet-100K: plain background 40.7 to 7.3 %, center or at least half 33.0 to 71.3 %). The only place they come apart is
   ATRNet-STAR, which is confounded as in point 4. On FAIR-CSAR most placed crops land on bright structure without a labeled
   object (49.8 to 61.6 %), and FAIR-CSAR labels only some object types (12,737 of 19,036 tiles have no labeled object), so its
   "object" shares are too low; this alone can make the plain-background measure look better than the object measure.

Verdict on (a): **INFERRED.** "Plain DINO wastes crops on empty background in scene pools, and removing that waste improves the
features for vehicle recognition" is consistent with every ATRNet-STAR comparison for the two working finders, survived two
pre-registered predictions (P1, P2), and has a matching change in where the models respond. It is not yet a law: it rests on two
scene pools and one target test, and three checks failed (P1b, P3, P5).

---

## (b) Spot coverage: does it explain SARMAE and the ATRNet-STAR null?

**MEASURED** (`scratch/where/spots.py` on `CropPlacement/outputs/measure/*.json`). A picture has at most 5 spots; a picture with
no spot keeps random placement. One spot is drawn per crop in proportion to its strength, so the shares below describe the spot
lists, not exactly the crops.

{{spots}}

### Reading of (b)

- **MEASURED. Why SARMAE helps less in the scene pools.** SARMAE gives almost every scene picture the maximum of 5 spots (85.9 %
  of SARDet-100K pictures, 96.7 % of FAIR-CSAR tiles; mean 4.63 and 4.94 spots per picture) and only 19.1 % and 4.3 % of those
  spots lie on a labeled object. The brightness rule is selective: 40.4 % of SARDet-100K pictures get exactly one spot, mean
  2.28 spots, 41.8 % on a labeled object. Both finders reach a similar share of the labeled objects on SARDet-100K (43.3 % vs
  38.0 %) and a similar number of on-object spots per picture (0.95 vs 0.89), but SARMAE adds about 3.7 other spots per picture.
  **INFERRED:** crops spread over 5 scattered points stay close to random placement, which is why SARMAE's crops change little
  (plain background 40.7 to 27.3 % against 40.7 to 7.3 % for the brightness rule). Coverage is not the problem (100 % of scene
  pictures get a spot); selectivity is.
- **MEASURED. The DINOSAR map** covers fewer labeled objects than the brightness rule (27.6 % vs 43.3 % on SARDet-100K) with fewer
  spots (1.50 per picture), yet ends with the same crop contents and the same gain. **INFERRED:** landing on labeled objects is not
  the deciding thing; avoiding plain background is the better description.
- **MEASURED. ATRNet-STAR, brightness rule: coverage does NOT explain the null.** 92.5 % of chips get a spot, 79.4 % of vehicles
  have a spot on them, and the crops do change (vehicle in the center of a small crop 40.4 to 63.8 %). The finder works there.
  What is different is the starting point: only 12.3 % of random small crops are plain background, because a 128-px chip with a
  vehicle box on about 17 % of its area (`looks.md`: boxes cover 16.99 % of 1000 test chips) leaves little room to miss.
  **INFERRED:** the null is a "nothing to fix" case (or a same-dataset case, see (a) point 4), not a "finder fails" case.
- **MEASURED. ATRNet-STAR, DINOSAR map:** only 39.9 % of chips get a spot, so 60.1 % of chips keep random placement; this explains
  its smaller change in crops (plain background 12.3 to 6.5 %) there.
- **MEASURED. ATRNet-STAR, SARMAE:** 78.3 % of chips get a spot, but only 41.6 % of spots are on the vehicle and only 44.3 % of
  vehicles get one; crops with plain background stay at 11.6 % (from 12.3 %), "bright, no labeled object" rises from 1.4 to 4.4 %.
  **INFERRED:** SARMAE pulls crops toward non-vehicle structure more often than toward the vehicle, which fits its consistent
  small loss there (frozen 0/3 at each label amount). **SPECULATION:** the big model's attention on a chip marks shadow or
  clutter edges.
- **MEASURED. FAIR-CSAR:** for every finder only 4.3 to 7.5 % of spots lie on a labeled object, and the gain on ATRNet-STAR is
  still clear for the brightness rule and DINOSAR map. This again says "on a labeled object" is the wrong yardstick for this pool
  (and its labels are incomplete).

---

## (c) Situations: broad or driven by a few sub-groups?

All of this is fine-tuned only: the frozen probe saved no per-picture predictions, so the largest effect (frozen) cannot be split
by situation yet. Sub-groups looked at: 138 in total (ATRNet-STAR 26 condition groups + 40 vehicle types; SARDet-100K chip test 25;
FAIR-CSAR chip test 29; detection 18), times 3 label amounts, 2 scene pools and 3 finders. Many sub-groups overlap (for example
"sea sources", "ship" and "Shipdataset"), so they are not independent.

Bars used. (A) higher (or lower) in 3/3 repeats in BOTH scene pools at the same label amount; by coin-flip chance 1 in 64 per
sub-group, label amount and direction. (B) higher (or lower) in 3/3 at two or more label amounts within one pool; chance 4.3 % per
sub-group and pool, and optimistic because the three label amounts reuse the same SSL models. (C) bar A at two or more label
amounts. **MEASURED** (`scratch/where/barcount.py`):

{{barcount}}

### ATRNet-STAR test

Condition groups (26: vehicle size 3, background 5, radar band 2, polarization 4, look-down angle 4, viewing direction 8):

{{atr_breadth}}

{{atr_range}}

Vehicle types, brightness rule vs random crops (**MEASURED**, `scratch/where/situ.py`):

{{atr_types_bright}}

{{atr_type_prop}}

{{atr_conc}}

{{atr_thirds}}

Reading:

- **MEASURED. Broad over imaging conditions.** At 1 % labels the brightness rule is higher in 3/3 repeats in 25 of 26 condition
  groups with SSL on SARDet-100K (the exception is woodland background, 20.3 vs 19.0, 2/3, 1,218 pictures) and in 23 of 26 with SSL
  on FAIR-CSAR; no group is 0/3. The gain ranges from +1.3 to +3.9 points (SSL on SARDet-100K) and +0.5 to +2.5 (SSL on FAIR-CSAR).
  Both radar bands, all four polarizations, all four look-down angles, all eight viewing directions and all three vehicle-size
  thirds gain. Of 198 group-and-label-amount cases (66 sub-groups x 3), 36 are 3/3 in both scene pools against about 3 expected
  by chance, and none is 0/3 in both.
- **MEASURED. It fades with labels in every group.** With SSL on SARDet-100K the count of 3/3 groups goes 25, 22, 8 of 26 at
  1 / 3 / 10 %; with SSL on FAIR-CSAR 23, 9, 3 of 26, and at 10 % 14 of 26 groups are 0/3.
- **MEASURED. Not driven by a few vehicle types in sign, moderately concentrated in size.** At 1 % labels 34 of 40 types (SSL on
  SARDet-100K) and 33 of 40 (SSL on FAIR-CSAR) have a mean gain above zero. The five largest gainers give 350 of the net 839
  pictures gained (SSL on SARDet-100K) and 273 of 538 (SSL on FAIR-CSAR). Hyundai_HLF25_II is the top gainer in both pools
  (59.3 vs 45.1, 3/3; 57.4 vs 44.6, 2/3) and Dongfeng_Tianjin_KR230 is in the top three in both (65.0 vs 54.8, 3/3; 65.2 vs 58.0, 3/3).
- **MEASURED. Which types gain is mostly not repeatable.** Types 3/3 in both scene pools: three at 1 % (Chevrolet_Blazer_1998,
  Dongfeng_Tianjin_KR230, FAW_Jiabao_T51), one at 3 % (Changfeng_Cheetah_CFA6473C), none at 10 %; no type passes at more than one
  label amount; no type is 0/3 in both pools at any label amount. The rank agreement of the 40 per-type gains between SSL on
  SARDet-100K and SSL on FAIR-CSAR is +0.12, 0.00 and +0.17 (1 / 3 / 10 %). **INFERRED:** per-type differences are dominated by
  noise (each type has 464 to 1,039 test chips, and 1 % labels means about 16 training chips per type: 652 labeled chips for 40
  types); a list of "types that gain" should not be reported as a finding.
- **MEASURED. No size pattern.** Rank agreement between a type's gain and its mean box area: +0.22 / +0.14 / +0.18 (SSL on
  SARDet-100K) and -0.06 / +0.31 / +0.27 (SSL on FAIR-CSAR), none clear. By thirds of the test pictures all three sizes gain at
  1 % (SSL on SARDet-100K: small 20.1 vs 17.2, medium 21.1 vs 18.9, large 37.2 vs 33.7, 3/3 each). "Large trucks vs small cars" is
  not supported. Bright vs dim vehicles was not measured (no brightness per type on file); given the previous point it would
  very likely chase noise.
- **MEASURED, caution.** Per-type gains of the brightness rule and of the DINOSAR map agree within a pool (+0.33 to +0.73), but both
  are differences against the same three random-crop models, so shared noise in that baseline produces agreement by itself.

Full per-condition and per-type tables are in appendix A7 and A8.

### SARDet-100K chip test, FAIR-CSAR chip test, detection

- **MEASURED. SARDet-100K chip test (25 sub-groups, two scene pools):** bar A is met once for the brightness rule (source HRSID at
  3 %: 97.3 vs 96.8 and 97.6 vs 97.1) against 1.2 expected by chance, and the same source is 0/3 at 10 % with SSL on FAIR-CSAR
  (94.1 vs 98.0). Nothing passes bar C. Verdict: noise.
  One pattern worth noting but not selling: at 1 % labels with SSL on SARDet-100K, 12 of 25 sub-groups are 3/3 higher and none
  0/3 (ships 97.9 vs 96.8, cars 88.1 vs 80.8, aircraft 94.6 vs 93.1, sea sources 97.6 vs 96.4), while tanks drop (68.8 vs 75.7,
  1/3). These groups overlap heavily, it does not repeat with SSL on FAIR-CSAR (0 of 25 sub-groups 3/3 higher, 5 lower), and it is
  gone at 3 % (2 of 25).
- **MEASURED. FAIR-CSAR chip test (29 sub-groups):** bar A is met 6 times higher and 4 times lower for the brightness rule (1.4
  expected each way); nothing passes bar C. The "higher" cases sit at 3 % labels, where the overall share of chips classified right
  is 3/3 in both scene pools (53.5 vs 51.1 and 53.8 vs 52.7): large objects 45.8 vs 42.8 and 45.0 vs 43.8, ships 45.2 vs 41.4 and
  44.7 vs 42.9. With SSL on SARDet-100K large objects are 3/3 at all three label amounts (37.5 vs 35.0, 45.8 vs 42.8, 56.9 vs 53.2)
  but with SSL on FAIR-CSAR only at 3 %. The "lower" cases are small aircraft and ship types with 31 to 216 test chips. Verdict:
  mostly noise in the fine types; a possible gain in overall accuracy for ships and large objects that the mean per-class metric
  hides (see the metric caution in (d)); not established.
  The earlier hand-seen hint (bridges and tanks gain at 1 % with SSL on SARDet-100K) holds at 1 % (bridge 31.4 vs 27.2, 3/3; tank
  85.9 vs 82.8, 3/3), but bridges are 37.6 vs 36.9 (1/3) at 3 % and are LOWER with SSL on ATRNet-STAR (24.5 vs 28.5, 0/3); there
  are 227 bridge test chips.
- **MEASURED. Detection (18 sub-groups, two scene pools):** with SSL on SARDet-100K the brightness rule is 3/3 at two or more label
  amounts in 8 of 18 sub-groups (0.8 expected by chance). The steady ones are cars (30.2 vs 28.6, 39.0 vs 37.3, 47.4 vs 46.3),
  tanks (11.4 vs 10.5, 15.8 vs 15.1, 21.1 vs 20.3), bridges (5.5 vs 5.2, 8.7 vs 8.6, 13.6 vs 12.8), medium-sized objects
  (24.8 vs 23.7, 31.7 vs 30.8, 39.2 vs 38.5) and the sources SIVED and MSAR. Ships do NOT gain (34.4 vs 34.5, 1/3; 40.0 vs 40.2,
  1/3; 47.2 vs 46.7, 3/3) and the largest ship source is lower at 1 % and 3 % (Shipdataset 39.0 vs 39.5 and 43.4 vs 44.1, 0/3
  each; also 0/3 at 3 % with SSL on FAIR-CSAR, 42.6 vs 43.4). Only "tank" passes bar C (3/3 in both scene pools at 1 % and 10 %),
  and with SSL on FAIR-CSAR its gain is 0.0 to 0.2 AP (10.9 vs 10.9, 21.6 vs 21.4). There is no "small objects" effect: small
  objects 15.5 vs 15.3 (2/3), 20.2 vs 19.5 (3/3), 26.0 vs 25.1 (3/3) gain about as much as medium ones.
- **MEASURED. No link between a source's wasted crops and its gain** (`scratch/where/persource.py`, SSL on SARDet-100K, brightness
  rule vs random crops; chip test = share of the source's chips classified right):

{{persource}}

Rank agreement over the 9 sources between the drop and the gain, brightness rule: chip test +0.03 / +0.08 / -0.24, detection
-0.13 / -0.27 / -0.52 (1 / 3 / 10 %). **MEASURED.** The sources that lose the most empty crops are ships at sea, which do not gain
in detection; the source that loses the fewest (SIVED, cars, 5.5 to 1.3 %) gains the most steadily. **INFERRED:** inside
SARDet-100K the gain follows the object kind (cars, tanks, bridges: compact objects in land clutter), not the amount of waste
removed in that source. **SPECULATION:** ships on dark sea are already easy for plain DINO, so cleaner crops add nothing there;
vehicles in clutter are where object-focused features pay, which would also fit the ATRNet-STAR result. This "vehicle-like targets
gain" reading ties the three places with a gain together, but it was formed after seeing the data.

---

## What can and cannot be claimed from this part

Can be claimed, with the numbers above:

1. Plain DINO's small crops show plain background in 40.7 % (SARDet-100K) and 34.7 % (FAIR-CSAR) of cases; a label-free
   brightness rule cuts this to 7.3 % and 16.4 % at identical crop sizes, counts and compute.
2. A MobileNetV2 trained this way gives better frozen features for ATRNet-STAR vehicle recognition from both scene pools
   (2.2 to 5.4 points, 18 of 18 repeats), and better fine-tuned accuracy when labels are scarce (1 % and 3 %), across all imaging
   conditions.
3. The size of the gain follows how much the crops changed, across finders (brightness rule = DINOSAR map > SARMAE) and across the
   two scene pools; a finder that puts 5 spots on nearly every picture (SARMAE) changes the crops little and gains little.
4. When random crops already contain the object (ATRNet-STAR chips, 12.3 % plain background), placement adds nothing to frozen
   features, as predicted in advance (P1, P2).
5. Detection on SARDet-100K improves by 0.5 to 1.0 mAP with SSL on SARDet-100K at all three label amounts (9 of 9 repeats).

Cannot be claimed:

1. "Crop placement improves cross-dataset transfer" in general: the chip tests do not move.
2. "The gain comes from specific vehicle types / small objects / sea scenes": no sub-group result survives the strict bar.
3. "Wasted crops is the cause": it ranks 9 points well, but it does not predict the test, fails inside SARDet-100K, and is confounded
   with same-dataset SSL at the low end.
4. Any gain at 10 % labels after fine-tuning; there the placed models are equal or slightly lower.

## Doubts and open issues

- All three finders of a pool are compared with the same three random-crop models. If one such trio is lucky or unlucky, every
  comparison in that pool moves together (for example the 0/3 results at 10 % labels in the FAIR-CSAR and ATRNet-STAR pools).
  More random-crop repeats would be the cheapest way to firm up small effects.
- The three label amounts reuse the same SSL models, so "3/3 at three label amounts" is not 9 independent confirmations of the SSL
  step; the independent units are 3 repeats x 2 scene pools.
- The ATRNet-STAR crop measurement is for the split-1 pool only; the other two splits were not measured.
- situations.json lacks 14 runs (SARDet-100K chip test, SSL on ATRNet-STAR); rerun `CropPlacement/analysis/situations.py` once
  those prediction files are on the PC.
- "Plain background" uses labeled boxes plus a 16-pixel bright-cluster rule; with 8 or 32 pixels the shares shift by a few points
  but the order of pools and finders stays (appendix A5).
- The fine-tuned FAIR-CSAR chip result depends on the metric (flat in mean per-class accuracy, positive in overall accuracy).
- The frozen probe, where the effect is largest and cleanest, has no per-picture predictions on file, so "broad over conditions"
  is shown for the fine-tuned models only.

## Small optional experiments that would close the gaps (none run here)

1. **A second vehicle or fine-grained target test, frozen probe only** (no new SSL): the whole positive result rests on ATRNet-STAR.
   Any other labeled SAR chip set of fine-grained targets would show whether "scene pool to object recognition" is general.
   Highest value, lowest cost.
2. **Dose on one pool:** SSL on SARDet-100K with the brightness rule applied to a fraction of the crops (for example 25 %, 50 %,
   75 %), frozen probe on ATRNet-STAR. This gives a dose curve without changing pool or finder and answers break-points 1, 2 and 4.
   Cost per SSL run: about 7 GPU hours (the ssl_gpu_hours entries read in `tracker/data/detection.json` are 6.9 to 7.6).
3. **Opposite control:** crops placed AWAY from the spots (more plain background than random). If waste is the cause, the frozen
   ATRNet-STAR score should fall below plain DINO.
4. **Separate "little waste" from "same dataset":** SSL on a scene pool cut down to object-centered tiles (little waste, still
   another dataset), random crops vs brightness rule. No gain there would support the waste reading; a gain would point to
   same-dataset SSL as the reason for the ATRNet-STAR null.
5. **Save per-picture predictions of the frozen probe** and rerun the situation split on them.

## TL;DR in plain words

- **What we tested and why.** We asked where moving DINO's crops onto bright spots helps, and whether "plain DINO wastes crops on
  empty background" explains it. For each of the 3 SSL datasets and 3 crop finders we lined up how much the crops changed against
  how much each test score changed, looked at which pictures get spots, and split every test into sub-groups.
- **What we found.** It helps in one clear place: SSL on big scenes (SARDet-100K or FAIR-CSAR), then recognizing vehicles on
  ATRNet-STAR. Frozen features improve by 2 to 5 points in every repeat (for example 28.6 vs 23.5 at 3 % labels with SSL on
  SARDet-100K); after fine-tuning the gain is about 2 to 3 points with 1 % labels (26.1 vs 23.3; 25.9 vs 24.1), smaller with 3 %,
  and gone with 10 %. The gain is spread over all radar bands, angles, backgrounds and vehicle sizes, not a few vehicle types. The
  more empty crops a finder removes, the bigger the gain (rank agreement +0.87 over 9 points), and two different finders that
  produce the same crops produce the same gain. It does not help the two chip tests, and it does nothing for frozen features
  when SSL is done on ATRNet-STAR itself, where few crops were empty to begin with. Detection on SARDet-100K gains a steady but
  small 0.5 to 1.0 mAP when SSL is also on SARDet-100K.
- **How good or bad for the story.** Good: the main effect is real, repeatable from two independent scene datasets, broad, and has
  a simple measurable explanation that passed two predictions made in advance. Weak points: it is one target test; "cross-dataset"
  is too wide a word for it; the explanation fails inside SARDet-100K and for SARMAE; and "little waste" and "same dataset" are
  mixed up in the one pool where placement does nothing.
- **What is next.** Test the frozen models on a second fine-grained target set, and run a dose curve on one pool (a fraction of
  crops placed, plus crops placed away from the spots). These two would turn "fits 9 points" into a defended claim.

---

## Appendix

### A1. Every pair for SARMAE and the DINOSAR map

Frozen probe, SARMAE vs random crops:

{{fz_sarmae}}

Frozen probe, DINOSAR map vs random crops:

{{fz_dinosar}}

Fine-tuned, SARMAE vs random crops:

{{ft_sarmae}}

Fine-tuned, DINOSAR map vs random crops:

{{ft_dinosar}}

### A2. Per-repeat differences on the ATRNet-STAR test, and noise levels

{{per_repeat}}

Standard deviation of the random-crop scores over the 3 repeats:

{{sd_same}}

Mean and standard deviation of the paired differences, brightness rule minus random crops:

{{sd_pair}}

### A3. The same pairs in the other metric, and detection details

Chip tests in overall accuracy, ATRNet-STAR in mean per-class accuracy, detection AP50 / AP75 / AP by object size. Each entry:
finder vs random crops (x/3).

{{altmetric}}

### A4. What the frozen models respond to on ATRNet-STAR test chips, next to the dose

{{looks}}

### A5. Sensitivity of the plain-background share to the bright-cluster size

{{sens}}

### A6. Spots and crops per SARDet-100K source

{{spots_source}}

Rank agreement over the 9 sources, per-source drop in plain-background small crops vs per-source gain (SSL on SARDet-100K):

{{persource_rho}}

### A7. ATRNet-STAR test by condition group, brightness rule vs random crops, fine-tuned

{{atr_cond}}

### A8. ATRNet-STAR test by vehicle type (sorted by mean box area), brightness rule vs random crops, fine-tuned

{{atr_pertype}}

Strict-bar counts per vehicle type for the other two finders.

**DINOSAR map vs random crops**

{{atr_types_other}}

### A9. SARDet-100K chip test by sub-group, brightness rule vs random crops, fine-tuned (share of the group classified right)

{{sub_sardet}}

### A10. FAIR-CSAR chip test by sub-group, brightness rule vs random crops, fine-tuned (share of the group classified right)

{{sub_fair}}

### A11. SARDet-100K detection by sub-group, brightness rule vs random crops (AP)

{{sub_det}}
