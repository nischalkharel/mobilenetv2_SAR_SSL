# Numbers ledger of the clean CropPlacement runs (written 2026-12-07 by the ledger agent)

Machine-readable copy: `research_notes/Paper case 2026-12-07/ledger.json`. Scripts: `research_notes/Paper case 2026-12-07/scratch/ledger/build_ledger.py` (reads the raw run folders and the frozen-probe CSV, writes ledger.json), `tables.py` and `write_md.py` (write this file; every number below is printed from ledger.json, none is typed by hand).

Labels used: **MEASURED** = read from a file or computed by the scripts from files (source given). **INFERRED** = logic on measured facts. **SPECULATION** = a guess, marked as such.

Conventions (the same as the project pages): a score is the mean of the 3 repeats rounded to 1 decimal; a printed change is the difference of the two rounded means; x/3 is the number of repeats (same split, same labeled images, same SSL seed) in which the first score is higher. Detection scores are mAP x 100. A "repeat" changes the labeled images AND the SSL seed together (seed = split - 1); the fine-tune seed is 0 in every run, so fine-tune randomness is never sampled separately.

## 1. Bottom line

1. **MEASURED, solid.** Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops (plain DINO): 1 % labels: 19.3 vs 16.2 (3/3; per repeat +3.30, +3.15, +2.81); 3 % labels: 28.6 vs 23.5 (3/3; per repeat +5.32, +4.73, +5.20); 10 % labels: 39.1 vs 33.7 (3/3; per repeat +5.13, +5.78, +5.33). Source: `CropPlacement/outputs/frozen_probe/frozen_probe.csv`.
2. **MEASURED, solid.** Same test, SSL on FAIR-CSAR, brightness rule vs random crops: 1 % labels: 19.8 vs 17.6 (3/3; per repeat +2.01, +2.50, +2.15); 3 % labels: 28.9 vs 25.9 (3/3; per repeat +2.24, +2.87, +3.85); 10 % labels: 39.5 vs 36.2 (3/3; per repeat +3.36, +3.00, +3.76).
3. **MEASURED, solid.** The DINOSAR map gives the same or a slightly higher frozen score than the brightness rule: SSL on SARDet-100K, DINOSAR map vs random crops: 1 % 19.9 vs 16.2; 3 % 29.3 vs 23.5; 10 % 39.6 vs 33.7; SSL on FAIR-CSAR: 1 % 19.4 vs 17.6; 3 % 29.0 vs 25.9; 10 % 39.6 vs 36.2 (3/3 in all six). Brightness rule vs DINOSAR map directly, SSL on SARDet-100K: 1 % 19.3 vs 19.9 (0/3); 3 % 28.6 vs 29.3 (0/3); 10 % 39.1 vs 39.6 (0/3). So the brightness rule is not better than the published DINOSAR map; it ties it or is slightly behind. SARMAE gives a much smaller gain.
4. **MEASURED.** After full fine-tuning the same gain is small and fades with more labels. ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops: 1 % labels: 26.1 vs 23.3 (3/3; per repeat +4.04, +1.78, +2.76); 3 % labels: 48.7 vs 46.6 (3/3; per repeat +3.58, +1.43, +1.49); 10 % labels: 73.9 vs 73.5 (2/3; per repeat +1.13, +0.15, -0.03). SSL on FAIR-CSAR: 1 % labels: 25.9 vs 24.1 (3/3; per repeat +1.53, +1.78, +2.20); 3 % labels: 47.8 vs 47.4 (3/3; per repeat +0.66, +0.45, +0.09); 10 % labels: 73.9 vs 74.4 (0/3; per repeat -0.46, -0.62, -0.40). Only the 1 % label results stand clear of repeat noise; at 10 % labels on FAIR-CSAR all three finders are slightly BELOW random crops in 3/3 repeats.
5. **MEASURED, null.** SSL on ATRNet-STAR itself (ATRNet-STAR test): brightness rule vs random crops, frozen probe: 1 % labels: 30.7 vs 30.3 (2/3; per repeat -0.01, +0.19, +0.80); 3 % labels: 43.0 vs 43.1 (1/3; per repeat +0.67, -0.35, -0.55); 10 % labels: 56.3 vs 56.5 (1/3; per repeat -0.62, +0.38, -0.51); fine-tuned: 1 % labels: 35.7 vs 34.7 (3/3; per repeat +0.61, +0.84, +1.56); 3 % labels: 56.5 vs 56.7 (1/3; per repeat +0.59, -0.56, -0.65); 10 % labels: 77.4 vs 77.8 (0/3; per repeat -0.51, -0.29, -0.42). SARMAE placement is worse than random crops there (frozen 10 %: 54.7 vs 56.5 (0/3; per repeat -2.03, -0.89, -2.38)).
6. **MEASURED, null to slightly negative.** On the SARDet-100K chip test and the FAIR-CSAR chip test no finder beats random crops in a way that stands clear of noise, in either mode. Among the 54 fine-tuned chip comparisons 3 are 3/3 up and 10 are 0/3; among the 54 frozen ones 3 are 3/3 up and 13 are 0/3 (chance alone gives about 6.8 of each per 54). One negative result is solid: frozen probe, SARDet-100K chip test, SSL on FAIR-CSAR, DINOSAR map vs random crops at 10 % labels: 90.0 vs 91.4 (0/3; per repeat -1.14, -1.72, -1.60).
7. **MEASURED, small but consistent.** SARDet-100K detection, SSL on SARDet-100K, brightness rule vs random crops: 1 % labels: 18.1 vs 17.6 (3/3; per repeat +0.06, +0.56, +0.59); 3 % labels: 23.3 vs 22.8 (3/3; per repeat +0.86, +0.50, +0.12); 10 % labels: 30.3 vs 29.3 (3/3; per repeat +0.83, +1.38, +0.78) (9 of 9 pairs up; the same for the DINOSAR map). With SSL on FAIR-CSAR there is no detection effect (1 % 17.3 vs 17.2 (1/3); 3 % 22.4 vs 22.7 (0/3); 10 % 30.2 vs 30.0 (3/3)). Detection after SSL on ATRNet-STAR is not run.
8. **MEASURED.** Plain DINO with random crops already beats no SSL on the ATRNet-STAR test from both scene pools after fine-tuning (SSL on SARDet-100K: 1 % 23.3 vs 20.7; 3 % 46.6 vs 43.2; 10 % 73.5 vs 72.0, 3/3 each; SSL on FAIR-CSAR: 1 % 24.1 vs 20.7; 3 % 47.4 vs 43.2; 10 % 74.4 vs 72.0, 3/3 each). In the clean runs there is no negative transfer from SARDet-100K scenes.
8b. **MEASURED.** SSL vs no SSL on the other tests, fine-tuned, random crops (plain DINO) vs no SSL (ImageNet start). SARDet-100K chip test, SSL on SARDet-100K: 1 % labels: 82.8 vs 81.0 (2/3; per repeat +1.27, +4.87, -0.72); 3 % labels: 92.6 vs 91.4 (3/3; per repeat +1.18, +1.66, +0.55); 10 % labels: 97.1 vs 96.5 (3/3; per repeat +0.26, +0.49, +1.12); SSL on FAIR-CSAR: 1 % 80.7 vs 81.0 (1/3); 3 % 91.8 vs 91.4 (2/3); 10 % 96.9 vs 96.5 (2/3); SSL on ATRNet-STAR: 1 % 80.9 vs 81.0 (1/3); 3 % 90.9 vs 91.4 (1/3); 10 % 97.3 vs 96.5 (3/3): on this test SSL adds little over the ImageNet start (0.6 to 1.8 points from SARDet-100K itself, nothing clear from the other two pools). FAIR-CSAR chip test: random crops from every pool are above no SSL in 3/3 at every label amount (for example SSL on FAIR-CSAR 1 % 28.2 vs 24.9; 3 % 33.5 vs 29.2; 10 % 43.3 vs 39.6). SARDet-100K detection: SSL on SARDet-100K 1 % 17.6 vs 15.7; 3 % 22.8 vs 21.3; 10 % 29.3 vs 28.5, SSL on FAIR-CSAR 1 % 17.2 vs 15.7; 3 % 22.7 vs 21.3; 10 % 30.0 vs 28.5, 3/3 in all six.
9. **MEASURED, context that limits the claim.** A frozen probe is far below fine-tuning on this test: at 10 % labels the best cross-dataset frozen score is 39.6 (SSL on SARDet-100K, DINOSAR map), while plain fine-tuning from ImageNet with no SSL reaches 72.0 and SSL on ATRNet-STAR itself gives 56.5 frozen. Placement closes only part of the gap between cross-dataset and same-dataset SSL.
10. **Predictions, re-judged as written:** P1 holds, P1b fails, P2 holds, P3 fails, P4 holds, P5 fails, P6a holds, P6b holds. Same verdicts as believed. Section 6 shows how thin some of the "holds" are.

## 2. Where the numbers come from, and integrity checks

- **MEASURED.** Raw fine-tune runs read: 432 (ATRNet-STAR test 117, SARDet-100K chip test 117, FAIR-CSAR chip test 117, SARDet-100K detection 81). That is 13 models x 9 for each classification test (12 SSL rows + no SSL) and 9 models x 9 for detection. Duplicate run folders for one place: 0. Runs not completed: 0.
- Scores are read from `eval_test/metrics.json` -> `overall_accuracy` (ATRNet-STAR test, 29,284 images), `eval_test_clean/metrics.json` -> `mean_per_class_accuracy` (both chip tests), `eval_best_test/metrics.json` -> `map` (detection).
- **MEASURED.** Comparison with `tracker/data/{classification,chips,fair_chips,detection}.json`: 432 scores compared, largest absolute difference 0.0050 points (the tracker stores 2 decimals), mismatches above 0.05: 0; tracker scores with no raw run: 0; raw runs missing in the tracker: 0; scores for which the tracker points to another run folder: 0. The tracker is a faithful copy of the raw runs.
- **MEASURED.** Rounding. The pages average the per-run scores after they are stored with 2 decimals (detection: mAP with 4 decimals, x 100). This ledger does the same for the fine-tuned scores, so its rounded means, printed changes and x/3 reproduce the pages: 144 fine-tuned means recomputed from the tracker's stored scores, 0 differ from the ledger. If the unrounded raw values are averaged instead, 6 of the means land on the other side of a rounding edge by 0.1 (none changes a verdict): ATRNet-STAR test, SSL on SARDet-100K, random crops (plain DINO), 3 % labels: 46.6 from 2-decimal scores, 46.5 from unrounded; SARDet-100K chip test, SSL on FAIR-CSAR, DINOSAR map, 1 % labels: 80.8 from 2-decimal scores, 80.7 from unrounded; FAIR-CSAR chip test, SSL on SARDet-100K, brightness rule, 3 % labels: 32.7 from 2-decimal scores, 32.6 from unrounded; FAIR-CSAR chip test, SSL on SARDet-100K, DINOSAR map, 1 % labels: 28.1 from 2-decimal scores, 28.0 from unrounded; FAIR-CSAR chip test, SSL on ATRNet-STAR, random crops (plain DINO), 3 % labels: 33.4 from 2-decimal scores, 33.3 from unrounded; SARDet-100K detection, SSL on SARDet-100K, brightness rule, 1 % labels: 18.1 from 2-decimal scores, 18.0 from unrounded. x/3 is the same either way in every comparison (0 differences).
- **MEASURED.** Frozen probe: 351 rows in `CropPlacement/outputs/frozen_probe/frozen_probe.csv` (3 tests x 13 models x 3 label amounts x 3 repeats). The backbone fingerprint (sha256) of every frozen row equals the one its fine-tune run loaded, and the number of training images is the same; problems found: 0.
- **MEASURED.** Every fine-tune of one SSL model (all tests, all label amounts) loaded the same backbone file; conflicts: 0. Each fine-tune on split k uses the SSL model of repeat k.
- **MEASURED.** Not run: 12 combinations, all of them detection after SSL on ATRNet-STAR (4 crop placements x 3 label amounts). Everything else is complete (3 of 3 repeats).

**No-SSL reference runs (which raw runs stand behind x_cp_base, c_base, f_base, d_base in `tracker/collect.py`):**

- ATRNet-STAR test (x_cp_base = compare label "CP ImageNet (no SSL), same script", folder pattern `*_XN_imagenet_mobilenetv2*`): `SARDet_to_ATR/outputs/finetune/` : 9 runs, first `20261203-184224_XN_imagenet_mobilenetv2_labeled_set_1pct_split3_seed0`, last `20261203-185203_XN_imagenet_mobilenetv2_labeled_set_10pct_seed0`; commits 9b2674a; SSL rows at commits 22d2218, 9b2674a, a70e643.
- SARDet-100K chip test (c_base = method `imagenet`): `SARDet_chips/outputs/finetune/` : 9 runs, first `20261119-183909_S1_imagenet_mobilenetv2_10pct_split1_seed0`, last `20261120-010711_S1_imagenet_mobilenetv2_1pct_split3_seed0`; commits fe6cf24; SSL rows at commits 22d2218, 9b2674a, a70e643.
- FAIR-CSAR chip test (f_base = method `imagenet`): `FAIR_chips/outputs/finetune/` : 9 runs, first `20261122-210020_F1_imagenet_mobilenetv2_10pct_split1_seed0`, last `20261122-215547_F1_imagenet_mobilenetv2_1pct_split3_seed0`; commits fd86362; SSL rows at commits 22d2218, 9b2674a, a70e643.
- SARDet-100K detection (d_base = `baseline_SARDet`): `SARDet/baseline_SARDet/outputs/finetune/` : 9 runs, first `20261113-113125_baseline_imagenet_10pct_split1_seed0`, last `20261114-181658_baseline_imagenet_1pct_split3_seed0`; commits 09e06e3, 8bafb39; SSL rows at commits 22d2218, 36f05ad, a3c7472.
- **MEASURED.** For every one of the SSL-row fine-tunes I compared with its no-SSL reference of the same label amount and split: the `data` and `train` blocks of `config.json` (detection: the whole shared fine-tune config, epochs, learning rate, seed, detector-head fingerprint, parameter counts, precision), the fingerprint of the training images, of the validation images and of the test images, the number of training images, the GPU type and the torch version. Differences found: 0. Fine-tune settings: classification tests 30 epochs, batch 64, AdamW, learning rate 0.0005, weight decay 0.01, cosine, input 224; detection 60 / 40 / 24 epochs for 1 / 3 / 10 % labels, batch 8, learning rate 0.0001.
- **MEASURED, a caveat.** The chip-test and detection references are older runs (2026-11-19, 2026-11-22, 2026-11-13/14) at older commits. `git diff` between those commits and the SSL-row commit shows no change in the committed fine-tune code (`SARDet_chips/finetune_chips.py` changed only its list of method names; `FAIR_chips/finetune_chips.py`, `SARDet/shared/`, `Experiments/mobileNetv2_DINO/*.py` unchanged). But every run records `uncommitted_changes: true`, so identical code cannot be proven from the run records alone. This matters only for "SSL vs no SSL" on the chip tests and detection, not for any finder vs random-crop comparison (those rows were all run in the same batch on 2026-12-03/04 and 2026-12-07).
- **MEASURED.** The ATRNet-STAR no-SSL reference here is the 2026-12-03 run through the same script as the SSL rows, not the older `a0` row.

## 3. The believed headline numbers, checked

| Believed | Ledger (MEASURED) | Verdict |
|---|---|---|
| Frozen probe, ATRNet-STAR test, SSL on SARDet-100K: brightness 19.3 / 28.6 / 39.1 vs random 16.2 / 23.5 / 33.7, 3/3 each | 19.3 vs 16.2 / 28.6 vs 23.5 / 39.1 vs 33.7; x/3 = 3, 3, 3 | confirmed |
| Same, SSL on FAIR-CSAR: 19.8 / 28.9 / 39.5 vs 17.6 / 25.9 / 36.2 | 19.8 vs 17.6 / 28.9 vs 25.9 / 39.5 vs 36.2; x/3 = 3, 3, 3 | confirmed |
| Fine-tuned, SSL on SARDet-100K: 26.1 vs 23.3 at 1 %, 73.9 vs 73.5 at 10 % | 26.1 vs 23.3 (3/3); 73.9 vs 73.5 (2/3) | confirmed; the 10 % one is noise |
| No gain when SSL is on ATRNet-STAR itself | frozen 30.7 vs 30.3 / 43.0 vs 43.1 / 56.3 vs 56.5 (2/3, 1/3, 1/3); fine-tuned 35.7 vs 34.7 / 56.5 vs 56.7 / 77.4 vs 77.8 (3/3, 1/3, 0/3) | confirmed, with one nuance: fine-tuned at 1 % labels is 3/3 up by about 1 point (not clear of noise), and at 10 % it is 0/3 |
| No gain on the two chip tests | see section 7; no positive comparison reaches "likely" | confirmed; several lean negative |
| Plain-background small crops, random vs brightness: ATRNet-STAR 12.3 -> 3.8 %, SARDet-100K 40.7 -> 7.3 %, FAIR-CSAR 34.7 -> 16.4 % | 12.3 -> 3.8; 40.7 -> 7.3; 34.7 -> 16.4 (`CropPlacement/outputs/measure/*.json`, seed 0, epoch 0) | confirmed |
| P1, P2, P4, P6a, P6b held; P1b, P3, P5 failed | section 6 | confirmed |

## 4. What is solid, what is likely, what is noise

Rule, written into `build_ledger.py` before the comparisons were sorted into the lists. The repeat noise of one paired difference is estimated per mode x test x label amount as the pooled standard deviation of the paired differences of all finder-vs-random comparisons there (each comparison gives 2 degrees of freedom; a real effect does not inflate it because the mean of each comparison is removed).

