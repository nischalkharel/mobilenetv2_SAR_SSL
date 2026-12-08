# 3. Why does crop placement help where it helps, and not elsewhere?

Written 2026-12-07 by the "why" agent. Read-only analysis of the clean CropPlacement runs. No training was run.
Every number below comes from a file in the repo or from a script in
`research_notes/Paper case 2026-12-07/scratch/why/` that reads those files (list in section 9).
Labels: MEASURED = read or computed from files; INFERRED = logic from measured facts; SPECULATION = not tested.
Scores are means of the 3 repeats rounded to 1 decimal; "x/3" = repeats (same split) in which the first-named score is higher.

## 0. Bottom line

1. The frozen-probe gain on the ATRNet-STAR test after SSL on scene datasets is real and stable (9 of 9 paired
   comparisons for the brightness rule and for the DINOSAR map, in both scene pools). MEASURED.
2. Why fine-tuning shrinks it is the best-explained part: the placed-crop model is a head start that the labeled data
   overwrites. With 10 % labels the placed model leads after epoch 1 (validation 22.1 vs 28.7) and the lead is gone by
   epoch 12. With 1 % labels there are too few update steps to erase it. MEASURED (learning curves). Supported.
3. The "it just learned to look at the middle" explanation is contradicted: ATRNet-STAR vehicles are NOT centered in
   the chip (the box covers the chip center in only 64.7 % of test chips), and off-center vehicles gain as much as
   centered ones. MEASURED.
4. The gain follows how many plain-background small crops the placement removes (rank correlation +0.87 over the 9
   placement variants), better than it follows how many object crops it adds (+0.47). MEASURED, but only 9 points from
   3 pools, and one other thing changes together with it (see H9), so cause is not proven.
5. Why the two chip tests show nothing is NOT pinned down. What the data allow: it is not a ceiling at 1 % labels, a
   gain of the ATRNet-STAR size (3 to 5 points) would have been seen, and the frozen chip scores lean slightly negative
   for placed crops (most clearly for SSL on FAIR-CSAR). The "object focus costs context" explanation fits but is
   only indirectly supported. One cheap CPU experiment (masking object or background in the test chips) would decide it.
6. Proportion: placement closes about a quarter (SSL on SARDet-100K: 22 to 26 %) or a sixth (SSL on FAIR-CSAR: 15 to
   18 %) of the frozen gap between scene-pool SSL and SSL on ATRNet-STAR itself. Useful, not a cure. MEASURED.

## 1. Headline numbers, verified

Source: `CropPlacement/outputs/frozen_probe/frozen_probe.csv` and `tracker/data/classification.json`, script `t1_tables.py`.
All headline numbers in the brief were reproduced exactly.

Frozen probe, ATRNet-STAR test (overall accuracy), random crops (plain DINO) vs brightness rule:

| SSL on | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|
| SARDet-100K | 16.2 vs 19.3 (3/3) | 23.5 vs 28.6 (3/3) | 33.7 vs 39.1 (3/3) |
| FAIR-CSAR | 17.6 vs 19.8 (3/3) | 25.9 vs 28.9 (3/3) | 36.2 vs 39.5 (3/3) |
| ATRNet-STAR | 30.3 vs 30.7 (2/3) | 43.1 vs 43.0 (1/3) | 56.5 vs 56.3 (1/3) |
| none (ImageNet start) | 10.1 | 13.9 | 19.2 |

DINOSAR map, same test, frozen: SSL on SARDet-100K 19.9 / 29.3 / 39.6 (3/3 each); SSL on FAIR-CSAR 19.4 / 29.0 / 39.6
(3/3 each). SARMAE: SSL on SARDet-100K 16.5 (2/3) / 24.7 (3/3) / 34.5 (3/3); SSL on FAIR-CSAR 18.7 / 27.2 / 37.7 (3/3 each).

Fine-tuned, same models, ATRNet-STAR test, random crops vs brightness rule:

| SSL on | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|
| SARDet-100K | 23.3 vs 26.1 (3/3) | 46.6 vs 48.7 (3/3) | 73.5 vs 73.9 (2/3) |
| FAIR-CSAR | 24.1 vs 25.9 (3/3) | 47.4 vs 47.8 (3/3) | 74.4 vs 73.9 (0/3) |
| ATRNet-STAR | 34.7 vs 35.7 (3/3) | 56.7 vs 56.5 (1/3) | 77.8 vs 77.4 (0/3) |
| none (ImageNet start) | 20.7 | 43.2 | 72.0 |

Two details the summary sentence in the brief hides (MEASURED):
- Fine-tuned with 1 % labels, SSL on ATRNet-STAR itself does show a small gain: random crops 34.7 vs brightness rule
  35.7 (3/3) and vs DINOSAR map 35.7 (3/3). Frozen shows none (30.3 vs 30.7, 2/3).
