# Review of story B ("the careful empirical study"), by reviewer_B_study, 2026-12-07

Role: hostile but fair reviewer (SAR + self-supervised learning). Target: `story_B_study.md`. I tried to refute it.

Labels: MEASURED = read from a file or computed by my scripts on raw files (source given). INFERRED = logic on measured facts. SPECULATION = a guess.
Scores: mean of 3 repeats rounded to 1 decimal; "a vs b (x/3)" = first vs second, x = repeats in which the first is higher.
My scripts (read-only on the repo) are in `research_notes/Paper case 2026-12-07/scratch/reviewer_B_study/`: `rederive.py` (frozen probe CSV), `ft_raw.py` (ATRNet-STAR fine-tunes rebuilt from the 108 raw run folders, learning curves), `rest.py` (crop content, response maps, chip tests, detection, tallies, rank agreement, label equivalents, SSL cost), `nearcopy.py` (new check, output `nearcopy_out.txt`).

## 0. Verdict in five lines

1. The numbers are right. I rebuilt well over 12 of them from raw files; two differ by 0.1 from a rounding edge, nothing else differs.
2. The story is honest about most limits, and its own verdict (short controlled-study paper, not a journal benchmark) is about right.
3. No issue is fatal for a 4-page conference paper worded as a "controlled case study". The "practitioner's study" framing is not supported (one SSL method, one backbone, one fine-tune recipe, no large reference, no cost on a CPU).
4. I found six things the story does not say and should: (a) the validation sets used for model selection are larger than the "1 % label" training sets; (b) the no-SSL baseline and the fine-tune recipe are untuned; (c) SARDet-100K "scenes" all contain a labeled object, so it is not a raw scene archive; (d) the response-map evidence is quoted from the most favorable pool only; (e) the "nothing on the chip tests" result depends on the metric; (f) the pooled sign test is described more strongly than the ledger supports.
5. One point moves in the story's favor: I ran the near-copy check on the clean models (no GPU). The own-chip lead holds on the 663 test chips with no near-copy (34.0 vs 23.8 at 1 % labels, 3/3). Weak point 8 can be closed.

## 1. Numbers I re-derived myself

All MEASURED. "OK" = equal to the story at the printed precision.