- **solid**: same direction in 3/3 repeats AND the smallest of the three paired differences is at least 2 pooled standard deviations.
- **likely**: same direction in 3/3 repeats AND the mean paired difference is at least 3 pooled standard errors (pooled SD / sqrt 3), but not solid.
- **noise**: everything else. "Noise" means "not distinguishable from repeat noise with 3 repeats", not "proven zero".

Of the 180 finder-vs-random-crop comparisons: 16 solid, 16 likely, 148 noise.

### Solid (16)

| Mode | Test | SSL images | Label amount | First vs second | Means (difference of rounded means) | Paired differences | x/3 | Pooled SD of a paired difference | Smallest paired difference above the max-minus-min of the random-crop scores? | Paired t p (2 df) |
|---|---|---|---|---|---|---|---|---|---|---|
| fine-tuned | ATRNet-STAR test | SARDet-100K | 1 % | brightness rule vs random crops (plain DINO) | 26.1 vs 23.3 (+2.8) | +4.04, +1.78, +2.76 | 3/3 | 0.84 | yes (0.31) | 0.049 |
| fine-tuned | ATRNet-STAR test | FAIR-CSAR | 1 % | DINOSAR map vs random crops (plain DINO) | 26.7 vs 24.1 (+2.6) | +2.39, +3.17, +2.10 | 3/3 | 0.84 | yes (1.03) | 0.015 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 1 % | brightness rule vs random crops (plain DINO) | 19.3 vs 16.2 (+3.1) | +3.30, +3.15, +2.81 | 3/3 | 0.51 | yes (1.01) | 0.002 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 1 % | DINOSAR map vs random crops (plain DINO) | 19.9 vs 16.2 (+3.7) | +3.35, +3.76, +3.93 | 3/3 | 0.51 | yes (1.01) | 0.002 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 3 % | brightness rule vs random crops (plain DINO) | 28.6 vs 23.5 (+5.1) | +5.32, +4.73, +5.20 | 3/3 | 0.56 | yes (0.59) | 0.001 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 3 % | DINOSAR map vs random crops (plain DINO) | 29.3 vs 23.5 (+5.8) | +5.53, +5.73, +6.21 | 3/3 | 0.56 | yes (0.59) | 0.001 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 10 % | brightness rule vs random crops (plain DINO) | 39.1 vs 33.7 (+5.4) | +5.13, +5.78, +5.33 | 3/3 | 0.57 | yes (1.23) | 0.001 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 10 % | DINOSAR map vs random crops (plain DINO) | 39.6 vs 33.7 (+5.9) | +5.50, +6.47, +5.83 | 3/3 | 0.57 | yes (1.23) | 0.002 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 1 % | brightness rule vs random crops (plain DINO) | 19.8 vs 17.6 (+2.2) | +2.01, +2.50, +2.15 | 3/3 | 0.51 | yes (0.68) | 0.004 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 1 % | DINOSAR map vs random crops (plain DINO) | 19.4 vs 17.6 (+1.8) | +1.73, +2.58, +1.34 | 3/3 | 0.51 | yes (0.68) | 0.036 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 3 % | brightness rule vs random crops (plain DINO) | 28.9 vs 25.9 (+3.0) | +2.24, +2.87, +3.85 | 3/3 | 0.56 | yes (1.79) | 0.024 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 3 % | DINOSAR map vs random crops (plain DINO) | 29.0 vs 25.9 (+3.1) | +2.12, +3.37, +3.86 | 3/3 | 0.56 | yes (1.79) | 0.027 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 10 % | brightness rule vs random crops (plain DINO) | 39.5 vs 36.2 (+3.3) | +3.36, +3.00, +3.76 | 3/3 | 0.57 | yes (1.05) | 0.004 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 10 % | SARMAE vs random crops (plain DINO) | 37.7 vs 36.2 (+1.5) | +1.35, +1.37, +1.98 | 3/3 | 0.57 | yes (1.05) | 0.017 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 10 % | DINOSAR map vs random crops (plain DINO) | 39.6 vs 36.2 (+3.4) | +2.45, +4.05, +3.71 | 3/3 | 0.57 | yes (1.05) | 0.020 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | 10 % | DINOSAR map vs random crops (plain DINO) | 90.0 vs 91.4 (-1.4) | -1.14, -1.72, -1.60 | 0/3 | 0.52 | no (2.48) | 0.014 |

**INFERRED.** Every solid positive result but two is the frozen probe on the ATRNet-STAR test with SSL on a scene pool (SARDet-100K or FAIR-CSAR), with the brightness rule or the DINOSAR map (SARMAE once). The two fine-tuned solid results are both at 1 % labels on the ATRNet-STAR test. The one solid negative result is on the SARDet-100K chip test.

### Likely (16)

| Mode | Test | SSL images | Label amount | First vs second | Means (difference of rounded means) | Paired differences | x/3 | Pooled SD of a paired difference | Smallest paired difference above the max-minus-min of the random-crop scores? | Paired t p (2 df) |
|---|---|---|---|---|---|---|---|---|---|---|
| fine-tuned | ATRNet-STAR test | SARDet-100K | 1 % | DINOSAR map vs random crops (plain DINO) | 25.8 vs 23.3 (+2.5) | +1.54, +1.63, +4.48 | 3/3 | 0.84 | yes (0.31) | 0.118 |
| fine-tuned | ATRNet-STAR test | SARDet-100K | 3 % | brightness rule vs random crops (plain DINO) | 48.7 vs 46.6 (+2.1) | +3.58, +1.43, +1.49 | 3/3 | 0.96 | no (1.65) | 0.092 |
| fine-tuned | ATRNet-STAR test | SARDet-100K | 3 % | DINOSAR map vs random crops (plain DINO) | 48.8 vs 46.6 (+2.2) | +3.23, +1.48, +2.00 | 3/3 | 0.96 | no (1.65) | 0.050 |
| fine-tuned | ATRNet-STAR test | FAIR-CSAR | 1 % | brightness rule vs random crops (plain DINO) | 25.9 vs 24.1 (+1.8) | +1.53, +1.78, +2.20 | 3/3 | 0.84 | yes (1.03) | 0.011 |
| fine-tuned | ATRNet-STAR test | ATRNet-STAR | 1 % | SARMAE vs random crops (plain DINO) | 33.2 vs 34.7 (-1.5) | -2.40, -0.72, -1.39 | 0/3 | 0.84 | no (1.10) | 0.091 |
| fine-tuned | SARDet-100K detection | SARDet-100K | 1 % | SARMAE vs random crops (plain DINO) | 18.2 vs 17.6 (+0.6) | +0.37, +0.83, +0.35 | 3/3 | 0.24 | no (1.51) | 0.081 |
| fine-tuned | SARDet-100K detection | SARDet-100K | 10 % | brightness rule vs random crops (plain DINO) | 30.3 vs 29.3 (+1.0) | +0.83, +1.38, +0.78 | 3/3 | 0.44 | no (0.84) | 0.035 |
| fine-tuned | SARDet-100K detection | SARDet-100K | 10 % | DINOSAR map vs random crops (plain DINO) | 30.4 vs 29.3 (+1.1) | +0.79, +1.62, +0.87 | 3/3 | 0.44 | no (0.84) | 0.054 |
| frozen probe | ATRNet-STAR test | SARDet-100K | 3 % | SARMAE vs random crops (plain DINO) | 24.7 vs 23.5 (+1.2) | +1.41, +0.51, +1.65 | 3/3 | 0.56 | no (0.59) | 0.076 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 1 % | SARMAE vs random crops (plain DINO) | 18.7 vs 17.6 (+1.1) | +1.61, +1.55, +0.41 | 3/3 | 0.51 | no (0.68) | 0.093 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | 3 % | SARMAE vs random crops (plain DINO) | 27.2 vs 25.9 (+1.3) | +1.42, +0.94, +1.45 | 3/3 | 0.56 | no (1.79) | 0.017 |
| frozen probe | ATRNet-STAR test | ATRNet-STAR | 3 % | SARMAE vs random crops (plain DINO) | 41.9 vs 43.1 (-1.2) | -1.13, -0.56, -1.69 | 0/3 | 0.56 | yes (0.24) | 0.074 |
| frozen probe | ATRNet-STAR test | ATRNet-STAR | 10 % | SARMAE vs random crops (plain DINO) | 54.7 vs 56.5 (-1.8) | -2.03, -0.89, -2.38 | 0/3 | 0.57 | no (1.33) | 0.059 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | 3 % | brightness rule vs random crops (plain DINO) | 84.0 vs 85.7 (-1.7) | -2.52, -0.97, -1.38 | 0/3 | 0.90 | no (2.47) | 0.073 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | 10 % | brightness rule vs random crops (plain DINO) | 90.2 vs 91.4 (-1.2) | -2.06, -1.03, -0.67 | 0/3 | 0.52 | no (2.48) | 0.095 |
| frozen probe | FAIR-CSAR chip test | FAIR-CSAR | 10 % | brightness rule vs random crops (plain DINO) | 32.5 vs 34.4 (-1.9) | -1.89, -0.49, -3.34 | 0/3 | 1.04 | no (2.83) | 0.146 |

### Noise list (the comparisons that are sometimes quoted but do not stand clear of repeat noise)

- Fine-tuned ATRNet-STAR test at 10 % labels, any finder, any SSL pool. Example: SSL on SARDet-100K, brightness rule vs random crops 73.9 vs 73.5 (2/3; per repeat +1.13, +0.15, -0.03).
- Fine-tuned ATRNet-STAR test, SSL on FAIR-CSAR, 3 % labels: brightness rule vs random crops 47.8 vs 47.4 (3/3; per repeat +0.66, +0.45, +0.09): 3/3 but tiny.
- SSL on ATRNet-STAR, brightness rule or DINOSAR map vs random crops, both modes. The fine-tuned 1 % result (35.7 vs 34.7 (3/3; per repeat +0.61, +0.84, +1.56)) is 3/3 but the mean is only 2.1 pooled standard errors.
- Every finder-vs-random comparison on the SARDet-100K chip test and the FAIR-CSAR chip test, fine-tuned (all 54) and frozen (all but the 4 negative ones listed above).
- Detection with SSL on FAIR-CSAR, every finder. Detection with SSL on SARDet-100K at 1 % and 3 % labels taken one label amount at a time (the 3/3 results there are +0.40 and +0.49 mAP points for the brightness rule); they only become convincing when the three label amounts are read together (section 5).
- SARMAE vs random crops almost everywhere, except the frozen ATRNet-STAR test with SSL on FAIR-CSAR (likely / solid, about +1.1 to +1.5) and SSL on ATRNet-STAR (likely negative).

## 5. Honest statistics: what 3 repeats can and cannot support

**What cannot be claimed (INFERRED from the design).**

- With 3 repeats an exact sign test can never go below p = 0.25 (two-sided) for a single comparison, even at 3/3. "3 of 3" alone is not statistical significance; chance gives 3/3 up in 1 of 8 comparisons and 0/3 in 1 of 8.
- A paired t-test on 3 differences has 2 degrees of freedom and needs t > 4.30 for p < 0.05; its SD estimate from 3 numbers is itself very unstable. I give its p-value but would not lean on it.
- Effect sizes are known only roughly. For the solid frozen results the range is about +/- 0.7 points; for fine-tuned results about +/- 1 point (table below).
- The 3 repeats change labels and SSL seed together and keep the fine-tune seed at 0. The spread across fine-tune seeds is not measured anywhere in the clean runs.
- The three finders of one pool are compared with the SAME three random-crop models, so "brightness, SARMAE and DINOSAR all beat random" is one piece of evidence about the control plus partially separate evidence about each finder, not three independent confirmations.
- The three label amounts are nested (ATRNet-STAR split 1: all 652 images of the 1 % set are inside the 1961-image 3 % set, share 1.00; 3 % inside 10 %: 1.00) and reuse the same SSL models. So "9 of 9" over 3 label amounts x 3 repeats is NOT 9 independent trials; there are 3 independent SSL-model pairs per pool. The 9-pair sign p-value (0.004 at 9/9) is shown only as a description.

**What can be claimed.** A direction that holds in 3/3 repeats with a smallest paired difference several times the repeat noise; and, where two SSL pools give 6 independent pairs of SSL models, an exact sign test (6/6 gives p = 0.031 two-sided).

**Repeat noise (MEASURED, computed in `build_ledger.py`).** The last column shows how much the random-crop score itself moves between repeats (this includes easier or harder labeled sets, which pairing removes).

| Mode | Test | Label amount | Pooled SD of one paired difference | Standard error of a 3-repeat mean difference | Median max-minus-min of the random-crop scores over the 3 repeats |
|---|---|---|---|---|---|
| fine-tuned | ATRNet-STAR test | 1 % | 0.84 | 0.48 | 1.03 |
| fine-tuned | ATRNet-STAR test | 3 % | 0.96 | 0.55 | 1.16 |
| fine-tuned | ATRNet-STAR test | 10 % | 0.66 | 0.38 | 0.59 |
| fine-tuned | SARDet-100K chip test | 1 % | 2.48 | 1.43 | 6.51 |
| fine-tuned | SARDet-100K chip test | 3 % | 0.75 | 0.43 | 2.96 |
| fine-tuned | SARDet-100K chip test | 10 % | 0.40 | 0.23 | 1.62 |
| fine-tuned | FAIR-CSAR chip test | 1 % | 1.49 | 0.86 | 3.21 |
| fine-tuned | FAIR-CSAR chip test | 3 % | 1.80 | 1.04 | 1.91 |
| fine-tuned | FAIR-CSAR chip test | 10 % | 1.75 | 1.01 | 3.33 |
| fine-tuned | SARDet-100K detection | 1 % | 0.24 | 0.14 | 1.31 |
| fine-tuned | SARDet-100K detection | 3 % | 0.40 | 0.23 | 1.44 |
| fine-tuned | SARDet-100K detection | 10 % | 0.44 | 0.25 | 0.51 |
| frozen probe | ATRNet-STAR test | 1 % | 0.51 | 0.29 | 1.01 |
| frozen probe | ATRNet-STAR test | 3 % | 0.56 | 0.33 | 0.59 |
| frozen probe | ATRNet-STAR test | 10 % | 0.57 | 0.33 | 1.23 |
| frozen probe | SARDet-100K chip test | 1 % | 1.46 | 0.84 | 5.67 |
| frozen probe | SARDet-100K chip test | 3 % | 0.90 | 0.52 | 2.90 |
| frozen probe | SARDet-100K chip test | 10 % | 0.52 | 0.30 | 2.44 |
| frozen probe | FAIR-CSAR chip test | 1 % | 1.33 | 0.77 | 4.00 |
| frozen probe | FAIR-CSAR chip test | 3 % | 1.62 | 0.93 | 2.04 |
| frozen probe | FAIR-CSAR chip test | 10 % | 1.04 | 0.60 | 2.83 |

**Rough ranges for the headline effects (mean paired difference, +/- t x pooled standard error; the degrees of freedom are nominal because finders share controls, so read these as rough):**

| Comparison | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|
| Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops | +3.09 (rough 95 % range +2.5 to +3.7) | +5.09 (rough 95 % range +4.4 to +5.8) | +5.42 (rough 95 % range +4.7 to +6.1) |
| Frozen probe, ATRNet-STAR test, SSL on FAIR-CSAR, brightness rule vs random crops | +2.22 (rough 95 % range +1.6 to +2.8) | +2.99 (rough 95 % range +2.3 to +3.7) | +3.38 (rough 95 % range +2.7 to +4.1) |
| Frozen probe, ATRNet-STAR test, SSL on ATRNet-STAR, brightness rule vs random crops | +0.33 (rough 95 % range -0.3 to +0.9) | -0.08 (rough 95 % range -0.8 to +0.6) | -0.25 (rough 95 % range -0.9 to +0.4) |
| Fine-tuned, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops | +2.86 (rough 95 % range +1.8 to +3.9) | +2.17 (rough 95 % range +1.0 to +3.3) | +0.42 (rough 95 % range -0.4 to +1.2) |
| Fine-tuned, ATRNet-STAR test, SSL on FAIR-CSAR, brightness rule vs random crops | +1.84 (rough 95 % range +0.8 to +2.9) | +0.40 (rough 95 % range -0.8 to +1.6) | -0.49 (rough 95 % range -1.3 to +0.3) |
| Fine-tuned, ATRNet-STAR test, SSL on ATRNet-STAR, brightness rule vs random crops | +1.00 (rough 95 % range -0.0 to +2.0) | -0.21 (rough 95 % range -1.4 to +1.0) | -0.41 (rough 95 % range -1.2 to +0.4) |
| Fine-tuned, SARDet-100K detection, SSL on SARDet-100K, brightness rule vs random crops | +0.40 (rough 95 % range +0.1 to +0.7) | +0.49 (rough 95 % range -0.0 to +1.0) | +1.00 (rough 95 % range +0.4 to +1.5) |

