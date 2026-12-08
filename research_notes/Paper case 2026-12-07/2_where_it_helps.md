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

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 30.7 vs 30.3 (2/3) | 43.0 vs 43.1 (1/3) | 56.3 vs 56.5 (1/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 78.1 vs 78.3 (1/3) | 87.1 vs 87.7 (1/3) | 92.3 vs 92.8 (0/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 74.2 vs 74.6 (1/3) | 84.0 vs 85.7 (0/3) | 90.2 vs 91.4 (0/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 73.9 vs 74.1 (1/3) | 84.4 vs 84.5 (1/3) | 90.4 vs 90.4 (1/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 24.0 vs 24.4 (1/3) | 26.6 vs 26.8 (2/3) | 34.0 vs 33.7 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.6 vs 24.5 (1/3) | 26.5 vs 27.2 (1/3) | 32.5 vs 34.4 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 22.7 vs 23.8 (1/3) | 26.6 vs 26.3 (2/3) | 33.6 vs 35.0 (1/3) | no |

### Fine-tuned

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 35.7 vs 34.7 (3/3) | 56.5 vs 56.7 (1/3) | 77.4 vs 77.8 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 83.3 vs 82.8 (2/3) | 92.2 vs 92.6 (0/3) | 97.1 vs 97.1 (2/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 81.9 vs 80.7 (1/3) | 91.9 vs 91.8 (2/3) | 96.7 vs 96.9 (1/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 81.2 vs 80.9 (2/3) | 90.5 vs 90.9 (1/3) | 97.1 vs 97.3 (0/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 27.1 vs 26.9 (2/3) | 32.7 vs 32.6 (2/3) | 42.4 vs 42.3 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 27.8 vs 28.2 (2/3) | 32.8 vs 33.5 (1/3) | 41.9 vs 43.3 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 28.4 vs 29.3 (1/3) | 33.6 vs 33.4 (2/3) | 44.1 vs 42.1 (3/3) | no |
| SARDet-100K | SARDet-100K detection (mAP) | 18.1 vs 17.6 (3/3) | 23.3 vs 22.8 (3/3) | 30.3 vs 29.3 (3/3) | yes |
| FAIR-CSAR | SARDet-100K detection (mAP) | 17.3 vs 17.2 (1/3) | 22.4 vs 22.7 (0/3) | 30.2 vs 30.0 (3/3) | no |
| ATRNet-STAR | SARDet-100K detection (mAP) | not run | not run | not run | no |

### Tally (brightness rule vs random crops; 3 label amounts per pair)

| Mode | Pair kind | comparisons | higher in 3/3 | lower in 3/3 (0/3) | mixed |
|---|---|---|---|---|---|
| frozen probe | scene pool -> ATRNet-STAR test | 6 | 6 | 0 | 0 |
| frozen probe | SSL on ATRNet-STAR -> ATRNet-STAR test | 3 | 0 | 0 | 3 |
| frozen probe | any pool -> chip tests | 18 | 0 | 4 | 14 |
| fine-tuned | scene pool -> ATRNet-STAR test | 6 | 4 | 1 | 1 |
| fine-tuned | SSL on ATRNet-STAR -> ATRNet-STAR test | 3 | 1 | 1 | 1 |
| fine-tuned | any pool -> chip tests | 18 | 1 | 3 | 14 |
| fine-tuned | scene pool -> detection | 6 | 4 | 1 | 1 |

### For reference: the level of each test without SSL and with random crops

| Test | Mode | Model | 1 % | 3 % | 10 % |
|---|---|---|---|---|---|
| ATRNet-STAR test (overall accuracy) | frozen probe | ImageNet start, no SSL | 10.1 | 13.9 | 19.2 |
| ATRNet-STAR test (overall accuracy) | frozen probe | SSL on SARDet-100K, random crops | 16.2 | 23.5 | 33.7 |
| ATRNet-STAR test (overall accuracy) | frozen probe | SSL on FAIR-CSAR, random crops | 17.6 | 25.9 | 36.2 |
| ATRNet-STAR test (overall accuracy) | frozen probe | SSL on ATRNet-STAR, random crops | 30.3 | 43.1 | 56.5 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | ImageNet start, no SSL | 20.7 | 43.2 | 72.0 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SSL on SARDet-100K, random crops | 23.3 | 46.6 | 73.5 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SSL on FAIR-CSAR, random crops | 24.1 | 47.4 | 74.4 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SSL on ATRNet-STAR, random crops | 34.7 | 56.7 | 77.8 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | ImageNet start, no SSL | 65.9 | 75.7 | 83.1 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SSL on SARDet-100K, random crops | 78.3 | 87.7 | 92.8 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SSL on FAIR-CSAR, random crops | 74.6 | 85.7 | 91.4 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SSL on ATRNet-STAR, random crops | 74.1 | 84.5 | 90.4 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | ImageNet start, no SSL | 81.0 | 91.4 | 96.5 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SSL on SARDet-100K, random crops | 82.8 | 92.6 | 97.1 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SSL on FAIR-CSAR, random crops | 80.7 | 91.8 | 96.9 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SSL on ATRNet-STAR, random crops | 80.9 | 90.9 | 97.3 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | ImageNet start, no SSL | 18.0 | 20.6 | 26.6 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SSL on SARDet-100K, random crops | 24.4 | 26.8 | 33.7 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SSL on FAIR-CSAR, random crops | 24.5 | 27.2 | 34.4 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SSL on ATRNet-STAR, random crops | 23.8 | 26.3 | 35.0 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | ImageNet start, no SSL | 24.9 | 29.2 | 39.6 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SSL on SARDet-100K, random crops | 26.9 | 32.6 | 42.3 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SSL on FAIR-CSAR, random crops | 28.2 | 33.5 | 43.3 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SSL on ATRNet-STAR, random crops | 29.3 | 33.4 | 42.1 |
| SARDet-100K detection (mAP) | fine-tuned | ImageNet start, no SSL | 15.7 | 21.3 | 28.5 |
| SARDet-100K detection (mAP) | fine-tuned | SSL on SARDet-100K, random crops | 17.6 | 22.8 | 29.3 |
| SARDet-100K detection (mAP) | fine-tuned | SSL on FAIR-CSAR, random crops | 17.2 | 22.7 | 30.0 |
| SARDet-100K detection (mAP) | fine-tuned | SSL on ATRNet-STAR, random crops | not run | not run | not run |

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

| SSL pool | Crops placed by | object in center | at least half an object, off-center | less than half | bright, no labeled object | plain background | center + at least half | no labeled object (bright + plain) |
|---|---|---|---|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 4.5 | 28.5 | 13.5 | 12.8 | 40.7 | 33.0 | 53.5 |
| SARDet-100K | brightness rule | 15.5 | 55.8 | 5.5 | 15.9 | 7.3 | 71.3 | 23.2 |
| SARDet-100K | SARMAE | 9.5 | 40.7 | 8.2 | 14.3 | 27.3 | 50.2 | 41.6 |
| SARDet-100K | DINOSAR map | 14.4 | 57.2 | 6.1 | 14.0 | 8.3 | 71.6 | 22.3 |
| FAIR-CSAR | random crops (plain DINO) | 2.5 | 8.0 | 5.0 | 49.8 | 34.7 | 10.5 | 84.5 |
| FAIR-CSAR | brightness rule | 4.9 | 14.3 | 2.9 | 61.6 | 16.4 | 19.2 | 77.9 |
| FAIR-CSAR | SARMAE | 2.9 | 10.4 | 3.8 | 53.1 | 29.7 | 13.3 | 82.9 |
| FAIR-CSAR | DINOSAR map | 4.9 | 14.5 | 2.9 | 61.3 | 16.5 | 19.4 | 77.8 |
| ATRNet-STAR | random crops (plain DINO) | 40.4 | 14.3 | 31.6 | 1.4 | 12.3 | 54.7 | 13.7 |
| ATRNet-STAR | brightness rule | 63.8 | 9.7 | 16.6 | 6.1 | 3.8 | 73.5 | 9.9 |
| ATRNet-STAR | SARMAE | 49.9 | 10.1 | 24.0 | 4.4 | 11.6 | 60.0 | 16.0 |
| ATRNet-STAR | DINOSAR map | 54.0 | 13.1 | 23.2 | 3.2 | 6.5 | 67.1 | 9.7 |

### The 9 points

Dose = change in crop content caused by the finder. Gain = finder vs random crops on the ATRNet-STAR test.

| SSL pool | Finder | plain background, random -> finder (drop) | center + at least half, random -> finder (rise) | frozen 1 %: finder vs random (x/3) | frozen 3 %: finder vs random (x/3) | frozen 10 %: finder vs random (x/3) | fine-tuned 1 %: finder vs random (x/3) | fine-tuned 3 %: finder vs random (x/3) | fine-tuned 10 %: finder vs random (x/3) |
|---|---|---|---|---|---|---|---|---|---|
| SARDet-100K | brightness rule | 40.7 -> 7.3 (33.4) | 33.0 -> 71.3 (+38.3) | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) |
| SARDet-100K | SARMAE | 40.7 -> 27.3 (13.4) | 33.0 -> 50.2 (+17.2) | 16.5 vs 16.2 (2/3) | 24.7 vs 23.5 (3/3) | 34.5 vs 33.7 (3/3) | 23.4 vs 23.3 (2/3) | 47.2 vs 46.6 (3/3) | 73.3 vs 73.5 (1/3) |
| SARDet-100K | DINOSAR map | 40.7 -> 8.3 (32.3) | 33.0 -> 71.6 (+38.6) | 19.9 vs 16.2 (3/3) | 29.3 vs 23.5 (3/3) | 39.6 vs 33.7 (3/3) | 25.8 vs 23.3 (3/3) | 48.8 vs 46.6 (3/3) | 73.6 vs 73.5 (1/3) |
| FAIR-CSAR | brightness rule | 34.7 -> 16.4 (18.3) | 10.5 -> 19.2 (+8.7) | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) |
| FAIR-CSAR | SARMAE | 34.7 -> 29.7 (5.0) | 10.5 -> 13.3 (+2.8) | 18.7 vs 17.6 (3/3) | 27.2 vs 25.9 (3/3) | 37.7 vs 36.2 (3/3) | 25.4 vs 24.1 (3/3) | 47.9 vs 47.4 (1/3) | 73.7 vs 74.4 (0/3) |
| FAIR-CSAR | DINOSAR map | 34.7 -> 16.5 (18.2) | 10.5 -> 19.4 (+8.9) | 19.4 vs 17.6 (3/3) | 29.0 vs 25.9 (3/3) | 39.6 vs 36.2 (3/3) | 26.7 vs 24.1 (3/3) | 47.7 vs 47.4 (2/3) | 73.9 vs 74.4 (0/3) |
| ATRNet-STAR | brightness rule | 12.3 -> 3.8 (8.5) | 54.7 -> 73.5 (+18.8) | 30.7 vs 30.3 (2/3) | 43.0 vs 43.1 (1/3) | 56.3 vs 56.5 (1/3) | 35.7 vs 34.7 (3/3) | 56.5 vs 56.7 (1/3) | 77.4 vs 77.8 (0/3) |
| ATRNet-STAR | SARMAE | 12.3 -> 11.6 (0.7) | 54.7 -> 60.0 (+5.3) | 29.7 vs 30.3 (0/3) | 41.9 vs 43.1 (0/3) | 54.7 vs 56.5 (0/3) | 33.2 vs 34.7 (0/3) | 56.1 vs 56.7 (0/3) | 77.2 vs 77.8 (0/3) |
| ATRNet-STAR | DINOSAR map | 12.3 -> 6.5 (5.8) | 54.7 -> 67.1 (+12.4) | 30.5 vs 30.3 (2/3) | 42.8 vs 43.1 (0/3) | 55.8 vs 56.5 (0/3) | 35.7 vs 34.7 (3/3) | 56.4 vs 56.7 (1/3) | 77.0 vs 77.8 (0/3) |

### Rank agreement

Spearman rank correlation between the crop measure and the raw mean gain. The p-values treat the 9 points as independent, which
they are not (see "Where it breaks", point 1), so read the correlations as a description, not as a test.

| Crop measure | Gain | Spearman, 9 points (p) | Spearman, 6 scene-pool points (p) | Pearson, 9 points |
|---|---|---|---|---|
| drop in plain-background small crops | frozen, 1 % labels | +0.87 (0.002) | +0.89 (0.019) | +0.92 |
| drop in plain-background small crops | frozen, 3 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.96 |
| drop in plain-background small crops | frozen, 10 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.94 |
| drop in plain-background small crops | fine-tuned, 1 % labels | +0.80 (0.010) | +0.77 (0.072) | +0.80 |
| drop in plain-background small crops | fine-tuned, 3 % labels | +0.73 (0.025) | +0.49 (0.329) | +0.92 |
| drop in plain-background small crops | fine-tuned, 10 % labels | +0.80 (0.010) | +0.83 (0.042) | +0.88 |
| rise in 'center + at least half' small crops | frozen, 1 % labels | +0.47 (0.205) | +0.60 (0.208) | +0.67 |
| rise in 'center + at least half' small crops | frozen, 3 % labels | +0.47 (0.205) | +0.66 (0.156) | +0.72 |
| rise in 'center + at least half' small crops | frozen, 10 % labels | +0.47 (0.205) | +0.66 (0.156) | +0.67 |
| rise in 'center + at least half' small crops | fine-tuned, 1 % labels | +0.37 (0.332) | +0.43 (0.397) | +0.54 |
| rise in 'center + at least half' small crops | fine-tuned, 3 % labels | +0.53 (0.139) | +0.77 (0.072) | +0.84 |
| rise in 'center + at least half' small crops | fine-tuned, 10 % labels | +0.78 (0.013) | +0.89 (0.019) | +0.91 |
| rise in 'object in center' small crops | frozen, 1 % labels | -0.13 (0.732) | +0.60 (0.208) | -0.23 |
| rise in 'object in center' small crops | frozen, 3 % labels | -0.23 (0.546) | +0.54 (0.266) | -0.26 |
| rise in 'object in center' small crops | frozen, 10 % labels | -0.23 (0.546) | +0.54 (0.266) | -0.30 |
| rise in 'object in center' small crops | fine-tuned, 1 % labels | -0.13 (0.732) | +0.43 (0.397) | -0.13 |
| rise in 'object in center' small crops | fine-tuned, 3 % labels | -0.17 (0.668) | +0.77 (0.072) | -0.14 |
| rise in 'object in center' small crops | fine-tuned, 10 % labels | +0.27 (0.488) | +1.00 (0.000) | +0.12 |
| drop in 'no labeled object' small crops | frozen, 1 % labels | +0.72 (0.030) | +0.60 (0.208) | +0.83 |
| drop in 'no labeled object' small crops | frozen, 3 % labels | +0.80 (0.010) | +0.66 (0.156) | +0.88 |
| drop in 'no labeled object' small crops | frozen, 10 % labels | +0.80 (0.010) | +0.66 (0.156) | +0.84 |
| drop in 'no labeled object' small crops | fine-tuned, 1 % labels | +0.62 (0.077) | +0.43 (0.397) | +0.66 |
| drop in 'no labeled object' small crops | fine-tuned, 3 % labels | +0.80 (0.010) | +0.77 (0.072) | +0.95 |
| drop in 'no labeled object' small crops | fine-tuned, 10 % labels | +0.77 (0.016) | +0.89 (0.019) | +0.93 |
| drop in plain background, all 10 crops | frozen, 1 % labels | +0.87 (0.002) | +0.89 (0.019) | +0.93 |
| drop in plain background, all 10 crops | frozen, 3 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.97 |
| drop in plain background, all 10 crops | frozen, 10 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.95 |
| drop in plain background, all 10 crops | fine-tuned, 1 % labels | +0.80 (0.010) | +0.77 (0.072) | +0.80 |
| drop in plain background, all 10 crops | fine-tuned, 3 % labels | +0.73 (0.025) | +0.49 (0.329) | +0.91 |
| drop in plain background, all 10 crops | fine-tuned, 10 % labels | +0.80 (0.010) | +0.83 (0.042) | +0.87 |
| relative drop in plain background (percent of random's share) | frozen, 1 % labels | +0.78 (0.013) | +0.89 (0.019) | +0.71 |
| relative drop in plain background (percent of random's share) | frozen, 3 % labels | +0.70 (0.036) | +0.83 (0.042) | +0.69 |
| relative drop in plain background (percent of random's share) | frozen, 10 % labels | +0.70 (0.036) | +0.83 (0.042) | +0.68 |
| relative drop in plain background (percent of random's share) | fine-tuned, 1 % labels | +0.75 (0.020) | +0.77 (0.072) | +0.77 |
| relative drop in plain background (percent of random's share) | fine-tuned, 3 % labels | +0.53 (0.139) | +0.49 (0.329) | +0.64 |
| relative drop in plain background (percent of random's share) | fine-tuned, 10 % labels | +0.73 (0.025) | +0.83 (0.042) | +0.68 |

### Order of the three finders inside each pool

| SSL pool | by drop in plain background | by rise in center + half | by gain, frozen 1 % | by gain, frozen 3 % | by gain, frozen 10 % | by gain, fine-tuned 1 % | by gain, fine-tuned 3 % | by gain, fine-tuned 10 % |
|---|---|---|---|---|---|---|---|---|
| SARDet-100K | brightness (+33.4) > DINOSAR (+32.3) > SARMAE (+13.4) | DINOSAR (+38.6) > brightness (+38.3) > SARMAE (+17.2) | DINOSAR (+3.7) > brightness (+3.1) > SARMAE (+0.3) | DINOSAR (+5.8) > brightness (+5.1) > SARMAE (+1.2) | DINOSAR (+5.9) > brightness (+5.4) > SARMAE (+0.8) | brightness (+2.9) > DINOSAR (+2.6) > SARMAE (+0.2) | DINOSAR (+2.2) > brightness (+2.2) > SARMAE (+0.6) | brightness (+0.4) > DINOSAR (+0.1) > SARMAE (-0.2) |
| FAIR-CSAR | brightness (+18.3) > DINOSAR (+18.2) > SARMAE (+5.0) | DINOSAR (+8.9) > brightness (+8.7) > SARMAE (+2.8) | brightness (+2.2) > DINOSAR (+1.9) > SARMAE (+1.2) | DINOSAR (+3.1) > brightness (+3.0) > SARMAE (+1.3) | DINOSAR (+3.4) > brightness (+3.4) > SARMAE (+1.6) | DINOSAR (+2.6) > brightness (+1.8) > SARMAE (+1.3) | SARMAE (+0.6) > brightness (+0.4) > DINOSAR (+0.3) | brightness (-0.5) > DINOSAR (-0.5) > SARMAE (-0.7) |
| ATRNet-STAR | brightness (+8.5) > DINOSAR (+5.8) > SARMAE (+0.7) | brightness (+18.8) > DINOSAR (+12.4) > SARMAE (+5.3) | brightness (+0.3) > DINOSAR (+0.2) > SARMAE (-0.6) | brightness (-0.1) > DINOSAR (-0.3) > SARMAE (-1.1) | brightness (-0.3) > DINOSAR (-0.7) > SARMAE (-1.8) | brightness (+1.0) > DINOSAR (+1.0) > SARMAE (-1.5) | brightness (-0.2) > DINOSAR (-0.3) > SARMAE (-0.6) | brightness (-0.4) > SARMAE (-0.6) > DINOSAR (-0.9) |

### Gain per point of plain-background crops removed (frozen probe)

| SSL pool | Finder | drop | 1 % | 3 % | 10 % |
|---|---|---|---|---|---|
| SARDet-100K | brightness rule | 33.4 | +3.09 / 33.4 = +0.092 | +5.09 / 33.4 = +0.152 | +5.42 / 33.4 = +0.162 |
| SARDet-100K | SARMAE | 13.4 | +0.30 / 13.4 = +0.022 | +1.19 / 13.4 = +0.089 | +0.77 / 13.4 = +0.057 |
| SARDet-100K | DINOSAR map | 32.3 | +3.68 / 32.3 = +0.114 | +5.82 / 32.3 = +0.180 | +5.94 / 32.3 = +0.184 |
| FAIR-CSAR | brightness rule | 18.3 | +2.22 / 18.3 = +0.121 | +2.99 / 18.3 = +0.163 | +3.38 / 18.3 = +0.184 |
| FAIR-CSAR | SARMAE | 5.0 | +1.19 / 5.0 = +0.240 | +1.27 / 5.0 = +0.256 | +1.57 / 5.0 = +0.316 |
| FAIR-CSAR | DINOSAR map | 18.2 | +1.88 / 18.2 = +0.103 | +3.12 / 18.2 = +0.171 | +3.41 / 18.2 = +0.187 |
| ATRNet-STAR | brightness rule | 8.5 | +0.33 / 8.5 = +0.039 | -0.08 / 8.5 = -0.009 | -0.25 / 8.5 = -0.029 |
| ATRNet-STAR | SARMAE | 0.7 | -0.61 / 0.7 = -0.884 | -1.13 / 0.7 = -1.633 | -1.77 / 0.7 = -2.556 |
| ATRNet-STAR | DINOSAR map | 5.8 | +0.19 / 5.8 = +0.033 | -0.28 / 5.8 = -0.048 | -0.72 / 5.8 = -0.123 |

### Do the two scene pools end at the same level once crops are placed?

| Mode | Label amount | random crops: SSL on FAIR-CSAR vs SSL on SARDet-100K | brightness rule: FAIR-CSAR vs SARDet-100K | DINOSAR map: FAIR-CSAR vs SARDet-100K |
|---|---|---|---|---|
| frozen probe | 1 % | 17.6 vs 16.2 | 19.8 vs 19.3 | 19.4 vs 19.9 |
| frozen probe | 3 % | 25.9 vs 23.5 | 28.9 vs 28.6 | 29.0 vs 29.3 |
| frozen probe | 10 % | 36.2 vs 33.7 | 39.5 vs 39.1 | 39.6 vs 39.6 |
| fine-tuned | 1 % | 24.1 vs 23.3 | 25.9 vs 26.1 | 26.7 vs 25.8 |
| fine-tuned | 3 % | 47.4 vs 46.6 | 47.8 vs 48.7 | 47.7 vs 48.8 |
| fine-tuned | 10 % | 74.4 vs 73.5 | 73.9 vs 73.9 | 73.9 vs 73.6 |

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

| SSL pool (group) | pictures | Finder | pictures with at least 1 spot (%) | exactly 1 spot (%) | 5 spots, the cap (%) | mean spots per picture | spots on a labeled object (%) | labeled objects with a spot (%) | mean spots on a labeled object per picture |
|---|---|---|---|---|---|---|---|---|---|
| SARDet-100K, all | 94,034 | brightness rule | 88.9 | 40.4 | 24.9 | 2.28 | 41.8 | 43.3 | 0.95 |
| SARDet-100K, all | 94,034 | SARMAE | 100.0 | 4.2 | 85.9 | 4.63 | 19.1 | 38.0 | 0.89 |
| SARDet-100K, all | 94,034 | DINOSAR map | 86.4 | 55.5 | 6.4 | 1.50 | 39.5 | 27.6 | 0.59 |
| SARDet-100K, sea sources | 36,998 | brightness rule | 95.2 | 65.4 | 6.8 | 1.58 | 71.5 | 74.1 | 1.13 |
| SARDet-100K, sea sources | 36,998 | SARMAE | 100.0 | 8.0 | 75.8 | 4.35 | 22.4 | 60.1 | 0.97 |
| SARDet-100K, sea sources | 36,998 | DINOSAR map | 90.6 | 74.1 | 1.9 | 1.18 | 67.3 | 52.0 | 0.79 |
| SARDet-100K, land sources | 57,036 | brightness rule | 84.8 | 24.2 | 36.5 | 2.73 | 30.6 | 31.1 | 0.84 |
| SARDet-100K, land sources | 57,036 | SARMAE | 100.0 | 1.7 | 92.5 | 4.82 | 17.2 | 29.2 | 0.83 |
| SARDet-100K, land sources | 57,036 | DINOSAR map | 83.6 | 43.4 | 9.2 | 1.71 | 27.1 | 17.9 | 0.46 |
| FAIR-CSAR, all | 19,036 | brightness rule | 83.3 | 17.1 | 46.2 | 3.03 | 7.5 | 19.5 | 0.23 |
| FAIR-CSAR, all | 19,036 | SARMAE | 100.0 | 0.2 | 96.7 | 4.94 | 4.3 | 16.5 | 0.21 |
| FAIR-CSAR, all | 19,036 | DINOSAR map | 93.7 | 28.4 | 18.9 | 2.49 | 7.3 | 15.9 | 0.18 |
| ATRNet-STAR, all | 65,387 | brightness rule | 92.5 | 35.3 | 7.4 | 2.06 | 53.9 | 79.4 | 1.11 |
| ATRNet-STAR, all | 65,387 | SARMAE | 78.3 | 50.3 | 0.0 | 1.11 | 41.6 | 44.3 | 0.46 |
| ATRNet-STAR, all | 65,387 | DINOSAR map | 39.9 | 39.3 | 0.0 | 0.41 | 78.6 | 31.9 | 0.32 |

FAIR-CSAR pictures without any labeled object: 12,737 of 19,036; SARDet-100K: 0; ATRNet-STAR: 0.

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

| Test | Finder | sub-groups | (A) group-and-label-amount cases higher 3/3 in BOTH scene pools / lower in both / expected by chance each | (B) sub-groups higher 3/3 at 2+ label amounts, SSL on SARDet-100K / FAIR-CSAR; lower; expected by chance per pool | (C) sub-groups passing A at 2+ label amounts: higher / lower |
|---|---|---|---|---|---|
| ATRNet-STAR test | brightness rule | 66 | 36 / 0 / 3.1 | 32 / 11; 0 / 1; 2.8 | 7 (Background scene / sandstone; Background scene / urban; Radar band / X; Polarization / HV; Viewing direction / 135-179 degrees; Viewing direction / 180-224 degrees; Viewing direction / 315-359 degrees) / 0 (none) |
| ATRNet-STAR test | SARMAE | 66 | 4 / 3 / 3.1 | 1 / 4; 1 / 2; 2.8 | 0 (none) / 0 (none) |
| ATRNet-STAR test | DINOSAR map | 66 | 36 / 0 / 3.1 | 32 / 7; 0 / 1; 2.8 | 2 (Vehicle type / SDLG_ZL40F; Vehicle type / SHACMAN_DeLong_M3000) / 0 (none) |
| SARDet-100K chip test | brightness rule | 25 | 1 / 0 / 1.2 | 1 / 0; 0 / 3; 1.1 | 0 (none) / 0 (none) |
| SARDet-100K chip test | SARMAE | 25 | 0 / 3 / 1.2 | 1 / 0; 0 / 3; 1.1 | 0 (none) / 0 (none) |
| SARDet-100K chip test | DINOSAR map | 25 | 0 / 5 / 1.2 | 0 / 0; 3 / 7; 1.1 | 0 (none) / 0 (none) |
| FAIR-CSAR chip test | brightness rule | 29 | 6 / 4 / 1.4 | 5 / 2; 1 / 4; 1.2 | 0 (none) / 0 (none) |
| FAIR-CSAR chip test | SARMAE | 29 | 0 / 0 / 1.4 | 2 / 0; 1 / 1; 1.2 | 0 (none) / 0 (none) |
| FAIR-CSAR chip test | DINOSAR map | 29 | 4 / 1 / 1.4 | 8 / 1; 0 / 3; 1.2 | 0 (none) / 0 (none) |
| SARDet-100K detection | brightness rule | 18 | 7 / 2 / 0.8 | 8 / 4; 1 / 1; 0.8 | 1 (Object type / tank) / 0 (none) |
| SARDet-100K detection | SARMAE | 18 | 1 / 0 / 0.8 | 5 / 0; 1 / 1; 0.8 | 0 (none) / 0 (none) |
| SARDet-100K detection | DINOSAR map | 18 | 1 / 1 / 0.8 | 6 / 1; 0 / 3; 0.8 | 0 (none) / 0 (none) |

### ATRNet-STAR test

Condition groups (26: vehicle size 3, background 5, radar band 2, polarization 4, look-down angle 4, viewing direction 8):

| SSL pool | Finder | 1 %: 3/3 higher / 0/3 | 3 %: 3/3 higher / 0/3 | 10 %: 3/3 higher / 0/3 |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 25 / 0 of 26 | 22 / 0 of 26 | 8 / 0 of 26 |
| SARDet-100K | SARMAE | 3 / 0 of 26 | 7 / 0 of 26 | 1 / 0 of 26 |
| SARDet-100K | DINOSAR map | 23 / 0 of 26 | 26 / 0 of 26 | 0 / 0 of 26 |
| FAIR-CSAR | brightness rule | 23 / 0 of 26 | 9 / 2 of 26 | 3 / 14 of 26 |
| FAIR-CSAR | SARMAE | 22 / 0 of 26 | 3 / 0 of 26 | 0 / 18 of 26 |
| FAIR-CSAR | DINOSAR map | 26 / 0 of 26 | 1 / 0 of 26 | 0 / 12 of 26 |
| ATRNet-STAR | brightness rule | 19 / 0 of 26 | 0 / 0 of 26 | 1 / 16 of 26 |
| ATRNet-STAR | SARMAE | 0 / 23 of 26 | 0 / 11 of 26 | 0 / 19 of 26 |
| ATRNet-STAR | DINOSAR map | 18 / 0 of 26 | 1 / 3 of 26 | 0 / 24 of 26 |

| SSL pool | Label amount | smallest gain (group) | largest gain (group) | overall |
|---|---|---|---|---|
| SARDet-100K | 1 % | +1.3 (Background scene: woodland) | +3.9 (Look-down angle: 30 degrees) | 26.1 vs 23.3 (3/3) |
| SARDet-100K | 3 % | +0.2 (Background scene: bare_soil) | +3.2 (Look-down angle: 45 degrees) | 48.7 vs 46.6 (3/3) |
| SARDet-100K | 10 % | -0.2 (Background scene: factory) | +1.4 (Background scene: woodland) | 73.9 vs 73.5 (2/3) |
| FAIR-CSAR | 1 % | +0.5 (Background scene: bare_soil) | +2.5 (Background scene: factory) | 25.9 vs 24.1 (3/3) |
| FAIR-CSAR | 3 % | -0.6 (Viewing direction: 45-89 degrees) | +1.6 (Background scene: sandstone) | 47.8 vs 47.4 (3/3) |
| FAIR-CSAR | 10 % | -2.5 (Background scene: bare_soil) | +0.9 (Background scene: woodland) | 73.9 vs 74.4 (0/3) |
| ATRNet-STAR | 1 % | +0.1 (Viewing direction: 225-269 degrees) | +3.0 (Background scene: bare_soil) | 35.7 vs 34.7 (3/3) |
| ATRNet-STAR | 3 % | -0.9 (Background scene: factory) | +1.5 (Background scene: woodland) | 56.5 vs 56.7 (1/3) |
| ATRNet-STAR | 10 % | -1.8 (Background scene: woodland) | +0.3 (Viewing direction: 45-89 degrees) | 77.4 vs 77.8 (0/3) |

Vehicle types, brightness rule vs random crops (**MEASURED**, `scratch/where/situ.py`):

- 1 % labels: 3/3 higher in 10 of 40 types (SSL on SARDet-100K) and 12 of 40 (SSL on FAIR-CSAR); 0/3 in 1 and 2; mean gain above zero in 34 and 33 of 40. 3/3 higher in BOTH scene pools: 3 (Chevrolet_Blazer_1998, Dongfeng_Tianjin_KR230, FAW_Jiabao_T51); 0/3 in BOTH: 0 (none).
- 3 % labels: 3/3 higher in 15 of 40 types (SSL on SARDet-100K) and 4 of 40 (SSL on FAIR-CSAR); 0/3 in 1 and 3; mean gain above zero in 33 and 22 of 40. 3/3 higher in BOTH scene pools: 1 (Changfeng_Cheetah_CFA6473C); 0/3 in BOTH: 0 (none).
- 10 % labels: 3/3 higher in 8 of 40 types (SSL on SARDet-100K) and 3 of 40 (SSL on FAIR-CSAR); 0/3 in 4 and 8; mean gain above zero in 25 and 22 of 40. 3/3 higher in BOTH scene pools: 0 (none); 0/3 in BOTH: 0 (none).

| Compared | 1 % | 3 % | 10 % |
|---|---|---|---|
| gain with SSL on SARDet-100K vs gain with SSL on FAIR-CSAR | +0.12 (p 0.458) | +0.00 (p 0.992) | +0.17 (p 0.291) |
| gain, brightness rule vs gain, DINOSAR map (SSL on SARDet-100K) | +0.59 (p 0.000) | +0.52 (p 0.001) | +0.51 (p 0.001) |
| gain, brightness rule vs gain, DINOSAR map (SSL on FAIR-CSAR) | +0.33 (p 0.037) | +0.61 (p 0.000) | +0.73 (p 0.000) |
| gain (SSL on SARDet-100K) vs mean box area of the type | +0.22 (p 0.168) | +0.14 (p 0.376) | +0.18 (p 0.266) |
| gain (SSL on FAIR-CSAR) vs mean box area of the type | -0.06 (p 0.715) | +0.31 (p 0.051) | +0.27 (p 0.092) |
| gain (SSL on SARDet-100K) vs the type's random-crop score | +0.39 (p 0.014) | +0.13 (p 0.438) | +0.11 (p 0.511) |
| gain (SSL on FAIR-CSAR) vs the type's random-crop score | +0.06 (p 0.721) | +0.22 (p 0.177) | +0.22 (p 0.179) |
| gain (SSL on ATRNet-STAR) vs gain (SSL on SARDet-100K) | +0.22 (p 0.178) | +0.06 (p 0.694) | -0.13 (p 0.439) |

- SSL on SARDet-100K, 1 % labels: net +839 pictures of 29,284 (+2.86 points); types with a gain add +904, types with a loss -65; top 5 gainers (Hyundai_HLF25_II +99, SDLG_ZL40F +81, Dongfeng_Tianjin_KR230 +70, WAW_Aochi_Hongrui +53, Hongqi_CA7180A3E +48) give +350; top 5 losers: Chery_qq3 -7, Jeep_Patriot -11, Dongfeng_Duolika -14, Foton_BJ1045V9JB5-54 -16, Chang'an_CS75_Plus -16.
- SSL on SARDet-100K, 3 % labels: net +634 pictures of 29,284 (+2.17 points); types with a gain add +680, types with a loss -45; top 5 gainers (Huanghai_N1 +44, WAW_Aochi_1800 +40, Yutong_ZK6120HY1 +37, Dongfeng_EQ6608LTV +37, FAW_Jiabao_T51 +34) give +191; top 5 losers: SHACMAN_DeLong_X3000 -5, Buick_GL8 -5, Lveco_Proud_2009 -8, Chang'an_CS75_Plus -9, Chery_Arrizo 5 -13.
- SSL on FAIR-CSAR, 1 % labels: net +538 pictures of 29,284 (+1.84 points); types with a gain add +638, types with a loss -100; top 5 gainers (Hyundai_HLF25_II +89, Dongfeng_Tianjin_KR230 +50, FAW_Jiabao_T51 +47, MAXUS_V80 +45, JINBEI_SY5033XJH +43) give +273; top 5 losers: Lveco_Proud_2009 -4, Dongfeng_Tianjin_DFH2200B -12, SHACMAN_DeLong_X3000 -18, Chang'an_CS75_Plus -29, Yutong_ZK6120HY1 -36.
- SSL on FAIR-CSAR, 3 % labels: net +117 pictures of 29,284 (+0.40 points); types with a gain add +280, types with a loss -163; top 5 gainers (CNHTC_HOWO +42, FAW_J6P +34, SHACMAN_DeLong_M3000 +25, Great_Wall_Voleex_C50 +23, WAW_Aochi_Hongrui +18) give +142; top 5 losers: Huanghai_N1 -13, Yangzi_YZK6590XCA -14, Dongfeng_Forthing_Lingzhi -15, Chang'an_CS75_Plus -20, Mitsubishi_Outlander_2003 -24.

| Group | mean box area range | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|
| 13 smallest types | 6.0 to 9.9 | +3.0 (11/13 types up) | +1.9 (11/13 types up) | -0.4 (6/13 types up) | +2.3 (12/13 types up) | -0.1 (5/13 types up) | -1.7 (4/13 types up) |
| 14 middle types | 10.2 to 17.5 | +1.7 (11/14 types up) | +2.2 (11/14 types up) | +0.8 (10/14 types up) | +2.7 (12/14 types up) | -0.2 (6/14 types up) | +0.1 (10/14 types up) |
| 13 largest types | 17.9 to 73.6 | +3.9 (12/13 types up) | +2.6 (11/13 types up) | +0.7 (9/13 types up) | +0.8 (9/13 types up) | +1.8 (11/13 types up) | +0.1 (8/13 types up) |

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

| Source | drop in plain-background small crops, brightness rule (points) | chip test 1 % | chip test 3 % | chip test 10 % | detection AP 1 % | detection AP 3 % | detection AP 10 % |
|---|---|---|---|---|---|---|---|
| Shipdataset | 48.8 | 99.6 vs 99.2 (3/3) | 99.8 vs 99.7 (2/3) | 99.9 vs 99.9 (1/3) | 39.0 vs 39.5 (0/3) | 43.4 vs 44.1 (0/3) | 49.9 vs 49.9 (1/3) |
| HRSID | 46.7 | 95.7 vs 93.0 (3/3) | 97.3 vs 96.8 (3/3) | 98.7 vs 98.4 (2/3) | 33.1 vs 32.5 (1/3) | 39.5 vs 38.3 (3/3) | 45.5 vs 44.7 (2/3) |
| MSAR | 39.6 | 89.4 vs 89.5 (2/3) | 93.1 vs 94.5 (1/3) | 99.0 vs 99.0 (1/3) | 19.6 vs 18.6 (3/3) | 25.9 vs 25.3 (3/3) | 34.9 vs 34.7 (2/3) |
| SSDD | 33.6 | 92.6 vs 92.9 (2/3) | 94.7 vs 91.9 (3/3) | 97.1 vs 98.5 (0/3) | 35.6 vs 36.3 (1/3) | 39.4 vs 41.1 (0/3) | 50.0 vs 50.5 (1/3) |
| AIR_SARShip | 27.2 | 88.2 vs 85.7 (2/3) | 90.6 vs 96.7 (1/3) | 98.7 vs 98.7 (2/3) | 8.6 vs 8.2 (3/3) | 11.7 vs 10.8 (2/3) | 15.1 vs 13.1 (2/3) |
| SADD | 16.8 | 96.8 vs 97.3 (2/3) | 99.1 vs 98.6 (2/3) | 99.5 vs 99.5 (1/3) | 20.7 vs 22.1 (0/3) | 29.1 vs 29.4 (2/3) | 38.9 vs 37.6 (3/3) |
| SAR-AIRcraft | 13.5 | 97.7 vs 95.9 (3/3) | 99.9 vs 99.6 (2/3) | 99.9 vs 99.9 (1/3) | 23.0 vs 22.9 (2/3) | 25.3 vs 25.6 (1/3) | 31.3 vs 30.5 (3/3) |
| OGSOD | 6.6 | 83.6 vs 85.3 (1/3) | 92.4 vs 92.7 (2/3) | 96.8 vs 97.1 (1/3) | 3.6 vs 3.7 (1/3) | 7.4 vs 6.9 (3/3) | 12.7 vs 11.5 (3/3) |
| SIVED | 4.2 | 88.1 vs 80.8 (3/3) | 96.9 vs 96.6 (2/3) | 99.8 vs 99.3 (2/3) | 30.5 vs 28.9 (3/3) | 39.1 vs 37.4 (3/3) | 47.4 vs 46.3 (3/3) |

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

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 16.5 vs 16.2 (2/3) | 24.7 vs 23.5 (3/3) | 34.5 vs 33.7 (3/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 18.7 vs 17.6 (3/3) | 27.2 vs 25.9 (3/3) | 37.7 vs 36.2 (3/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 29.7 vs 30.3 (0/3) | 41.9 vs 43.1 (0/3) | 54.7 vs 56.5 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 77.8 vs 78.3 (2/3) | 87.4 vs 87.7 (1/3) | 92.4 vs 92.8 (1/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 74.7 vs 74.6 (1/3) | 84.5 vs 85.7 (0/3) | 90.9 vs 91.4 (1/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 74.8 vs 74.1 (3/3) | 84.7 vs 84.5 (2/3) | 91.0 vs 90.4 (3/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 23.4 vs 24.4 (1/3) | 26.8 vs 26.8 (2/3) | 33.4 vs 33.7 (0/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.1 vs 24.5 (0/3) | 26.6 vs 27.2 (2/3) | 33.3 vs 34.4 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.2 vs 23.8 (1/3) | 27.1 vs 26.3 (2/3) | 35.1 vs 35.0 (2/3) | no |

Frozen probe, DINOSAR map vs random crops:

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 19.9 vs 16.2 (3/3) | 29.3 vs 23.5 (3/3) | 39.6 vs 33.7 (3/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 19.4 vs 17.6 (3/3) | 29.0 vs 25.9 (3/3) | 39.6 vs 36.2 (3/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 30.5 vs 30.3 (2/3) | 42.8 vs 43.1 (0/3) | 55.8 vs 56.5 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 78.1 vs 78.3 (2/3) | 87.4 vs 87.7 (1/3) | 92.5 vs 92.8 (1/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 74.6 vs 74.6 (2/3) | 84.4 vs 85.7 (0/3) | 90.0 vs 91.4 (0/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 73.8 vs 74.1 (1/3) | 85.0 vs 84.5 (2/3) | 90.6 vs 90.4 (2/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 22.9 vs 24.4 (0/3) | 26.5 vs 26.8 (2/3) | 34.1 vs 33.7 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.3 vs 24.5 (1/3) | 27.0 vs 27.2 (1/3) | 33.2 vs 34.4 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.4 vs 23.8 (1/3) | 27.6 vs 26.3 (3/3) | 33.8 vs 35.0 (0/3) | no |

Fine-tuned, SARMAE vs random crops:

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 23.4 vs 23.3 (2/3) | 47.2 vs 46.6 (3/3) | 73.3 vs 73.5 (1/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 25.4 vs 24.1 (3/3) | 47.9 vs 47.4 (1/3) | 73.7 vs 74.4 (0/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 33.2 vs 34.7 (0/3) | 56.1 vs 56.7 (0/3) | 77.2 vs 77.8 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 82.0 vs 82.8 (2/3) | 92.6 vs 92.6 (1/3) | 97.0 vs 97.1 (2/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 81.0 vs 80.7 (2/3) | 91.4 vs 91.8 (1/3) | 96.9 vs 96.9 (1/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 80.6 vs 80.9 (0/3) | 91.2 vs 90.9 (2/3) | 96.9 vs 97.3 (0/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 27.5 vs 26.9 (2/3) | 32.5 vs 32.6 (1/3) | 41.6 vs 42.3 (1/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 28.2 vs 28.2 (1/3) | 32.5 vs 33.5 (1/3) | 41.3 vs 43.3 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 27.7 vs 29.3 (0/3) | 35.0 vs 33.4 (2/3) | 44.1 vs 42.1 (2/3) | no |
| SARDet-100K | SARDet-100K detection (mAP) | 18.2 vs 17.6 (3/3) | 23.0 vs 22.8 (2/3) | 29.8 vs 29.3 (3/3) | yes |
| FAIR-CSAR | SARDet-100K detection (mAP) | 17.6 vs 17.2 (3/3) | 22.6 vs 22.7 (1/3) | 29.9 vs 30.0 (2/3) | no |
| ATRNet-STAR | SARDet-100K detection (mAP) | not run | not run | not run | no |

Fine-tuned, DINOSAR map vs random crops:

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 25.8 vs 23.3 (3/3) | 48.8 vs 46.6 (3/3) | 73.6 vs 73.5 (1/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 26.7 vs 24.1 (3/3) | 47.7 vs 47.4 (2/3) | 73.9 vs 74.4 (0/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 35.7 vs 34.7 (3/3) | 56.4 vs 56.7 (1/3) | 77.0 vs 77.8 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 82.2 vs 82.8 (2/3) | 91.3 vs 92.6 (0/3) | 97.0 vs 97.1 (0/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 80.8 vs 80.7 (2/3) | 91.5 vs 91.8 (1/3) | 96.4 vs 96.9 (0/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 82.1 vs 80.9 (2/3) | 90.5 vs 90.9 (2/3) | 97.0 vs 97.3 (1/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 28.1 vs 26.9 (3/3) | 32.8 vs 32.6 (2/3) | 42.5 vs 42.3 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 27.8 vs 28.2 (1/3) | 32.2 vs 33.5 (1/3) | 41.5 vs 43.3 (1/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 29.0 vs 29.3 (2/3) | 33.0 vs 33.4 (2/3) | 42.9 vs 42.1 (3/3) | no |
| SARDet-100K | SARDet-100K detection (mAP) | 17.8 vs 17.6 (3/3) | 23.2 vs 22.8 (3/3) | 30.4 vs 29.3 (3/3) | yes |
| FAIR-CSAR | SARDet-100K detection (mAP) | 17.4 vs 17.2 (2/3) | 22.8 vs 22.7 (3/3) | 29.8 vs 30.0 (1/3) | no |
| ATRNet-STAR | SARDet-100K detection (mAP) | not run | not run | not run | no |

### A2. Per-repeat differences on the ATRNet-STAR test, and noise levels

| Mode | SSL on | Finder | 1 %: repeats 1, 2, 3 | 3 % | 10 % |
|---|---|---|---|---|---|
| frozen probe | SARDet-100K | brightness rule | +3.3, +3.1, +2.8 | +5.3, +4.7, +5.2 | +5.1, +5.8, +5.3 |
| frozen probe | SARDet-100K | SARMAE | +0.3, -0.4, +1.0 | +1.4, +0.5, +1.7 | +0.5, +0.3, +1.5 |
| frozen probe | SARDet-100K | DINOSAR map | +3.3, +3.8, +3.9 | +5.5, +5.7, +6.2 | +5.5, +6.5, +5.8 |
| frozen probe | FAIR-CSAR | brightness rule | +2.0, +2.5, +2.1 | +2.2, +2.9, +3.8 | +3.4, +3.0, +3.8 |
| frozen probe | FAIR-CSAR | SARMAE | +1.6, +1.6, +0.4 | +1.4, +0.9, +1.4 | +1.4, +1.4, +2.0 |
| frozen probe | FAIR-CSAR | DINOSAR map | +1.7, +2.6, +1.3 | +2.1, +3.4, +3.9 | +2.4, +4.1, +3.7 |
| frozen probe | ATRNet-STAR | brightness rule | -0.0, +0.2, +0.8 | +0.7, -0.3, -0.5 | -0.6, +0.4, -0.5 |
| frozen probe | ATRNet-STAR | SARMAE | -1.2, -0.2, -0.4 | -1.1, -0.6, -1.7 | -2.0, -0.9, -2.4 |
| frozen probe | ATRNet-STAR | DINOSAR map | -0.3, +0.7, +0.1 | -0.3, -0.2, -0.3 | -0.4, -0.4, -1.3 |
| fine-tuned | SARDet-100K | brightness rule | +4.0, +1.8, +2.8 | +3.6, +1.4, +1.5 | +1.1, +0.2, -0.0 |
| fine-tuned | SARDet-100K | SARMAE | +0.0, -0.6, +1.0 | +1.2, +0.0, +0.7 | +0.9, -0.2, -1.2 |
| fine-tuned | SARDet-100K | DINOSAR map | +1.5, +1.6, +4.5 | +3.2, +1.5, +2.0 | +1.7, -1.1, -0.2 |
| fine-tuned | FAIR-CSAR | brightness rule | +1.5, +1.8, +2.2 | +0.7, +0.4, +0.1 | -0.5, -0.6, -0.4 |
| fine-tuned | FAIR-CSAR | SARMAE | +1.4, +1.1, +1.5 | +2.0, -0.1, -0.2 | -0.9, -0.7, -0.5 |
| fine-tuned | FAIR-CSAR | DINOSAR map | +2.4, +3.2, +2.1 | +1.8, +0.6, -1.6 | -0.3, -0.3, -0.9 |
| fine-tuned | ATRNet-STAR | brightness rule | +0.6, +0.8, +1.6 | +0.6, -0.6, -0.6 | -0.5, -0.3, -0.4 |
| fine-tuned | ATRNet-STAR | SARMAE | -2.4, -0.7, -1.4 | -0.2, -0.5, -1.1 | -0.3, -1.0, -0.6 |
| fine-tuned | ATRNet-STAR | DINOSAR map | +0.8, +1.4, +0.7 | +0.4, -0.6, -0.7 | -0.9, -0.8, -0.9 |

Standard deviation of the random-crop scores over the 3 repeats:

| Test | Mode | SD of random-crop scores over repeats (pools SARDet-100K / FAIR-CSAR / ATRNet-STAR), 1 % | 3 % | 10 % |
|---|---|---|---|---|
| ATRNet-STAR test (overall accuracy) | frozen probe | 0.51 / 0.36 / 0.95 | 0.30 / 0.98 / 0.12 | 0.62 / 0.57 / 0.74 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | 0.16 / 0.58 / 0.55 | 0.94 / 0.49 / 0.59 | 1.04 / 0.32 / 0.07 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | 3.05 / 1.92 / 2.89 | 1.99 / 1.40 / 1.45 | 0.79 / 1.27 / 1.23 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | 3.46 / 3.41 / 3.62 | 1.56 / 1.65 / 1.66 | 0.87 / 1.26 / 0.79 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | 2.00 / 2.87 / 1.18 | 1.08 / 2.06 / 1.13 | 1.05 / 1.48 / 1.76 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | 2.55 / 1.61 / 1.22 | 0.70 / 1.69 / 1.05 | 3.09 / 0.75 / 1.71 |
| SARDet-100K detection (mAP) | fine-tuned | 0.77 / 0.58 / n/a | 0.76 / 0.68 / n/a | 0.42 / 0.09 / n/a |

Mean and standard deviation of the paired differences, brightness rule minus random crops:

| Test | Mode | SSL on | 1 %: mean diff (SD) | 3 % | 10 % |
|---|---|---|---|---|---|
| ATRNet-STAR test (overall accuracy) | frozen probe | SARDet-100K | +3.09 (0.25) | +5.09 (0.31) | +5.42 (0.33) |
| ATRNet-STAR test (overall accuracy) | frozen probe | FAIR-CSAR | +2.22 (0.26) | +2.99 (0.81) | +3.38 (0.38) |
| ATRNet-STAR test (overall accuracy) | frozen probe | ATRNet-STAR | +0.33 (0.42) | -0.08 (0.65) | -0.25 (0.55) |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SARDet-100K | +2.86 (1.13) | +2.17 (1.22) | +0.42 (0.62) |
| ATRNet-STAR test (overall accuracy) | fine-tuned | FAIR-CSAR | +1.84 (0.34) | +0.40 (0.29) | -0.49 (0.11) |
| ATRNet-STAR test (overall accuracy) | fine-tuned | ATRNet-STAR | +1.00 (0.50) | -0.21 (0.69) | -0.41 (0.11) |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SARDet-100K | -0.21 (2.23) | -0.58 (2.10) | -0.47 (0.29) |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | FAIR-CSAR | -0.39 (1.27) | -1.62 (0.80) | -1.26 (0.72) |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | ATRNet-STAR | -0.19 (1.04) | -0.08 (0.39) | -0.04 (0.13) |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SARDet-100K | +0.55 (2.29) | -0.39 (0.42) | -0.01 (0.27) |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | FAIR-CSAR | +1.13 (3.11) | +0.06 (0.87) | -0.22 (0.53) |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | ATRNet-STAR | +0.33 (1.58) | -0.32 (0.33) | -0.22 (0.27) |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SARDet-100K | -0.38 (1.62) | -0.13 (3.19) | +0.29 (0.47) |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | FAIR-CSAR | -0.91 (1.16) | -0.68 (0.85) | -1.91 (1.42) |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | ATRNet-STAR | -1.08 (1.63) | +0.32 (1.01) | -1.40 (1.94) |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SARDet-100K | +0.21 (0.95) | +0.03 (0.22) | +0.04 (2.27) |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | FAIR-CSAR | -0.43 (1.67) | -0.65 (1.07) | -1.34 (0.98) |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | ATRNet-STAR | -0.89 (2.67) | +0.28 (1.55) | +1.98 (1.48) |
| SARDet-100K detection (mAP) | fine-tuned | SARDet-100K | +0.40 (0.30) | +0.49 (0.37) | +1.00 (0.33) |
| SARDet-100K detection (mAP) | fine-tuned | FAIR-CSAR | +0.06 (0.23) | -0.30 (0.48) | +0.24 (0.13) |
| SARDet-100K detection (mAP) | fine-tuned | ATRNet-STAR | not run | not run | not run |

### A3. The same pairs in the other metric, and detection details

Chip tests in overall accuracy, ATRNet-STAR in mean per-class accuracy, detection AP50 / AP75 / AP by object size. Each entry:
finder vs random crops (x/3).

| Mode | SSL on | Test, metric | Finder | 1 % | 3 % | 10 % |
|---|---|---|---|---|---|---|
| fine-tuned | SARDet-100K | ATRNet-STAR test, mean per-class accuracy | brightness rule | 26.1 vs 23.3 (3/3) | 48.8 vs 46.5 (3/3) | 73.9 vs 73.5 (2/3) |
| fine-tuned | SARDet-100K | ATRNet-STAR test, mean per-class accuracy | SARMAE | 23.4 vs 23.3 (1/3) | 47.2 vs 46.5 (3/3) | 73.3 vs 73.5 (1/3) |
| fine-tuned | SARDet-100K | ATRNet-STAR test, mean per-class accuracy | DINOSAR map | 25.8 vs 23.3 (3/3) | 48.8 vs 46.5 (3/3) | 73.6 vs 73.5 (1/3) |
| fine-tuned | FAIR-CSAR | ATRNet-STAR test, mean per-class accuracy | brightness rule | 26.0 vs 24.0 (3/3) | 47.7 vs 47.3 (3/3) | 73.9 vs 74.4 (0/3) |
| fine-tuned | FAIR-CSAR | ATRNet-STAR test, mean per-class accuracy | SARMAE | 25.4 vs 24.0 (3/3) | 47.9 vs 47.3 (1/3) | 73.7 vs 74.4 (0/3) |
| fine-tuned | FAIR-CSAR | ATRNet-STAR test, mean per-class accuracy | DINOSAR map | 26.6 vs 24.0 (3/3) | 47.7 vs 47.3 (2/3) | 73.9 vs 74.4 (0/3) |
| fine-tuned | ATRNet-STAR | ATRNet-STAR test, mean per-class accuracy | brightness rule | 35.6 vs 34.7 (3/3) | 56.4 vs 56.7 (1/3) | 77.4 vs 77.8 (0/3) |
| fine-tuned | ATRNet-STAR | ATRNet-STAR test, mean per-class accuracy | SARMAE | 33.1 vs 34.7 (0/3) | 56.0 vs 56.7 (0/3) | 77.1 vs 77.8 (0/3) |
| fine-tuned | ATRNet-STAR | ATRNet-STAR test, mean per-class accuracy | DINOSAR map | 35.7 vs 34.7 (3/3) | 56.3 vs 56.7 (1/3) | 76.9 vs 77.8 (0/3) |
| fine-tuned | SARDet-100K | SARDet-100K chip test, overall accuracy | brightness rule | 93.4 vs 92.4 (2/3) | 96.9 vs 97.0 (1/3) | 99.0 vs 99.0 (1/3) |
| fine-tuned | SARDet-100K | SARDet-100K chip test, overall accuracy | SARMAE | 92.2 vs 92.4 (1/3) | 97.1 vs 97.0 (2/3) | 99.0 vs 99.0 (1/3) |
| fine-tuned | SARDet-100K | SARDet-100K chip test, overall accuracy | DINOSAR map | 92.6 vs 92.4 (2/3) | 96.9 vs 97.0 (1/3) | 99.0 vs 99.0 (1/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K chip test, overall accuracy | brightness rule | 92.2 vs 92.1 (1/3) | 96.8 vs 96.6 (3/3) | 98.3 vs 98.9 (1/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K chip test, overall accuracy | SARMAE | 91.6 vs 92.1 (1/3) | 96.6 vs 96.6 (1/3) | 98.9 vs 98.9 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K chip test, overall accuracy | DINOSAR map | 91.9 vs 92.1 (1/3) | 96.3 vs 96.6 (0/3) | 98.6 vs 98.9 (1/3) |
| fine-tuned | ATRNet-STAR | SARDet-100K chip test, overall accuracy | brightness rule | 92.0 vs 92.3 (2/3) | 96.6 vs 96.4 (3/3) | 98.9 vs 98.9 (1/3) |
| fine-tuned | ATRNet-STAR | SARDet-100K chip test, overall accuracy | SARMAE | 91.3 vs 92.3 (0/3) | 96.5 vs 96.4 (2/3) | 98.9 vs 98.9 (1/3) |
| fine-tuned | ATRNet-STAR | SARDet-100K chip test, overall accuracy | DINOSAR map | 93.0 vs 92.3 (3/3) | 96.0 vs 96.4 (0/3) | 98.7 vs 98.9 (1/3) |
| fine-tuned | SARDet-100K | FAIR-CSAR chip test, overall accuracy | brightness rule | 46.1 vs 44.5 (2/3) | 53.5 vs 51.1 (3/3) | 62.2 vs 60.9 (3/3) |
| fine-tuned | SARDet-100K | FAIR-CSAR chip test, overall accuracy | SARMAE | 45.4 vs 44.5 (2/3) | 51.4 vs 51.1 (2/3) | 61.6 vs 60.9 (3/3) |
| fine-tuned | SARDet-100K | FAIR-CSAR chip test, overall accuracy | DINOSAR map | 46.7 vs 44.5 (3/3) | 52.9 vs 51.1 (3/3) | 62.9 vs 60.9 (3/3) |
| fine-tuned | FAIR-CSAR | FAIR-CSAR chip test, overall accuracy | brightness rule | 47.3 vs 46.9 (2/3) | 53.8 vs 52.7 (3/3) | 62.7 vs 62.5 (2/3) |
| fine-tuned | FAIR-CSAR | FAIR-CSAR chip test, overall accuracy | SARMAE | 47.5 vs 46.9 (2/3) | 53.8 vs 52.7 (2/3) | 62.2 vs 62.5 (1/3) |
| fine-tuned | FAIR-CSAR | FAIR-CSAR chip test, overall accuracy | DINOSAR map | 47.7 vs 46.9 (3/3) | 53.9 vs 52.7 (3/3) | 61.2 vs 62.5 (0/3) |
| fine-tuned | ATRNet-STAR | FAIR-CSAR chip test, overall accuracy | brightness rule | 48.0 vs 48.4 (1/3) | 56.2 vs 55.9 (2/3) | 65.1 vs 63.8 (2/3) |
| fine-tuned | ATRNet-STAR | FAIR-CSAR chip test, overall accuracy | SARMAE | 47.6 vs 48.4 (0/3) | 57.0 vs 55.9 (2/3) | 64.1 vs 63.8 (1/3) |
| fine-tuned | ATRNet-STAR | FAIR-CSAR chip test, overall accuracy | DINOSAR map | 48.3 vs 48.4 (2/3) | 55.9 vs 55.9 (2/3) | 64.6 vs 63.8 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP50 | brightness rule | 41.1 vs 40.3 (3/3) | 50.7 vs 49.8 (3/3) | 61.5 vs 60.2 (3/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP50 | SARMAE | 40.8 vs 40.3 (3/3) | 50.2 vs 49.8 (2/3) | 61.0 vs 60.2 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP50 | DINOSAR map | 40.5 vs 40.3 (2/3) | 50.5 vs 49.8 (3/3) | 61.4 vs 60.2 (3/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP50 | brightness rule | 39.6 vs 39.2 (3/3) | 49.1 vs 49.6 (1/3) | 61.1 vs 61.2 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP50 | SARMAE | 40.0 vs 39.2 (2/3) | 49.5 vs 49.6 (1/3) | 61.1 vs 61.2 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP50 | DINOSAR map | 39.1 vs 39.2 (1/3) | 49.5 vs 49.6 (1/3) | 60.9 vs 61.2 (1/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP75 | brightness rule | 13.0 vs 12.5 (2/3) | 18.1 vs 17.8 (2/3) | 26.9 vs 25.3 (3/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP75 | SARMAE | 13.3 vs 12.5 (3/3) | 17.8 vs 17.8 (1/3) | 26.0 vs 25.3 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP75 | DINOSAR map | 12.9 vs 12.5 (3/3) | 18.4 vs 17.8 (3/3) | 26.7 vs 25.3 (3/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP75 | brightness rule | 12.2 vs 12.6 (1/3) | 17.2 vs 17.7 (0/3) | 26.4 vs 26.2 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP75 | SARMAE | 12.5 vs 12.6 (1/3) | 17.5 vs 17.7 (1/3) | 26.2 vs 26.2 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP75 | DINOSAR map | 12.8 vs 12.6 (3/3) | 17.7 vs 17.7 (2/3) | 25.9 vs 26.2 (1/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP small objects | brightness rule | 15.5 vs 15.3 (2/3) | 20.2 vs 19.5 (3/3) | 26.0 vs 25.1 (3/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP small objects | SARMAE | 15.5 vs 15.3 (2/3) | 19.9 vs 19.5 (1/3) | 25.9 vs 25.1 (3/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP small objects | DINOSAR map | 15.8 vs 15.3 (3/3) | 20.3 vs 19.5 (3/3) | 26.0 vs 25.1 (3/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP small objects | brightness rule | 15.3 vs 15.2 (2/3) | 19.7 vs 20.1 (0/3) | 26.4 vs 26.1 (3/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP small objects | SARMAE | 15.4 vs 15.2 (3/3) | 19.6 vs 20.1 (0/3) | 26.0 vs 26.1 (0/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP small objects | DINOSAR map | 15.0 vs 15.2 (2/3) | 20.0 vs 20.1 (1/3) | 26.2 vs 26.1 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP medium objects | brightness rule | 24.8 vs 23.7 (3/3) | 31.7 vs 30.8 (3/3) | 39.2 vs 38.5 (3/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP medium objects | SARMAE | 24.5 vs 23.7 (2/3) | 31.0 vs 30.8 (1/3) | 39.0 vs 38.5 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP medium objects | DINOSAR map | 24.2 vs 23.7 (3/3) | 31.3 vs 30.8 (1/3) | 39.7 vs 38.5 (3/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP medium objects | brightness rule | 24.0 vs 24.3 (1/3) | 30.8 vs 30.9 (2/3) | 39.2 vs 39.3 (1/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP medium objects | SARMAE | 24.4 vs 24.3 (2/3) | 31.0 vs 30.9 (2/3) | 38.8 vs 39.3 (1/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP medium objects | DINOSAR map | 24.3 vs 24.3 (2/3) | 30.9 vs 30.9 (1/3) | 39.1 vs 39.3 (1/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP large objects | brightness rule | 11.0 vs 10.8 (2/3) | 17.9 vs 17.4 (2/3) | 28.9 vs 26.8 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP large objects | SARMAE | 10.8 vs 10.8 (1/3) | 18.0 vs 17.4 (2/3) | 28.0 vs 26.8 (2/3) |
| fine-tuned | SARDet-100K | SARDet-100K detection, AP large objects | DINOSAR map | 10.2 vs 10.8 (0/3) | 17.7 vs 17.4 (2/3) | 28.5 vs 26.8 (3/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP large objects | brightness rule | 9.4 vs 9.5 (2/3) | 16.7 vs 17.0 (1/3) | 28.1 vs 27.4 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP large objects | SARMAE | 10.4 vs 9.5 (3/3) | 16.7 vs 17.0 (1/3) | 27.5 vs 27.4 (2/3) |
| fine-tuned | FAIR-CSAR | SARDet-100K detection, AP large objects | DINOSAR map | 10.0 vs 9.5 (2/3) | 16.9 vs 17.0 (2/3) | 26.4 vs 27.4 (1/3) |
| frozen probe | SARDet-100K | ATRNet-STAR test, mean per-class accuracy | brightness rule | 19.1 vs 16.0 (3/3) | 28.4 vs 23.2 (3/3) | 39.0 vs 33.5 (3/3) |
| frozen probe | SARDet-100K | ATRNet-STAR test, mean per-class accuracy | SARMAE | 16.2 vs 16.0 (2/3) | 24.4 vs 23.2 (3/3) | 34.3 vs 33.5 (3/3) |
| frozen probe | SARDet-100K | ATRNet-STAR test, mean per-class accuracy | DINOSAR map | 19.6 vs 16.0 (3/3) | 29.1 vs 23.2 (3/3) | 39.4 vs 33.5 (3/3) |
| frozen probe | FAIR-CSAR | ATRNet-STAR test, mean per-class accuracy | brightness rule | 19.5 vs 17.3 (3/3) | 28.6 vs 25.7 (3/3) | 39.3 vs 36.0 (3/3) |
| frozen probe | FAIR-CSAR | ATRNet-STAR test, mean per-class accuracy | SARMAE | 18.6 vs 17.3 (3/3) | 27.1 vs 25.7 (3/3) | 37.6 vs 36.0 (3/3) |
| frozen probe | FAIR-CSAR | ATRNet-STAR test, mean per-class accuracy | DINOSAR map | 19.2 vs 17.3 (3/3) | 28.8 vs 25.7 (3/3) | 39.3 vs 36.0 (3/3) |
| frozen probe | ATRNet-STAR | ATRNet-STAR test, mean per-class accuracy | brightness rule | 30.3 vs 30.1 (2/3) | 42.6 vs 42.7 (1/3) | 55.9 vs 56.3 (1/3) |
| frozen probe | ATRNet-STAR | ATRNet-STAR test, mean per-class accuracy | SARMAE | 29.5 vs 30.1 (0/3) | 41.6 vs 42.7 (0/3) | 54.5 vs 56.3 (0/3) |
| frozen probe | ATRNet-STAR | ATRNet-STAR test, mean per-class accuracy | DINOSAR map | 30.2 vs 30.1 (1/3) | 42.4 vs 42.7 (0/3) | 55.5 vs 56.3 (0/3) |
| frozen probe | SARDet-100K | SARDet-100K chip test, overall accuracy | brightness rule | 90.3 vs 90.4 (1/3) | 94.8 vs 94.8 (2/3) | 96.9 vs 97.2 (0/3) |
| frozen probe | SARDet-100K | SARDet-100K chip test, overall accuracy | SARMAE | 90.2 vs 90.4 (2/3) | 95.0 vs 94.8 (2/3) | 97.0 vs 97.2 (1/3) |
| frozen probe | SARDet-100K | SARDet-100K chip test, overall accuracy | DINOSAR map | 90.2 vs 90.4 (2/3) | 94.9 vs 94.8 (2/3) | 97.0 vs 97.2 (1/3) |
| frozen probe | FAIR-CSAR | SARDet-100K chip test, overall accuracy | brightness rule | 88.3 vs 88.6 (1/3) | 93.2 vs 93.6 (1/3) | 95.8 vs 96.2 (1/3) |
| frozen probe | FAIR-CSAR | SARDet-100K chip test, overall accuracy | SARMAE | 88.4 vs 88.6 (2/3) | 93.1 vs 93.6 (0/3) | 96.1 vs 96.2 (1/3) |
| frozen probe | FAIR-CSAR | SARDet-100K chip test, overall accuracy | DINOSAR map | 87.9 vs 88.6 (0/3) | 93.1 vs 93.6 (0/3) | 95.5 vs 96.2 (0/3) |
| frozen probe | ATRNet-STAR | SARDet-100K chip test, overall accuracy | brightness rule | 88.3 vs 88.5 (1/3) | 92.9 vs 93.5 (0/3) | 95.8 vs 96.1 (0/3) |
| frozen probe | ATRNet-STAR | SARDet-100K chip test, overall accuracy | SARMAE | 88.5 vs 88.5 (2/3) | 93.1 vs 93.5 (1/3) | 96.0 vs 96.1 (1/3) |
| frozen probe | ATRNet-STAR | SARDet-100K chip test, overall accuracy | DINOSAR map | 88.3 vs 88.5 (1/3) | 93.5 vs 93.5 (1/3) | 96.3 vs 96.1 (3/3) |
| frozen probe | SARDet-100K | FAIR-CSAR chip test, overall accuracy | brightness rule | 45.6 vs 44.9 (2/3) | 51.9 vs 51.9 (2/3) | 56.0 vs 55.9 (1/3) |
| frozen probe | SARDet-100K | FAIR-CSAR chip test, overall accuracy | SARMAE | 44.6 vs 44.9 (1/3) | 51.1 vs 51.9 (0/3) | 55.4 vs 55.9 (2/3) |
| frozen probe | SARDet-100K | FAIR-CSAR chip test, overall accuracy | DINOSAR map | 45.0 vs 44.9 (1/3) | 50.9 vs 51.9 (1/3) | 56.1 vs 55.9 (1/3) |
| frozen probe | FAIR-CSAR | FAIR-CSAR chip test, overall accuracy | brightness rule | 45.3 vs 46.0 (0/3) | 51.8 vs 50.6 (2/3) | 56.0 vs 56.3 (0/3) |
| frozen probe | FAIR-CSAR | FAIR-CSAR chip test, overall accuracy | SARMAE | 46.3 vs 46.0 (2/3) | 51.3 vs 50.6 (2/3) | 56.3 vs 56.3 (1/3) |
| frozen probe | FAIR-CSAR | FAIR-CSAR chip test, overall accuracy | DINOSAR map | 46.6 vs 46.0 (2/3) | 51.5 vs 50.6 (2/3) | 56.0 vs 56.3 (1/3) |
| frozen probe | ATRNet-STAR | FAIR-CSAR chip test, overall accuracy | brightness rule | 44.8 vs 45.5 (2/3) | 50.4 vs 51.7 (0/3) | 55.4 vs 57.9 (0/3) |
| frozen probe | ATRNet-STAR | FAIR-CSAR chip test, overall accuracy | SARMAE | 46.2 vs 45.5 (1/3) | 52.0 vs 51.7 (2/3) | 57.1 vs 57.9 (1/3) |
| frozen probe | ATRNet-STAR | FAIR-CSAR chip test, overall accuracy | DINOSAR map | 45.3 vs 45.5 (0/3) | 51.8 vs 51.7 (2/3) | 57.3 vs 57.9 (1/3) |

### A4. What the frozen models respond to on ATRNet-STAR test chips, next to the dose

| SSL pool | Finder | drop in plain-background small crops | mass in boxes, finder vs random (x/3) | frozen gain at 3 % labels (points) |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 33.4 | 27.5 vs 24.4 (3/3) | +5.1 |
| SARDet-100K | SARMAE | 13.4 | 24.8 vs 24.4 (3/3) | +1.2 |
| SARDet-100K | DINOSAR map | 32.3 | 27.9 vs 24.4 (3/3) | +5.8 |
| FAIR-CSAR | brightness rule | 18.3 | 27.7 vs 24.9 (3/3) | +3.0 |
| FAIR-CSAR | SARMAE | 5.0 | 24.0 vs 24.9 (0/3) | +1.3 |
| FAIR-CSAR | DINOSAR map | 18.2 | 28.1 vs 24.9 (3/3) | +3.1 |
| ATRNet-STAR | brightness rule | 8.5 | 34.4 vs 32.9 (3/3) | -0.1 |
| ATRNet-STAR | SARMAE | 0.7 | 32.2 vs 32.9 (0/3) | -1.1 |
| ATRNet-STAR | DINOSAR map | 5.8 | 34.3 vs 32.9 (3/3) | -0.3 |

Spearman, 9 points: drop in plain background vs change in mass in boxes +0.85 (p 0.004); change in mass in boxes vs frozen gain at 3 % +0.77 (p 0.016).

### A5. Sensitivity of the plain-background share to the bright-cluster size

| SSL pool | Finder | 8 px | 16 px (used) | 32 px |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 34.1 | 40.7 | 45.6 |
| SARDet-100K | brightness rule | 3.8 | 7.3 | 11.6 |
| SARDet-100K | SARMAE | 21.5 | 27.3 | 32.2 |
| SARDet-100K | DINOSAR map | 5.2 | 8.3 | 12.0 |
| FAIR-CSAR | random crops (plain DINO) | 28.5 | 34.7 | 41.2 |
| FAIR-CSAR | brightness rule | 12.1 | 16.4 | 21.7 |
| FAIR-CSAR | SARMAE | 23.1 | 29.7 | 36.7 |
| FAIR-CSAR | DINOSAR map | 12.1 | 16.5 | 21.7 |
| ATRNet-STAR | random crops (plain DINO) | 11.3 | 12.3 | 13.0 |
| ATRNet-STAR | brightness rule | 1.6 | 3.8 | 6.2 |
| ATRNet-STAR | SARMAE | 9.8 | 11.6 | 13.3 |
| ATRNet-STAR | DINOSAR map | 5.6 | 6.5 | 7.5 |

### A6. Spots and crops per SARDet-100K source

| Source | pictures | random | brightness rule | SARMAE | DINOSAR map | brightness spots on an object (%) | SARMAE spots on an object (%) | DINOSAR spots on an object (%) |
|---|---|---|---|---|---|---|---|---|
| AIR_SARShip | 708 | 35.8 | 8.6 | 26.3 | 8.2 | 52.0 | 22.5 | 55.5 |
| HRSID | 3,640 | 47.3 | 0.6 | 26.7 | 0.7 | 79.4 | 27.7 | 72.2 |
| MSAR | 27,159 | 49.8 | 10.2 | 33.0 | 11.0 | 49.6 | 22.7 | 43.3 |
| OGSOD | 14,664 | 18.8 | 12.2 | 17.0 | 13.9 | 13.6 | 4.1 | 4.3 |
| SADD | 795 | 22.0 | 5.2 | 16.5 | 7.5 | 57.4 | 40.0 | 48.5 |
| SAR-AIRcraft | 13,581 | 17.2 | 3.7 | 9.7 | 3.9 | 14.6 | 18.6 | 18.5 |
| SIVED | 837 | 5.5 | 1.3 | 8.9 | 1.8 | 69.2 | 36.2 | 65.0 |
| SSDD | 916 | 34.7 | 1.1 | 18.9 | 1.8 | 83.3 | 36.0 | 69.8 |
| Shipdataset | 31,734 | 53.9 | 5.1 | 35.6 | 6.6 | 70.6 | 21.3 | 66.6 |

Rank agreement over the 9 sources, per-source drop in plain-background small crops vs per-source gain (SSL on SARDet-100K):

| Finder | Test | 1 % | 3 % | 10 % |
|---|---|---|---|---|
| brightness rule | chip test (share right) | +0.03 (p 0.93) | +0.08 (p 0.83) | -0.24 (p 0.53) |
| brightness rule | detection AP | -0.13 (p 0.73) | -0.27 (p 0.49) | -0.52 (p 0.15) |
| SARMAE | chip test (share right) | -0.20 (p 0.61) | +0.05 (p 0.90) | -0.03 (p 0.93) |
| SARMAE | detection AP | -0.02 (p 0.97) | +0.08 (p 0.83) | -0.48 (p 0.19) |
| DINOSAR map | chip test (share right) | -0.25 (p 0.52) | +0.40 (p 0.29) | +0.03 (p 0.93) |
| DINOSAR map | detection AP | -0.03 (p 0.93) | -0.25 (p 0.52) | -0.62 (p 0.08) |

### A7. ATRNet-STAR test by condition group, brightness rule vs random crops, fine-tuned

| Situation | Group | Pictures | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|---|
| All test pictures | all | 29284 | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) |
| Vehicle size (share of the chip) | small (up to 10 %) | 9780 | 20.1 vs 17.2 (3/3) | 39.0 vs 37.3 (3/3) | 65.8 vs 65.6 (2/3) | 20.2 vs 17.9 (3/3) | 37.7 vs 37.9 (0/3) | 65.6 vs 66.4 (1/3) |
| Vehicle size (share of the chip) | medium (10 to 17 %) | 9785 | 21.1 vs 18.9 (3/3) | 43.6 vs 41.3 (3/3) | 71.4 vs 70.9 (2/3) | 21.2 vs 19.2 (3/3) | 42.6 vs 42.4 (1/3) | 71.7 vs 72.3 (0/3) |
| Vehicle size (share of the chip) | large (over 17 %) | 9719 | 37.2 vs 33.7 (3/3) | 63.6 vs 61.1 (3/3) | 84.6 vs 84.1 (3/3) | 36.5 vs 35.3 (2/3) | 63.1 vs 61.9 (3/3) | 84.6 vs 84.6 (1/3) |
| Background scene | sandstone | 4581 | 22.4 vs 19.3 (3/3) | 41.6 vs 39.6 (3/3) | 64.0 vs 63.2 (3/3) | 21.8 vs 20.3 (3/3) | 40.6 vs 39.0 (3/3) | 63.9 vs 64.2 (1/3) |
| Background scene | factory | 9564 | 26.9 vs 23.9 (3/3) | 48.6 vs 46.9 (3/3) | 73.7 vs 73.9 (1/3) | 26.8 vs 24.3 (3/3) | 47.9 vs 48.2 (0/3) | 74.2 vs 74.9 (1/3) |
| Background scene | urban | 12665 | 27.1 vs 24.4 (3/3) | 51.8 vs 49.1 (3/3) | 78.0 vs 77.4 (3/3) | 27.0 vs 25.4 (3/3) | 50.7 vs 50.1 (3/3) | 77.9 vs 78.3 (0/3) |
| Background scene | bare_soil | 1256 | 29.2 vs 25.9 (3/3) | 53.1 vs 52.9 (2/3) | 78.6 vs 77.9 (2/3) | 28.8 vs 28.3 (2/3) | 53.0 vs 52.6 (1/3) | 77.4 vs 79.9 (0/3) |
| Background scene | woodland | 1218 | 20.3 vs 19.0 (2/3) | 39.4 vs 37.7 (2/3) | 64.4 vs 63.1 (2/3) | 21.0 vs 18.6 (3/3) | 38.6 vs 38.9 (1/3) | 64.3 vs 63.4 (3/3) |
| Radar band | KU | 8234 | 25.6 vs 23.1 (3/3) | 47.7 vs 45.8 (3/3) | 72.4 vs 71.8 (3/3) | 25.6 vs 23.5 (3/3) | 47.1 vs 46.7 (2/3) | 72.6 vs 73.0 (0/3) |
| Radar band | X | 21050 | 26.3 vs 23.3 (3/3) | 49.1 vs 46.9 (3/3) | 74.5 vs 74.1 (1/3) | 26.1 vs 24.3 (3/3) | 48.0 vs 47.6 (3/3) | 74.5 vs 75.0 (0/3) |
| Polarization | HH | 7260 | 25.6 vs 22.7 (3/3) | 47.3 vs 45.1 (3/3) | 72.5 vs 72.7 (2/3) | 25.5 vs 23.6 (3/3) | 46.3 vs 46.0 (2/3) | 72.8 vs 73.8 (0/3) |
| Polarization | HV | 7370 | 26.8 vs 23.8 (3/3) | 49.8 vs 47.7 (3/3) | 75.3 vs 74.6 (3/3) | 26.7 vs 24.6 (3/3) | 49.3 vs 48.6 (3/3) | 75.5 vs 75.3 (3/3) |
| Polarization | VH | 7303 | 26.7 vs 24.1 (3/3) | 51.3 vs 48.7 (3/3) | 76.3 vs 75.7 (2/3) | 26.8 vs 25.3 (3/3) | 49.5 vs 49.1 (2/3) | 76.1 vs 76.9 (0/3) |
| Polarization | VV | 7351 | 25.3 vs 22.4 (3/3) | 46.5 vs 44.7 (3/3) | 71.5 vs 70.9 (2/3) | 24.7 vs 22.8 (3/3) | 46.0 vs 45.7 (2/3) | 71.4 vs 71.8 (1/3) |
| Look-down angle | 15 degrees | 6689 | 26.2 vs 23.4 (3/3) | 49.1 vs 47.2 (2/3) | 74.1 vs 73.5 (2/3) | 26.1 vs 24.2 (3/3) | 48.3 vs 48.0 (2/3) | 74.6 vs 74.4 (3/3) |
| Look-down angle | 30 degrees | 7493 | 31.0 vs 27.1 (3/3) | 56.3 vs 54.2 (3/3) | 79.9 vs 79.3 (3/3) | 30.7 vs 28.5 (3/3) | 55.6 vs 54.6 (2/3) | 79.9 vs 80.2 (0/3) |
| Look-down angle | 45 degrees | 7558 | 28.7 vs 25.5 (3/3) | 54.2 vs 51.1 (3/3) | 79.5 vs 79.2 (2/3) | 28.4 vs 26.3 (3/3) | 52.8 vs 52.6 (2/3) | 79.6 vs 80.6 (0/3) |
| Look-down angle | 60 degrees | 7544 | 18.7 vs 17.1 (3/3) | 35.4 vs 33.9 (3/3) | 62.2 vs 62.0 (2/3) | 18.6 vs 17.5 (3/3) | 34.5 vs 34.3 (1/3) | 61.8 vs 62.5 (0/3) |
| Viewing direction | 90-134 degrees | 3656 | 26.7 vs 23.9 (3/3) | 47.4 vs 45.7 (3/3) | 72.0 vs 71.3 (2/3) | 26.5 vs 25.7 (2/3) | 46.9 vs 46.1 (3/3) | 71.8 vs 72.5 (0/3) |
| Viewing direction | 135-179 degrees | 3869 | 25.7 vs 23.4 (3/3) | 48.5 vs 47.0 (3/3) | 76.0 vs 76.1 (1/3) | 25.7 vs 23.5 (3/3) | 47.8 vs 47.0 (3/3) | 76.5 vs 76.4 (2/3) |
| Viewing direction | 180-224 degrees | 3684 | 23.8 vs 21.6 (3/3) | 45.5 vs 43.3 (3/3) | 71.5 vs 71.1 (1/3) | 23.9 vs 21.5 (3/3) | 44.2 vs 43.7 (3/3) | 70.9 vs 71.7 (0/3) |
| Viewing direction | 270-314 degrees | 3463 | 25.3 vs 22.3 (3/3) | 46.7 vs 44.3 (3/3) | 70.1 vs 69.7 (2/3) | 25.2 vs 23.7 (3/3) | 46.7 vs 46.3 (2/3) | 70.3 vs 70.6 (1/3) |
| Viewing direction | 315-359 degrees | 3754 | 26.0 vs 23.3 (3/3) | 51.3 vs 49.4 (3/3) | 76.4 vs 75.6 (2/3) | 26.3 vs 23.8 (3/3) | 50.5 vs 49.7 (3/3) | 76.7 vs 77.1 (1/3) |
| Viewing direction | 45-89 degrees | 3678 | 29.2 vs 26.0 (3/3) | 52.4 vs 50.0 (2/3) | 77.2 vs 76.5 (3/3) | 28.9 vs 26.5 (3/3) | 50.3 vs 50.9 (1/3) | 77.0 vs 77.9 (0/3) |
| Viewing direction | 225-269 degrees | 3465 | 27.5 vs 24.0 (3/3) | 50.0 vs 47.7 (3/3) | 75.4 vs 75.3 (2/3) | 26.6 vs 25.3 (3/3) | 49.6 vs 49.2 (2/3) | 76.2 vs 76.3 (2/3) |
| Viewing direction | 0-44 degrees | 3715 | 24.8 vs 21.7 (3/3) | 47.7 vs 45.0 (3/3) | 72.4 vs 71.9 (3/3) | 24.6 vs 23.0 (3/3) | 46.1 vs 46.1 (2/3) | 72.0 vs 72.9 (0/3) |

### A8. ATRNet-STAR test by vehicle type (sorted by mean box area), brightness rule vs random crops, fine-tuned

| Vehicle type | test pictures | mean box area (% of chip) | SSL on SARDet-100K, 1 % | SSL on FAIR-CSAR, 1 % | SSL on SARDet-100K, 3 % | SSL on FAIR-CSAR, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|---|
| SHACMAN_DeLong_X3000 | 634 | 73.6 | 88.6 vs 86.0 (2/3) | 83.4 vs 86.2 (0/3) | 93.7 vs 94.4 (0/3) | 93.9 vs 93.9 (2/3) | 97.5 vs 97.3 (2/3) | 97.1 vs 97.4 (2/3) |
| SHACMAN_DeLong_M3000 | 550 | 70.0 | 26.3 vs 23.2 (2/3) | 29.0 vs 26.5 (3/3) | 70.4 vs 65.2 (2/3) | 70.3 vs 65.8 (2/3) | 91.7 vs 92.8 (0/3) | 92.0 vs 91.9 (2/3) |
| Yutong_ZK6120HY1 | 708 | 45.9 | 44.0 vs 41.3 (2/3) | 47.0 vs 52.0 (1/3) | 75.2 vs 70.1 (3/3) | 77.3 vs 75.1 (2/3) | 91.7 vs 90.5 (2/3) | 91.2 vs 92.6 (0/3) |
| CNHTC_HOWO | 711 | 34.0 | 34.0 vs 28.9 (2/3) | 31.3 vs 29.7 (1/3) | 67.2 vs 65.7 (2/3) | 69.5 vs 63.5 (3/3) | 84.0 vs 86.5 (0/3) | 86.0 vs 85.1 (2/3) |
| FAW_J6P | 655 | 33.3 | 30.1 vs 23.5 (3/3) | 24.7 vs 23.4 (2/3) | 60.8 vs 59.7 (2/3) | 59.9 vs 54.7 (3/3) | 87.2 vs 85.1 (2/3) | 86.3 vs 85.0 (3/3) |
| Dongfeng_Tianjin_KR230 | 682 | 32.3 | 65.0 vs 54.8 (3/3) | 65.2 vs 58.0 (3/3) | 86.7 vs 82.3 (3/3) | 84.6 vs 85.7 (0/3) | 93.4 vs 92.4 (2/3) | 93.5 vs 93.4 (1/3) |
| Dongfeng_Tianjin_DFH2200B | 664 | 24.8 | 43.0 vs 38.4 (2/3) | 37.8 vs 39.7 (1/3) | 72.3 vs 68.7 (3/3) | 71.1 vs 68.9 (2/3) | 87.6 vs 86.1 (3/3) | 88.3 vs 87.9 (2/3) |
| Dongfeng_Duolika | 620 | 21.5 | 25.0 vs 27.3 (1/3) | 26.3 vs 24.9 (2/3) | 52.9 vs 51.1 (2/3) | 54.5 vs 53.4 (1/3) | 85.9 vs 83.5 (3/3) | 85.3 vs 85.5 (1/3) |
| Lveco_Proud_2009 | 848 | 19.8 | 23.3 vs 22.4 (2/3) | 22.3 vs 22.8 (1/3) | 49.1 vs 50.0 (2/3) | 48.4 vs 47.5 (1/3) | 75.4 vs 74.6 (2/3) | 73.2 vs 74.7 (0/3) |
| Dongfeng_EQ6608LTV | 1039 | 19.0 | 34.4 vs 32.9 (1/3) | 34.7 vs 32.5 (2/3) | 57.8 vs 54.3 (3/3) | 56.7 vs 57.7 (1/3) | 80.7 vs 80.8 (1/3) | 81.1 vs 78.9 (2/3) |
| SDLG_ZL40F | 981 | 18.3 | 44.6 vs 36.4 (3/3) | 42.8 vs 42.3 (2/3) | 66.7 vs 63.5 (3/3) | 65.8 vs 65.5 (1/3) | 84.7 vs 85.2 (2/3) | 86.0 vs 84.6 (2/3) |
| Changlin_8228-5 | 658 | 18.1 | 28.7 vs 26.4 (2/3) | 25.0 vs 23.3 (2/3) | 54.6 vs 51.4 (3/3) | 51.1 vs 50.1 (2/3) | 80.1 vs 76.5 (3/3) | 79.5 vs 79.0 (2/3) |
| WAW_Aochi_Hongrui | 945 | 17.9 | 26.6 vs 21.0 (3/3) | 24.3 vs 22.5 (2/3) | 52.5 vs 49.5 (2/3) | 51.6 vs 49.6 (2/3) | 80.8 vs 79.4 (2/3) | 80.2 vs 82.1 (1/3) |
| WAW_Aochi_1800 | 624 | 17.5 | 29.2 vs 23.3 (3/3) | 28.8 vs 25.3 (2/3) | 61.1 vs 54.6 (3/3) | 57.5 vs 55.9 (2/3) | 82.3 vs 82.2 (1/3) | 80.2 vs 79.7 (2/3) |
| Yangzi_YZK6590XCA | 680 | 16.4 | 26.5 vs 21.1 (3/3) | 22.5 vs 21.3 (2/3) | 48.3 vs 45.6 (2/3) | 48.2 vs 50.3 (1/3) | 73.5 vs 75.1 (0/3) | 76.3 vs 76.4 (1/3) |
| Foton_BJ1045V9JB5-54 | 717 | 14.8 | 35.4 vs 37.6 (1/3) | 40.0 vs 36.0 (3/3) | 54.9 vs 54.8 (2/3) | 53.7 vs 53.9 (1/3) | 81.0 vs 79.6 (2/3) | 83.3 vs 81.7 (2/3) |
| JAC_Junling | 822 | 14.5 | 18.3 vs 18.2 (1/3) | 20.6 vs 19.0 (3/3) | 45.5 vs 44.2 (3/3) | 45.5 vs 46.1 (2/3) | 74.9 vs 73.1 (1/3) | 73.8 vs 77.3 (0/3) |
| MAXUS_V80 | 695 | 14.2 | 23.2 vs 22.1 (2/3) | 28.3 vs 21.9 (3/3) | 44.7 vs 43.6 (2/3) | 44.3 vs 43.1 (1/3) | 76.0 vs 74.2 (3/3) | 75.6 vs 75.5 (2/3) |
| Great_Wall_poer | 818 | 13.9 | 20.5 vs 16.5 (2/3) | 24.2 vs 19.4 (3/3) | 50.3 vs 50.7 (1/3) | 50.7 vs 51.4 (1/3) | 77.8 vs 76.4 (3/3) | 79.2 vs 77.8 (2/3) |
| JINBEI_SY5033XJH | 873 | 12.7 | 21.4 vs 19.1 (2/3) | 23.9 vs 18.9 (3/3) | 45.9 vs 44.0 (2/3) | 47.2 vs 45.2 (2/3) | 74.7 vs 71.4 (2/3) | 76.5 vs 74.2 (2/3) |
| Huanghai_N1 | 622 | 11.6 | 16.1 vs 14.6 (2/3) | 16.7 vs 13.8 (3/3) | 46.5 vs 39.4 (3/3) | 42.3 vs 44.5 (1/3) | 78.1 vs 76.9 (3/3) | 77.8 vs 77.4 (1/3) |
| Buick_GL8 | 787 | 11.5 | 20.4 vs 18.8 (2/3) | 19.7 vs 18.8 (2/3) | 41.7 vs 42.4 (2/3) | 42.8 vs 42.8 (2/3) | 69.6 vs 70.7 (2/3) | 70.1 vs 69.7 (1/3) |
| Dongfeng_Forthing_Lingzhi | 916 | 11.3 | 14.0 vs 14.3 (2/3) | 15.7 vs 15.8 (1/3) | 36.4 vs 34.9 (2/3) | 35.4 vs 37.1 (0/3) | 65.2 vs 63.6 (1/3) | 65.6 vs 65.2 (1/3) |
| FAW_Jiabao_T51 | 666 | 11.1 | 25.5 vs 21.5 (3/3) | 26.3 vs 19.3 (3/3) | 47.6 vs 42.4 (3/3) | 43.5 vs 43.2 (1/3) | 76.1 vs 74.5 (2/3) | 75.0 vs 74.4 (3/3) |
| Changfeng_Cheetah_CFA6473C | 464 | 11.1 | 8.3 vs 8.0 (1/3) | 8.8 vs 6.8 (2/3) | 28.1 vs 24.1 (3/3) | 27.7 vs 25.9 (3/3) | 61.7 vs 62.7 (1/3) | 63.0 vs 64.9 (1/3) |
| Chang'an_Starlight_4500 | 777 | 10.6 | 13.6 vs 11.2 (2/3) | 14.5 vs 12.8 (3/3) | 33.9 vs 32.0 (3/3) | 30.5 vs 31.1 (1/3) | 67.0 vs 67.0 (2/3) | 71.0 vs 69.3 (2/3) |
| Chang'an_CS75_Plus | 977 | 10.2 | 15.7 vs 17.3 (1/3) | 14.6 vs 17.6 (0/3) | 34.6 vs 35.5 (1/3) | 37.4 vs 39.5 (1/3) | 63.8 vs 62.5 (2/3) | 62.5 vs 64.7 (0/3) |
| Chevrolet_Blazer_1998 | 554 | 9.9 | 15.8 vs 11.1 (3/3) | 18.8 vs 15.0 (3/3) | 34.1 vs 30.4 (2/3) | 30.2 vs 31.9 (1/3) | 62.0 vs 62.3 (2/3) | 63.3 vs 62.5 (2/3) |
| Wuling_Rongguang_V | 662 | 9.9 | 11.6 vs 11.3 (2/3) | 11.4 vs 10.6 (1/3) | 26.6 vs 22.6 (3/3) | 23.6 vs 24.2 (2/3) | 53.3 vs 50.9 (3/3) | 53.3 vs 54.5 (2/3) |
| Hongqi_h5 | 623 | 9.8 | 7.7 vs 5.9 (2/3) | 8.7 vs 8.3 (1/3) | 21.6 vs 20.7 (2/3) | 21.3 vs 19.7 (3/3) | 51.6 vs 52.9 (1/3) | 48.6 vs 53.2 (0/3) |
| Hongqi_CA7180A3E | 750 | 9.7 | 26.0 vs 19.6 (3/3) | 23.6 vs 22.8 (2/3) | 43.2 vs 39.4 (2/3) | 41.1 vs 42.4 (0/3) | 72.6 vs 70.3 (2/3) | 71.1 vs 70.9 (2/3) |
| Mitsubishi_Outlander_2003 | 785 | 9.5 | 18.4 vs 14.3 (2/3) | 14.7 vs 14.2 (1/3) | 31.3 vs 27.9 (3/3) | 30.7 vs 33.8 (1/3) | 62.5 vs 65.1 (1/3) | 61.9 vs 67.2 (0/3) |
| Lincoln_MKC | 638 | 9.5 | 19.6 vs 18.2 (2/3) | 19.6 vs 16.8 (2/3) | 48.9 vs 47.4 (2/3) | 44.9 vs 45.9 (1/3) | 70.8 vs 70.7 (2/3) | 71.6 vs 70.8 (2/3) |
| Jeep_Patriot | 667 | 9.4 | 7.5 vs 9.0 (1/3) | 10.2 vs 8.8 (1/3) | 19.8 vs 18.1 (2/3) | 18.9 vs 19.8 (1/3) | 44.8 vs 49.0 (0/3) | 46.7 vs 48.5 (1/3) |
| Great_Wall_Voleex_C50 | 974 | 9.1 | 17.9 vs 15.9 (2/3) | 17.7 vs 17.7 (2/3) | 38.8 vs 36.7 (2/3) | 36.5 vs 34.2 (2/3) | 62.5 vs 66.3 (1/3) | 63.6 vs 69.1 (0/3) |
| Buick_Excelle_GT | 609 | 9.0 | 13.2 vs 12.7 (2/3) | 14.5 vs 11.0 (3/3) | 28.5 vs 26.5 (2/3) | 27.8 vs 24.8 (2/3) | 61.3 vs 61.0 (2/3) | 56.5 vs 59.6 (1/3) |
| Chery_Arrizo 5 | 660 | 9.0 | 11.3 vs 11.0 (2/3) | 12.7 vs 11.3 (2/3) | 21.4 vs 23.3 (1/3) | 21.4 vs 21.7 (1/3) | 48.8 vs 48.8 (2/3) | 49.8 vs 47.1 (3/3) |
| Hawtai_EV160B | 790 | 7.6 | 19.9 vs 14.0 (2/3) | 13.7 vs 13.2 (2/3) | 34.3 vs 34.7 (1/3) | 36.5 vs 35.5 (2/3) | 65.2 vs 64.0 (2/3) | 63.2 vs 64.1 (1/3) |
| Chery_qq3 | 744 | 7.4 | 15.1 vs 16.0 (0/3) | 17.6 vs 16.3 (1/3) | 40.2 vs 38.3 (2/3) | 35.6 vs 36.2 (1/3) | 67.6 vs 66.6 (3/3) | 66.8 vs 70.1 (2/3) |
| Hyundai_HLF25_II | 695 | 6.0 | 59.3 vs 45.1 (3/3) | 57.4 vs 44.6 (2/3) | 82.3 vs 79.8 (3/3) | 79.6 vs 79.4 (2/3) | 91.3 vs 91.4 (1/3) | 90.9 vs 91.8 (0/3) |

Strict-bar counts per vehicle type for the other two finders.

**DINOSAR map vs random crops**

- 1 % labels: 3/3 higher in 15 of 40 types (SSL on SARDet-100K) and 16 of 40 (SSL on FAIR-CSAR); 0/3 in 3 and 0; mean gain above zero in 28 and 37 of 40. 3/3 higher in BOTH scene pools: 8 (Chery_Arrizo 5, Dongfeng_Tianjin_KR230, FAW_Jiabao_T51, Huanghai_N1, Hyundai_HLF25_II, SDLG_ZL40F, SHACMAN_DeLong_M3000, WAW_Aochi_Hongrui); 0/3 in BOTH: 0 (none).
- 3 % labels: 3/3 higher in 19 of 40 types (SSL on SARDet-100K) and 7 of 40 (SSL on FAIR-CSAR); 0/3 in 0 and 3; mean gain above zero in 33 and 20 of 40. 3/3 higher in BOTH scene pools: 3 (JINBEI_SY5033XJH, SDLG_ZL40F, SHACMAN_DeLong_M3000); 0/3 in BOTH: 0 (none).
- 10 % labels: 3/3 higher in 4 of 40 types (SSL on SARDet-100K) and 3 of 40 (SSL on FAIR-CSAR); 0/3 in 3 and 7; mean gain above zero in 19 and 17 of 40. 3/3 higher in BOTH scene pools: 1 (Great_Wall_poer); 0/3 in BOTH: 0 (none).

**SARMAE vs random crops**

- 1 % labels: 3/3 higher in 4 of 40 types (SSL on SARDet-100K) and 7 of 40 (SSL on FAIR-CSAR); 0/3 in 6 and 4; mean gain above zero in 18 and 34 of 40. 3/3 higher in BOTH scene pools: 2 (Chevrolet_Blazer_1998, Hyundai_HLF25_II); 0/3 in BOTH: 2 (Dongfeng_Duolika, Yutong_ZK6120HY1).
- 3 % labels: 3/3 higher in 10 of 40 types (SSL on SARDet-100K) and 5 of 40 (SSL on FAIR-CSAR); 0/3 in 4 and 5; mean gain above zero in 25 and 28 of 40. 3/3 higher in BOTH scene pools: 0 (none); 0/3 in BOTH: 0 (none).
- 10 % labels: 3/3 higher in 3 of 40 types (SSL on SARDet-100K) and 3 of 40 (SSL on FAIR-CSAR); 0/3 in 3 and 10; mean gain above zero in 16 and 17 of 40. 3/3 higher in BOTH scene pools: 0 (none); 0/3 in BOTH: 1 (Hawtai_EV160B).

### A9. SARDet-100K chip test by sub-group, brightness rule vs random crops, fine-tuned (share of the group classified right)

| Situation | Group | Pictures | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|---|
| All test pictures | all | 24000 | 93.4 vs 92.4 (2/3) | 96.9 vs 97.0 (1/3) | 99.0 vs 99.0 (1/3) | 92.2 vs 92.1 (1/3) | 96.8 vs 96.6 (3/3) | 98.3 vs 98.9 (1/3) |
| Object size (longer side) | small (up to 29 px) | 8106 | 88.0 vs 88.6 (2/3) | 93.9 vs 94.4 (1/3) | 98.1 vs 98.3 (0/3) | 86.9 vs 86.3 (2/3) | 93.9 vs 93.6 (3/3) | 96.6 vs 98.0 (1/3) |
| Object size (longer side) | large (over 63 px) | 7866 | 95.9 vs 94.3 (3/3) | 98.5 vs 98.4 (2/3) | 99.4 vs 99.2 (2/3) | 94.3 vs 94.9 (1/3) | 98.1 vs 97.9 (2/3) | 99.0 vs 99.2 (1/3) |
| Object size (longer side) | medium (29 to 63 px) | 8028 | 96.2 vs 94.5 (3/3) | 98.3 vs 98.1 (2/3) | 99.5 vs 99.4 (2/3) | 95.4 vs 95.3 (2/3) | 98.3 vs 98.3 (2/3) | 99.2 vs 99.5 (1/3) |
| Surroundings | land sources | 15464 | 91.0 vs 90.2 (2/3) | 96.0 vs 96.2 (1/3) | 98.8 vs 98.8 (1/3) | 90.0 vs 89.5 (1/3) | 95.8 vs 95.6 (2/3) | 98.6 vs 98.8 (1/3) |
| Surroundings | sea sources | 8536 | 97.6 vs 96.4 (3/3) | 98.5 vs 98.4 (2/3) | 99.3 vs 99.3 (1/3) | 96.1 vs 97.0 (1/3) | 98.5 vs 98.3 (1/3) | 97.7 vs 99.1 (0/3) |
| Crop waste of the source (note 3, P5) | small drop: SADD, SAR-AIRcraft, SIVED, OGSOD | 12358 | 91.4 vs 90.4 (2/3) | 96.7 vs 96.7 (1/3) | 98.7 vs 98.8 (1/3) | 90.1 vs 89.5 (1/3) | 96.3 vs 96.5 (1/3) | 98.4 vs 98.7 (1/3) |
| Crop waste of the source (note 3, P5) | big drop: HRSID, Shipdataset, MSAR, SSDD | 11339 | 95.6 vs 94.8 (3/3) | 97.2 vs 97.3 (1/3) | 99.3 vs 99.2 (1/3) | 95.1 vs 95.3 (1/3) | 97.5 vs 96.9 (3/3) | 98.1 vs 99.1 (1/3) |
| Crop waste of the source (note 3, P5) | in between (AIR_SARShip) | 303 | 88.2 vs 85.7 (2/3) | 90.6 vs 96.7 (1/3) | 98.7 vs 98.7 (2/3) | 66.7 vs 79.5 (0/3) | 90.6 vs 89.3 (1/3) | 98.4 vs 98.6 (0/3) |
| Source dataset | OGSOD | 4673 | 83.6 vs 85.3 (1/3) | 92.4 vs 92.7 (2/3) | 96.8 vs 97.1 (1/3) | 81.4 vs 80.8 (1/3) | 91.9 vs 92.4 (1/3) | 96.4 vs 96.8 (1/3) |
| Source dataset | SAR-AIRcraft | 5959 | 97.7 vs 95.9 (3/3) | 99.9 vs 99.6 (2/3) | 99.9 vs 99.9 (1/3) | 96.6 vs 96.7 (1/3) | 99.5 vs 99.4 (2/3) | 99.7 vs 99.8 (1/3) |
| Source dataset | MSAR | 3106 | 89.4 vs 89.5 (2/3) | 93.1 vs 94.5 (1/3) | 99.0 vs 99.0 (1/3) | 89.6 vs 89.3 (1/3) | 93.9 vs 92.1 (3/3) | 99.2 vs 99.1 (2/3) |
| Source dataset | Shipdataset | 5017 | 99.6 vs 99.2 (3/3) | 99.8 vs 99.7 (2/3) | 99.9 vs 99.9 (1/3) | 99.4 vs 99.5 (2/3) | 99.8 vs 99.8 (0/3) | 99.8 vs 99.9 (1/3) |
| Source dataset | HRSID | 2947 | 95.7 vs 93.0 (3/3) | 97.3 vs 96.8 (3/3) | 98.7 vs 98.4 (2/3) | 94.2 vs 94.9 (1/3) | 97.6 vs 97.1 (3/3) | 94.1 vs 98.0 (0/3) |
| Source dataset | SIVED | 1230 | 88.1 vs 80.8 (3/3) | 96.9 vs 96.6 (2/3) | 99.8 vs 99.3 (2/3) | 88.7 vs 83.8 (2/3) | 97.3 vs 96.7 (2/3) | 99.3 vs 99.9 (0/3) |
| Source dataset | SADD | 496 | 96.8 vs 97.3 (2/3) | 99.1 vs 98.6 (2/3) | 99.5 vs 99.5 (1/3) | 96.6 vs 98.5 (0/3) | 97.0 vs 99.0 (1/3) | 99.5 vs 99.6 (0/3) |
| Source dataset | AIR_SARShip | 303 | 88.2 vs 85.7 (2/3) | 90.6 vs 96.7 (1/3) | 98.7 vs 98.7 (2/3) | 66.7 vs 79.5 (0/3) | 90.6 vs 89.3 (1/3) | 98.4 vs 98.6 (0/3) |
| Source dataset | SSDD | 269 | 92.6 vs 92.9 (2/3) | 94.7 vs 91.9 (3/3) | 97.1 vs 98.5 (0/3) | 89.0 vs 92.7 (0/3) | 94.5 vs 94.7 (2/3) | 96.8 vs 97.8 (1/3) |
| Other objects in the chip | alone | 18866 | 97.1 vs 95.8 (3/3) | 98.7 vs 98.4 (2/3) | 99.5 vs 99.4 (2/3) | 96.5 vs 96.7 (0/3) | 98.4 vs 98.4 (3/3) | 99.1 vs 99.4 (1/3) |
| Other objects in the chip | with neighbors | 5134 | 79.5 vs 80.1 (2/3) | 90.2 vs 91.7 (1/3) | 97.1 vs 97.4 (0/3) | 76.2 vs 75.2 (1/3) | 90.6 vs 89.8 (3/3) | 95.0 vs 97.0 (1/3) |
| Object type | bridge | 3259 | 95.1 vs 94.0 (1/3) | 96.7 vs 95.5 (2/3) | 98.3 vs 98.4 (1/3) | 96.3 vs 96.7 (2/3) | 95.8 vs 96.0 (1/3) | 97.6 vs 98.5 (1/3) |
| Object type | aircraft | 6742 | 94.6 vs 93.1 (3/3) | 97.4 vs 97.9 (1/3) | 99.7 vs 99.7 (2/3) | 94.2 vs 93.9 (1/3) | 97.1 vs 96.6 (2/3) | 99.7 vs 99.6 (1/3) |
| Object type | ship | 10681 | 97.9 vs 96.8 (3/3) | 98.6 vs 98.5 (2/3) | 99.4 vs 99.4 (2/3) | 96.4 vs 97.4 (1/3) | 98.7 vs 98.5 (1/3) | 98.1 vs 99.2 (0/3) |
| Object type | harbor | 373 | 55.5 vs 56.2 (1/3) | 74.4 vs 75.3 (1/3) | 89.6 vs 89.3 (2/3) | 55.1 vs 54.4 (2/3) | 72.0 vs 72.1 (1/3) | 89.4 vs 88.2 (2/3) |
| Object type | car | 1230 | 88.1 vs 80.8 (3/3) | 96.9 vs 96.6 (2/3) | 99.8 vs 99.3 (2/3) | 88.7 vs 83.8 (2/3) | 97.3 vs 96.7 (2/3) | 99.3 vs 99.9 (0/3) |
| Object type | tank | 1715 | 68.8 vs 75.7 (1/3) | 89.0 vs 91.4 (2/3) | 95.9 vs 96.7 (0/3) | 60.5 vs 58.2 (1/3) | 90.2 vs 90.8 (1/3) | 96.1 vs 96.1 (2/3) |

### A10. FAIR-CSAR chip test by sub-group, brightness rule vs random crops, fine-tuned (share of the group classified right)

| Situation | Group | Pictures | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % | SSL on ATRNet-STAR, 1 % | SSL on ATRNet-STAR, 3 % | SSL on ATRNet-STAR, 10 % |
|---|---|---|---|---|---|---|---|---|---|---|---|
| All test pictures | all | 4486 | 46.1 vs 44.5 (2/3) | 53.5 vs 51.1 (3/3) | 62.2 vs 60.9 (3/3) | 47.3 vs 46.9 (2/3) | 53.8 vs 52.7 (3/3) | 62.7 vs 62.5 (2/3) | 48.0 vs 48.4 (1/3) | 56.2 vs 55.9 (2/3) | 65.1 vs 63.8 (2/3) |
| Object size (longer side) | large (over 69 px) | 1440 | 37.5 vs 35.0 (3/3) | 45.8 vs 42.8 (3/3) | 56.9 vs 53.2 (3/3) | 38.3 vs 37.8 (1/3) | 45.0 vs 43.8 (3/3) | 56.9 vs 56.3 (2/3) | 38.2 vs 38.8 (1/3) | 46.1 vs 45.7 (2/3) | 58.0 vs 56.5 (3/3) |
| Object size (longer side) | medium (42 to 69 px) | 1499 | 47.3 vs 46.9 (2/3) | 54.6 vs 52.8 (3/3) | 64.0 vs 62.5 (2/3) | 50.0 vs 48.9 (3/3) | 55.5 vs 54.3 (2/3) | 63.8 vs 64.5 (1/3) | 50.0 vs 51.5 (1/3) | 58.5 vs 58.0 (2/3) | 67.6 vs 66.6 (2/3) |
| Object size (longer side) | small (up to 42 px) | 1547 | 52.7 vs 51.0 (2/3) | 59.6 vs 57.1 (2/3) | 65.5 vs 66.6 (0/3) | 53.2 vs 53.4 (1/3) | 60.5 vs 59.5 (2/3) | 66.9 vs 66.3 (2/3) | 55.3 vs 54.3 (3/3) | 63.2 vs 63.3 (2/3) | 69.2 vs 67.8 (3/3) |
| Object category | Ship | 1928 | 32.5 vs 31.6 (2/3) | 45.2 vs 41.4 (3/3) | 52.4 vs 50.1 (3/3) | 33.6 vs 32.5 (1/3) | 44.7 vs 42.9 (3/3) | 51.5 vs 51.8 (1/3) | 33.6 vs 34.2 (1/3) | 47.9 vs 47.0 (2/3) | 56.1 vs 53.3 (3/3) |
| Object category | Tank | 1340 | 85.9 vs 82.8 (3/3) | 85.1 vs 82.4 (3/3) | 91.8 vs 92.3 (1/3) | 87.1 vs 87.1 (2/3) | 86.8 vs 84.6 (2/3) | 94.2 vs 93.3 (2/3) | 89.5 vs 87.7 (2/3) | 88.2 vs 87.9 (1/3) | 95.0 vs 94.9 (2/3) |
| Object category | Aircraft | 813 | 22.8 vs 22.9 (1/3) | 30.3 vs 30.1 (2/3) | 39.7 vs 39.2 (1/3) | 24.1 vs 25.7 (1/3) | 29.9 vs 31.9 (0/3) | 39.5 vs 41.0 (0/3) | 25.8 vs 26.4 (1/3) | 32.5 vs 32.4 (2/3) | 41.2 vs 40.3 (1/3) |
| Object category | Bridge | 227 | 31.4 vs 27.2 (3/3) | 37.6 vs 36.9 (1/3) | 64.5 vs 61.8 (2/3) | 34.5 vs 31.1 (3/3) | 41.6 vs 43.0 (1/3) | 67.0 vs 62.9 (3/3) | 24.5 vs 28.5 (0/3) | 38.6 vs 42.0 (0/3) | 64.8 vs 66.5 (1/3) |
| Object category | Tower_Crane | 178 | 17.4 vs 16.1 (2/3) | 32.2 vs 33.1 (1/3) | 46.6 vs 40.8 (2/3) | 20.0 vs 18.0 (2/3) | 29.8 vs 27.0 (2/3) | 47.0 vs 44.0 (2/3) | 24.5 vs 32.0 (0/3) | 34.5 vs 35.6 (1/3) | 46.4 vs 47.2 (1/3) |
| Object type | General_Cargo_Ship | 745 | 36.3 vs 34.8 (2/3) | 52.9 vs 50.4 (2/3) | 57.8 vs 58.3 (1/3) | 39.6 vs 39.9 (1/3) | 56.8 vs 54.2 (3/3) | 58.7 vs 56.9 (1/3) | 44.1 vs 42.8 (2/3) | 57.1 vs 60.2 (0/3) | 66.0 vs 62.8 (2/3) |
| Object type | Other_Ship | 677 | 30.1 vs 27.8 (2/3) | 46.5 vs 36.8 (3/3) | 56.4 vs 48.9 (2/3) | 28.6 vs 27.5 (1/3) | 41.1 vs 36.0 (3/3) | 53.0 vs 56.0 (0/3) | 24.5 vs 29.0 (0/3) | 48.7 vs 43.6 (2/3) | 57.1 vs 55.0 (2/3) |
| Object type | Motion_Defocusing_Ship | 182 | 51.8 vs 53.1 (1/3) | 45.6 vs 51.8 (0/3) | 55.1 vs 56.8 (2/3) | 53.1 vs 48.5 (2/3) | 48.2 vs 57.9 (0/3) | 55.1 vs 54.9 (1/3) | 51.1 vs 46.0 (1/3) | 52.7 vs 52.0 (1/3) | 56.4 vs 56.2 (1/3) |
| Object type | Bulk_Carrier | 58 | 24.7 vs 28.7 (1/3) | 27.6 vs 27.6 (2/3) | 36.8 vs 31.0 (3/3) | 27.0 vs 24.1 (3/3) | 31.6 vs 30.5 (1/3) | 46.0 vs 40.8 (2/3) | 26.4 vs 20.7 (2/3) | 22.4 vs 19.0 (1/3) | 36.2 vs 28.2 (2/3) |
| Object type | Tank | 1340 | 85.9 vs 82.8 (3/3) | 85.1 vs 82.4 (3/3) | 91.8 vs 92.3 (1/3) | 87.1 vs 87.1 (2/3) | 86.8 vs 84.6 (2/3) | 94.2 vs 93.3 (2/3) | 89.5 vs 87.7 (2/3) | 88.2 vs 87.9 (1/3) | 95.0 vs 94.9 (2/3) |
| Object type | Airbus_A220 | 216 | 28.7 vs 33.6 (0/3) | 42.9 vs 41.4 (2/3) | 50.0 vs 44.1 (2/3) | 34.6 vs 38.6 (0/3) | 43.5 vs 48.0 (1/3) | 50.3 vs 49.8 (1/3) | 36.7 vs 37.5 (2/3) | 50.6 vs 49.5 (1/3) | 51.5 vs 50.9 (1/3) |
| Object type | Airbus_A320 | 72 | 11.1 vs 14.8 (0/3) | 20.8 vs 16.7 (3/3) | 45.8 vs 38.9 (2/3) | 19.0 vs 14.8 (2/3) | 17.6 vs 18.5 (1/3) | 41.2 vs 42.1 (2/3) | 21.8 vs 21.8 (2/3) | 18.1 vs 17.6 (1/3) | 39.8 vs 46.8 (1/3) |
| Object type | Other_Aircraft | 113 | 21.5 vs 17.4 (2/3) | 16.5 vs 13.3 (3/3) | 10.3 vs 15.9 (0/3) | 15.9 vs 15.6 (2/3) | 13.6 vs 13.6 (2/3) | 11.8 vs 12.7 (1/3) | 16.2 vs 16.8 (1/3) | 12.1 vs 7.4 (3/3) | 11.5 vs 10.3 (2/3) |
| Object type | Gulfstream | 79 | 5.9 vs 3.8 (2/3) | 4.2 vs 2.1 (2/3) | 5.1 vs 5.9 (1/3) | 2.1 vs 4.6 (0/3) | 5.1 vs 4.2 (1/3) | 5.9 vs 8.4 (0/3) | 3.0 vs 7.6 (0/3) | 7.6 vs 7.6 (1/3) | 7.6 vs 6.3 (2/3) |
| Object type | Bridge | 227 | 31.4 vs 27.2 (3/3) | 37.6 vs 36.9 (1/3) | 64.5 vs 61.8 (2/3) | 34.5 vs 31.1 (3/3) | 41.6 vs 43.0 (1/3) | 67.0 vs 62.9 (3/3) | 24.5 vs 28.5 (0/3) | 38.6 vs 42.0 (0/3) | 64.8 vs 66.5 (1/3) |
| Object type | Boeing737 | 77 | 27.3 vs 17.3 (2/3) | 32.0 vs 32.5 (1/3) | 43.3 vs 43.7 (1/3) | 26.8 vs 29.4 (2/3) | 28.6 vs 27.3 (1/3) | 35.1 vs 37.2 (1/3) | 26.8 vs 25.1 (1/3) | 29.0 vs 36.8 (0/3) | 42.0 vs 38.5 (1/3) |
| Object type | Boeing777 | 31 | 6.5 vs 6.5 (1/3) | 9.7 vs 10.8 (0/3) | 12.9 vs 18.3 (0/3) | 4.3 vs 8.6 (0/3) | 8.6 vs 7.5 (1/3) | 15.1 vs 17.2 (0/3) | 6.5 vs 8.6 (1/3) | 6.5 vs 11.8 (0/3) | 16.1 vs 14.0 (2/3) |
| Object type | Helicopter | 78 | 22.2 vs 15.8 (2/3) | 57.7 vs 62.0 (2/3) | 73.1 vs 71.4 (1/3) | 17.9 vs 14.5 (2/3) | 45.7 vs 58.1 (0/3) | 78.6 vs 79.5 (1/3) | 25.2 vs 17.5 (2/3) | 53.4 vs 56.8 (2/3) | 73.9 vs 75.6 (1/3) |
| Object type | Warship | 91 | 17.9 vs 19.8 (1/3) | 35.9 vs 32.6 (2/3) | 44.3 vs 39.2 (2/3) | 20.9 vs 22.3 (1/3) | 30.0 vs 26.7 (3/3) | 35.5 vs 39.2 (1/3) | 15.4 vs 14.7 (2/3) | 28.9 vs 30.4 (2/3) | 45.4 vs 40.7 (3/3) |
| Object type | Container_Ship | 99 | 19.9 vs 24.2 (1/3) | 20.9 vs 22.9 (0/3) | 24.2 vs 27.9 (1/3) | 20.2 vs 13.5 (2/3) | 16.5 vs 25.9 (0/3) | 23.2 vs 24.6 (1/3) | 23.9 vs 27.3 (0/3) | 24.2 vs 19.9 (3/3) | 25.9 vs 22.9 (2/3) |
| Object type | Oil_Tanker | 76 | 10.5 vs 10.1 (2/3) | 12.7 vs 15.4 (1/3) | 17.1 vs 20.6 (2/3) | 9.7 vs 9.2 (1/3) | 13.6 vs 7.9 (2/3) | 18.4 vs 16.7 (2/3) | 8.8 vs 10.1 (1/3) | 11.4 vs 13.6 (1/3) | 16.2 vs 11.8 (2/3) |
| Object type | Airbus_A330 | 53 | 35.9 vs 39.0 (1/3) | 36.5 vs 39.6 (1/3) | 55.3 vs 60.4 (1/3) | 41.5 vs 38.4 (2/3) | 41.5 vs 41.5 (1/3) | 57.9 vs 56.6 (2/3) | 46.5 vs 42.1 (2/3) | 40.9 vs 45.3 (1/3) | 62.9 vs 64.2 (1/3) |
| Object type | Boeing767 | 48 | 27.8 vs 36.8 (1/3) | 26.4 vs 34.7 (0/3) | 59.7 vs 68.1 (1/3) | 38.2 vs 43.8 (0/3) | 46.5 vs 39.6 (2/3) | 64.6 vs 70.8 (0/3) | 28.5 vs 43.8 (0/3) | 47.9 vs 40.3 (1/3) | 72.2 vs 57.6 (3/3) |
| Object type | Tower_Crane | 178 | 17.4 vs 16.1 (2/3) | 32.2 vs 33.1 (1/3) | 46.6 vs 40.8 (2/3) | 20.0 vs 18.0 (2/3) | 29.8 vs 27.0 (2/3) | 47.0 vs 44.0 (2/3) | 24.5 vs 32.0 (0/3) | 34.5 vs 35.6 (1/3) | 46.4 vs 47.2 (1/3) |
| Satellite | GF3B | 280 | 44.8 vs 44.3 (2/3) | 49.8 vs 52.1 (0/3) | 56.3 vs 56.8 (1/3) | 50.1 vs 51.4 (1/3) | 52.7 vs 52.4 (1/3) | 58.1 vs 60.1 (0/3) | 49.6 vs 50.6 (0/3) | 51.8 vs 51.7 (1/3) | 57.6 vs 58.3 (1/3) |
| Satellite | GF3 | 4206 | 46.2 vs 44.5 (2/3) | 53.8 vs 51.0 (3/3) | 62.6 vs 61.2 (3/3) | 47.2 vs 46.6 (2/3) | 53.9 vs 52.8 (3/3) | 63.0 vs 62.6 (2/3) | 47.9 vs 48.2 (1/3) | 56.4 vs 56.1 (2/3) | 65.6 vs 64.2 (2/3) |

### A11. SARDet-100K detection by sub-group, brightness rule vs random crops (AP)

| Situation | Group | Pictures | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|---|
| All test pictures | all |  | 18.1 vs 17.6 (3/3) | 23.3 vs 22.8 (3/3) | 30.3 vs 29.3 (3/3) | 17.3 vs 17.2 (1/3) | 22.4 vs 22.7 (0/3) | 30.2 vs 30.0 (3/3) |
| Object size | small |  | 15.5 vs 15.3 (2/3) | 20.2 vs 19.5 (3/3) | 26.0 vs 25.1 (3/3) | 15.3 vs 15.2 (2/3) | 19.7 vs 20.1 (0/3) | 26.4 vs 26.1 (3/3) |
| Object size | medium |  | 24.8 vs 23.7 (3/3) | 31.7 vs 30.8 (3/3) | 39.2 vs 38.5 (3/3) | 24.0 vs 24.3 (1/3) | 30.8 vs 30.9 (2/3) | 39.2 vs 39.3 (1/3) |
| Object size | large |  | 11.0 vs 10.8 (2/3) | 17.9 vs 17.4 (2/3) | 28.9 vs 26.8 (2/3) | 9.4 vs 9.5 (2/3) | 16.7 vs 17.0 (1/3) | 28.1 vs 27.4 (2/3) |
| Object type | ship |  | 34.4 vs 34.5 (1/3) | 40.0 vs 40.2 (1/3) | 47.2 vs 46.7 (3/3) | 33.7 vs 33.9 (1/3) | 39.1 vs 39.7 (0/3) | 46.6 vs 46.6 (1/3) |
| Object type | aircraft |  | 21.8 vs 21.8 (1/3) | 24.5 vs 24.8 (1/3) | 30.8 vs 30.0 (3/3) | 20.9 vs 21.0 (2/3) | 23.6 vs 24.1 (1/3) | 29.9 vs 29.6 (2/3) |
| Object type | car |  | 30.2 vs 28.6 (3/3) | 39.0 vs 37.3 (3/3) | 47.4 vs 46.3 (3/3) | 28.7 vs 28.4 (2/3) | 37.0 vs 37.6 (1/3) | 46.6 vs 47.1 (1/3) |
| Object type | tank |  | 11.4 vs 10.5 (3/3) | 15.8 vs 15.1 (3/3) | 21.1 vs 20.3 (3/3) | 10.9 vs 10.9 (3/3) | 15.7 vs 15.5 (2/3) | 21.6 vs 21.4 (3/3) |
| Object type | bridge |  | 5.5 vs 5.2 (3/3) | 8.7 vs 8.6 (3/3) | 13.6 vs 12.8 (3/3) | 5.1 vs 5.2 (2/3) | 8.5 vs 8.8 (1/3) | 14.2 vs 13.8 (3/3) |
| Object type | harbor |  | 5.0 vs 5.3 (1/3) | 11.9 vs 10.8 (2/3) | 21.7 vs 19.6 (3/3) | 4.5 vs 3.9 (3/3) | 10.3 vs 10.4 (1/3) | 22.6 vs 21.5 (3/3) |
| Source dataset | AIR_SARShip |  | 8.6 vs 8.2 (3/3) | 11.7 vs 10.8 (2/3) | 15.1 vs 13.1 (2/3) | 9.2 vs 8.4 (2/3) | 12.3 vs 11.4 (3/3) | 15.1 vs 14.7 (3/3) |
| Source dataset | HRSID |  | 33.1 vs 32.5 (1/3) | 39.5 vs 38.3 (3/3) | 45.5 vs 44.7 (2/3) | 32.6 vs 32.4 (2/3) | 38.5 vs 38.7 (1/3) | 45.5 vs 44.9 (2/3) |
| Source dataset | MSAR |  | 19.6 vs 18.6 (3/3) | 25.9 vs 25.3 (3/3) | 34.9 vs 34.7 (2/3) | 18.8 vs 19.4 (0/3) | 25.0 vs 25.3 (1/3) | 34.8 vs 34.7 (2/3) |
| Source dataset | OGSOD |  | 3.6 vs 3.7 (1/3) | 7.4 vs 6.9 (3/3) | 12.7 vs 11.5 (3/3) | 3.4 vs 3.2 (3/3) | 6.9 vs 7.0 (1/3) | 13.4 vs 12.9 (3/3) |
| Source dataset | SADD |  | 20.7 vs 22.1 (0/3) | 29.1 vs 29.4 (2/3) | 38.9 vs 37.6 (3/3) | 19.0 vs 20.5 (0/3) | 27.0 vs 28.5 (0/3) | 38.8 vs 38.1 (2/3) |
| Source dataset | SAR-AIRcraft |  | 23.0 vs 22.9 (2/3) | 25.3 vs 25.6 (1/3) | 31.3 vs 30.5 (3/3) | 22.1 vs 22.1 (2/3) | 24.5 vs 25.0 (1/3) | 30.3 vs 30.0 (3/3) |
| Source dataset | SIVED |  | 30.5 vs 28.9 (3/3) | 39.1 vs 37.4 (3/3) | 47.4 vs 46.3 (3/3) | 29.0 vs 28.7 (2/3) | 37.2 vs 37.8 (1/3) | 46.6 vs 47.3 (1/3) |
| Source dataset | SSDD |  | 35.6 vs 36.3 (1/3) | 39.4 vs 41.1 (0/3) | 50.0 vs 50.5 (1/3) | 34.8 vs 35.4 (1/3) | 40.0 vs 40.4 (1/3) | 48.1 vs 49.2 (1/3) |
| Source dataset | Shipdataset |  | 39.0 vs 39.5 (0/3) | 43.4 vs 44.1 (0/3) | 49.9 vs 49.9 (1/3) | 38.6 vs 39.0 (1/3) | 42.6 vs 43.4 (0/3) | 49.1 vs 49.3 (1/3) |