| # | Story claim (id) | My value | Source I used | Result |
|---|---|---|---|---|
| 1 | Frozen probe, ATRNet-STAR test, brightness rule vs random crops, SSL on SARDet-100K: 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7 (3/3 each) [C1] | same | `CropPlacement/outputs/frozen_probe/frozen_probe.csv` | OK |
| 2 | Same, SSL on FAIR-CSAR: 19.8 vs 17.6, 28.9 vs 25.9, 39.5 vs 36.2 (3/3 each) [C1] | same | same | OK |
| 3 | Frozen probe, no SSL: 10.1 / 13.9 / 19.2; 65.9 / 75.7 / 83.1; 18.0 / 20.6 / 26.6 [B2] | same | same | OK |
| 4 | Fine-tuned, ATRNet-STAR test, brightness rule vs random crops, SSL on SARDet-100K: 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3) [C2] | 26.1 vs 23.3 (3/3), 48.7 vs **46.5** (3/3), 73.9 vs 73.5 (2/3) | `SARDet_to_ATR/outputs/finetune/*_cp_*/eval_test/metrics.json` (108 folders; largest gap to `tracker/data/classification.json` is 0.0049) | **0.1 mismatch**: raw mean is 46.549 (45.977, 47.627, 46.042); the tracker stores 2 decimals (mean 46.55) and the story rounded that up |
| 5 | Same, SSL on FAIR-CSAR: 25.9 vs 24.1 (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3) [C2] | same | same | OK |
| 6 | Fine-tuned, plain DINO vs no SSL, three pools [G1]; own chips vs scene pools 34.7 vs 23.3, 56.7 vs 46.6, 77.8 vs 73.5 and 34.7 vs 24.1, 56.7 vs 47.4, 77.8 vs 74.4 [D1] | same except 46.5 as in row 4 | same; no-SSL reference runs are the 2026-12-03 `*_XN_imagenet_*` folders | OK |
| 7 | SSL on ATRNet-STAR, brightness rule vs random crops, fine-tuned 35.7 vs 34.7 (3/3), 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3); frozen 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3) [C3] | same | raw folders, frozen CSV | OK |
| 8 | Plain-background small crops: random 40.7 / 34.7 / 12.3 %, brightness 7.3 / 16.4 / 3.8 %, DINOSAR map 8.3 / 16.5 / 6.5 %, SARMAE 27.3 / 29.7 / 11.6 %; large crops 8.4 / 19.1 / 0.1 % [M1]; 12,737 of 19,036 FAIR tiles unlabeled [M2]; 40.4 % [M3] | same | `CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.json` | OK |
| 9 | Response maps, ATRNet-STAR test chips, SSL on SARDet-100K: 24.4 % vs 27.5 % (3/3), 53.1 % vs 69.6 % (3/3), box 16.99 % [W1] | same | `CropPlacement/outputs/analysis/looks_per_model.csv` | OK, but see issue 9 (other pools were left out) |
| 10 | Fine-tuned above frozen in 351 of 351 [E1] | 351 of 351 | tracker files + frozen CSV | OK |
| 11 | Rank agreement +0.95 / +0.95 / +0.85; +0.42 / +0.37 / +0.53; -0.05 / +0.23 / +0.71; inside scene pools +0.88 / +0.72 / +0.02 [E3] | same, except +0.52 where the story has +0.53 (tie handling) | same | OK |
| 12 | Learning curves 22.1 vs 28.7, 66.5 vs 66.8, 72.0 vs 71.5; leads 3.1 / 4.3 / 3.7 [E4] | same | `history.csv` of the 12 run folders | OK |
| 13 | Label equivalents 2.0 %, 5.3 %, 1.1 %, 1.2 %, 1.3 % [E5] | 1.98, 5.28, 1.13, 1.18, 1.30 and 1.29 | tracker file | OK |
| 14 | Chip-test tallies: fine-tuned 3 of 54 are 3/3, 10 are 0/3; frozen 3 and 13 [C5] | same | tracker files + frozen CSV | OK |
| 15 | Plain DINO vs no SSL tally: 27 of 27 frozen; 27 of 33 fine-tuned, 3 are 2/3, 3 are 1/3 [G8] | same | same | OK |
| 16 | SSL cost 6.9 to 7.6 GPU-hours, 9.19 GB, 260.8 GPU-hours [A3] | 6.907 to 7.593, 9.19, 260.8 | `CropPlacement/outputs/ssl/*/run_info.json` | OK |
| 17 | Detection, SSL on SARDet-100K, brightness rule vs random crops 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each) [C6] | **18.0** vs 17.6 (3/3), 23.3 vs 22.8 (3/3), 30.3 vs 29.3 (3/3) | `CropPlacement/outputs/finetune/*/eval_best_test/metrics.json` | **0.1 mismatch**: raw mean 18.046. In repeat 1 the two scores are 17.87 vs 17.81, a margin of 0.06 mAP |
| 18 | Share of the gap recovered: 25 / 21 / 10 % and 17 / 4 / -15 % fine-tuned; 22 / 26 / 24 % and 17 / 17 / 17 % frozen [C8] | same | raw folders, frozen CSV | OK |
| 19 | Off-center vehicles: 17.5 vs 20.4 and 26.4 vs 29.3 (3/3 each), box covers center in 64.7 % [W3] | same | `predictions.csv` + cached boxes `scratch/why/atr_test_geom.npz` | OK |
| 20 | Chip-test and detection tables in points 4, 6 and 8 (all cells I compared) | same | `tracker/data/{chips,fair_chips,detection}.json` | OK |
| 21 | 663 of 29,284 test chips have no near-copy [W6] | 663 (336 unseen + 327 same pose) | `PaperChecks/outputs/atr_test_tiers.csv` | OK |

Not re-derived by me: the repeat-noise table [A9], the SARMAE spot cost [A10], the 25 of 26 condition groups [W4], the +0.87 rank correlation [W2], and every literature fact [L1 to L7].

## 2. New check I ran: near-copies (closes weak point 8, opens a small warning)

MEASURED, `nearcopy.py`: fine-tuned clean models re-scored on the 663 ATRNet-STAR test chips with no near-copy in the official training folder.