**Pooling over the two scene pools (legitimate: 6 different pairs of SSL models; the labeled sets and the test set are shared, each pair's difference is averaged over its 3 label amounts first).**

- Frozen probe, ATRNet-STAR test, brightness rule vs random crops: 6/6 SSL-model pairs higher, exact sign test p = 0.031, mean difference +3.69 points, one-sample t on the 6 pair means p = 0.0002.
- Frozen probe, ATRNet-STAR test, DINOSAR map vs random crops: 6/6 SSL-model pairs higher, exact sign test p = 0.031, mean difference +3.97 points, one-sample t on the 6 pair means p = 0.0008.
- Frozen probe, ATRNet-STAR test, SARMAE vs random crops: 6/6 SSL-model pairs higher, exact sign test p = 0.031, mean difference +1.05 points, one-sample t on the 6 pair means p = 0.0040.
- Fine-tuned, ATRNet-STAR test, brightness rule vs random crops: 6/6 SSL-model pairs higher, exact sign test p = 0.031, mean difference +1.20 points, one-sample t on the 6 pair means p = 0.0234.
- Fine-tuned, ATRNet-STAR test, DINOSAR map vs random crops: 5/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference +1.21 points, one-sample t on the 6 pair means p = 0.0192.
- Fine-tuned, ATRNet-STAR test, SARMAE vs random crops: 5/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference +0.30 points, one-sample t on the 6 pair means p = 0.1255.
- Fine-tuned, SARDet-100K detection, brightness rule vs random crops: 5/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference +0.32 points, one-sample t on the 6 pair means p = 0.0951.
- Fine-tuned, SARDet-100K detection, DINOSAR map vs random crops: 5/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference +0.31 points, one-sample t on the 6 pair means p = 0.0578.
- Fine-tuned, SARDet-100K detection, SARMAE vs random crops: 5/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference +0.24 points, one-sample t on the 6 pair means p = 0.1413.
- Frozen probe, SARDet-100K chip test, brightness rule vs random crops: 2/6 SSL-model pairs higher, exact sign test p = 0.688, mean difference -0.76 points, one-sample t on the 6 pair means p = 0.1424.
- Frozen probe, SARDet-100K chip test, DINOSAR map vs random crops: 3/6 SSL-model pairs higher, exact sign test p = 1.000, mean difference -0.57 points, one-sample t on the 6 pair means p = 0.1456.
- Frozen probe, SARDet-100K chip test, SARMAE vs random crops: 2/6 SSL-model pairs higher, exact sign test p = 0.688, mean difference -0.43 points, one-sample t on the 6 pair means p = 0.1354.
- Frozen probe, FAIR-CSAR chip test, brightness rule vs random crops: 2/6 SSL-model pairs higher, exact sign test p = 0.688, mean difference -0.62 points, one-sample t on the 6 pair means p = 0.2303.
- Frozen probe, FAIR-CSAR chip test, DINOSAR map vs random crops: 0/6 SSL-model pairs higher, exact sign test p = 0.031, mean difference -0.67 points, one-sample t on the 6 pair means p = 0.0420.
- Frozen probe, FAIR-CSAR chip test, SARMAE vs random crops: 0/6 SSL-model pairs higher, exact sign test p = 0.031, mean difference -0.75 points, one-sample t on the 6 pair means p = 0.0118.
- Fine-tuned, SARDet-100K chip test, brightness rule vs random crops: 3/6 SSL-model pairs higher, exact sign test p = 1.000, mean difference +0.19 points, one-sample t on the 6 pair means p = 0.6465.
- Fine-tuned, SARDet-100K chip test, DINOSAR map vs random crops: 1/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference -0.47 points, one-sample t on the 6 pair means p = 0.0646.
- Fine-tuned, SARDet-100K chip test, SARMAE vs random crops: 4/6 SSL-model pairs higher, exact sign test p = 0.688, mean difference -0.16 points, one-sample t on the 6 pair means p = 0.6862.
- Fine-tuned, FAIR-CSAR chip test, brightness rule vs random crops: 2/6 SSL-model pairs higher, exact sign test p = 0.688, mean difference -0.36 points, one-sample t on the 6 pair means p = 0.4169.
- Fine-tuned, FAIR-CSAR chip test, DINOSAR map vs random crops: 3/6 SSL-model pairs higher, exact sign test p = 1.000, mean difference -0.32 points, one-sample t on the 6 pair means p = 0.4466.
- Fine-tuned, FAIR-CSAR chip test, SARMAE vs random crops: 1/6 SSL-model pairs higher, exact sign test p = 0.219, mean difference -0.52 points, one-sample t on the 6 pair means p = 0.3079.

**INFERRED.** Pooled over the two scene pools, the brightness rule beats random crops on the ATRNet-STAR test in 6 of 6 SSL-model pairs both frozen and fine-tuned (p = 0.031 each); the frozen effect is about three times the fine-tuned one. On the FAIR-CSAR chip test the frozen scores of SARMAE and the DINOSAR map are LOWER than random crops in 6 of 6 pairs (p = 0.031), by under 1 point: a small cost, at the edge of what 6 pairs can show. These 6-pair tests were not planned in advance and 21 of them are listed here, so about one at p = 0.03 is expected by chance; only the ATRNet-STAR frozen ones are far beyond that.

**Counting 3/3 and 0/3 against chance (MEASURED counts; chance = 1/8 each; comparisons inside a pool are not independent because they share the random-crop models).**

| Mode and test | Finder-vs-random comparisons | 3/3 up | 0/3 | Expected of each by chance |
|---|---|---|---|---|
| Frozen probe, ATRNet-STAR test | 27 | 17 | 5 | 3.4 |
| Fine-tuned, ATRNet-STAR test | 27 | 11 | 8 | 3.4 |
| Fine-tuned, SARDet-100K detection | 18 | 11 | 1 | 2.2 |
| Frozen probe, SARDet-100K chip test | 27 | 2 | 6 | 3.4 |
| Fine-tuned, SARDet-100K chip test | 27 | 0 | 7 | 3.4 |
| Frozen probe, FAIR-CSAR chip test | 27 | 1 | 7 | 3.4 |
| Fine-tuned, FAIR-CSAR chip test | 27 | 3 | 3 | 3.4 |
| All | 180 | 45 | 37 | 22.5 |

**INFERRED.** The surplus of 3/3-up sits in the ATRNet-STAR test (frozen and fine-tuned at low labels) and in detection. The chip tests show no surplus of 3/3-up and a mild surplus of 0/3: placement does not help there and may cost a little. The fine-tuned ATRNet-STAR test also has more 0/3 than chance: they are the 10 % label results with SSL on FAIR-CSAR and on ATRNet-STAR and the SARMAE results with SSL on ATRNet-STAR (section 7).

**Pooled sign counts per SSL pool (descriptive; the 9 pairs are not independent, the 3 "independent units" are the 3 SSL-model pairs, each averaged over its label amounts).**

| Mode | Test | SSL images | First | 9 pairs higher (3 label amounts x 3 repeats) | Sign p if the 9 were independent (they are not) | Independent units higher | Sign p on independent units | Mean difference | Smallest / largest single pair |
|---|---|---|---|---|---|---|---|---|---|
| fine-tuned | ATRNet-STAR test | SARDet-100K | brightness rule | 8/9 | 0.0391 | 3/3 | 0.2500 | +1.81 | -0.03 / +4.04 |
| fine-tuned | ATRNet-STAR test | FAIR-CSAR | brightness rule | 6/9 | 0.5078 | 3/3 | 0.2500 | +0.58 | -0.62 / +2.20 |
| fine-tuned | ATRNet-STAR test | ATRNet-STAR | brightness rule | 4/9 | 1.0000 | 2/3 | 1.0000 | +0.13 | -0.65 / +1.56 |
| fine-tuned | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 6/6 | 0.0312 | +1.20 | +0.54 / +2.92 |
| fine-tuned | ATRNet-STAR test | SARDet-100K | SARMAE | 6/9 | 0.5078 | 2/3 | 1.0000 | +0.20 | -1.19 / +1.16 |
| fine-tuned | ATRNet-STAR test | FAIR-CSAR | SARMAE | 4/9 | 1.0000 | 3/3 | 0.2500 | +0.40 | -0.91 / +2.00 |
| fine-tuned | ATRNet-STAR test | ATRNet-STAR | SARMAE | 0/9 | 0.0039 | 0/3 | 0.2500 | -0.92 | -2.40 / -0.17 |
| fine-tuned | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 5/6 | 0.2188 | +0.30 | -0.25 / +0.83 |
| fine-tuned | ATRNet-STAR test | SARDet-100K | DINOSAR map | 7/9 | 0.1797 | 3/3 | 0.2500 | +1.64 | -1.10 / +4.48 |
| fine-tuned | ATRNet-STAR test | FAIR-CSAR | DINOSAR map | 5/9 | 1.0000 | 2/3 | 1.0000 | +0.78 | -1.56 / +3.17 |
| fine-tuned | ATRNet-STAR test | ATRNet-STAR | DINOSAR map | 4/9 | 1.0000 | 1/3 | 1.0000 | -0.07 | -0.92 / +1.40 |
| fine-tuned | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 5/6 | 0.2188 | +1.21 | -0.13 / +2.16 |
| fine-tuned | SARDet-100K chip test | SARDet-100K | brightness rule | 4/9 | 1.0000 | 2/3 | 1.0000 | +0.05 | -2.09 / +2.02 |
| fine-tuned | SARDet-100K chip test | FAIR-CSAR | brightness rule | 4/9 | 1.0000 | 1/3 | 1.0000 | +0.32 | -1.17 / +4.67 |
| fine-tuned | SARDet-100K chip test | ATRNet-STAR | brightness rule | 3/9 | 0.5078 | 1/3 | 1.0000 | -0.07 | -1.29 / +1.86 |
| fine-tuned | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 3/6 | 1.0000 | +0.19 | -1.09 / +1.56 |
| fine-tuned | SARDet-100K chip test | SARDet-100K | SARMAE | 5/9 | 1.0000 | 2/3 | 1.0000 | -0.28 | -4.69 / +1.23 |
| fine-tuned | SARDet-100K chip test | FAIR-CSAR | SARMAE | 4/9 | 1.0000 | 2/3 | 1.0000 | -0.03 | -3.74 / +3.83 |
| fine-tuned | SARDet-100K chip test | ATRNet-STAR | SARMAE | 2/9 | 0.1797 | 1/3 | 1.0000 | -0.14 | -0.96 / +1.25 |
| fine-tuned | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 4/6 | 0.6875 | -0.16 | -1.34 / +0.86 |
| fine-tuned | SARDet-100K chip test | SARDet-100K | DINOSAR map | 2/9 | 0.1797 | 0/3 | 0.2500 | -0.69 | -3.28 / +1.10 |
| fine-tuned | SARDet-100K chip test | FAIR-CSAR | DINOSAR map | 3/9 | 0.5078 | 1/3 | 1.0000 | -0.26 | -1.08 / +1.09 |
| fine-tuned | SARDet-100K chip test | ATRNet-STAR | DINOSAR map | 5/9 | 1.0000 | 1/3 | 1.0000 | +0.20 | -1.10 / +3.83 |
| fine-tuned | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 1/6 | 0.2188 | -0.47 | -1.34 / +0.18 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K | brightness rule | 6/9 | 0.5078 | 2/3 | 1.0000 | +0.09 | -2.54 / +1.69 |
| fine-tuned | FAIR-CSAR chip test | FAIR-CSAR | brightness rule | 3/9 | 0.5078 | 0/3 | 0.2500 | -0.81 | -2.35 / +0.85 |
| fine-tuned | FAIR-CSAR chip test | ATRNet-STAR | brightness rule | 6/9 | 0.5078 | 1/3 | 1.0000 | +0.46 | -2.83 / +3.34 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 2/6 | 0.6875 | -0.36 | -1.51 / +0.80 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K | SARMAE | 4/9 | 1.0000 | 1/3 | 1.0000 | -0.09 | -3.29 / +2.39 |
| fine-tuned | FAIR-CSAR chip test | FAIR-CSAR | SARMAE | 2/9 | 0.1797 | 0/3 | 0.2500 | -0.95 | -3.23 / +1.23 |
| fine-tuned | FAIR-CSAR chip test | ATRNet-STAR | SARMAE | 4/9 | 1.0000 | 2/3 | 1.0000 | +0.67 | -2.46 / +4.67 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 1/6 | 0.2188 | -0.52 | -1.48 / +1.57 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K | DINOSAR map | 7/9 | 0.1797 | 3/3 | 0.2500 | +0.49 | -1.58 / +1.25 |
| fine-tuned | FAIR-CSAR chip test | FAIR-CSAR | DINOSAR map | 3/9 | 0.5078 | 0/3 | 0.2500 | -1.13 | -4.18 / +1.00 |
| fine-tuned | FAIR-CSAR chip test | ATRNet-STAR | DINOSAR map | 7/9 | 0.1797 | 2/3 | 1.0000 | +0.04 | -2.50 / +1.43 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 3/6 | 1.0000 | -0.32 | -1.29 / +0.99 |
| fine-tuned | SARDet-100K detection | SARDet-100K | brightness rule | 9/9 | 0.0039 | 3/3 | 0.2500 | +0.63 | +0.06 / +1.38 |
| fine-tuned | SARDet-100K detection | FAIR-CSAR | brightness rule | 4/9 | 1.0000 | 2/3 | 1.0000 | -0.00 | -0.85 / +0.38 |
| fine-tuned | SARDet-100K detection | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 5/6 | 0.2188 | +0.32 | -0.17 / +0.81 |
| fine-tuned | SARDet-100K detection | SARDet-100K | SARMAE | 8/9 | 0.0391 | 2/3 | 1.0000 | +0.41 | -0.59 / +1.41 |
| fine-tuned | SARDet-100K detection | FAIR-CSAR | SARMAE | 6/9 | 0.5078 | 3/3 | 0.2500 | +0.08 | -0.57 / +0.59 |
| fine-tuned | SARDet-100K detection | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 5/6 | 0.2188 | +0.24 | -0.05 / +0.84 |
| fine-tuned | SARDet-100K detection | SARDet-100K | DINOSAR map | 9/9 | 0.0039 | 3/3 | 0.2500 | +0.57 | +0.09 / +1.62 |
| fine-tuned | SARDet-100K detection | FAIR-CSAR | DINOSAR map | 6/9 | 0.5078 | 2/3 | 1.0000 | +0.04 | -0.48 / +0.39 |
| fine-tuned | SARDet-100K detection | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 5/6 | 0.2188 | +0.31 | -0.00 / +0.71 |
| frozen probe | ATRNet-STAR test | SARDet-100K | brightness rule | 9/9 | 0.0039 | 3/3 | 0.2500 | +4.53 | +2.81 / +5.78 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | brightness rule | 9/9 | 0.0039 | 3/3 | 0.2500 | +2.86 | +2.01 / +3.85 |
| frozen probe | ATRNet-STAR test | ATRNet-STAR | brightness rule | 4/9 | 1.0000 | 2/3 | 1.0000 | +0.00 | -0.62 / +0.80 |
| frozen probe | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 6/6 | 0.0312 | +3.69 | +2.54 / +4.59 |
| frozen probe | ATRNet-STAR test | SARDet-100K | SARMAE | 8/9 | 0.0391 | 3/3 | 0.2500 | +0.75 | -0.39 / +1.65 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | SARMAE | 9/9 | 0.0039 | 3/3 | 0.2500 | +1.34 | +0.41 / +1.98 |
| frozen probe | ATRNet-STAR test | ATRNet-STAR | SARMAE | 0/9 | 0.0039 | 0/3 | 0.2500 | -1.17 | -2.38 / -0.23 |
| frozen probe | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 6/6 | 0.0312 | +1.05 | +0.15 / +1.46 |
| frozen probe | ATRNet-STAR test | SARDet-100K | DINOSAR map | 9/9 | 0.0039 | 3/3 | 0.2500 | +5.15 | +3.35 / +6.47 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | DINOSAR map | 9/9 | 0.0039 | 3/3 | 0.2500 | +2.80 | +1.34 / +4.05 |
| frozen probe | ATRNet-STAR test | ATRNet-STAR | DINOSAR map | 2/9 | 0.1797 | 1/3 | 1.0000 | -0.27 | -1.31 / +0.71 |
| frozen probe | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 6/6 | 0.0312 | +3.97 | +2.10 / +5.33 |
| frozen probe | SARDet-100K chip test | SARDet-100K | brightness rule | 2/9 | 0.1797 | 2/3 | 1.0000 | -0.42 | -2.83 / +2.01 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | brightness rule | 1/9 | 0.0391 | 0/3 | 0.2500 | -1.09 | -2.52 / +1.02 |
| frozen probe | SARDet-100K chip test | ATRNet-STAR | brightness rule | 3/9 | 0.5078 | 1/3 | 1.0000 | -0.10 | -1.04 / +0.98 |
| frozen probe | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 2/6 | 0.6875 | -0.76 | -2.01 / +0.37 |
| frozen probe | SARDet-100K chip test | SARDet-100K | SARMAE | 4/9 | 1.0000 | 1/3 | 1.0000 | -0.35 | -2.25 / +0.65 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | SARMAE | 2/9 | 0.1797 | 1/3 | 1.0000 | -0.51 | -1.51 / +1.52 |
| frozen probe | SARDet-100K chip test | ATRNet-STAR | SARMAE | 8/9 | 0.0391 | 3/3 | 0.2500 | +0.50 | -0.27 / +1.53 |
| frozen probe | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 2/6 | 0.6875 | -0.43 | -1.10 / +0.29 |
| frozen probe | SARDet-100K chip test | SARDet-100K | DINOSAR map | 4/9 | 1.0000 | 2/3 | 1.0000 | -0.24 | -1.28 / +0.57 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | DINOSAR map | 2/9 | 0.1797 | 1/3 | 1.0000 | -0.89 | -2.13 / +1.79 |
| frozen probe | SARDet-100K chip test | ATRNet-STAR | DINOSAR map | 5/9 | 1.0000 | 2/3 | 1.0000 | +0.12 | -2.17 / +1.16 |
| frozen probe | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 3/6 | 1.0000 | -0.57 | -1.70 / +0.35 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K | brightness rule | 5/9 | 1.0000 | 2/3 | 1.0000 | -0.07 | -3.63 / +2.63 |
| frozen probe | FAIR-CSAR chip test | FAIR-CSAR | brightness rule | 2/9 | 0.1797 | 0/3 | 0.2500 | -1.17 | -3.34 / +0.31 |
| frozen probe | FAIR-CSAR chip test | ATRNet-STAR | brightness rule | 4/9 | 1.0000 | 0/3 | 0.2500 | -0.72 | -2.81 / +1.12 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | brightness rule | - | - | 2/6 | 0.6875 | -0.62 | -1.70 / +1.00 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K | SARMAE | 3/9 | 0.5078 | 0/3 | 0.2500 | -0.47 | -2.36 / +1.10 |
| frozen probe | FAIR-CSAR chip test | FAIR-CSAR | SARMAE | 2/9 | 0.1797 | 0/3 | 0.2500 | -1.04 | -2.35 / +0.32 |
| frozen probe | FAIR-CSAR chip test | ATRNet-STAR | SARMAE | 5/9 | 1.0000 | 1/3 | 1.0000 | +0.12 | -1.21 / +1.98 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | SARMAE | - | - | 0/6 | 0.0312 | -0.75 | -1.31 / -0.03 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K | DINOSAR map | 4/9 | 1.0000 | 0/3 | 0.2500 | -0.48 | -2.83 / +1.59 |
| frozen probe | FAIR-CSAR chip test | FAIR-CSAR | DINOSAR map | 2/9 | 0.1797 | 0/3 | 0.2500 | -0.86 | -3.73 / +0.62 |
| frozen probe | FAIR-CSAR chip test | ATRNet-STAR | DINOSAR map | 4/9 | 1.0000 | 1/3 | 1.0000 | -0.12 | -1.68 / +1.74 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | DINOSAR map | - | - | 0/6 | 0.0312 | -0.67 | -1.64 / -0.09 |

**Random crops (plain DINO) vs no SSL (ImageNet start), same layout.**

| Mode | Test | SSL images | First | 9 pairs higher (3 label amounts x 3 repeats) | Sign p if the 9 were independent (they are not) | Independent units higher | Sign p on independent units | Mean difference | Smallest / largest single pair |
|---|---|---|---|---|---|---|---|---|---|
| fine-tuned | ATRNet-STAR test | SARDet-100K | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +2.46 | +0.19 / +4.25 |
| fine-tuned | ATRNet-STAR test | FAIR-CSAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +3.34 | +2.12 / +4.94 |
| fine-tuned | ATRNet-STAR test | ATRNet-STAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +11.12 | +5.52 / +15.10 |
| fine-tuned | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 6/6 | 0.0312 | +2.90 | +1.68 / +3.95 |
| fine-tuned | SARDet-100K chip test | SARDet-100K | random crops (plain DINO) | 8/9 | 0.0391 | 3/3 | 0.2500 | +1.19 | -0.72 / +4.87 |
| fine-tuned | SARDet-100K chip test | FAIR-CSAR | random crops (plain DINO) | 5/9 | 1.0000 | 2/3 | 1.0000 | +0.18 | -2.03 / +1.78 |
| fine-tuned | SARDet-100K chip test | ATRNet-STAR | random crops (plain DINO) | 5/9 | 1.0000 | 2/3 | 1.0000 | +0.05 | -1.38 / +2.15 |
| fine-tuned | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 5/6 | 0.2188 | +0.68 | -0.01 / +2.34 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +2.74 | +0.30 / +6.88 |
| fine-tuned | FAIR-CSAR chip test | FAIR-CSAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +3.76 | +1.77 / +5.91 |
| fine-tuned | FAIR-CSAR chip test | ATRNet-STAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +3.71 | +0.93 / +7.07 |
| fine-tuned | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 6/6 | 0.0312 | +3.25 | +1.43 / +4.61 |
| fine-tuned | SARDet-100K detection | SARDet-100K | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +1.41 | +0.33 / +2.47 |
| fine-tuned | SARDet-100K detection | FAIR-CSAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +1.47 | +1.25 / +1.74 |
| fine-tuned | SARDet-100K detection | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 6/6 | 0.0312 | +1.44 | +1.00 / +1.63 |
| frozen probe | ATRNet-STAR test | SARDet-100K | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +10.07 | +5.11 / +15.06 |
| frozen probe | ATRNet-STAR test | FAIR-CSAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +12.14 | +6.66 / +17.39 |
| frozen probe | ATRNet-STAR test | ATRNet-STAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +28.90 | +19.52 / +37.70 |
| frozen probe | ATRNet-STAR test | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 6/6 | 0.0312 | +11.11 | +9.86 / +12.69 |
| frozen probe | SARDet-100K chip test | SARDet-100K | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +11.35 | +8.56 / +14.60 |
| frozen probe | SARDet-100K chip test | FAIR-CSAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +8.97 | +6.64 / +10.65 |
| frozen probe | SARDet-100K chip test | ATRNet-STAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +8.11 | +4.84 / +10.40 |
| frozen probe | SARDet-100K chip test | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 6/6 | 0.0312 | +10.16 | +7.40 / +12.89 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +6.56 | +4.34 / +9.16 |
| frozen probe | FAIR-CSAR chip test | FAIR-CSAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +6.94 | +4.97 / +9.97 |
| frozen probe | FAIR-CSAR chip test | ATRNet-STAR | random crops (plain DINO) | 9/9 | 0.0039 | 3/3 | 0.2500 | +6.61 | +4.61 / +10.93 |
| frozen probe | FAIR-CSAR chip test | SARDet-100K and FAIR-CSAR together | random crops (plain DINO) | - | - | 6/6 | 0.0312 | +6.75 | +4.96 / +8.33 |

## 6. Predictions re-judged exactly as written

Source of the wording: `CropPlacement/PREDICTIONS_2026-12-04.md` (P1 to P4), `_note2.md` (P1b), `_note3.md` (P5, P6). Judged the way the files say: mean of the 3 repeats, difference of the two rounded scores, fine-tuned scores for P1 to P5 (the "results already known" in the file are fine-tuned scores).

| Prediction | As written | Result (MEASURED) | Verdict |
|---|---|---|---|
| P1 (main) | SSL on ATRNet-STAR, ATRNet-STAR test, 1 % labels (fine-tuned): brightness rule minus random crops smaller than +1.8 points. | SSL on ATRNet-STAR, brightness rule 35.7 vs SSL on ATRNet-STAR, random crops (plain DINO) 34.7; difference of the rounded means +1.0; per repeat +0.61, +0.84, +1.56; higher in 3/3 | **holds** (+1.0 < +1.8) |
| P1b | Same setting: the gain falls between +1.8 and +2.8. | same numbers | **fails** (+1.0 is below +1.8) |
| P2 | Same setting with the DINOSAR map: smaller than +2.5 points. | SSL on ATRNet-STAR, DINOSAR map 35.7 vs SSL on ATRNet-STAR, random crops (plain DINO) 34.7; difference of the rounded means +1.0; per repeat +0.79, +1.40, +0.68; higher in 3/3 | **holds** (+1.0 < +2.5) |
| P3 | Same setting with SARMAE: between -1.0 and +1.0 points. | SSL on ATRNet-STAR, SARMAE 33.2 vs SSL on ATRNet-STAR, random crops (plain DINO) 34.7; difference of the rounded means -1.5; per repeat -2.40, -0.72, -1.39; higher in 0/3 | **fails** (-1.5 is outside -1.0 to +1.0) |
| P4 | SARDet-100K detection, SSL on SARDet-100K, 1 % labels: brightness rule at least as high as random crops (difference 0 or more). | SSL on SARDet-100K, brightness rule 18.1 vs SSL on SARDet-100K, random crops (plain DINO) 17.6; difference of the rounded means +0.5; per repeat +0.06, +0.56, +0.59; higher in 3/3 | **holds** |
| P5 | SARDet-100K chip test, SSL on SARDet-100K, 1 % labels (fine-tuned): the brightness-rule gain over random crops is larger on chips of the big-drop sources (HRSID, Shipdataset, MSAR, SSDD pooled) than on chips of the small-drop sources (SADD, SAR-AIRcraft, SIVED, OGSOD pooled). Score = share of the group's chips classified right. | Big-drop sources (11339 clean test chips): brightness rule 95.6 vs random crops 94.8, difference of rounded means +0.8, per repeat +0.28, +0.19, +2.11, 3/3. Small-drop sources (12358 chips): 91.4 vs 90.4, +1.0, per repeat +2.47, -0.45, +0.79, 2/3. Gain on big minus gain on small per repeat: -2.19, +0.64, +1.31. | **fails** (+0.8 is not larger than +1.0) |
| P6a | SSL on SARDet-100K, SARDet-100K test scenes, frozen models: the brightness-rule model puts a larger share of its response inside the labeled boxes than the random-crop model, in 3 of 3 repeats. | Share of response inside boxes: brightness rule 5.4 % vs random crops 4.9 % (per repeat 5.38, 5.34, 5.45 vs 4.89, 4.68, 5.00), higher in 3/3. Source `CropPlacement/outputs/analysis/looks_per_model.csv`. | **holds** |
| P6b | Same models: telling a crop with an object from an empty crop from frozen features works at least as well for the brightness-rule model as for the random-crop model (mean of 3 repeats). | Object vs empty crop, linear probe accuracy: brightness rule 89.0 % vs random crops 88.7 % (per repeat 88.8, 89.1, 89.2 vs 88.6, 89.1, 88.5), higher in 2/3, one tie. | **holds** (at least as high) |

Honest reading of the verdicts:

- **P1, P2 hold, and the frozen probe agrees** (extra information, the predictions were written for fine-tuned scores). Frozen probe, SSL on ATRNet-STAR, ATRNet-STAR test, 1 % labels: SSL on ATRNet-STAR, brightness rule 30.7 vs SSL on ATRNet-STAR, random crops (plain DINO) 30.3; difference of the rounded means +0.4; per repeat -0.01, +0.19, +0.80; higher in 2/3; SSL on ATRNet-STAR, DINOSAR map 30.5 vs SSL on ATRNet-STAR, random crops (plain DINO) 30.3; difference of the rounded means +0.2; per repeat -0.25, +0.71, +0.12; higher in 2/3.
- **INFERRED.** P1 and P2 were "smaller than" predictions with generous thresholds; a zero effect also satisfies them. They are consistent with the wasted-crops idea but they do not test its strength.
- **P1b fails** and **P3 fails**: the rival measure (share of crops on an object) predicted a middle-sized gain for ATRNet-STAR and SARMAE was predicted harmless; in fact SARMAE placement on ATRNet-STAR chips is worse than random crops in 0/3 repeats fine-tuned and frozen.
- **P4 holds but thinly**: the 1 % detection gain is +0.40 mAP points with one repeat at +0.06. The stronger support is that the 3 % and 10 % label results agree (9 of 9 pairs).
- **P5 fails**: both source groups gain about the same (unrounded mean gains +0.86 and +0.94); the per-repeat gap flips sign. On the full (not clean) test chips the verdict is the same (+0.8 vs +0.9). Pooling the per-source scores the page way (after rounding each to 1 decimal) gives the same verdict (+0.8 vs +1.0). Neither gain stands clear of noise, so the honest statement is "no dose-response inside SARDet-100K was detected", not "the opposite was shown".
- **P6a holds clearly** (3/3, each repeat about +0.5 points of response share on a base of about 5 %). Note from the same file: the ImageNet start with no SSL puts 6.06 % of its response in the boxes, MORE than either SSL model (random crops 4.86 %, brightness rule 5.39 %). The boxes cover 3.27 % of a picture.
- **P6b holds only as "not worse"**: 89.03 vs 88.73, differences +0.2, +0.0, +0.7. The open question (object vs bright empty patch): 89.00 vs 88.77, higher in 1/3, no detectable difference either way.

Check of the "results already known" table inside the predictions file (fine-tuned, ATRNet-STAR test, 1 % labels): all six numbers are reproduced:

- SARDet-100K / brightness rule: SSL on SARDet-100K, brightness rule 26.1 vs SSL on SARDet-100K, random crops (plain DINO) 23.3; difference of the rounded means +2.8; per repeat +4.04, +1.78, +2.76; higher in 3/3
- SARDet-100K / SARMAE: SSL on SARDet-100K, SARMAE 23.4 vs SSL on SARDet-100K, random crops (plain DINO) 23.3; difference of the rounded means +0.1; per repeat +0.03, -0.56, +1.03; higher in 2/3
- SARDet-100K / DINOSAR map: SSL on SARDet-100K, DINOSAR map 25.8 vs SSL on SARDet-100K, random crops (plain DINO) 23.3; difference of the rounded means +2.5; per repeat +1.54, +1.63, +4.48; higher in 3/3
- FAIR-CSAR / brightness rule: SSL on FAIR-CSAR, brightness rule 25.9 vs SSL on FAIR-CSAR, random crops (plain DINO) 24.1; difference of the rounded means +1.8; per repeat +1.53, +1.78, +2.20; higher in 3/3
- FAIR-CSAR / SARMAE: SSL on FAIR-CSAR, SARMAE 25.4 vs SSL on FAIR-CSAR, random crops (plain DINO) 24.1; difference of the rounded means +1.3; per repeat +1.39, +1.10, +1.48; higher in 3/3
- FAIR-CSAR / DINOSAR map: SSL on FAIR-CSAR, DINOSAR map 26.7 vs SSL on FAIR-CSAR, random crops (plain DINO) 24.1; difference of the rounded means +2.6; per repeat +2.39, +3.17, +2.10; higher in 3/3

## 7. Full tables

In the finder tables each entry reads: finder mean vs random-crop mean (difference of the rounded means); paired differences of repeat 1, 2, 3; x/3; tier if not noise.

### ATRNet-STAR test, fine-tuned

**ATRNet-STAR test (overall accuracy, %), fine-tuned.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **20.7** (21.05, 20.86, 20.19) | **43.2** (43.27, 43.38, 42.97) | **72.0** (72.10, 72.29, 71.61) |
| SARDet-100K | random crops (plain DINO) | **23.3** (23.20, 23.44, 23.13) | **46.6** (45.98, 47.63, 46.04) | **73.5** (72.29, 74.11, 74.06) |
| SARDet-100K | brightness rule | **26.1** (27.24, 25.22, 25.89) | **48.7** (49.56, 49.06, 47.53) | **73.9** (73.42, 74.26, 74.03) |
| SARDet-100K | SARMAE | **23.4** (23.23, 22.88, 24.16) | **47.2** (47.14, 47.64, 46.70) | **73.3** (73.19, 73.90, 72.87) |
| SARDet-100K | DINOSAR map | **25.8** (24.74, 25.07, 27.61) | **48.8** (49.21, 49.11, 48.04) | **73.6** (74.01, 73.01, 73.88) |
| FAIR-CSAR | random crops (plain DINO) | **24.1** (24.46, 23.43, 24.42) | **47.4** (46.94, 47.27, 47.91) | **74.4** (74.22, 74.81, 74.28) |
| FAIR-CSAR | brightness rule | **25.9** (25.99, 25.21, 26.62) | **47.8** (47.60, 47.72, 48.00) | **73.9** (73.76, 74.19, 73.88) |
| FAIR-CSAR | SARMAE | **25.4** (25.85, 24.53, 25.90) | **47.9** (48.94, 47.16, 47.69) | **73.7** (73.31, 74.16, 73.76) |
| FAIR-CSAR | DINOSAR map | **26.7** (26.85, 26.60, 26.52) | **47.7** (48.71, 47.92, 46.35) | **73.9** (73.93, 74.49, 73.35) |
| ATRNet-STAR | random crops (plain DINO) | **34.7** (34.62, 34.19, 35.29) | **56.7** (56.09, 57.25, 56.86) | **77.8** (77.78, 77.81, 77.92) |
| ATRNet-STAR | brightness rule | **35.7** (35.23, 35.03, 36.85) | **56.5** (56.68, 56.69, 56.21) | **77.4** (77.27, 77.52, 77.50) |
| ATRNet-STAR | SARMAE | **33.2** (32.22, 33.47, 33.90) | **56.1** (55.92, 56.73, 55.72) | **77.2** (77.46, 76.80, 77.30) |
| ATRNet-STAR | DINOSAR map | **35.7** (35.41, 35.59, 35.97) | **56.4** (56.52, 56.61, 56.16) | **77.0** (76.90, 77.04, 77.00) |

**ATRNet-STAR test (overall accuracy, %), fine-tuned: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 26.1 vs 23.3 (+2.8); +4.04, +1.78, +2.76; 3/3 **SOLID** | 48.7 vs 46.6 (+2.1); +3.58, +1.43, +1.49; 3/3 *likely* | 73.9 vs 73.5 (+0.4); +1.13, +0.15, -0.03; 2/3 |
| SARDet-100K | SARMAE | 23.4 vs 23.3 (+0.1); +0.03, -0.56, +1.03; 2/3 | 47.2 vs 46.6 (+0.6); +1.16, +0.01, +0.66; 3/3 | 73.3 vs 73.5 (-0.2); +0.90, -0.21, -1.19; 1/3 |
| SARDet-100K | DINOSAR map | 25.8 vs 23.3 (+2.5); +1.54, +1.63, +4.48; 3/3 *likely* | 48.8 vs 46.6 (+2.2); +3.23, +1.48, +2.00; 3/3 *likely* | 73.6 vs 73.5 (+0.1); +1.72, -1.10, -0.18; 1/3 |
| FAIR-CSAR | brightness rule | 25.9 vs 24.1 (+1.8); +1.53, +1.78, +2.20; 3/3 *likely* | 47.8 vs 47.4 (+0.4); +0.66, +0.45, +0.09; 3/3 | 73.9 vs 74.4 (-0.5); -0.46, -0.62, -0.40; 0/3 |
| FAIR-CSAR | SARMAE | 25.4 vs 24.1 (+1.3); +1.39, +1.10, +1.48; 3/3 | 47.9 vs 47.4 (+0.5); +2.00, -0.11, -0.22; 1/3 | 73.7 vs 74.4 (-0.7); -0.91, -0.65, -0.52; 0/3 |
| FAIR-CSAR | DINOSAR map | 26.7 vs 24.1 (+2.6); +2.39, +3.17, +2.10; 3/3 **SOLID** | 47.7 vs 47.4 (+0.3); +1.77, +0.65, -1.56; 2/3 | 73.9 vs 74.4 (-0.5); -0.29, -0.32, -0.93; 0/3 |
| ATRNet-STAR | brightness rule | 35.7 vs 34.7 (+1.0); +0.61, +0.84, +1.56; 3/3 | 56.5 vs 56.7 (-0.2); +0.59, -0.56, -0.65; 1/3 | 77.4 vs 77.8 (-0.4); -0.51, -0.29, -0.42; 0/3 |
| ATRNet-STAR | SARMAE | 33.2 vs 34.7 (-1.5); -2.40, -0.72, -1.39; 0/3 *likely* | 56.1 vs 56.7 (-0.6); -0.17, -0.52, -1.14; 0/3 | 77.2 vs 77.8 (-0.6); -0.32, -1.01, -0.62; 0/3 |
| ATRNet-STAR | DINOSAR map | 35.7 vs 34.7 (+1.0); +0.79, +1.40, +0.68; 3/3 | 56.4 vs 56.7 (-0.3); +0.43, -0.64, -0.70; 1/3 | 77.0 vs 77.8 (-0.8); -0.88, -0.77, -0.92; 0/3 |

**ATRNet-STAR test (overall accuracy, %), fine-tuned: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 23.3 vs 20.7 (+2.6); +2.15, +2.58, +2.94; 3/3 | 46.6 vs 43.2 (+3.4); +2.71, +4.25, +3.07; 3/3 | 73.5 vs 72.0 (+1.5); +0.19, +1.82, +2.45; 3/3 |
| SARDet-100K | brightness rule | 26.1 vs 20.7 (+5.4); +6.19, +4.36, +5.70; 3/3 | 48.7 vs 43.2 (+5.5); +6.29, +5.68, +4.56; 3/3 | 73.9 vs 72.0 (+1.9); +1.32, +1.97, +2.42; 3/3 |
| SARDet-100K | SARMAE | 23.4 vs 20.7 (+2.7); +2.18, +2.02, +3.97; 3/3 | 47.2 vs 43.2 (+4.0); +3.87, +4.26, +3.73; 3/3 | 73.3 vs 72.0 (+1.3); +1.09, +1.61, +1.26; 3/3 |
| SARDet-100K | DINOSAR map | 25.8 vs 20.7 (+5.1); +3.69, +4.21, +7.42; 3/3 | 48.8 vs 43.2 (+5.6); +5.94, +5.73, +5.07; 3/3 | 73.6 vs 72.0 (+1.6); +1.91, +0.72, +2.27; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 24.1 vs 20.7 (+3.4); +3.41, +2.57, +4.23; 3/3 | 47.4 vs 43.2 (+4.2); +3.67, +3.89, +4.94; 3/3 | 74.4 vs 72.0 (+2.4); +2.12, +2.52, +2.67; 3/3 |
| FAIR-CSAR | brightness rule | 25.9 vs 20.7 (+5.2); +4.94, +4.35, +6.43; 3/3 | 47.8 vs 43.2 (+4.6); +4.33, +4.34, +5.03; 3/3 | 73.9 vs 72.0 (+1.9); +1.66, +1.90, +2.27; 3/3 |
| FAIR-CSAR | SARMAE | 25.4 vs 20.7 (+4.7); +4.80, +3.67, +5.71; 3/3 | 47.9 vs 43.2 (+4.7); +5.67, +3.78, +4.72; 3/3 | 73.7 vs 72.0 (+1.7); +1.21, +1.87, +2.15; 3/3 |
| FAIR-CSAR | DINOSAR map | 26.7 vs 20.7 (+6.0); +5.80, +5.74, +6.33; 3/3 | 47.7 vs 43.2 (+4.5); +5.44, +4.54, +3.38; 3/3 | 73.9 vs 72.0 (+1.9); +1.83, +2.20, +1.74; 3/3 |
| ATRNet-STAR | random crops (plain DINO) | 34.7 vs 20.7 (+14.0); +13.57, +13.33, +15.10; 3/3 | 56.7 vs 43.2 (+13.5); +12.82, +13.87, +13.89; 3/3 | 77.8 vs 72.0 (+5.8); +5.68, +5.52, +6.31; 3/3 |
| ATRNet-STAR | brightness rule | 35.7 vs 20.7 (+15.0); +14.18, +14.17, +16.66; 3/3 | 56.5 vs 43.2 (+13.3); +13.41, +13.31, +13.24; 3/3 | 77.4 vs 72.0 (+5.4); +5.17, +5.23, +5.89; 3/3 |
| ATRNet-STAR | SARMAE | 33.2 vs 20.7 (+12.5); +11.17, +12.61, +13.71; 3/3 | 56.1 vs 43.2 (+12.9); +12.65, +13.35, +12.75; 3/3 | 77.2 vs 72.0 (+5.2); +5.36, +4.51, +5.69; 3/3 |
| ATRNet-STAR | DINOSAR map | 35.7 vs 20.7 (+15.0); +14.36, +14.73, +15.78; 3/3 | 56.4 vs 43.2 (+13.2); +13.25, +13.23, +13.19; 3/3 | 77.0 vs 72.0 (+5.0); +4.80, +4.75, +5.39; 3/3 |

### SARDet-100K chip test, fine-tuned

**SARDet-100K chip test (mean per-class accuracy, %), fine-tuned.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **81.0** (82.87, 80.48, 79.56) | **91.4** (92.54, 91.50, 90.24) | **96.5** (96.25, 97.64, 95.63) |
| SARDet-100K | random crops (plain DINO) | **82.8** (84.14, 85.35, 78.84) | **92.6** (93.72, 93.16, 90.79) | **97.1** (96.51, 98.13, 96.75) |
| SARDet-100K | brightness rule | **83.3** (85.87, 83.26, 80.86) | **92.2** (93.64, 92.29, 90.58) | **97.1** (96.74, 97.82, 96.80) |
| SARDet-100K | SARMAE | **82.0** (85.37, 80.66, 80.07) | **92.6** (93.53, 93.81, 90.34) | **97.0** (96.06, 98.14, 96.85) |
| SARDet-100K | DINOSAR map | **82.2** (85.24, 82.07, 79.17) | **91.3** (91.75, 92.61, 89.44) | **97.0** (96.39, 97.95, 96.60) |
| FAIR-CSAR | random crops (plain DINO) | **80.7** (84.65, 78.45, 79.07) | **91.8** (92.63, 92.85, 89.89) | **96.9** (95.84, 98.30, 96.62) |
| FAIR-CSAR | brightness rule | **81.9** (84.54, 83.12, 77.90) | **91.9** (91.69, 93.40, 90.47) | **96.7** (95.33, 97.75, 97.01) |
| FAIR-CSAR | SARMAE | **81.0** (80.91, 82.28, 79.87) | **91.4** (91.84, 92.06, 90.39) | **96.9** (96.63, 97.85, 96.16) |
| FAIR-CSAR | DINOSAR map | **80.8** (84.84, 78.74, 78.67) | **91.5** (91.55, 91.90, 90.98) | **96.4** (95.16, 97.67, 96.46) |
| ATRNet-STAR | random crops (plain DINO) | **80.9** (85.02, 79.54, 78.18) | **90.9** (91.57, 92.04, 88.96) | **97.3** (96.54, 98.11, 97.23) |
| ATRNet-STAR | brightness rule | **81.2** (83.73, 79.96, 80.04) | **90.5** (91.61, 91.44, 88.57) | **97.1** (96.01, 97.99, 97.22) |
| ATRNet-STAR | SARMAE | **80.6** (84.37, 79.33, 78.05) | **91.2** (91.81, 93.29, 88.48) | **96.9** (96.45, 97.91, 96.27) |
| ATRNet-STAR | DINOSAR map | **82.1** (84.07, 83.37, 78.92) | **90.5** (91.65, 92.05, 87.86) | **97.0** (96.66, 97.65, 96.74) |

**SARDet-100K chip test (mean per-class accuracy, %), fine-tuned: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 83.3 vs 82.8 (+0.5); +1.73, -2.09, +2.02; 2/3 | 92.2 vs 92.6 (-0.4); -0.08, -0.87, -0.21; 0/3 | 97.1 vs 97.1 (+0.0); +0.23, -0.31, +0.05; 2/3 |
| SARDet-100K | SARMAE | 82.0 vs 82.8 (-0.8); +1.23, -4.69, +1.23; 2/3 | 92.6 vs 92.6 (+0.0); -0.19, +0.65, -0.45; 1/3 | 97.0 vs 97.1 (-0.1); -0.45, +0.01, +0.10; 2/3 |
| SARDet-100K | DINOSAR map | 82.2 vs 82.8 (-0.6); +1.10, -3.28, +0.33; 2/3 | 91.3 vs 92.6 (-1.3); -1.97, -0.55, -1.35; 0/3 | 97.0 vs 97.1 (-0.1); -0.12, -0.18, -0.15; 0/3 |
| FAIR-CSAR | brightness rule | 81.9 vs 80.7 (+1.2); -0.11, +4.67, -1.17; 1/3 | 91.9 vs 91.8 (+0.1); -0.94, +0.55, +0.58; 2/3 | 96.7 vs 96.9 (-0.2); -0.51, -0.55, +0.39; 1/3 |
| FAIR-CSAR | SARMAE | 81.0 vs 80.7 (+0.3); -3.74, +3.83, +0.80; 2/3 | 91.4 vs 91.8 (-0.4); -0.79, -0.79, +0.50; 1/3 | 96.9 vs 96.9 (+0.0); +0.79, -0.45, -0.46; 1/3 |
| FAIR-CSAR | DINOSAR map | 80.8 vs 80.7 (+0.1); +0.19, +0.29, -0.40; 2/3 | 91.5 vs 91.8 (-0.3); -1.08, -0.95, +1.09; 1/3 | 96.4 vs 96.9 (-0.5); -0.68, -0.63, -0.16; 0/3 |
| ATRNet-STAR | brightness rule | 81.2 vs 80.9 (+0.3); -1.29, +0.42, +1.86; 2/3 | 90.5 vs 90.9 (-0.4); +0.04, -0.60, -0.39; 1/3 | 97.1 vs 97.3 (-0.2); -0.53, -0.12, -0.01; 0/3 |
| ATRNet-STAR | SARMAE | 80.6 vs 80.9 (-0.3); -0.65, -0.21, -0.13; 0/3 | 91.2 vs 90.9 (+0.3); +0.24, +1.25, -0.48; 2/3 | 96.9 vs 97.3 (-0.4); -0.09, -0.20, -0.96; 0/3 |
| ATRNet-STAR | DINOSAR map | 82.1 vs 80.9 (+1.2); -0.95, +3.83, +0.74; 2/3 | 90.5 vs 90.9 (-0.4); +0.08, +0.01, -1.10; 2/3 | 97.0 vs 97.3 (-0.3); +0.12, -0.46, -0.49; 1/3 |

**SARDet-100K chip test (mean per-class accuracy, %), fine-tuned: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 82.8 vs 81.0 (+1.8); +1.27, +4.87, -0.72; 2/3 | 92.6 vs 91.4 (+1.2); +1.18, +1.66, +0.55; 3/3 | 97.1 vs 96.5 (+0.6); +0.26, +0.49, +1.12; 3/3 |
| SARDet-100K | brightness rule | 83.3 vs 81.0 (+2.3); +3.00, +2.78, +1.30; 3/3 | 92.2 vs 91.4 (+0.8); +1.10, +0.79, +0.34; 3/3 | 97.1 vs 96.5 (+0.6); +0.49, +0.18, +1.17; 3/3 |
| SARDet-100K | SARMAE | 82.0 vs 81.0 (+1.0); +2.50, +0.18, +0.51; 3/3 | 92.6 vs 91.4 (+1.2); +0.99, +2.31, +0.10; 3/3 | 97.0 vs 96.5 (+0.5); -0.19, +0.50, +1.22; 2/3 |
| SARDet-100K | DINOSAR map | 82.2 vs 81.0 (+1.2); +2.37, +1.59, -0.39; 2/3 | 91.3 vs 91.4 (-0.1); -0.79, +1.11, -0.80; 1/3 | 97.0 vs 96.5 (+0.5); +0.14, +0.31, +0.97; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 80.7 vs 81.0 (-0.3); +1.78, -2.03, -0.49; 1/3 | 91.8 vs 91.4 (+0.4); +0.09, +1.35, -0.35; 2/3 | 96.9 vs 96.5 (+0.4); -0.41, +0.66, +0.99; 2/3 |
| FAIR-CSAR | brightness rule | 81.9 vs 81.0 (+0.9); +1.67, +2.64, -1.66; 2/3 | 91.9 vs 91.4 (+0.5); -0.85, +1.90, +0.23; 2/3 | 96.7 vs 96.5 (+0.2); -0.92, +0.11, +1.38; 2/3 |
| FAIR-CSAR | SARMAE | 81.0 vs 81.0 (+0.0); -1.96, +1.80, +0.31; 2/3 | 91.4 vs 91.4 (+0.0); -0.70, +0.56, +0.15; 2/3 | 96.9 vs 96.5 (+0.4); +0.38, +0.21, +0.53; 3/3 |
| FAIR-CSAR | DINOSAR map | 80.8 vs 81.0 (-0.2); +1.97, -1.74, -0.89; 1/3 | 91.5 vs 91.4 (+0.1); -0.99, +0.40, +0.74; 2/3 | 96.4 vs 96.5 (-0.1); -1.09, +0.03, +0.83; 2/3 |
| ATRNet-STAR | random crops (plain DINO) | 80.9 vs 81.0 (-0.1); +2.15, -0.94, -1.38; 1/3 | 90.9 vs 91.4 (-0.5); -0.97, +0.54, -1.28; 1/3 | 97.3 vs 96.5 (+0.8); +0.29, +0.47, +1.60; 3/3 |
| ATRNet-STAR | brightness rule | 81.2 vs 81.0 (+0.2); +0.86, -0.52, +0.48; 2/3 | 90.5 vs 91.4 (-0.9); -0.93, -0.06, -1.67; 0/3 | 97.1 vs 96.5 (+0.6); -0.24, +0.35, +1.59; 2/3 |
| ATRNet-STAR | SARMAE | 80.6 vs 81.0 (-0.4); +1.50, -1.15, -1.51; 1/3 | 91.2 vs 91.4 (-0.2); -0.73, +1.79, -1.76; 1/3 | 96.9 vs 96.5 (+0.4); +0.20, +0.27, +0.64; 3/3 |
| ATRNet-STAR | DINOSAR map | 82.1 vs 81.0 (+1.1); +1.20, +2.89, -0.64; 2/3 | 90.5 vs 91.4 (-0.9); -0.89, +0.55, -2.38; 1/3 | 97.0 vs 96.5 (+0.5); +0.41, +0.01, +1.11; 3/3 |

### FAIR-CSAR chip test, fine-tuned

**FAIR-CSAR chip test (mean per-class accuracy, %), fine-tuned.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **24.9** (21.89, 28.02, 24.84) | **29.2** (30.48, 29.48, 27.49) | **39.6** (40.61, 39.31, 38.82) |
| SARDet-100K | random crops (plain DINO) | **26.9** (24.55, 29.61, 26.57) | **32.6** (33.27, 31.87, 32.71) | **42.3** (41.70, 39.61, 45.70) |
| SARDet-100K | brightness rule | **27.1** (25.50, 30.14, 25.71) | **32.7** (33.42, 32.04, 32.49) | **42.4** (42.68, 41.30, 43.16) |
| SARDet-100K | SARMAE | **27.5** (26.17, 30.43, 25.81) | **32.5** (30.59, 34.26, 32.65) | **41.6** (41.38, 41.12, 42.41) |
| SARDet-100K | DINOSAR map | **28.1** (25.80, 30.57, 27.78) | **32.8** (32.23, 33.01, 33.16) | **42.5** (42.87, 40.49, 44.12) |
| FAIR-CSAR | random crops (plain DINO) | **28.2** (26.58, 29.79, 28.24) | **33.5** (32.76, 35.39, 32.23) | **43.3** (43.89, 42.43, 43.47) |
| FAIR-CSAR | brightness rule | **27.8** (26.75, 30.64, 25.92) | **32.8** (32.29, 35.71, 30.43) | **41.9** (41.54, 41.17, 43.07) |
| FAIR-CSAR | SARMAE | **28.2** (25.58, 31.02, 28.12) | **32.5** (33.04, 32.94, 31.66) | **41.3** (41.76, 39.20, 42.92) |
| FAIR-CSAR | DINOSAR map | **27.8** (27.58, 29.59, 26.30) | **32.2** (32.77, 34.23, 29.71) | **41.5** (39.71, 40.65, 44.07) |
| ATRNet-STAR | random crops (plain DINO) | **29.3** (27.99, 29.48, 30.40) | **33.4** (32.84, 32.65, 34.56) | **42.1** (42.58, 40.24, 43.57) |
| ATRNet-STAR | brightness rule | **28.4** (25.16, 31.63, 28.40) | **33.6** (33.52, 34.24, 33.13) | **44.1** (42.98, 43.58, 45.77) |
| ATRNet-STAR | SARMAE | **27.7** (27.09, 28.10, 27.94) | **35.0** (34.79, 37.32, 32.84) | **44.1** (42.40, 43.14, 46.72) |
| ATRNet-STAR | DINOSAR map | **29.0** (28.60, 30.42, 27.90) | **33.0** (34.27, 32.72, 32.08) | **42.9** (43.29, 41.04, 44.33) |

**FAIR-CSAR chip test (mean per-class accuracy, %), fine-tuned: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 27.1 vs 26.9 (+0.2); +0.95, +0.53, -0.86; 2/3 | 32.7 vs 32.6 (+0.1); +0.15, +0.17, -0.22; 2/3 | 42.4 vs 42.3 (+0.1); +0.98, +1.69, -2.54; 2/3 |
| SARDet-100K | SARMAE | 27.5 vs 26.9 (+0.6); +1.62, +0.82, -0.76; 2/3 | 32.5 vs 32.6 (-0.1); -2.68, +2.39, -0.06; 1/3 | 41.6 vs 42.3 (-0.7); -0.32, +1.51, -3.29; 1/3 |
| SARDet-100K | DINOSAR map | 28.1 vs 26.9 (+1.2); +1.25, +0.96, +1.21; 3/3 | 32.8 vs 32.6 (+0.2); -1.04, +1.14, +0.45; 2/3 | 42.5 vs 42.3 (+0.2); +1.17, +0.88, -1.58; 2/3 |
| FAIR-CSAR | brightness rule | 27.8 vs 28.2 (-0.4); +0.17, +0.85, -2.32; 2/3 | 32.8 vs 33.5 (-0.7); -0.47, +0.32, -1.80; 1/3 | 41.9 vs 43.3 (-1.4); -2.35, -1.26, -0.40; 0/3 |
| FAIR-CSAR | SARMAE | 28.2 vs 28.2 (+0.0); -1.00, +1.23, -0.12; 1/3 | 32.5 vs 33.5 (-1.0); +0.28, -2.45, -0.57; 1/3 | 41.3 vs 43.3 (-2.0); -2.13, -3.23, -0.55; 0/3 |
| FAIR-CSAR | DINOSAR map | 27.8 vs 28.2 (-0.4); +1.00, -0.20, -1.94; 1/3 | 32.2 vs 33.5 (-1.3); +0.01, -1.16, -2.52; 1/3 | 41.5 vs 43.3 (-1.8); -4.18, -1.78, +0.60; 1/3 |
| ATRNet-STAR | brightness rule | 28.4 vs 29.3 (-0.9); -2.83, +2.15, -2.00; 1/3 | 33.6 vs 33.4 (+0.2); +0.68, +1.59, -1.43; 2/3 | 44.1 vs 42.1 (+2.0); +0.40, +3.34, +2.20; 3/3 |
| ATRNet-STAR | SARMAE | 27.7 vs 29.3 (-1.6); -0.90, -1.38, -2.46; 0/3 | 35.0 vs 33.4 (+1.6); +1.95, +4.67, -1.72; 2/3 | 44.1 vs 42.1 (+2.0); -0.18, +2.90, +3.15; 2/3 |
| ATRNet-STAR | DINOSAR map | 29.0 vs 29.3 (-0.3); +0.61, +0.94, -2.50; 2/3 | 33.0 vs 33.4 (-0.4); +1.43, +0.07, -2.48; 2/3 | 42.9 vs 42.1 (+0.8); +0.71, +0.80, +0.76; 3/3 |

**FAIR-CSAR chip test (mean per-class accuracy, %), fine-tuned: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 26.9 vs 24.9 (+2.0); +2.66, +1.59, +1.73; 3/3 | 32.6 vs 29.2 (+3.4); +2.79, +2.39, +5.22; 3/3 | 42.3 vs 39.6 (+2.7); +1.09, +0.30, +6.88; 3/3 |
| SARDet-100K | brightness rule | 27.1 vs 24.9 (+2.2); +3.61, +2.12, +0.87; 3/3 | 32.7 vs 29.2 (+3.5); +2.94, +2.56, +5.00; 3/3 | 42.4 vs 39.6 (+2.8); +2.07, +1.99, +4.34; 3/3 |
| SARDet-100K | SARMAE | 27.5 vs 24.9 (+2.6); +4.28, +2.41, +0.97; 3/3 | 32.5 vs 29.2 (+3.3); +0.11, +4.78, +5.16; 3/3 | 41.6 vs 39.6 (+2.0); +0.77, +1.81, +3.59; 3/3 |
| SARDet-100K | DINOSAR map | 28.1 vs 24.9 (+3.2); +3.91, +2.55, +2.94; 3/3 | 32.8 vs 29.2 (+3.6); +1.75, +3.53, +5.67; 3/3 | 42.5 vs 39.6 (+2.9); +2.26, +1.18, +5.30; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 28.2 vs 24.9 (+3.3); +4.69, +1.77, +3.40; 3/3 | 33.5 vs 29.2 (+4.3); +2.28, +5.91, +4.74; 3/3 | 43.3 vs 39.6 (+3.7); +3.28, +3.12, +4.65; 3/3 |
| FAIR-CSAR | brightness rule | 27.8 vs 24.9 (+2.9); +4.86, +2.62, +1.08; 3/3 | 32.8 vs 29.2 (+3.6); +1.81, +6.23, +2.94; 3/3 | 41.9 vs 39.6 (+2.3); +0.93, +1.86, +4.25; 3/3 |
| FAIR-CSAR | SARMAE | 28.2 vs 24.9 (+3.3); +3.69, +3.00, +3.28; 3/3 | 32.5 vs 29.2 (+3.3); +2.56, +3.46, +4.17; 3/3 | 41.3 vs 39.6 (+1.7); +1.15, -0.11, +4.10; 2/3 |
| FAIR-CSAR | DINOSAR map | 27.8 vs 24.9 (+2.9); +5.69, +1.57, +1.46; 3/3 | 32.2 vs 29.2 (+3.0); +2.29, +4.75, +2.22; 3/3 | 41.5 vs 39.6 (+1.9); -0.90, +1.34, +5.25; 2/3 |
| ATRNet-STAR | random crops (plain DINO) | 29.3 vs 24.9 (+4.4); +6.10, +1.46, +5.56; 3/3 | 33.4 vs 29.2 (+4.2); +2.36, +3.17, +7.07; 3/3 | 42.1 vs 39.6 (+2.5); +1.97, +0.93, +4.75; 3/3 |
| ATRNet-STAR | brightness rule | 28.4 vs 24.9 (+3.5); +3.27, +3.61, +3.56; 3/3 | 33.6 vs 29.2 (+4.4); +3.04, +4.76, +5.64; 3/3 | 44.1 vs 39.6 (+4.5); +2.37, +4.27, +6.95; 3/3 |
| ATRNet-STAR | SARMAE | 27.7 vs 24.9 (+2.8); +5.20, +0.08, +3.10; 3/3 | 35.0 vs 29.2 (+5.8); +4.31, +7.84, +5.35; 3/3 | 44.1 vs 39.6 (+4.5); +1.79, +3.83, +7.90; 3/3 |
| ATRNet-STAR | DINOSAR map | 29.0 vs 24.9 (+4.1); +6.71, +2.40, +3.06; 3/3 | 33.0 vs 29.2 (+3.8); +3.79, +3.24, +4.59; 3/3 | 42.9 vs 39.6 (+3.3); +2.68, +1.73, +5.51; 3/3 |

### SARDet-100K detection, fine-tuned

**SARDet-100K detection (mAP x 100), fine-tuned.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **15.7** (15.34, 15.53, 16.15) | **21.3** (20.73, 21.39, 21.79) | **28.5** (28.36, 28.50, 28.73) |
| SARDet-100K | random crops (plain DINO) | **17.6** (17.81, 16.81, 18.32) | **22.8** (22.06, 22.78, 23.58) | **29.3** (29.35, 28.83, 29.67) |
| SARDet-100K | brightness rule | **18.1** (17.87, 17.37, 18.91) | **23.3** (22.92, 23.28, 23.70) | **30.3** (30.18, 30.21, 30.45) |
| SARDet-100K | SARMAE | **18.2** (18.18, 17.64, 18.67) | **23.0** (22.83, 23.06, 22.99) | **29.8** (29.51, 30.24, 29.77) |
| SARDet-100K | DINOSAR map | **17.8** (17.90, 17.04, 18.54) | **23.2** (22.84, 23.07, 23.83) | **30.4** (30.14, 30.45, 30.54) |
| FAIR-CSAR | random crops (plain DINO) | **17.2** (17.02, 16.78, 17.89) | **22.7** (21.99, 22.75, 23.35) | **30.0** (30.09, 29.92, 30.00) |
| FAIR-CSAR | brightness rule | **17.3** (16.91, 17.10, 17.86) | **22.4** (21.98, 22.71, 22.50) | **30.2** (30.23, 30.11, 30.38) |
| FAIR-CSAR | SARMAE | **17.6** (17.61, 17.23, 17.97) | **22.6** (22.05, 22.64, 23.18) | **29.9** (29.52, 30.16, 30.12) |
| FAIR-CSAR | DINOSAR map | **17.4** (17.31, 16.67, 18.28) | **22.8** (22.19, 22.81, 23.39) | **29.8** (29.61, 29.96, 29.94) |
| ATRNet-STAR | random crops (plain DINO) | not run | not run | not run |
| ATRNet-STAR | brightness rule | not run | not run | not run |
| ATRNet-STAR | SARMAE | not run | not run | not run |
| ATRNet-STAR | DINOSAR map | not run | not run | not run |

**SARDet-100K detection (mAP x 100), fine-tuned: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 18.1 vs 17.6 (+0.5); +0.06, +0.56, +0.59; 3/3 | 23.3 vs 22.8 (+0.5); +0.86, +0.50, +0.12; 3/3 | 30.3 vs 29.3 (+1.0); +0.83, +1.38, +0.78; 3/3 *likely* |
| SARDet-100K | SARMAE | 18.2 vs 17.6 (+0.6); +0.37, +0.83, +0.35; 3/3 *likely* | 23.0 vs 22.8 (+0.2); +0.77, +0.28, -0.59; 2/3 | 29.8 vs 29.3 (+0.5); +0.16, +1.41, +0.10; 3/3 |
| SARDet-100K | DINOSAR map | 17.8 vs 17.6 (+0.2); +0.09, +0.23, +0.22; 3/3 | 23.2 vs 22.8 (+0.4); +0.78, +0.29, +0.25; 3/3 | 30.4 vs 29.3 (+1.1); +0.79, +1.62, +0.87; 3/3 *likely* |
| FAIR-CSAR | brightness rule | 17.3 vs 17.2 (+0.1); -0.11, +0.32, -0.03; 1/3 | 22.4 vs 22.7 (-0.3); -0.01, -0.04, -0.85; 0/3 | 30.2 vs 30.0 (+0.2); +0.14, +0.19, +0.38; 3/3 |
| FAIR-CSAR | SARMAE | 17.6 vs 17.2 (+0.4); +0.59, +0.45, +0.08; 3/3 | 22.6 vs 22.7 (-0.1); +0.06, -0.11, -0.17; 1/3 | 29.9 vs 30.0 (-0.1); -0.57, +0.24, +0.12; 2/3 |
| FAIR-CSAR | DINOSAR map | 17.4 vs 17.2 (+0.2); +0.29, -0.11, +0.39; 2/3 | 22.8 vs 22.7 (+0.1); +0.20, +0.06, +0.04; 3/3 | 29.8 vs 30.0 (-0.2); -0.48, +0.04, -0.06; 1/3 |
| ATRNet-STAR | brightness rule | not run | not run | not run |
| ATRNet-STAR | SARMAE | not run | not run | not run |
| ATRNet-STAR | DINOSAR map | not run | not run | not run |

**SARDet-100K detection (mAP x 100), fine-tuned: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 17.6 vs 15.7 (+1.9); +2.47, +1.28, +2.17; 3/3 | 22.8 vs 21.3 (+1.5); +1.33, +1.39, +1.79; 3/3 | 29.3 vs 28.5 (+0.8); +0.99, +0.33, +0.94; 3/3 |
| SARDet-100K | brightness rule | 18.1 vs 15.7 (+2.4); +2.53, +1.84, +2.76; 3/3 | 23.3 vs 21.3 (+2.0); +2.19, +1.89, +1.91; 3/3 | 30.3 vs 28.5 (+1.8); +1.82, +1.71, +1.72; 3/3 |
| SARDet-100K | SARMAE | 18.2 vs 15.7 (+2.5); +2.84, +2.11, +2.52; 3/3 | 23.0 vs 21.3 (+1.7); +2.10, +1.67, +1.20; 3/3 | 29.8 vs 28.5 (+1.3); +1.15, +1.74, +1.04; 3/3 |
| SARDet-100K | DINOSAR map | 17.8 vs 15.7 (+2.1); +2.56, +1.51, +2.39; 3/3 | 23.2 vs 21.3 (+1.9); +2.11, +1.68, +2.04; 3/3 | 30.4 vs 28.5 (+1.9); +1.78, +1.95, +1.81; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 17.2 vs 15.7 (+1.5); +1.68, +1.25, +1.74; 3/3 | 22.7 vs 21.3 (+1.4); +1.26, +1.36, +1.56; 3/3 | 30.0 vs 28.5 (+1.5); +1.73, +1.42, +1.27; 3/3 |
| FAIR-CSAR | brightness rule | 17.3 vs 15.7 (+1.6); +1.57, +1.57, +1.71; 3/3 | 22.4 vs 21.3 (+1.1); +1.25, +1.32, +0.71; 3/3 | 30.2 vs 28.5 (+1.7); +1.87, +1.61, +1.65; 3/3 |
| FAIR-CSAR | SARMAE | 17.6 vs 15.7 (+1.9); +2.27, +1.70, +1.82; 3/3 | 22.6 vs 21.3 (+1.3); +1.32, +1.25, +1.39; 3/3 | 29.9 vs 28.5 (+1.4); +1.16, +1.66, +1.39; 3/3 |
| FAIR-CSAR | DINOSAR map | 17.4 vs 15.7 (+1.7); +1.97, +1.14, +2.13; 3/3 | 22.8 vs 21.3 (+1.5); +1.46, +1.42, +1.60; 3/3 | 29.8 vs 28.5 (+1.3); +1.25, +1.46, +1.21; 3/3 |
| ATRNet-STAR | random crops (plain DINO) | not run | not run | not run |
| ATRNet-STAR | brightness rule | not run | not run | not run |
| ATRNet-STAR | SARMAE | not run | not run | not run |
| ATRNet-STAR | DINOSAR map | not run | not run | not run |

### ATRNet-STAR test, frozen probe

**ATRNet-STAR test (overall accuracy, %), frozen probe.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **10.1** (9.70, 9.42, 11.05) | **13.9** (14.01, 13.98, 13.77) | **19.2** (19.41, 18.96, 19.28) |
| SARDet-100K | random crops (plain DINO) | **16.2** (16.77, 15.76, 16.16) | **23.5** (23.48, 23.78, 23.19) | **33.7** (33.63, 33.11, 34.34) |
| SARDet-100K | brightness rule | **19.3** (20.07, 18.91, 18.97) | **28.6** (28.81, 28.51, 28.39) | **39.1** (38.76, 38.89, 39.67) |
| SARDet-100K | SARMAE | **16.5** (17.06, 15.37, 17.16) | **24.7** (24.89, 24.29, 24.84) | **34.5** (34.09, 33.45, 35.83) |
| SARDet-100K | DINOSAR map | **19.9** (20.11, 19.52, 20.10) | **29.3** (29.01, 29.51, 29.40) | **39.6** (39.13, 39.58, 40.17) |
| FAIR-CSAR | random crops (plain DINO) | **17.6** (17.82, 17.15, 17.71) | **25.9** (26.57, 26.36, 24.79) | **36.2** (36.80, 35.75, 35.90) |
| FAIR-CSAR | brightness rule | **19.8** (19.83, 19.65, 19.85) | **28.9** (28.82, 29.23, 28.64) | **39.5** (40.16, 38.76, 39.66) |
| FAIR-CSAR | SARMAE | **18.7** (19.43, 18.70, 18.12) | **27.2** (28.00, 27.30, 26.23) | **37.7** (38.16, 37.12, 37.88) |
| FAIR-CSAR | DINOSAR map | **19.4** (19.55, 19.72, 19.05) | **29.0** (28.69, 29.74, 28.64) | **39.6** (39.25, 39.81, 39.62) |
| ATRNet-STAR | random crops (plain DINO) | **30.3** (31.13, 29.27, 30.58) | **43.1** (43.03, 42.95, 43.18) | **56.5** (56.87, 55.65, 56.98) |
| ATRNet-STAR | brightness rule | **30.7** (31.12, 29.46, 31.38) | **43.0** (43.70, 42.60, 42.63) | **56.3** (56.25, 56.03, 56.48) |
| ATRNet-STAR | SARMAE | **29.7** (29.88, 29.05, 30.22) | **41.9** (41.89, 42.39, 41.49) | **54.7** (54.84, 54.76, 54.61) |
| ATRNet-STAR | DINOSAR map | **30.5** (30.87, 29.99, 30.70) | **42.8** (42.68, 42.75, 42.88) | **55.8** (56.46, 55.23, 55.67) |

**ATRNet-STAR test (overall accuracy, %), frozen probe: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 19.3 vs 16.2 (+3.1); +3.30, +3.15, +2.81; 3/3 **SOLID** | 28.6 vs 23.5 (+5.1); +5.32, +4.73, +5.20; 3/3 **SOLID** | 39.1 vs 33.7 (+5.4); +5.13, +5.78, +5.33; 3/3 **SOLID** |
| SARDet-100K | SARMAE | 16.5 vs 16.2 (+0.3); +0.29, -0.39, +1.00; 2/3 | 24.7 vs 23.5 (+1.2); +1.41, +0.51, +1.65; 3/3 *likely* | 34.5 vs 33.7 (+0.8); +0.47, +0.34, +1.49; 3/3 |
| SARDet-100K | DINOSAR map | 19.9 vs 16.2 (+3.7); +3.35, +3.76, +3.93; 3/3 **SOLID** | 29.3 vs 23.5 (+5.8); +5.53, +5.73, +6.21; 3/3 **SOLID** | 39.6 vs 33.7 (+5.9); +5.50, +6.47, +5.83; 3/3 **SOLID** |
| FAIR-CSAR | brightness rule | 19.8 vs 17.6 (+2.2); +2.01, +2.50, +2.15; 3/3 **SOLID** | 28.9 vs 25.9 (+3.0); +2.24, +2.87, +3.85; 3/3 **SOLID** | 39.5 vs 36.2 (+3.3); +3.36, +3.00, +3.76; 3/3 **SOLID** |
| FAIR-CSAR | SARMAE | 18.7 vs 17.6 (+1.1); +1.61, +1.55, +0.41; 3/3 *likely* | 27.2 vs 25.9 (+1.3); +1.42, +0.94, +1.45; 3/3 *likely* | 37.7 vs 36.2 (+1.5); +1.35, +1.37, +1.98; 3/3 **SOLID** |
| FAIR-CSAR | DINOSAR map | 19.4 vs 17.6 (+1.8); +1.73, +2.58, +1.34; 3/3 **SOLID** | 29.0 vs 25.9 (+3.1); +2.12, +3.37, +3.86; 3/3 **SOLID** | 39.6 vs 36.2 (+3.4); +2.45, +4.05, +3.71; 3/3 **SOLID** |
| ATRNet-STAR | brightness rule | 30.7 vs 30.3 (+0.4); -0.01, +0.19, +0.80; 2/3 | 43.0 vs 43.1 (-0.1); +0.67, -0.35, -0.55; 1/3 | 56.3 vs 56.5 (-0.2); -0.62, +0.38, -0.51; 1/3 |
| ATRNet-STAR | SARMAE | 29.7 vs 30.3 (-0.6); -1.25, -0.23, -0.35; 0/3 | 41.9 vs 43.1 (-1.2); -1.13, -0.56, -1.69; 0/3 *likely* | 54.7 vs 56.5 (-1.8); -2.03, -0.89, -2.38; 0/3 *likely* |
| ATRNet-STAR | DINOSAR map | 30.5 vs 30.3 (+0.2); -0.25, +0.71, +0.12; 2/3 | 42.8 vs 43.1 (-0.3); -0.34, -0.20, -0.30; 0/3 | 55.8 vs 56.5 (-0.7); -0.41, -0.42, -1.31; 0/3 |

**ATRNet-STAR test (overall accuracy, %), frozen probe: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 16.2 vs 10.1 (+6.1); +7.07, +6.34, +5.11; 3/3 | 23.5 vs 13.9 (+9.6); +9.48, +9.80, +9.43; 3/3 | 33.7 vs 19.2 (+14.5); +14.22, +14.15, +15.06; 3/3 |
| SARDet-100K | brightness rule | 19.3 vs 10.1 (+9.2); +10.37, +9.49, +7.92; 3/3 | 28.6 vs 13.9 (+14.7); +14.80, +14.53, +14.63; 3/3 | 39.1 vs 19.2 (+19.9); +19.35, +19.93, +20.39; 3/3 |
| SARDet-100K | SARMAE | 16.5 vs 10.1 (+6.4); +7.36, +5.95, +6.11; 3/3 | 24.7 vs 13.9 (+10.8); +10.88, +10.31, +11.07; 3/3 | 34.5 vs 19.2 (+15.3); +14.68, +14.49, +16.55; 3/3 |
| SARDet-100K | DINOSAR map | 19.9 vs 10.1 (+9.8); +10.41, +10.10, +9.04; 3/3 | 29.3 vs 13.9 (+15.4); +15.00, +15.53, +15.63; 3/3 | 39.6 vs 19.2 (+20.4); +19.72, +20.62, +20.89; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 17.6 vs 10.1 (+7.5); +8.12, +7.73, +6.66; 3/3 | 25.9 vs 13.9 (+12.0); +12.57, +12.38, +11.02; 3/3 | 36.2 vs 19.2 (+17.0); +17.39, +16.79, +16.62; 3/3 |
| FAIR-CSAR | brightness rule | 19.8 vs 10.1 (+9.7); +10.13, +10.23, +8.80; 3/3 | 28.9 vs 13.9 (+15.0); +14.81, +15.25, +14.87; 3/3 | 39.5 vs 19.2 (+20.3); +20.75, +19.80, +20.38; 3/3 |
| FAIR-CSAR | SARMAE | 18.7 vs 10.1 (+8.6); +9.73, +9.28, +7.07; 3/3 | 27.2 vs 13.9 (+13.3); +13.99, +13.32, +12.47; 3/3 | 37.7 vs 19.2 (+18.5); +18.75, +18.16, +18.60; 3/3 |
| FAIR-CSAR | DINOSAR map | 19.4 vs 10.1 (+9.3); +9.85, +10.31, +7.99; 3/3 | 29.0 vs 13.9 (+15.1); +14.68, +15.76, +14.88; 3/3 | 39.6 vs 19.2 (+20.4); +19.84, +20.85, +20.34; 3/3 |
| ATRNet-STAR | random crops (plain DINO) | 30.3 vs 10.1 (+20.2); +21.43, +19.86, +19.52; 3/3 | 43.1 vs 13.9 (+29.2); +29.02, +28.97, +29.42; 3/3 | 56.5 vs 19.2 (+37.3); +37.46, +36.69, +37.70; 3/3 |
| ATRNet-STAR | brightness rule | 30.7 vs 10.1 (+20.6); +21.42, +20.05, +20.32; 3/3 | 43.0 vs 13.9 (+29.1); +29.69, +28.62, +28.87; 3/3 | 56.3 vs 19.2 (+37.1); +36.84, +37.07, +37.20; 3/3 |
| ATRNet-STAR | SARMAE | 29.7 vs 10.1 (+19.6); +20.18, +19.63, +19.17; 3/3 | 41.9 vs 13.9 (+28.0); +27.89, +28.41, +27.73; 3/3 | 54.7 vs 19.2 (+35.5); +35.43, +35.80, +35.33; 3/3 |
| ATRNet-STAR | DINOSAR map | 30.5 vs 10.1 (+20.4); +21.18, +20.57, +19.64; 3/3 | 42.8 vs 13.9 (+28.9); +28.67, +28.77, +29.11; 3/3 | 55.8 vs 19.2 (+36.6); +37.05, +36.27, +36.39; 3/3 |

### SARDet-100K chip test, frozen probe

**SARDet-100K chip test (mean per-class accuracy, %), frozen probe.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **65.9** (66.89, 64.10, 66.78) | **75.7** (75.85, 75.84, 75.51) | **83.1** (81.84, 83.31, 84.09) |
| SARDet-100K | random crops (plain DINO) | **78.3** (81.49, 78.05, 75.41) | **87.7** (89.68, 87.58, 85.71) | **92.8** (92.10, 93.65, 92.65) |
| SARDet-100K | brightness rule | **78.1** (79.03, 77.85, 77.42) | **87.1** (86.85, 88.90, 85.49) | **92.3** (91.52, 93.51, 91.95) |
| SARDet-100K | SARMAE | **77.8** (79.24, 78.24, 76.06) | **87.4** (89.35, 87.08, 85.89) | **92.4** (91.78, 92.80, 92.67) |
| SARDet-100K | DINOSAR map | **78.1** (80.21, 78.61, 75.59) | **87.4** (88.71, 87.77, 85.64) | **92.5** (91.12, 93.93, 92.54) |
| FAIR-CSAR | random crops (plain DINO) | **74.6** (76.77, 73.49, 73.42) | **85.7** (86.50, 86.42, 84.03) | **91.4** (90.36, 92.84, 91.13) |
| FAIR-CSAR | brightness rule | **74.2** (75.33, 72.73, 74.44) | **84.0** (83.98, 85.45, 82.66) | **90.2** (88.30, 91.80, 90.46) |
| FAIR-CSAR | SARMAE | **74.7** (76.05, 73.24, 74.94) | **84.5** (84.99, 85.35, 83.10) | **90.9** (89.28, 92.09, 91.29) |
| FAIR-CSAR | DINOSAR map | **74.6** (74.94, 73.75, 75.21) | **84.4** (84.38, 84.85, 83.93) | **90.0** (89.22, 91.12, 89.53) |
| ATRNet-STAR | random crops (plain DINO) | **74.1** (77.29, 73.49, 71.62) | **84.5** (85.99, 84.41, 83.09) | **90.4** (89.31, 91.74, 90.27) |
| ATRNet-STAR | brightness rule | **73.9** (76.25, 72.98, 72.59) | **84.4** (85.56, 84.75, 82.94) | **90.4** (89.39, 91.58, 90.23) |
| ATRNet-STAR | SARMAE | **74.8** (77.58, 73.74, 73.15) | **84.7** (86.47, 84.89, 82.82) | **91.0** (90.03, 91.87, 91.17) |
| ATRNet-STAR | DINOSAR map | **73.8** (77.23, 71.31, 72.77) | **85.0** (85.96, 85.33, 83.86) | **90.6** (90.19, 91.23, 90.40) |

**SARDet-100K chip test (mean per-class accuracy, %), frozen probe: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 78.1 vs 78.3 (-0.2); -2.46, -0.19, +2.01; 1/3 | 87.1 vs 87.7 (-0.6); -2.83, +1.32, -0.21; 1/3 | 92.3 vs 92.8 (-0.5); -0.58, -0.14, -0.69; 0/3 |
| SARDet-100K | SARMAE | 77.8 vs 78.3 (-0.5); -2.25, +0.19, +0.65; 2/3 | 87.4 vs 87.7 (-0.3); -0.33, -0.51, +0.18; 1/3 | 92.4 vs 92.8 (-0.4); -0.32, -0.85, +0.03; 1/3 |
| SARDet-100K | DINOSAR map | 78.1 vs 78.3 (-0.2); -1.28, +0.57, +0.18; 2/3 | 87.4 vs 87.7 (-0.3); -0.97, +0.19, -0.07; 1/3 | 92.5 vs 92.8 (-0.3); -0.97, +0.28, -0.10; 1/3 |
| FAIR-CSAR | brightness rule | 74.2 vs 74.6 (-0.4); -1.45, -0.76, +1.02; 1/3 | 84.0 vs 85.7 (-1.7); -2.52, -0.97, -1.38; 0/3 *likely* | 90.2 vs 91.4 (-1.2); -2.06, -1.03, -0.67; 0/3 *likely* |
| FAIR-CSAR | SARMAE | 74.7 vs 74.6 (+0.1); -0.72, -0.25, +1.52; 1/3 | 84.5 vs 85.7 (-1.2); -1.51, -1.06, -0.93; 0/3 | 90.9 vs 91.4 (-0.5); -1.07, -0.75, +0.16; 1/3 |
| FAIR-CSAR | DINOSAR map | 74.6 vs 74.6 (+0.0); -1.84, +0.26, +1.79; 2/3 | 84.4 vs 85.7 (-1.3); -2.13, -1.57, -0.10; 0/3 | 90.0 vs 91.4 (-1.4); -1.14, -1.72, -1.60; 0/3 **SOLID** |
| ATRNet-STAR | brightness rule | 73.9 vs 74.1 (-0.2); -1.04, -0.51, +0.98; 1/3 | 84.4 vs 84.5 (-0.1); -0.43, +0.35, -0.15; 1/3 | 90.4 vs 90.4 (+0.0); +0.09, -0.17, -0.04; 1/3 |
| ATRNet-STAR | SARMAE | 74.8 vs 74.1 (+0.7); +0.29, +0.26, +1.53; 3/3 | 84.7 vs 84.5 (+0.2); +0.47, +0.49, -0.27; 2/3 | 91.0 vs 90.4 (+0.6); +0.72, +0.13, +0.90; 3/3 |
| ATRNet-STAR | DINOSAR map | 73.8 vs 74.1 (-0.3); -0.06, -2.17, +1.16; 1/3 | 85.0 vs 84.5 (+0.5); -0.03, +0.92, +0.77; 2/3 | 90.6 vs 90.4 (+0.2); +0.89, -0.51, +0.14; 2/3 |

**SARDet-100K chip test (mean per-class accuracy, %), frozen probe: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 78.3 vs 65.9 (+12.4); +14.60, +13.95, +8.63; 3/3 | 87.7 vs 75.7 (+12.0); +13.83, +11.75, +10.20; 3/3 | 92.8 vs 83.1 (+9.7); +10.26, +10.34, +8.56; 3/3 |
| SARDet-100K | brightness rule | 78.1 vs 65.9 (+12.2); +12.14, +13.76, +10.64; 3/3 | 87.1 vs 75.7 (+11.4); +10.99, +13.07, +9.98; 3/3 | 92.3 vs 83.1 (+9.2); +9.68, +10.20, +7.87; 3/3 |
| SARDet-100K | SARMAE | 77.8 vs 65.9 (+11.9); +12.35, +14.14, +9.28; 3/3 | 87.4 vs 75.7 (+11.7); +13.50, +11.24, +10.38; 3/3 | 92.4 vs 83.1 (+9.3); +9.94, +9.49, +8.59; 3/3 |
| SARDet-100K | DINOSAR map | 78.1 vs 65.9 (+12.2); +13.32, +14.52, +8.82; 3/3 | 87.4 vs 75.7 (+11.7); +12.86, +11.93, +10.13; 3/3 | 92.5 vs 83.1 (+9.4); +9.28, +10.62, +8.46; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 74.6 vs 65.9 (+8.7); +9.88, +9.39, +6.64; 3/3 | 85.7 vs 75.7 (+10.0); +10.65, +10.58, +8.52; 3/3 | 91.4 vs 83.1 (+8.3); +8.52, +9.53, +7.04; 3/3 |
| FAIR-CSAR | brightness rule | 74.2 vs 65.9 (+8.3); +8.44, +8.63, +7.66; 3/3 | 84.0 vs 75.7 (+8.3); +8.13, +9.61, +7.15; 3/3 | 90.2 vs 83.1 (+7.1); +6.46, +8.50, +6.37; 3/3 |
| FAIR-CSAR | SARMAE | 74.7 vs 65.9 (+8.8); +9.16, +9.14, +8.16; 3/3 | 84.5 vs 75.7 (+8.8); +9.14, +9.52, +7.59; 3/3 | 90.9 vs 83.1 (+7.8); +7.44, +8.78, +7.21; 3/3 |
| FAIR-CSAR | DINOSAR map | 74.6 vs 65.9 (+8.7); +8.04, +9.65, +8.43; 3/3 | 84.4 vs 75.7 (+8.7); +8.52, +9.01, +8.42; 3/3 | 90.0 vs 83.1 (+6.9); +7.38, +7.81, +5.44; 3/3 |
| ATRNet-STAR | random crops (plain DINO) | 74.1 vs 65.9 (+8.2); +10.40, +9.39, +4.84; 3/3 | 84.5 vs 75.7 (+8.8); +10.14, +8.57, +7.58; 3/3 | 90.4 vs 83.1 (+7.3); +7.47, +8.44, +6.18; 3/3 |
| ATRNet-STAR | brightness rule | 73.9 vs 65.9 (+8.0); +9.36, +8.88, +5.82; 3/3 | 84.4 vs 75.7 (+8.7); +9.71, +8.92, +7.43; 3/3 | 90.4 vs 83.1 (+7.3); +7.55, +8.27, +6.14; 3/3 |
| ATRNet-STAR | SARMAE | 74.8 vs 65.9 (+8.9); +10.69, +9.64, +6.37; 3/3 | 84.7 vs 75.7 (+9.0); +10.61, +9.06, +7.31; 3/3 | 91.0 vs 83.1 (+7.9); +8.19, +8.56, +7.08; 3/3 |
| ATRNet-STAR | DINOSAR map | 73.8 vs 65.9 (+7.9); +10.34, +7.21, +6.00; 3/3 | 85.0 vs 75.7 (+9.3); +10.11, +9.49, +8.35; 3/3 | 90.6 vs 83.1 (+7.5); +8.35, +7.92, +6.32; 3/3 |

### FAIR-CSAR chip test, frozen probe

**FAIR-CSAR chip test (mean per-class accuracy, %), frozen probe.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | **18.0** (17.52, 19.18, 17.26) | **20.6** (22.00, 21.12, 18.82) | **26.6** (28.23, 25.55, 26.08) |
| SARDet-100K | random crops (plain DINO) | **24.4** (22.42, 26.43, 24.43) | **26.8** (26.34, 25.94, 27.98) | **33.7** (33.86, 32.65, 34.73) |
| SARDet-100K | brightness rule | **24.0** (23.50, 26.33, 22.31) | **26.6** (26.94, 28.57, 24.36) | **34.0** (33.62, 33.11, 35.37) |
| SARDet-100K | SARMAE | **23.4** (21.70, 24.07, 24.46) | **26.8** (27.00, 27.04, 26.25) | **33.4** (33.84, 31.68, 34.55) |
| SARDet-100K | DINOSAR map | **22.9** (20.45, 24.98, 23.27) | **26.5** (26.88, 27.53, 25.15) | **34.1** (34.25, 32.25, 35.73) |
| FAIR-CSAR | random crops (plain DINO) | **24.5** (23.53, 27.72, 22.23) | **27.2** (27.43, 29.15, 25.04) | **34.4** (33.88, 33.22, 36.05) |
| FAIR-CSAR | brightness rule | **23.6** (21.53, 26.68, 22.55) | **26.5** (26.46, 27.79, 25.32) | **32.5** (31.99, 32.73, 32.72) |
| FAIR-CSAR | SARMAE | **23.1** (21.18, 26.45, 21.57) | **26.6** (27.75, 27.02, 25.10) | **33.3** (32.19, 32.70, 35.00) |
| FAIR-CSAR | DINOSAR map | **23.3** (23.33, 23.99, 22.60) | **27.0** (28.05, 28.28, 24.55) | **33.2** (33.13, 32.92, 33.63) |
| ATRNet-STAR | random crops (plain DINO) | **23.8** (22.67, 25.02, 23.59) | **26.3** (27.59, 25.74, 25.55) | **35.0** (34.52, 33.62, 37.01) |
| ATRNet-STAR | brightness rule | **22.7** (21.48, 22.37, 24.19) | **26.6** (26.77, 26.39, 26.67) | **33.6** (35.33, 31.41, 34.20) |
| ATRNet-STAR | SARMAE | **23.2** (21.46, 25.17, 23.11) | **27.1** (27.23, 27.72, 26.23) | **35.1** (35.79, 33.66, 35.99) |
| ATRNet-STAR | DINOSAR map | **23.4** (20.99, 25.79, 23.29) | **27.6** (28.49, 27.48, 26.68) | **33.8** (33.52, 32.29, 35.69) |

**FAIR-CSAR chip test (mean per-class accuracy, %), frozen probe: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.

| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 24.0 vs 24.4 (-0.4); +1.08, -0.10, -2.12; 1/3 | 26.6 vs 26.8 (-0.2); +0.60, +2.63, -3.63; 2/3 | 34.0 vs 33.7 (+0.3); -0.25, +0.46, +0.64; 2/3 |
| SARDet-100K | SARMAE | 23.4 vs 24.4 (-1.0); -0.72, -2.36, +0.03; 1/3 | 26.8 vs 26.8 (+0.0); +0.65, +1.10, -1.74; 2/3 | 33.4 vs 33.7 (-0.3); -0.02, -0.97, -0.18; 0/3 |
| SARDet-100K | DINOSAR map | 22.9 vs 24.4 (-1.5); -1.97, -1.45, -1.16; 0/3 | 26.5 vs 26.8 (-0.3); +0.54, +1.59, -2.83; 2/3 | 34.1 vs 33.7 (+0.4); +0.39, -0.40, +1.00; 2/3 |
| FAIR-CSAR | brightness rule | 23.6 vs 24.5 (-0.9); -2.00, -1.04, +0.31; 1/3 | 26.5 vs 27.2 (-0.7); -0.96, -1.36, +0.28; 1/3 | 32.5 vs 34.4 (-1.9); -1.89, -0.49, -3.34; 0/3 *likely* |
| FAIR-CSAR | SARMAE | 23.1 vs 24.5 (-1.4); -2.35, -1.27, -0.67; 0/3 | 26.6 vs 27.2 (-0.6); +0.32, -2.14, +0.06; 2/3 | 33.3 vs 34.4 (-1.1); -1.69, -0.53, -1.06; 0/3 |
| FAIR-CSAR | DINOSAR map | 23.3 vs 24.5 (-1.2); -0.20, -3.73, +0.37; 1/3 | 27.0 vs 27.2 (-0.2); +0.62, -0.87, -0.49; 1/3 | 33.2 vs 34.4 (-1.2); -0.75, -0.30, -2.42; 0/3 |
| ATRNet-STAR | brightness rule | 22.7 vs 23.8 (-1.1); -1.19, -2.65, +0.61; 1/3 | 26.6 vs 26.3 (+0.3); -0.82, +0.65, +1.12; 2/3 | 33.6 vs 35.0 (-1.4); +0.81, -2.20, -2.81; 1/3 |
| ATRNet-STAR | SARMAE | 23.2 vs 23.8 (-0.6); -1.21, +0.15, -0.47; 1/3 | 27.1 vs 26.3 (+0.8); -0.36, +1.98, +0.68; 2/3 | 35.1 vs 35.0 (+0.1); +1.27, +0.05, -1.02; 2/3 |
| ATRNet-STAR | DINOSAR map | 23.4 vs 23.8 (-0.4); -1.68, +0.78, -0.29; 1/3 | 27.6 vs 26.3 (+1.3); +0.91, +1.74, +1.13; 3/3 | 33.8 vs 35.0 (-1.2); -1.00, -1.33, -1.32; 0/3 |

**FAIR-CSAR chip test (mean per-class accuracy, %), frozen probe: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which SSL is higher.

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 24.4 vs 18.0 (+6.4); +4.91, +7.25, +7.17; 3/3 | 26.8 vs 20.6 (+6.2); +4.34, +4.82, +9.16; 3/3 | 33.7 vs 26.6 (+7.1); +5.63, +7.10, +8.65; 3/3 |
| SARDet-100K | brightness rule | 24.0 vs 18.0 (+6.0); +5.99, +7.15, +5.05; 3/3 | 26.6 vs 20.6 (+6.0); +4.94, +7.45, +5.54; 3/3 | 34.0 vs 26.6 (+7.4); +5.38, +7.56, +9.29; 3/3 |
| SARDet-100K | SARMAE | 23.4 vs 18.0 (+5.4); +4.19, +4.89, +7.20; 3/3 | 26.8 vs 20.6 (+6.2); +4.99, +5.92, +7.43; 3/3 | 33.4 vs 26.6 (+6.8); +5.61, +6.13, +8.47; 3/3 |
| SARDet-100K | DINOSAR map | 22.9 vs 18.0 (+4.9); +2.94, +5.80, +6.01; 3/3 | 26.5 vs 20.6 (+5.9); +4.88, +6.40, +6.33; 3/3 | 34.1 vs 26.6 (+7.5); +6.01, +6.70, +9.65; 3/3 |
| FAIR-CSAR | random crops (plain DINO) | 24.5 vs 18.0 (+6.5); +6.02, +8.54, +4.97; 3/3 | 27.2 vs 20.6 (+6.6); +5.42, +8.03, +6.22; 3/3 | 34.4 vs 26.6 (+7.8); +5.64, +7.67, +9.97; 3/3 |
| FAIR-CSAR | brightness rule | 23.6 vs 18.0 (+5.6); +4.01, +7.50, +5.29; 3/3 | 26.5 vs 20.6 (+5.9); +4.46, +6.67, +6.50; 3/3 | 32.5 vs 26.6 (+5.9); +3.76, +7.18, +6.64; 3/3 |
| FAIR-CSAR | SARMAE | 23.1 vs 18.0 (+5.1); +3.66, +7.27, +4.31; 3/3 | 26.6 vs 20.6 (+6.0); +5.74, +5.89, +6.28; 3/3 | 33.3 vs 26.6 (+6.7); +3.96, +7.15, +8.92; 3/3 |
| FAIR-CSAR | DINOSAR map | 23.3 vs 18.0 (+5.3); +5.82, +4.81, +5.34; 3/3 | 27.0 vs 20.6 (+6.4); +6.05, +7.16, +5.73; 3/3 | 33.2 vs 26.6 (+6.6); +4.89, +7.37, +7.56; 3/3 |
| ATRNet-STAR | random crops (plain DINO) | 23.8 vs 18.0 (+5.8); +5.16, +5.84, +6.33; 3/3 | 26.3 vs 20.6 (+5.7); +5.58, +4.61, +6.73; 3/3 | 35.0 vs 26.6 (+8.4); +6.29, +8.07, +10.93; 3/3 |
| ATRNet-STAR | brightness rule | 22.7 vs 18.0 (+4.7); +3.96, +3.19, +6.93; 3/3 | 26.6 vs 20.6 (+6.0); +4.76, +5.27, +7.85; 3/3 | 33.6 vs 26.6 (+7.0); +7.10, +5.87, +8.12; 3/3 |
| ATRNet-STAR | SARMAE | 23.2 vs 18.0 (+5.2); +3.95, +5.99, +5.85; 3/3 | 27.1 vs 20.6 (+6.5); +5.22, +6.59, +7.41; 3/3 | 35.1 vs 26.6 (+8.5); +7.56, +8.12, +9.91; 3/3 |
| ATRNet-STAR | DINOSAR map | 23.4 vs 18.0 (+5.4); +3.48, +6.61, +6.03; 3/3 | 27.6 vs 20.6 (+7.0); +6.49, +6.35, +7.86; 3/3 | 33.8 vs 26.6 (+7.2); +5.28, +6.74, +9.61; 3/3 |

## 8. Two extra views built from the same numbers

### 8a. Does a bigger drop in plain-background crops go with a bigger gain? (descriptive)

ATRNet-STAR test. "Drop" = share of small training crops that show plain background with random crops minus the share with the finder (`CropPlacement/outputs/measure/*.json`). Frozen gain = mean paired difference finder minus random crops, averaged over the 3 label amounts. Fine-tuned gain = mean paired difference at 1 % labels.

| SSL images | Finder | Plain-background small crops: random -> finder (%) | Drop (points) | Object-in-center small crops: random -> finder (%) | Frozen gain (points) | Fine-tuned gain at 1 % labels (points, x/3) |
|---|---|---|---|---|---|---|
| SARDet-100K | brightness rule | 40.7 -> 7.3 | 33.4 | 4.5 -> 15.4 | +4.53 | +2.86 (3/3) |
| SARDet-100K | SARMAE | 40.7 -> 27.2 | 13.4 | 4.5 -> 9.5 | +0.75 | +0.17 (2/3) |
| SARDet-100K | DINOSAR map | 40.7 -> 8.3 | 32.3 | 4.5 -> 14.4 | +5.15 | +2.55 (3/3) |
| FAIR-CSAR | brightness rule | 34.7 -> 16.4 | 18.3 | 2.5 -> 4.9 | +2.86 | +1.84 (3/3) |
| FAIR-CSAR | SARMAE | 34.7 -> 29.7 | 5.0 | 2.5 -> 2.9 | +1.34 | +1.32 (3/3) |
| FAIR-CSAR | DINOSAR map | 34.7 -> 16.5 | 18.2 | 2.5 -> 4.8 | +2.80 | +2.55 (3/3) |
| ATRNet-STAR | brightness rule | 12.3 -> 3.8 | 8.5 | 40.4 -> 63.8 | +0.00 | +1.00 (3/3) |
| ATRNet-STAR | SARMAE | 12.3 -> 11.6 | 0.7 | 40.4 -> 49.9 | -1.17 | -1.50 (0/3) |
| ATRNet-STAR | DINOSAR map | 12.3 -> 6.5 | 5.8 | 40.4 -> 54.0 | -0.27 | +0.96 (3/3) |

- **MEASURED.** Spearman rank correlation between the drop and the frozen gain over the 9 rows: 0.88 (nominal p = 0.0016); between the drop and the fine-tuned 1 % gain: 0.80 (nominal p = 0.010). Over the 6 scene-pool rows only (cross-dataset), drop vs frozen gain: 0.89 (nominal p = 0.019).
- **INFERRED, with strong caveats.** The 9 rows are not 9 independent experiments: there are 3 pools, the finders of a pool share one control, and the ATRNet-STAR rows are same-dataset SSL while the other 6 are cross-dataset. So the pattern is compatible with the wasted-crops idea but also with "placement helps only when SSL images are scenes and the test is object chips". The "object in the center" share does NOT track the gain (ATRNet-STAR has the largest rise and no gain). The FAIR-CSAR "plain background" numbers lean on incomplete labels (12,737 of 19,036 tiles have no labeled object), as the measure file itself warns.

### 8b. Frozen probe vs fine-tuning of the same models (ATRNet-STAR test)

| Model | Frozen probe 1 / 3 / 10 % labels | Fine-tuned 1 / 3 / 10 % labels |
|---|---|---|
| No SSL (ImageNet start) | 10.1 / 13.9 / 19.2 | 20.7 / 43.2 / 72.0 |
| SSL on SARDet-100K, random crops (plain DINO) | 16.2 / 23.5 / 33.7 | 23.3 / 46.6 / 73.5 |
| SSL on SARDet-100K, brightness rule | 19.3 / 28.6 / 39.1 | 26.1 / 48.7 / 73.9 |
| SSL on SARDet-100K, DINOSAR map | 19.9 / 29.3 / 39.6 | 25.8 / 48.8 / 73.6 |
| SSL on FAIR-CSAR, random crops (plain DINO) | 17.6 / 25.9 / 36.2 | 24.1 / 47.4 / 74.4 |
| SSL on FAIR-CSAR, brightness rule | 19.8 / 28.9 / 39.5 | 25.9 / 47.8 / 73.9 |
| SSL on FAIR-CSAR, DINOSAR map | 19.4 / 29.0 / 39.6 | 26.7 / 47.7 / 73.9 |
| SSL on ATRNet-STAR, random crops (plain DINO) | 30.3 / 43.1 / 56.5 | 34.7 / 56.7 / 77.8 |
| SSL on ATRNet-STAR, brightness rule | 30.7 / 43.0 / 56.3 | 35.7 / 56.5 / 77.4 |

- **MEASURED.** On the ATRNet-STAR test fine-tuning beats the frozen probe of the same model for all 13 models, all 3 label amounts and all 3 repeats (0 exceptions; on the two chip tests there are 0). With no SSL at all, fine-tuning reaches 72.0 at 10 % labels; the best cross-dataset frozen probe reaches 39.6.
- **MEASURED.** At 10 % labels the brightness rule recovers 24 % of the frozen-probe gap between SSL on SARDet-100K with random crops and SSL on ATRNet-STAR itself with random crops.
- **INFERRED.** The frozen gain is real but lives in a low-accuracy regime (40 classes, linear classifier). A paper claim built on it has to say why frozen features matter for the application (for example on-board use without fine-tuning, or feature quality as the object of study), because for accuracy alone one would simply fine-tune.

## 9. Doubts and open points

1. Only 3 repeats, labels and SSL seed changed together, fine-tune seed fixed: fine-tune run-to-run noise is unknown. Everything that is not "solid" above could move with 2 more repeats.
2. The solid frozen result is on ONE test (ATRNet-STAR vehicles). The other two classification tests show nothing or a small cost. "Object-level transfer" is therefore supported by one target dataset, from two scene pools.
3. The brightness rule does not beat the published DINOSAR map. Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs DINOSAR map: 1 % 19.3 vs 19.9 (0/3; per repeat -0.04, -0.61, -1.12); 3 % 28.6 vs 29.3 (0/3; per repeat -0.20, -1.00, -1.01); 10 % 39.1 vs 39.6 (0/3; per repeat -0.37, -0.69, -0.50): the DINOSAR map is ahead in 9 of 9 pairs, by an amount my rule still files under noise. With SSL on FAIR-CSAR the two are level (1 % 19.8 vs 19.4 (2/3); 3 % 28.9 vs 29.0 (1/3); 10 % 39.5 vs 39.6 (2/3)). Any novelty claim has to rest on something other than "our rule is better".
4. No-SSL references for the chip tests and detection are older runs; settings and data fingerprints match, committed code is unchanged, but all runs carry `uncommitted_changes: true`.
5. Detection after SSL on ATRNet-STAR is missing (12 combinations).
6. The 6-pair pooled tests and the dose-response view were chosen after seeing the data; treat them as descriptions, not as confirmatory tests.
7. P1 and P2 were easy to satisfy (a zero effect passes). Of the sharper predictions, P6a and P4 held; P1b, P3 and P5 failed, and P5 was the only direct test of a dose-response inside one dataset. The written-in-advance record supports "smallest gain where the least is wasted" only in the weak sense of a null on ATRNet-STAR.

## TL;DR in plain words

- What was checked: every clean score was rebuilt from the raw run folders and compared with the tracker (432 fine-tune scores, no mismatch), the frozen scores were read from the CSV (351 rows), and every comparison was put next to the repeat noise.
- What holds up: placing DINO's crops on bright spots (or on the DINOSAR map) makes the FROZEN features clearly better for telling ATRNet-STAR vehicles apart when SSL ran on SARDet-100K or FAIR-CSAR scenes: higher in every repeat, several times the noise. The size is 2 to 6 points depending on the SSL images and the label amount. After fine-tuning a 2 to 3 point gain remains at 1 % labels (and about 2 points at 3 % labels with SSL on SARDet-100K) and is gone at 10 %.
- What does not hold up: any gain when SSL runs on ATRNet-STAR itself, any gain on the two chip tests (they lean slightly negative), and any claim that the brightness rule is better than the DINOSAR map.
- In between: a small detection gain (about half a mAP point, up to 1 point at 10 % labels) when SSL and detection both use SARDet-100K, consistent in 9 of 9 pairs but small.
- For the story: one strong, clean, narrow result (frozen, scene pools, one target dataset), surrounded by honest nulls. More repeats and a second object-level target would be the cheapest ways to make it sturdier.