- Fine-tuned with 10 % labels, placement is slightly but consistently WORSE than random crops when SSL is on FAIR-CSAR
  (74.4 vs 73.9 / 73.7 / 73.9 for brightness / SARMAE / DINOSAR, 0/3 each) and on ATRNet-STAR (77.8 vs 77.4 / 77.2 /
  77.0, 0/3 each). Under one point, but 18 of 18 repeats agree.

## 2. Corrections to assumptions in the brief

- "Test chips have the object in the center" is wrong for ATRNet-STAR. MEASURED from the .xml boxes of all 29,284 test
  chips (`t8_offset.py`): the vehicle box center is a median 20.9 px away from the chip center (chips are 128 px; 5th to
  95th percentile 4.5 to 37.2 px), and the box covers the chip center in only 64.7 % of chips. The fine-tune code says
  the same in a comment (`Experiments/mobileNetv2_DINO/data.py`: "Targets are already off-center in the data").
- "Nothing on the two chip tests" depends on the score for the FAIR-CSAR chip test when fine-tuned. With the page's
  score (mean per-class accuracy, 22 classes, some with very few test chips) there is nothing: SSL on SARDet-100K,
  random crops vs brightness rule 26.9 vs 27.1 (2/3), 32.6 vs 32.7 (2/3), 42.3 vs 42.4 (2/3). With overall accuracy
  (share of the 4,486 test chips right, `tracker/data/fair_chips.json` field `overall`) the same runs give 44.5 vs 46.1
  (2/3), 51.1 vs 53.5 (3/3), 60.9 vs 62.2 (3/3); DINOSAR map 46.7 / 52.9 / 62.9 (3/3 each). The gain sits in ships
  (41.4 vs 45.2 at 3 %, 50.1 vs 52.4 at 10 %, 3/3 each) and large objects (`situations.json`). The frozen probe shows
  no such gain on either score (overall accuracy 44.9 vs 45.6, 51.9 vs 51.9, 55.9 vs 56.0). So: no frozen effect, a
  modest fine-tuned effect in overall accuracy only. Treat as a hint, not a result.

## 3. The explanations, one by one

### H1. Fewer wasted views, so more of the SSL signal is about objects

For (MEASURED):
- Within each scene pool the four placements line up in the same order on "plain-background small crops" and on the
  frozen ATRNet-STAR score at 10 % labels. SSL on SARDet-100K: random 40.7 % plain background, 33.7; SARMAE 27.3 %,
  34.5; DINOSAR map 8.3 %, 39.6; brightness rule 7.3 %, 39.1. SSL on FAIR-CSAR: random 34.7 %, 36.2; SARMAE 29.7 %,
  37.7; DINOSAR map 16.5 %, 39.6; brightness rule 16.4 %, 39.5 (`measure/*.md`, `frozen_probe.csv`, `t9_corr.py`).
- Over the 9 placement variants (3 finders x 3 pools) the drop in plain-background small crops and the frozen gain have
  rank correlation +0.87 at every label amount (+0.83 to +0.89 over the 6 scene-pool variants). The rise in object
  crops ("object in the middle" + "whole object off-center") tracks the gain much less: +0.47 over 9, +0.60 to +0.66
  over 6 (`t11_dose.py`). This agrees with the pre-registered outcome: P1 (plain-background measure) held, P1b
  (object-crop measure) failed.
- SSL on ATRNet-STAR: placement adds 18.8 points of object crops (54.7 to 73.5 %) but removes only 8.5 points of
  plain background (12.3 to 3.8 %), and gives no frozen gain (56.5 vs 56.3 at 10 %). So "more object views" alone does
  not produce the gain; "fewer empty views" fits better.

Against (MEASURED):
- Not proportional. Per point of plain background removed, the frozen gain at 10 % is about 0.16 (SARDet-100K,
  brightness: 33.4 points removed, 33.7 vs 39.1), 0.18 (FAIR-CSAR, brightness: 18.3 removed, 36.2 vs 39.5), 0.06
  (SARDet-100K, SARMAE: 13.4 removed, 33.7 vs 34.5), 0.3 (FAIR-CSAR, SARMAE: 5.0 removed, 36.2 vs 37.7). A straight
  line through the scene pools would predict roughly +1.4 for SSL on ATRNet-STAR with the brightness rule (8.5 points
  removed); measured is 56.5 vs 56.3 (1/3). So waste removed is not the only thing that matters.
- The crops a finder lands on also matter: SARMAE removes 13.4 points of plain background on SARDet-100K yet barely
  moves the score, and on ATRNet-STAR it makes things worse (frozen 56.5 vs 54.7 at 10 %, 0/3; fine-tuned 0/9).
- 9 variants from 3 pools are not 9 independent points. This is a correlation, and H9 below changes together with it.