- Own chips vs scene pools, plain DINO, 663 chips: SSL on ATRNet-STAR vs SSL on SARDet-100K 34.0 vs 23.8, 57.6 vs 44.8, 76.3 vs 72.2 at 1 / 3 / 10 % labels (3/3 each); vs SSL on FAIR-CSAR 34.0 vs 24.9, 57.6 vs 49.4, 76.3 vs 72.7 (3/3 each). On all 29,284 chips the same comparisons are 34.7 vs 23.3, 56.7 vs 46.5, 77.8 vs 73.5. INFERRED: the own-chip lead is not instance memory. The speculation in point 7 of the story can be replaced by this measurement.
- Plain DINO vs no SSL on the 663 chips: SSL on SARDet-100K 23.8 vs 18.9, 44.8 vs 41.1, 72.2 vs 68.8 (3/3 each); SSL on FAIR-CSAR 24.9 vs 18.9, 49.4 vs 41.1, 72.7 vs 68.8 (3/3 each). The generic SSL benefit also holds.
- Placement on the 663 chips, brightness rule vs random crops: at 1 % labels 27.0 vs 23.8 (2/3, SSL on SARDet-100K) and 26.2 vs 24.9 (2/3, SSL on FAIR-CSAR). At 10 % labels the brightness rule is lower in 0/3 for all three pools: 70.2 vs 72.2 (SARDet-100K), 70.6 vs 72.7 (FAIR-CSAR), 74.4 vs 76.3 (ATRNet-STAR). The DINOSAR map does not show this (71.1 vs 72.2, 1/3; 72.8 vs 72.7, 2/3; 75.8 vs 76.3, 1/3). INFERRED: 663 chips give a sampling error of roughly 1.7 points per run and the three pools share the same chips and labeled sets, so this is a warning, not a finding. It should still be reported, because it is the only look at chips that are not near-copies.

## 3. Issues, rated

### FATAL

None for a 4-page paper worded as a controlled case study.
**F1 (fatal for the framing only). "What should a practitioner do" is not answerable from one SSL method, one backbone, one fine-tune recipe, no large reference and no CPU cost.** The story admits this (weak points 1, 2). The guidance table in point 6a and the "ranked to-do list" in point 11 still read as general advice. Fix: rewording (rename the lens "controlled case study of DINO on MobileNetV2"; turn the guidance table into "what we observed"). For a journal: a second backbone or SSL method, about 50 to 60 GPU-hours by the history note.

### MAJOR

**M1. The "1 % labels" settings use more labeled validation chips than training chips, and the story does not say so.** MEASURED (`frozen_probe.csv` columns `n_train`, `n_val`): ATRNet-STAR 652 or 653 training chips vs 800 validation chips; FAIR-CSAR chip test 270 to 313 vs 1,950; SARDet-100K chip test 2,032 to 2,197 vs 4,258. The validation labels pick the best epoch of every fine-tune and the regularization strength of every frozen probe. INFERRED: a reviewer will say the low-label claim is overstated, and that the label equivalents in point 6c ignore 800 extra labeled chips. Partial defense from existing data (MEASURED, `ft_raw.py`): without any selection the gap is still there at the last epoch, validation accuracy 22.3 vs 25.9 after epoch 30 (ATRNet-STAR, 1 % labels, SSL on SARDet-100K, random crops vs brightness rule). Fix: state it; report last-epoch test scores (no training, only evaluation of saved checkpoints; detection already has `eval_last_test`).

**M2. The no-SSL baseline and the fine-tune recipe are untuned, so every "SSL adds x" is conditional on one recipe.** MEASURED (`config.json`): one learning rate 0.0005 for all weights, 30 epochs, flip plus 8-pixel shift as the only augmentation. MEASURED (`history.csv`): at 1 % labels the final training accuracy is 99.5 % (no SSL) and 99.9 % (SSL on SARDet-100K), validation loss rises after epoch 10. INFERRED: the 1 % runs memorize 652 chips; a tuned baseline (lower backbone learning rate, stronger augmentation, label smoothing) could move the 20.7 reference by more than the 2.6-point SSL benefit from a scene pool (23.3 vs 20.7). The story lists "one recipe" (weak point 13) only in the direction "a gentler recipe may keep the placement lead". The hostile direction is the opposite. Fix: a small sweep (3 learning rates x 2 augmentation levels) for no SSL and plain DINO at 1 % and 10 % labels; fine-tunes take 1.6 to 7.6 minutes, so a few GPU-hours.

**M3. Effects under about 2 points rest on 3 repeats with one fine-tune seed, yet the guidance table gives instructions from them.** MEASURED per-repeat differences, fine-tuned ATRNet-STAR test, brightness rule minus random crops: SSL on SARDet-100K at 1 % labels 4.04, 1.78, 2.77; SSL on FAIR-CSAR 1.53, 1.79, 2.20; at 3 % labels with SSL on FAIR-CSAR 0.66, 0.44, 0.09 (47.8 vs 47.4, "3/3"). Detection at 1 % labels: 0.06, 0.56, 0.59 mAP (18.0 vs 17.6, "3/3"). INFERRED: "3/3" with margins of 0.06 to 0.09 is not evidence. The story says this in weak point 6 but the guidance row "place the crops with the brightness rule" cites 47.8 vs 47.4 (3/3) as support. Fix: extra fine-tune seeds (about 8 GPU-hours per seed by the story's own estimate), and remove sub-1-point comparisons from the guidance.

**M4. "Public scene archive" and "wide scenes" overstate what the pools are.** MEASURED (`measure/sardet.json`): 0 of the 94,034 SARDet-100K pictures have no labeled object; with random crops 91.6 % of the large crops are not plain background. SARDet-100K is a set of detection tiles that someone already cut around objects. MEASURED (`measure/fair_tiles.json`): FAIR-CSAR has 12,737 of 19,036 tiles without a labeled object, and only 7.5 % of the brightness spots there fall on a labeled object. INFERRED: the study has no raw, uncurated scene pool, which is what a practitioner's "pile of unlabeled SAR" usually is. The share of empty crops, and so the size of the placement effect, could be very different there. Fix: rewording ("detection tile sets"); or one SSL pool of raw scenes (about 22 GPU-hours per variant with 3 repeats).

**M5. The two headline levers each show on one target dataset, and the pools differ in everything at once.** MEASURED: the own-dataset pool leads clearly only on the ATRNet-STAR test. After fine-tuning it does not lead on the SARDet-100K chip test (82.8 vs 80.7, 1/3 at 1 % labels) or the FAIR-CSAR chip test (28.2 vs 29.3, 1/3), and not in detection at 10 % labels (29.3 vs 30.0, 0/3). So in 3 of 4 tests "use your own data" is not supported after fine-tuning. The ATRNet-STAR pool differs from the scene pools in sensor, resolution, object scale relative to the crop, being pre-cut around the target, and holding the same 40 vehicle types (65,387 chips, 100 times the labeled set). The story calls pool comparisons "descriptive" in weak point 7 but leads the one-sentence claim and the TL;DR with them. Fix: rewording (say "on the one fine-grained vehicle test"); a second vehicle target (MSTAR frozen probe, CPU only) as the story proposes.

**M6. Alternative explanation not ruled out for every frozen result: BatchNorm statistics.** The frozen probe keeps the running averages from SSL. INFERRED: crops placed on bright spots have different intensity statistics than random crops of dark scenes, and ATRNet-STAR chips are bright in the middle. A better match of running averages to the test chips, not better features, could produce part of the frozen placement gain and part of the own-chip frozen lead. The story's defense (the placed model also leads after the first fine-tune epoch) is indirect, because weights also change in that epoch. Fix: analysis on existing models, CPU only: recompute the running averages on unlabeled target chips, then rerun the probe; add a nearest-neighbor score.

**M7. The "so what" attack. Verdict on the story's answer: honest, but it leaves little.** The story answers by leading with fine-tuned numbers and by turning the frozen vs fine-tuned gap into a finding. That is the right move. What remains after it: (a) INFERRED from the story's own label equivalents and 652 chips per 1 %: plain DINO on a scene pool is worth about 85 to 120 extra labeled chips at 1 % labels (1.13 % and 1.18 % vs 1.00 %), the brightness rule about 70 to 110 more on top (1.29 % and 1.30 %), for 7 A100 GPU-hours; SSL on own chips is worth about 640 chips (1.98 %). (b) The frozen vs fine-tuned gap is a known pattern (Newell and Deng; MAE; Inkawhich for SAR), as the story says. (c) A frozen MobileNetV2 has no use case: the fine-tune takes 1.6 minutes and scores 73.9 where the frozen probe scores 39.1 (10 % labels, SSL on SARDet-100K, brightness rule). So the paper cannot argue from practical gain. It can only argue from "a clean measurement of a small effect and its boundaries". That is enough for a short conference paper, not for a journal.

**M8. The guidance "do not pick the SSL model by the frozen score at 10 % labels" does not follow.** MEASURED: rank agreement inside the scene pools is +0.02 at 10 % labels. But at 10 % labels the fine-tuned scores of those models differ by less than the repeat noise (73.3 to 73.9 with SSL on SARDet-100K; 73.7 to 74.4 with SSL on FAIR-CSAR). INFERRED: there is nothing to rank, so zero agreement is expected and harmless. Picking by frozen score would cost at most about 0.5 points, and across all 13 models it picks correctly (+0.85). Fix: rewording ("the frozen ranking carries no information about fine-tuned differences at 10 % labels because those differences are within noise").

**M9. Mechanism evidence is quoted from the most favorable case.** MEASURED (`looks_per_model.csv`):
- "Strongest response inside the box 53.1 % vs 69.6 %" is for SSL on SARDet-100K. With SSL on FAIR-CSAR it is 70.8 % vs 72.2 % (brightness higher in 2/3). With SSL on ATRNet-STAR it falls from 90.8 % to 79.7 % (0/3).
- The ImageNet start with no SSL puts 25.7 % of its response inside the vehicle box, more than plain DINO on SARDet-100K (24.4 %), while its frozen accuracy is far lower (19.2 vs 33.7 at 10 % labels). So "responds more on the vehicle" does not track accuracy across models.
- "Plain background" is defined as no labeled object and no bright cluster. The brightness rule places crops on bright clusters, so the drop in "plain background" is partly true by construction, and the +0.87 rank correlation over 9 non-independent points is partly circular. The share also moves with the cluster size used: 34.1 % to 45.6 % for random crops on SARDet-100K.
- Realization 4 says plain DINO "spends a third or more of its small crops comparing empty ground with empty ground". In DINO the small crops are matched to the two large crops, and only 8.4 % of the large crops on SARDet-100K are plain background. INFERRED: an empty small crop is mostly asked to predict a large crop that holds an object. The sentence is wrong as a description of the loss.
Fix: rewording and showing all three pools; the "redraw empty crops" SSL variant (about 21 GPU-hours) is the only real test of the mechanism.

**M10. "Nothing on the chip tests" depends on the metric, and the metric differs between tests.** MEASURED (`tracker/data/fair_chips.json`, field `overall`): FAIR-CSAR chip test, fine-tuned, SSL on SARDet-100K, overall accuracy: brightness rule vs random crops 46.1 vs 44.5 (2/3), 53.5 vs 51.1 (3/3), 62.2 vs 60.9 (3/3); DINOSAR map vs random crops 46.7 vs 44.5, 52.9 vs 51.1, 62.9 vs 60.9 (3/3 each). With mean per-class accuracy the same runs give 27.1 vs 26.9 (2/3), 32.7 vs 32.6 (2/3), 42.4 vs 42.3 (2/3). The ATRNet-STAR test is scored with overall accuracy, the chip tests with mean per-class accuracy. The frozen probe shows no gain on either metric (45.6 vs 44.9, 51.9 vs 51.9, 56.0 vs 55.9). The story mentions the metric only inside weak point 10. Fix: rewording and both metrics in the tables.

**M11. The pooled sign test is described more strongly than it is.** The story [A11] says "6 independent pairs ... 6 of 6 both frozen and fine-tuned (p = 0.031 each)". MEASURED in `1_ledger.md` section 5: each pair's difference is first averaged over the three label amounts, and the pairs share labeled sets and the test set. MEASURED by me: fine-tuned at 10 % labels alone only 2 of the 6 pairs are higher. By the same test the ledger also finds placement lower in 0 of 6 pairs on the frozen FAIR-CSAR chip test for the DINOSAR map and for SARMAE (p = 0.031 each), which the story calls "null to slightly negative". About 18 pooled tests were run with no correction. Fix: rewording (say "averaged over label amounts"; treat the two negative results with the same words as the positive one).

**M12. Novelty is thinner than the "new" list suggests, and the closest paper was not read.** MEASURED in `4_literature.md`: the DINOSAR article returned HTTP 403; everything about it comes from its repository. So "it shows no fine-tuned comparison" and "does not report where it does not help" are unverified for the article itself. Its ablation also has a nearest-neighbor gain of 11.78 to 19.76 that the story omits. The "DINOSAR map" finder here is DINOSAR's content map passed through this project's spot rule, not DINOSAR's crop procedure. The literature note also lists a MobileNet SSL paper on SAR chips (Sensors 26(1):122) and an 11 M parameter SAR-SimCLR, which the story's "no published answer for a compact CNN on SAR" skips. INFERRED: what is safely new is the crop-content count, the position-only control with the fine-tuned side, and the boundaries. Fix: read the article through a library; reword.

### MINOR

- m1. Two rounding edges: 46.6 should be 46.5 (raw 46.549), 18.1 should be 18.0 (raw 18.046). Differences that use them shift by 0.1.
- m2. "5 held, 3 failed": P1 and P1b cannot both hold by design (`PREDICTIONS_2026-12-04_note2.md`), P1 and P2 are "smaller than" predictions passed by a near-null, P4 and P6b are "at least as high". P6b is 89.0 % vs 88.7 % with the brightness model higher in only 2/3 repeats. The predictions were written after the main scene-pool fine-tune results were known (the file lists them). The story is mostly open about this; add the P1/P1b point.
- m3. Point 7 explains the washout by "about ten times as many weight updates" at 10 % labels. MEASURED: the 1 % runs already reach 99.5 to 99.9 % training accuracy, so the number of updates is not what limits them; the amount of labeled information is. The two are confounded (30 epochs at every label amount). A 300-epoch run at 1 % labels (about 16 minutes each) would separate them.
- m4. "Placement no longer matters" at 10 % labels: MEASURED, with SSL on FAIR-CSAR and on ATRNet-STAR all three finders are lower than random crops in 0/3 (74.4 vs 73.9 / 73.7 / 73.9 and 77.8 vs 77.4 / 77.2 / 77.0), 18 of 18 repeats. All share the same random-crop models, so it is one piece of evidence, but "slightly lower" is the accurate wording.
- m5. "There is no negative transfer in the clean runs" (point 3) is said after ATRNet-STAR numbers only. MEASURED on the SARDet-100K chip test, fine-tuned: SSL on FAIR-CSAR 80.7 vs 81.0 (1/3), SSL on ATRNet-STAR 80.9 vs 81.0 (1/3) and 90.9 vs 91.4 (1/3). Say "on this test".
- m6. "Free" brightness rule: label-free and model-free, but one constant was set after looking at pictures, and it needs one pass over the pool. The DINOSAR map is equally model-free, so "a large SAR model is not needed" contrasts only with SARMAE, used in one particular way.
- m7. An unexpected positive is buried in a tally: FAIR-CSAR chip test, fine-tuned, SSL on ATRNet-STAR, 10 % labels, brightness rule vs random crops 44.1 vs 42.1 (3/3). The mechanism predicts nothing there. It shows how large chance effects are on that test.
- m8. The no-SSL references for the chip tests and detection are November runs at other commits (`fe6cf24`, `fd86362`, `8bafb39`, `09e06e3`); the story says so in weak point 14. Rerunning them is 27 short fine-tunes plus 9 detection runs.
- m9. "Own-chip SSL is worth roughly twice the labels" comes from a log interpolation through three points and ignores M1.

## 4. Results left out that cut against the story

MEASURED, all from files named above:
1. Peak response falls with the brightness rule when SSL is on ATRNet-STAR (90.8 % to 79.7 %, 0/3); ImageNet start has more response in the box than plain DINO on SARDet-100K (M9).
2. FAIR-CSAR chip test is positive in overall accuracy after fine-tuning (M10), against "nothing elsewhere".
3. On the 663 chips without near-copies the brightness rule is lower at 10 % labels in 0/3 for all three pools (section 2).
4. Fine-tuned at 10 % labels only 2 of 6 scene-pool pairs favor the brightness rule (M11).
5. Detection "3/3" at 1 % labels includes a margin of 0.06 mAP (M3).
6. Background only: in the older recipe an "object-only" variant led plain DINO by 9.4 points at 1 % labels (`PaperChecks/outputs/paired_stats.md`); the clean position-only gain is 26.1 vs 23.3. INFERRED: most of the older effect was crop size or recipe, not position. The story mentions the older recipe only as a lead (H1). Fine, but a reader of the older pages will ask.

## 5. Does each main claim follow from the data?

| Claim in the story | Follows? |
|---|---|
| Plain DINO on SAR helps over the ImageNet start in almost every tested setting | Yes for this recipe (27 of 27 frozen, 27 of 33 fine-tuned). Conditional on an untuned baseline (M2) and on the validation budget (M1). |
| Which pictures is the dominant lever on the vehicle test | Yes as an observation on one dataset; near-copy attack answered (section 2). Not a general rule (M5). |
| Placement is a smaller lever that pays only from scene pools to vehicle chips with few labels | Yes at 1 % labels (26.1 vs 23.3 and 25.9 vs 24.1, 3/3 each; t on 3 differences 4.4 and 9.5). Weak at 3 % with SSL on FAIR-CSAR. "Only" is too strong given M10. One target dataset. |
| The frozen probe makes gains look several times larger | Yes. Known pattern. |
| Fewer empty crops explains the placement gain | Not shown. Correlation is partly circular, the within-dataset dose prediction P5 failed, the response-map evidence is mixed (M9), BatchNorm statistics untested (M6). The story labels it INFERRED and "not proven", which is correct; Realization 4 wording goes further. |
| A free rule equals the DINOSAR map; SARMAE attention is worse | Yes as measured under one spot rule. |
| Guidance table | Does not follow as general guidance (F1, M3, M8). |

## 6. Fairest venue level

- **Today:** IGARSS or a workshop (EarthVision, ML4RS): would pass as a controlled case study with the rewording below. IEEE GRSL: I would expect major revision or reject (single recipe, single seed, untuned baseline, no external reference, one target for each lever). TGRS, JSTARS, main-track vision: no.
- **After the cheapest fixes** (no or little GPU: rewording, last-epoch scores, near-copy table from section 2, both metrics, BatchNorm recalculation plus nearest-neighbor probe, a second vehicle target through the frozen probe, one public large SAR model through the frozen probe with parameter and CPU timing; plus about 15 to 25 GPU-hours for two extra fine-tune seeds and a baseline recipe sweep): GRSL becomes a fair submission. JSTARS needs in addition a second backbone or SSL method and the "redraw empty crops" control (about 70 to 80 GPU-hours more). TGRS stays unlikely because the main new effect is small after fine-tuning.

## 7. Sentences that must be changed or deleted

1. Title line: "what should a practitioner with a compact model and a pile of unlabeled SAR do?" Change to "a controlled case study of DINO on MobileNetV2 over three SAR pools".
2. Point 1: "crop placement is a free but smaller lever that pays only when the pictures are wide scenes". Change "free" to "label-free", "wide scenes" to "detection tile sets (SARDet-100K, FAIR-CSAR)", and "only" to "clearly only".
3. Point 1 and everywhere: "48.7 vs 46.6" becomes "48.7 vs 46.5"; "56.7 vs 46.6" becomes "56.7 vs 46.5"; "46.6 vs 43.2" becomes "46.5 vs 43.2" (G1, D1, C2, tables in points 3, 4, 6a).
4. Points 6a, 8, C6, Q1: detection "18.1 vs 17.6" becomes "18.0 vs 17.6"; add that one of the three margins is 0.06 mAP.
5. Point 2: "large public archives of wide scenes". Change to "public detection datasets; every SARDet-100K picture holds a labeled object".
6. Point 2: "So the practical questions below have no published answer for a compact CNN on SAR." Add the MobileNet SSL paper and the 11 M SAR-SimCLR from the literature note, or soften to "no controlled answer that we found".
7. Point 3: "there is no negative transfer in the clean runs". Add "on the ATRNet-STAR test".
8. Point 3: "it shows no fine-tuned comparison of the two". Add "in its repository pages; the article itself was not read".
9. Realization 4: "plain DINO spends a third or more of its small crops comparing empty ground with empty ground". Change to "a third or more of its small crops show plain background; these are matched to large crops, of which 8.4 % (SARDet-100K) and 19.1 % (FAIR-CSAR) are plain background". Add that "plain background" is defined with a brightness criterion.
10. Point 6a, row "Only a public scene archive ... 1 % to 3 % labels: place the crops with the brightness rule". Limit to 1 % labels, or to 3 % only for SSL on SARDet-100K; delete "47.8 vs 47.4 (3/3)" as support.
11. Point 6a, row "Same, 10 % labels ... placement no longer matters". Change to "placement is level or slightly lower (0/3 with SSL on FAIR-CSAR)".
12. Point 6a, row "Same, backbone must stay frozen". Delete, or state that no use case for a frozen MobileNetV2 is shown (39.1 frozen vs 73.9 fine-tuned).
13. Point 6a, row "Target = coarse object chips or aircraft and ship types ... do not place crops". Add the overall-accuracy result (53.5 vs 51.1, 3/3 at 3 % labels) and say the null holds for mean per-class accuracy.
14. Point 6a, row "Do not pick the SSL model by the frozen score when you have about 10 % labels". Replace with the wording in M8.
15. Point 6c: "own-chip SSL is worth roughly twice the labels". Add "from a three-point interpolation, not counting the 800 labeled validation chips used for model selection".
16. Point 7: "SPECULATION: part of the own-chip lead may therefore come from having seen almost the same vehicle ... the clean models have not been checked this way." Replace with the measurement in section 2 of this review.
17. Point 7: "The fine-tune ... makes about ten times as many weight updates". Add that the 1 % runs reach 99.5 to 99.9 % training accuracy, so labeled information and number of updates are confounded.
18. Point 7: "the frozen models respond more on the vehicle ... 53.1 % vs 69.6 %". Add the other two pools (70.8 % vs 72.2 %, 2/3; 90.8 % vs 79.7 %, 0/3) and the ImageNet value (25.7 % of the response in the box).
19. Point 8 and TL;DR: "and nothing elsewhere" / "and nowhere else". Change to "no clear gain elsewhere on mean per-class accuracy; small detection gains within noise; a fine-tuned gain in overall accuracy on the FAIR-CSAR chip test".
20. Point 10 and A11: "6 independent pairs ... 6 of 6 pairs both frozen and fine-tuned (exact sign test p = 0.031 each)". Change to "6 pairs of SSL models that share labeled sets, differences averaged over the three label amounts"; add "2 of 6 at 10 % labels fine-tuned" and the two 0 of 6 results on the frozen FAIR-CSAR chip test.
21. Point 8: "5 held, 3 failed". Add "P1 and P1b exclude each other; the predictions were written after the scene-pool fine-tune results were known".
22. Point 9: "The practical finding that a free brightness rule equals the published DINOSAR content map". Add "used as a spot source under our spot rule, not DINOSAR's own crop procedure".
23. Point 11: "it gives a small team a ranked to-do list with measured sizes" and "Do not buy a large model to place crops". Reword as observations for DINO on MobileNetV2 with this fine-tune recipe.
24. Point 12, weak point 8: "No defense yet". Replace with the result of section 2.
25. A8 or point 2: add the validation set sizes next to every "1 % labels" (652 vs 800; 270 to 313 vs 1,950; 2,032 to 2,197 vs 4,258).

## TL;DR in plain words

- What I tested and why: whether story B's numbers and conclusions survive a hostile read, by rebuilding its numbers from raw files and looking for what it left out.
- What I found: the numbers are correct (two 0.1 rounding slips). The conclusions are mostly fair, but the "advice for practitioners" framing, the mechanism wording and several "only" and "nothing" statements go beyond the data. Six undeclared weaknesses are listed in section 0. The near-copy worry is now answered in the story's favor.
- How good or bad for the story: good enough for a short conference paper as a controlled case study; not enough for a journal without cheap extra checks; the practical size of every scene-pool effect is small.
- What is next: apply the 25 wording changes, add the four no-GPU analyses (last-epoch scores, near-copy table, both metrics, BatchNorm recalculation), then extra fine-tune seeds and a baseline recipe sweep.