Verdict: supported as the best single predictor; not proven as the cause, and clearly not a linear law.
Cheapest decisive experiment: an SSL variant that removes empty views WITHOUT anchoring crops on spots ("random crops,
but redraw a small crop that contains no bright spot"). If it matches the brightness rule, H1 is the cause; if it sits
near plain DINO, H9 is. Cost: 3 SSL runs on SARDet-100K at about 7 GPU-hours each (MEASURED: `ssl_gpu_hours` 6.9 to 7.6
in `tracker/data/detection.json`), plus the frozen probe (minutes). About 21 GPU-hours. This is the one expensive
experiment worth considering, because a reviewer will ask exactly this.

### H2. Object-focused pooled features: helps when background is a nuisance, not when context is informative

For:
- MEASURED: placement makes the frozen model respond more inside the labeled boxes on every test set, in almost every
  picture. ATRNet-STAR test chips, SSL on SARDet-100K: share of the response inside the box 24.4 % (random) vs 27.5 %
  (brightness), 3/3, higher in 86.9 % of the 1,000 pictures; strongest response inside the box 53.1 % vs 69.6 % of
  pictures. SSL on FAIR-CSAR: 24.9 % vs 27.7 %, higher in 86.5 % of pictures (`looks_per_picture.csv`, `t7_looks.py`).
- MEASURED: inside a scene pool, the 12 models' share of response in boxes and their frozen ATRNet-STAR accuracy
  (10 % labels) are strongly rank-correlated: +0.89 (SSL on SARDet-100K), +0.73 (SSL on FAIR-CSAR) (`t9_corr.py`).
- MEASURED: placed-crop models carry slightly LESS information about which source dataset a scene comes from.
  Linear probe on 4,000 SARDet-100K validation scenes (`CropPlacement/outputs/probes/*/probe_results.json`,
  `t2_probes.py`): SSL on SARDet-100K, random 96.8 % vs brightness 96.0 % (0/3) vs DINOSAR 96.5 % (0/3); SSL on
  FAIR-CSAR, 95.2 % vs 94.5 % (0/3) vs 94.1 % (0/3). Small, but 12 of 12 repeats in the same direction. Source and
  sensor are "context".
- MEASURED: on the SARDet-100K chip test the class is almost given by the source: 6 of the 9 sources hold one object
  type (for example the "car" class is exactly the SIVED source, 1,230 test chips, identical scores in both tables of
  `situations.md`). A frozen classifier can use the sensor and background signature there.
- MEASURED: frozen chip scores lean negative for placed crops. Pooled over 3 label amounts x 3 repeats, placed minus
  random, SARDet-100K chip test: SSL on FAIR-CSAR brightness -1.09 (positive in 1 of 9), DINOSAR -0.89 (2 of 9); SSL on
  SARDet-100K brightness -0.42 (2 of 9). FAIR-CSAR chip test: SSL on FAIR-CSAR brightness -1.17 (2 of 9), SARMAE -1.04
  (2 of 9), DINOSAR -0.86 (2 of 9) (`t4_frozen.py`, section 6 of its output).
- MEASURED (fine-tuned, 1 % labels, SARDet-100K chip test, SSL on SARDet-100K): objects alone in the chip gain (95.8 vs
  97.1, 3/3), objects with neighbors do not (80.1 vs 79.5, 2/3; DINOSAR 80.1 vs 75.5, 0/3); storage tanks, which come
  in clusters, lose (75.7 vs 68.8, 1/3; 96.7 vs 95.9 at 10 %, 0/3).

Against:
- MEASURED: "responds more inside the box" is not sufficient for a gain. SSL on ATRNet-STAR, brightness rule: response
  in boxes rises 32.9 % to 34.4 % (3/3) with no frozen gain (56.5 vs 56.3). SSL on FAIR-CSAR, SARMAE: response in boxes
  FALLS 24.9 % to 24.0 % (0/3, higher in only 19.8 % of pictures) yet the frozen score rises (36.2 vs 37.7, 3/3).
- MEASURED: the ImageNet start has a larger share of response in boxes (25.7 %) than plain DINO on SARDet-100K (24.4 %)
  but a far lower frozen score (19.2 vs 33.7 at 10 %). The measure says where the model responds, not whether the
  response separates vehicle types.
- MEASURED: inside ATRNet-STAR the fine-tuned gain does not grow where there is more background in the chip. 1 %
  labels, SSL on SARDet-100K: small vehicles (box up to 10 % of the chip) 17.2 vs 20.1, medium 18.9 vs 21.1, large 33.7
  vs 37.2 (3/3 each). All backgrounds gain about equally (sandstone 19.3 vs 22.4, factory 23.9 vs 26.9, urban 24.4 vs
  27.1). No frozen per-picture scores exist, so this is fine-tuned only.
- The "context is informative" half is INFERRED from the source-probe and the class-source overlap, not tested.

Verdict: partly supported, indirectly. It is the most coherent account of "ATRNet-STAR yes, chip tests no", but no
existing measurement isolates object features from background features.
Cheapest decisive experiment (CPU only, needs the 36 backbone files copied from the cluster or run there in minutes):
frozen probe on three edited versions of the ATRNet-STAR chips, random crops vs brightness rule: (a) background kept,
vehicle box filled with surrounding texture; (b) vehicle kept, everything outside the box filled; (c) unchanged. H2
predicts the placed model's lead survives (b) and vanishes in (a). Same edit on the SARDet-100K chips shows how much of
that test is solvable from context alone (if (a) still scores high there, context is doing the work). Cost: feature
extraction for about 37,000 chips x 6 to 12 models, a few CPU hours in total, no training beyond logistic regression.

### H3. Center prior ("look at the middle")

Against (MEASURED):
- ATRNet-STAR vehicles are not centered (section 2).
- Fine-tuned, 1 % labels, SSL on SARDet-100K, random crops vs brightness rule, test chips split by where the vehicle
  sits (`t8_offset.py`): box covers the chip center 26.4 vs 29.3 (3/3, 18,944 chips); box does NOT cover the center
  17.5 vs 20.4 (3/3, 10,340 chips). By offset thirds: 29.1 vs 32.1, 22.6 vs 25.3, 18.1 vs 21.0 (3/3 each). SSL on
  FAIR-CSAR: 27.5 vs 29.0 (3/3) and 18.0 vs 20.3 (3/3). The gain is the same size for off-center vehicles.
- Frozen models, 1,000 ATRNet-STAR test chips: the extra response inside the box appears at every offset. SSL on
  SARDet-100K, response in box divided by box area: low offset 1.36 vs 1.47, middle 1.50 vs 1.75, high offset 1.52 vs
  1.78 (`t7_looks.py`).
- SARDet-100K test scenes, where objects are anywhere: in the 437 of 1,000 scenes with NO box pixel in the middle
  window (central half of width and height), response in boxes still rises, 2.61 % vs 3.08 % (SSL on SARDet-100K,
  95 % interval of the per-picture difference +0.41 to +0.55) and 2.58 % vs 3.45 % (SSL on FAIR-CSAR). A center prior
  would lower it there.
For: nothing in the data.

Verdict: contradicted. Remaining gap: the frozen ACCURACY by offset was not measured (the frozen probe saves no
per-picture predictions). Cheapest closure: rerun `frozen_probe.py` saving predictions and split by offset. No new
compute beyond the existing probe run.

### H4. Fine-grained test (40 vehicle types) vs coarse test

For: the one test with a clear gain is fine-grained within one object family (MEASURED), and the gain is spread over
the types: fine-tuned 1 % labels, SSL on SARDet-100K, 34 of 40 vehicle types score higher with the brightness rule
(median +2.3 per type) (`t10_sit.py`).
Against (MEASURED): the FAIR-CSAR chip test is also fine-grained (12 aircraft types, 7 ship types among its 22
classes) and shows no frozen gain on either score (section 2), and aircraft show nothing even when fine-tuned (SSL on
SARDet-100K, 1 / 3 / 10 % labels: 22.9 vs 22.8, 30.1 vs 30.3, 39.2 vs 39.6).
Verdict: contradicted as a general rule; "fine-grained" alone does not predict the gain. It cannot be separated from
"vehicles on cluttered ground" with one positive test.
Cheapest decisive experiment: a second fine-grained vehicle test with frozen features. MSTAR chips come with
ATRNet-STAR's SOC-50 setting (the memory note says they are on the PC; not checked by me). CPU feature extraction only.
SPECULATION until run.

### H5. Scale or resolution match between placed crops and ATRNet-STAR chips

Logic (INFERRED): crop sizes are identical for random and placed crops (README and `tests_report.json`), so the size
at which an object is seen cannot differ between them. H5 cannot by itself explain random vs placed. It could only
explain WHICH test benefits.
For (rough, INFERRED from medians): an ATRNet-STAR vehicle covers a median 12.6 % of the chip, about a third of its
side; the chip tests cut a window of 1.5 x the object, so the object fills about two thirds of the side. ATRNet-STAR
chips therefore contain much more background per object than the chip tests.
Against (MEASURED): no size trend inside ATRNet-STAR (H2, small / medium / large vehicles gain alike), and on the
SARDet-100K chip test the size split is mixed (1 % labels, SSL on SARDet-100K: small 88.6 vs 88.0, medium 94.5 vs
96.2, large 94.3 vs 95.9).
Verdict: untestable with current data; no support.
Cheapest decisive experiment: re-cut the ATRNet-STAR test chips tight (1.5 x box, like the chip tests) and the
SARDet-100K chips wide (3 x box), frozen probe on both. CPU feature extraction only; can share the run with the H2 edit.

### H6. Ceiling or saturation on the chip tests

Against (MEASURED):
- SARDet-100K chip test, frozen, 1 % labels: SSL models score 78.3 (random, SSL on SARDet-100K), the same models
  fine-tuned reach 82.8 at 1 % and 97.1 at 10 %. There are 20 points of headroom at 1 % and still no gain (78.3 vs
  78.1, 1/3).
- FAIR-CSAR chip test: frozen 24.4 / 26.8 / 33.7, nowhere near a ceiling, no gain.
- SSL itself is clearly visible on both chip tests (frozen, 10 %: no SSL 83.1 vs SSL on SARDet-100K 92.8; no SSL 26.6
  vs 33.7), so the tests can register better features.
For (MEASURED): the chip tests are noisier. Range of the random-crop frozen score over the 3 repeats: ATRNet-STAR 0.2
to 1.9 points; SARDet-100K chips 1.6 to 6.1; FAIR-CSAR chips 2.0 to 5.5. The spread of the 9 paired differences is 0.6
to 1.8 points, so their mean is known to about +/-0.3 to 0.6. INFERRED: a gain of the ATRNet-STAR size (3 to 5 points)
would have been seen; a gain under about 1 point cannot be excluded, and the observed means are between -1.2 and +0.5.
At 10 % labels on the SARDet-100K chip test fine-tuned (97.1) there IS a ceiling.
Verdict: contradicted as the main explanation for the frozen probe; true only for fine-tuned SARDet-100K chips at
3 % and 10 % labels. The chip tests need more repeats or a less noisy score before small effects can be discussed.

### H7. Fine-tuning washes the gain out because the labeled data teaches the same thing

For (MEASURED, `history.csv` of every ATRNet-STAR fine-tune, `t6_curves.py`; validation = 800 chips, mean of 3 repeats):
- SSL on SARDet-100K, 10 % labels, random crops vs brightness rule, validation accuracy by epoch: epoch 1 22.1 vs
  28.7; epoch 3 44.6 vs 49.8; epoch 5 55.9 vs 57.2; epoch 12 66.5 vs 66.8; epoch 20 70.8 vs 70.5; epoch 30 72.0 vs
  71.5. Mean lead: epochs 1 to 5 +3.4, epochs 6 to 15 +0.6, epochs 16 to 30 -0.3. A head start that converges.
- 3 % labels: lead +5.1 (epochs 1 to 5), +4.1, +2.8 (epochs 16 to 30). Shrinking, not gone.
- 1 % labels: lead +3.1, +4.3, +3.7. It stays, and training accuracy already reaches 99.9 % by epoch 20: the labeled
  set is fitted before the starting point is forgotten.
- INFERRED from the config (batch 64, 30 epochs, one learning rate 0.0005 for all weights, AdamW, nothing frozen): the
  fine-tune makes about 330 / 930 / 3,090 weight updates at 1 / 3 / 10 % labels. The gain shrinks in step with the
  number of updates.
- Frozen and fine-tuned rankings of the 24 scene-pool models agree when labels are scarce and stop agreeing when
  they are not (rank correlation after removing each pool's and repeat's mean): +0.88 at 1 %, +0.72 at 3 %, +0.02 at
  10 % (`t4_frozen.py`).
- Fine-tuning dwarfs everything at 10 % labels: no SSL 72.0, plain DINO on SARDet-100K 73.5, brightness rule 73.9,
  even though their frozen scores are 19.2, 33.7 and 39.1.
Against: nothing. One nuance: at 10 % the placed model ends slightly lower when SSL is on FAIR-CSAR or ATRNet-STAR
(section 1), so "converge to the same point" is not exact; the difference is under one point.
Verdict: supported. This is the strongest "why" in the study.
Cheapest follow-up (optional, turns the finding into a recipe): fine-tune at 10 % labels with a 10 x smaller
learning rate for the backbone than for the classifier, or train the classifier first and then fine-tune. If the
frozen lead then survives, the washout is a property of the fine-tune recipe. Cost: 12 short fine-tunes (random and
brightness, 2 scene pools, 3 repeats), minutes each on a GPU; too slow to be pleasant on the CPU PC.

### H8 (added). BatchNorm statistics artifact of the frozen probe

The frozen probe and `looks.py` run the backbone with the BatchNorm averages stored during SSL
(`frozen_probe.py`: `.eval()`). Placed crops are brighter and more object-heavy than random scene crops, so those
stored averages could simply sit closer to ATRNet-STAR chips. That would be a statistics match, not better filters.
Against (INFERRED from MEASURED curves): fine-tuning runs BatchNorm in training mode (`engine.py`), which replaces the
stored averages within the first epoch, and the placed model still leads after epoch 1 (10 % labels: 22.1 vs 28.7;
3 %: 7.4 vs 13.2) and for all 30 epochs at 1 %. A pure BatchNorm-statistics effect would vanish at once.
For: nothing measured; not excluded as a partial contributor to the frozen number.
Verdict: unlikely to be the main cause; untested directly.
Cheapest decisive experiment: recompute the BatchNorm averages of both models on unlabeled ATRNet-STAR chips (forward
passes only), then rerun the frozen probe. CPU, about an hour. Worth doing because it is the first technical objection
to any frozen-probe claim.

### H9 (added). Placement makes all ten views share the same content, which changes the SSL task itself

MEASURED (`CropPlacement/outputs/ssl/*/history.csv`, final epoch, `t3_sslhist.py`): the DINO loss is far lower with
placed crops. SSL on SARDet-100K: random 0.87, SARMAE 0.75, brightness 0.59, DINOSAR 0.56. SSL on FAIR-CSAR: 1.03,
0.82, 0.39, 0.29. SSL on ATRNet-STAR: 1.35, 0.99, 0.65, 1.03. In all 27 placed runs the loss is below its random
partner. INFERRED: with at most 5 spots per picture (38,027 SARDet-100K scenes have exactly one), every crop contains
the same few spots, so views overlap more and are easier to match. This is a second change that comes bundled with
"fewer empty crops".
Does a lower SSL loss explain the gain? Against (MEASURED): SSL on ATRNet-STAR halves the loss (1.35 vs 0.65) with no
gain downstream. For: inside the two scene pools the loss order and the frozen-score order are the same.
Also MEASURED (probes on SARDet-100K validation scenes): placed-crop features are spread over more directions
(effective rank, SSL on SARDet-100K 453 vs 487 brightness vs 489 DINOSAR, 3/3; SSL on FAIR-CSAR 457 vs 511 vs 539, 3/3).
Verdict: cannot be separated from H1 with the current runs. The experiment under H1 separates them.

### Why SSL on ATRNet-STAR itself shows nothing

- MEASURED: plain DINO already wastes little there: 12.3 % plain-background small crops, and 40.4 % of small crops
  already have the vehicle in the middle. Placement removes 8.5 points of waste, the least of the three pools. P1
  predicted "smaller than the smallest scene-pool gain" and held.
- MEASURED: the brightness rule is less clean on these chips: only 53.9 % of its spots lie on the vehicle, and "bright
  but no labeled object" small crops rise from 1.4 % to 6.1 % (`measure/atrnet.md`). The frozen model's strongest
  response lands on the vehicle LESS often (90.8 % vs 79.7 % of pictures, 0/3).
- INFERRED: in-domain, background crops are the same ground clutter the test contains, so they are not pure waste;
  learning to ignore that clutter is part of the job. SPECULATION beyond that.
- MEASURED nuance: a small fine-tuned gain at 1 % labels (34.7 vs 35.7, 3/3) and a small loss at 10 % (77.8 vs 77.4,
  0/3). SARMAE placement hurts in every setting (frozen 0/9, fine-tuned 0/9).

## 4. Putting the frozen gain in proportion

MEASURED (`t4_frozen.py`), frozen probe, ATRNet-STAR test. "Gap" = SSL on ATRNet-STAR with random crops minus SSL on
the scene pool with random crops.

| SSL on | Placement | 1 %: random, placed, in-domain | gap closed | 3 % | gap closed | 10 % | gap closed |
|---|---|---|---|---|---|---|---|
| SARDet-100K | brightness rule | 16.2, 19.3, 30.3 | 22 % | 23.5, 28.6, 43.1 | 26 % | 33.7, 39.1, 56.5 | 24 % |
| SARDet-100K | DINOSAR map | 16.2, 19.9, 30.3 | 26 % | 23.5, 29.3, 43.1 | 30 % | 33.7, 39.6, 56.5 | 26 % |
| SARDet-100K | SARMAE | 16.2, 16.5, 30.3 | 2 % | 23.5, 24.7, 43.1 | 6 % | 33.7, 34.5, 56.5 | 3 % |
| FAIR-CSAR | brightness rule | 17.6, 19.8, 30.3 | 17 % | 25.9, 28.9, 43.1 | 17 % | 36.2, 39.5, 56.5 | 17 % |
| FAIR-CSAR | DINOSAR map | 17.6, 19.4, 30.3 | 15 % | 25.9, 29.0, 43.1 | 18 % | 36.2, 39.6, 56.5 | 17 % |
| FAIR-CSAR | SARMAE | 17.6, 18.7, 30.3 | 9 % | 25.9, 27.2, 43.1 | 7 % | 36.2, 37.7, 56.5 | 8 % |

The share closed is nearly the same at every label amount and in every repeat (brightness on SARDet-100K: 20 to 27 %
per repeat). Three quarters or more of the gap to in-domain SSL remains.

Why the frozen gain "grows with labels" (MEASURED, then INFERRED): in points it grows (SSL on SARDet-100K: 16.2 vs
19.3, 23.5 vs 28.6, 33.7 vs 39.1) but as a ratio it does not (placed / random = 1.19, 1.22, 1.16; SSL on FAIR-CSAR
1.13, 1.12, 1.09). All frozen scores roughly double from 1 % to 10 % labels because a 1,280-number classifier for 40
classes trained on 652 images (about 16 per class) is starved; the better features keep a roughly constant relative
edge, and a constant share of the gap to in-domain. So the growth is a scale effect, not placement mattering more with
more labels.

Label equivalent (INFERRED by interpolating the random-crop scores between the three measured label amounts on a log
scale): SSL on SARDet-100K, the brightness rule at 1 % labels (19.3) equals random crops at about 1.6 % labels, and at
3 % (28.6) about 5.5 %; SSL on FAIR-CSAR about 1.3 % and 4.3 %. Roughly 1.3 to 1.8 times the labels, frozen only.

Honest scale check (MEASURED): frozen scores are low in absolute terms. At 10 % labels the best frozen scene-pool model
scores 39.6, the same models fine-tuned score 73.5 to 74.4, and no SSL at all fine-tuned scores 72.0. The frozen gain
matters for uses where the backbone cannot be fine-tuned or labels are about 1 %; it is not a deployment gain at 10 %.

## 5. Does frozen predict fine-tuned? (all 36 models)

MEASURED (`t4_frozen.py`), rank correlation between frozen and fine-tuned score, ATRNet-STAR test: all 36 models +0.94
(1 %), +0.87 (3 %), +0.68 (10 %); this is dominated by the pool (in-domain far ahead). Inside the scene pools, after
removing pool and repeat means (24 models): +0.88, +0.72, +0.02. On the chip tests the same within-pool measure is
near zero at every label amount (SARDet-100K chips -0.24, +0.08, +0.21; FAIR-CSAR chips -0.10, +0.10, +0.10):
there, differences between placements are noise in both modes.

## 6. Is the frozen probe trustworthy?

Checked in `frozen_probe.py`, `frozen_probe.md`, `frozen_probe.csv`:
- Same labeled images, validation set and test set as the fine-tunes, read with the fine-tune code; repeat k's model
  is paired with repeat k's labeled set; overlap between training, validation and test is checked in code. Fine.
- Same evaluation transform for all models (128 px chip resized to 224, no augmentation); features standardized with
  training images only; L2 strength chosen on validation, test scored once. Fine.
- The validation set shows the same gap as the test set (MEASURED, 800 validation chips): SSL on SARDet-100K, random
  vs brightness 15.2 vs 19.2, 21.9 vs 26.2, 31.2 vs 35.6 (3/3 each); SSL on FAIR-CSAR 17.8 vs 21.2, 25.4 vs 28.4,
  33.5 vs 37.5 (3/3 each). Mean per-class accuracy gives the same picture as overall accuracy (16.0 vs 19.1, 23.2 vs
  28.4, 33.5 vs 39.0 for SSL on SARDet-100K).
- Weak point 1: the chosen L2 strength is scattered over the whole grid at 1 % and 3 % labels (ATRNet-STAR, 1 %: all six
  grid values chosen, the weakest one 12 of 39 times), because 800 validation images cannot tell the settings apart.
  Scores per L2 value were not saved, so I cannot show the gap holds at every setting. The consistency of the gap
  across 18 scene-pool comparisons makes a selection artifact unlikely (INFERRED). Cheap fix: save the full L2 grid.
- Weak point 2: BatchNorm averages come from SSL (H8). Cheap fix described there.
- Weak point 3: one feature layer only (final average pool) and one classifier type. A k-nearest-neighbor score on
  the same features would cost nothing and guard against "the linear classifier happens to like one model".
- Weak point 4: no per-picture predictions saved, so the frozen gain cannot be split by situation.
- Not an unfairness, but worth stating: a picture without a spot falls back to random crops (final-epoch share of
  such draws: brightness 11.1 % on SARDet-100K, 16.7 % on FAIR-CSAR, 7.5 % on ATRNet-STAR; DINOSAR map 60.1 % on
  ATRNet-STAR), so the DINOSAR-map variant on ATRNet-STAR is mostly plain DINO. Training length is equal in steps
  (146,900 vs 148,500 vs about 147,000), not in epochs.
I found nothing that favors placed crops unfairly. Random and placed models differ only in crop position and share
every later step.

## 7. What the evidence supports as the "why" story

Supported by measurement:
1. On scene datasets plain DINO spends 35 to 41 % of its small crops on plain background; placement cuts that to 7 to
   16 %. The frozen gain on ATRNet-STAR follows this drop in rank order across placements and pools.
2. The placed-crop models respond more to objects, anywhere in the picture, on all three test sets; this is not a
   center habit.
3. The effect is a better starting representation that labeled fine-tuning re-learns: it is fully visible frozen,
   visible fine-tuned at 1 % and 3 % labels, and gone at 10 %.
4. It does not appear when SSL is already on object chips (little waste to remove).

Not established:
5. Why the two chip tests do not benefit. Best current reading (H2): those tests can be solved partly from context
   and sensor signature, which placed-crop models carry slightly less of; ATRNet-STAR's 40 vehicle types on shared
   backgrounds cannot. Indirect support only. Until the masking experiment is run, the paper can only say "the gain was
   seen on one of three classification tests" and must not claim a general object-level benefit.
6. Whether the cause is "fewer empty views" (H1) or "all views share an anchor" (H9).
7. Whether any of it holds on a second vehicle test set. One positive test set is the weakest point of the whole story.

## 8. Experiments ranked by cost (all optional)

| # | Experiment | Decides | Cost |
|---|---|---|---|
| 1 | Rerun the frozen probe saving per-picture predictions, the full L2 grid, and a nearest-neighbor score | H3 (frozen), probe robustness, frozen situations | one probe rerun, no new method |
| 2 | Recompute BatchNorm averages on ATRNet-STAR chips, then probe | H8 | about 1 CPU hour |
| 3 | Frozen probe on edited ATRNet-STAR and SARDet-100K chips: object filled, background filled, tight and wide re-cuts | H2, H5 | a few CPU hours |
| 4 | Frozen probe on a second vehicle chip set (MSTAR if it is on disk) and on ATRNet-STAR's other-scene test setting | H4, generality, background as nuisance | a few CPU hours |
| 5 | Fine-tune at 10 % labels with a small backbone learning rate | H7 as a recipe | 12 short GPU fine-tunes |
| 6 | SSL with "redraw empty small crops" (no anchoring), SARDet-100K, 3 repeats | H1 vs H9 | about 21 GPU-hours |

Experiments 1 to 4 need the 36 backbone files on the PC or a short cluster job; none trains a backbone.

## 9. Sources and scripts

Data read: `CropPlacement/outputs/frozen_probe/frozen_probe.csv` and `.md`; `CropPlacement/outputs/analysis/looks_per_model.csv`,
`looks_per_picture.csv`, `looks.md`, `situations.json`, `situations.md`; `CropPlacement/outputs/measure/{atrnet,sardet,fair_tiles}.md`;
`CropPlacement/outputs/probes/*/probe_results.json`; `CropPlacement/outputs/ssl/*/history.csv`;
`tracker/data/{classification,chips,fair_chips,detection}.json`; `SARDet_to_ATR/outputs/finetune/*cp_*/history.csv` and
`eval_test/predictions.csv`; ATRNet-STAR test `.xml` boxes; SARDet-100K `test.json` (box positions only).
Code read for definitions: `CropPlacement/README.md`, `analysis/looks.py`, `analysis/frozen_probe.py`,
`analysis/situations.py`, `SARDet_to_ATR/config_finetune.json`, `Experiments/mobileNetv2_DINO/engine.py` and `data.py`.

Scripts (all in `research_notes/Paper case 2026-12-07/scratch/why/`): `load.py` (loaders), `t1_tables.py` (all scores
per repeat), `t2_probes.py` (SSL feature probes), `t3_sslhist.py` (SSL loss), `t4_frozen.py` (gap closed, label
equivalent, rank agreement, probe settings, pooled differences), `t6_curves.py` (fine-tune learning curves),
`t7_looks.py` (per-picture response and box position), `t8_offset.py` (fine-tuned accuracy by vehicle offset),
`t9_corr.py`, `t10_sit.py`, `t11_dose.py`.

Doubts to carry forward:
- `situations.json` lacks repeat 3 for some SSL-on-ATRNet-STAR entries of the SARDet-100K chip test (for example
  brightness rule at 1 % and 3 % labels), although `tracker/data/chips.json` has all three. It was probably built before
  those runs finished. Rebuild before quoting chip-test situations for SSL on ATRNet-STAR.
- The "car" gain on the SARDet-100K chip test at 1 % labels (80.8 vs 88.1, 3/3) rests mostly on one repeat (71.5 vs
  83.8) and is gone at 3 % (96.6 vs 96.9, 2/3). A hint that vehicles benefit on a second dataset, not evidence.
- Detection was not my topic, but note it does not wash out: SSL on SARDet-100K, random crops vs brightness rule, mAP
  17.6 vs 18.1, 22.8 vs 23.3, 29.3 vs 30.3 (3/3 at every label amount), growing with labels. That is the opposite
  trend from classification fine-tuning and deserves its own explanation.

## TL;DR in plain words

What we tested and why: we asked why moving DINO's crops onto bright spots helps on ATRNet-STAR after SSL on scene
datasets, why the help fades after fine-tuning, and why the other tests show nothing, and we checked seven-plus
candidate reasons against the numbers already on disk.
What we found: the fade is explained (labeled training catches up; the lead is there at epoch 1 and gone by epoch 12
with 10 % labels). The "it only learned to look at the middle" worry is ruled out, because ATRNet-STAR vehicles are
not in the middle and off-center ones gain just as much. The gain goes with how many empty crops are removed, but
that is a pattern over 9 cases, not proof. Why the two chip tests show nothing is still open; the best guess (those
tests can be solved from surroundings) has only indirect support.
How good or bad for the story: good that the main effect is clean, repeatable and has a believable reason; a
weakness that it shows on one test set, closes only about a quarter of the gap to in-domain SSL, and disappears with
10 % labels and fine-tuning.
What is next: four cheap CPU checks (save per-picture frozen predictions, recompute BatchNorm averages, mask object or
background in the test chips, try a second vehicle set), and one optional 21 GPU-hour SSL run that tells "fewer empty
crops" apart from "all crops share the same spot".
