# Final numbers audit of `reports/Paper case 2026-12-07.md`

Written 2026-12-07. Facts only. Every number in the report was recomputed from raw sources where a raw source
exists. Scripts: `scratch/final_audit/` (`core.py`, `a1_scores.py`, `a2_counts.py`, `a3_misc.py`, `a4_atr.py`,
`a5_pred_old.py`, `a6_rest.py`). Nothing was edited outside that folder and this file. No git state was changed.

Convention used: score = mean of the 3 repeats at full raw precision, rounded once to 1 decimal. "x/3" = repeats
(same split) where the first score is higher.

Verdicts: **exact**, **rounding-only**, **WRONG**, **cannot verify** (with "matches note X" where only an earlier
agent note exists).

Source keys:

- FT = raw fine-tune run folders (`SARDet_to_ATR/outputs/finetune/*cp_*` and `*XN_imagenet*`, `SARDet_chips/outputs/finetune`,
  `FAIR_chips/outputs/finetune`, `CropPlacement/outputs/finetune`, `SARDet/baseline_SARDet/outputs/finetune`), file
  `eval_test/metrics.json`, `eval_test_clean/metrics.json` or `eval_best_test/metrics.json`; the run folder of each
  score was found through the `run` field of `tracker/data/*.json` and checked against the folder name (model, label
  amount, split) and the `ssl_run` field. 432 scores read, 0 mismatches.
- FZ = `CropPlacement/outputs/frozen_probe/frozen_probe.csv`
- MEAS = `CropPlacement/outputs/measure/{atrnet,sardet,fair_tiles}.json`
- SPOT = `CropPlacement/outputs/spots/*_summary.json`
- SSL = `CropPlacement/outputs/ssl/*/history.csv`, `config.json`, `run_info.json`
- HIST = `history.csv` of the ATRNet-STAR fine-tune runs
- LK = `CropPlacement/outputs/analysis/looks_per_model.csv`
- SIT = `CropPlacement/outputs/analysis/situations.json`
- GIT = read-only `git log`
- ATR = `../ATRNet-STAR/Ground_Range/Amplitude_8bit/*/SOC_50classes` and `SOC_40classes`
- PRED = `CropPlacement/PREDICTIONS_2026-12-04*.md`

## Summary

- Table rows graded: 122. Exact: 100. Exact in part: 3 (rows 69, 110, 121). Rounding-only: 8. WRONG: 3 (all small,
  none changes a headline score). Cannot verify from raw sources: 8 rows, grouped as C1 to C7 (5 of the 7 match an
  earlier note; 2 are cost estimates with no stated design).
- No headline score is wrong. All 18 cells of the section 1 table are right except one last digit (46.6 should be 46.5).

### WRONG

| # | Where in the report | Stated | Recomputed | Source |
|---|---|---|---|---|
| W1 | Section 2 table, row "Detection, SSL on SARDet-100K, same dataset", Strength cell: "consistent but under 1 point" | under 1 point | differences of the means: 0.40 (1 %), 0.50 (3 %), 1.00 (10 %; 30.282 vs 29.282, unrounded 1.0002). At 10 % it is 1.0 point, not under 1 | FT |
| W2 | Section 2 table, row "Placement helps fine-tuned at 1 % labels", Strength cell: "solid, small" (for both 26.1 vs 23.3 and 25.9 vs 24.1) | both solid | under the rule that gives "16 solid of 180", SSL on SARDet-100K (26.1 vs 23.3) is solid; SSL on FAIR-CSAR brightness rule (25.9 vs 24.1; differences +1.53, +1.79, +2.20; pooled SD 0.84) is "likely", not solid. The solid one from FAIR-CSAR at 1 % is the DINOSAR map (26.7 vs 24.1) | FT |
| W3 | Section 5, Story 1, "What current practice does": DINOSAR "tested frozen only" | frozen only | cannot recompute from raw; differs from note `audit_numbers.md` section 2.2: DINOSAR's crop ablation table is frozen only, but its results page also has a SARDet-100K detection table (random-crop DINO 54.22 AP vs DINOSAR ViT-B 55.28 AP) | note `audit_numbers.md` 2.2, `4_literature.md` line 115 |

### Rounding-only

| # | Where in the report | Stated | Recomputed | Source |
|---|---|---|---|---|
| R1 | Section 1 table, row "SARDet-100K, fine-tuned", cell "3 % labels": "48.7 vs 46.6 (3/3)" | 46.6 | 46.5 (raw mean 46.549; 46.55 only when the tracker's 2-decimal scores are averaged) | FT |
| R2 | Section 3, item 1: "23.3 / 46.6 / 73.5 vs no SSL 20.7 / 43.2 / 72.0" | 46.6 | 46.5 (same score as R1) | FT |
| R3 | Section 3, item 1: "The older runs gave 17.8 / 41.9 / 72.3" | 41.9 | 41.8 (raw mean 41.8499; tracker 2-decimal mean 41.8500) | FT (`SARDet_to_ATR/outputs/finetune/*XA_dino_sardetssl*`) |
| R4 | Section 4 table, row 1: "agree at 1 % labels (+0.88) and not at all at 10 % (+0.02)" | +0.02 | +0.03 from raw fine-tune scores (0.0348); +0.02 (0.0217) only with the tracker's 2-decimal scores. +0.88 is exact (0.8835) | FZ, FT |
| R5 | Section 2, sentence "clearly larger than the repeat-to-repeat spread of about 0.5 points" | about 0.5 | pooled SD of one paired difference is 0.50 / 0.57 / 0.57 only for the frozen ATRNet-STAR test. Fine-tuned ATRNet-STAR test 0.84 / 0.96 / 0.65; detection 0.25 / 0.40 / 0.44; chip tests 0.40 to 2.48 | FZ, FT |
| R6 | Section 2 table, row "Brightness rule vs DINOSAR map", Strength cell "a tie within about half a point"; Section 5 Story 3 "by about half a point" | about half a point | SSL on SARDet-100K, differences of means: -0.59, -0.74, -0.52 (single repeats -0.04 to -1.12). SSL on FAIR-CSAR: +0.34, -0.13, -0.03 | FZ |
| R7 | Section 4 table, row 4: "It marks 5 spots on almost every picture" | almost every | 85.9 % of SARDet-100K pictures get 5 spots (80,782 of 94,034); 99.98 % get at least 1 | MEAS |
| R8 | Section 5 Story 1 "Weak points": "roughly what 60 to 110 extra labeled chips out of 652 would give, an estimate" | 60 to 110 | log-linear interpolation of the 1 % and 3 % fine-tuned scores: 94 chips (SSL on SARDet-100K) and 59 (SSL on FAIR-CSAR) on the random-crop curve of the same SSL images; 111 and 72 on the no-SSL curve. Range 59 to 111. Notes say "60 to 90" (`review_A_fix.md`) and "70 to 110" (`review_B_study.md`) | FT |

### Cannot verify from raw sources

| # | Where in the report | Stated | What I can say | Source |
|---|---|---|---|---|
| C1 | Section 2, "Cleanliness": "169 score comparisons: 158 exact, 11 rounding-only, 0 wrong" | 169 / 158 / 11 / 0 | matches note `audit_numbers.md` lines 15 to 16; the list of 169 is not stored, so not recounted | note |
| C2 | Section 3, item 3: DINOSAR "k-NN 11.78 to 19.76 and linear probe 19.87 to 22.84", ViT-S | same | matches notes `4_literature.md` line 114 and `audit_numbers.md` lines 107 to 109; not on disk | note |
| C3 | Section 0 item 3 "DINOSAR (2026)"; Section 4 "A 2026 preprint"; Section 5 "optical work since 2021" | same | matches note `4_literature.md` (DOI 10.1080/17538947.2026.2757416; Shaya, arXiv 2611.21827; NeurIPS 2021 references) | note |
| C4 | Section 5 Story 1: DINOSAR "7-million-picture mixed pool" | 7 million | matches note `4_literature.md` line 112 ("UniSAR-7M"); `audit_numbers.md` section 4 says the tile count itself was not confirmed | note |
| C5 | Section 4 table, row 3: "only about 5 distinct levels" | about 5 | matches note `2_where_it_helps.md` line 330. Raw drops in plain-background small crops: 33.4, 32.3, 18.3, 18.2, 13.4, 8.5, 5.8, 5.0, 0.7 | MEAS, note |
| C6 | Section 7 table, experiment 4: "under 10 GPU-hours" | under 10 | number of seeds not stated, so no figure to recompute. One ATRNet-STAR fine-tune takes 1.5 / 2.7 / 7.3 minutes at 1 / 3 / 10 % labels | FT (`train_minutes`) |
| C7 | Section 7 table, experiment 6: "about 3 GPU-hours per condition" | about 3 | design not stated. 24 scene-SSL models fine-tuned at all three label amounts took 4.61 hours on the standard test; at 10 % labels only, 2.93 hours | FT (`train_minutes`) |

One more fact next to experiment 7 and 8 ("about 22 GPU-hours per variant", verdict exact below): 22 is three repeats of
a clean SSL run. The one older-recipe SSL run on 512 px pictures recorded 22.954 GPU-hours for a single repeat
(`ssl_cost.gpu_hours` in `SARDet_to_ATR/outputs/finetune/20261117-182236_XA_dino_*/run_info.json`).

## Full table

### Header and section 0

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 1 | "12 agents: five ..., three ..., three ..., and one" | 12 = 5 + 3 + 3 + 1 | 5 + 3 + 3 + 1 = 12; note files present: 5 evidence, 3 stories, 3 reviews, 1 audit | exact | notes folder |
| 2 | "mean of 3 repeats"; "1 %, 3 %, 10 %" | 3; 3 amounts | 3 splits; 1pct, 3pct, 10pct in every source | exact | FT, FZ |
| 3 | 0.1 "(6 of 6 comparisons)" frozen, brightness vs random, both scene datasets | 6 of 6 at 3/3 | 6 of 6 at 3/3 | exact | FZ |
| 4 | 0.2 "survives only with few labels (1 % and 3 %) and is gone or slightly negative at 10 %" | - | fine-tuned 1 %: 26.1 vs 23.3 (3/3), 25.9 vs 24.1 (3/3); 3 %: 48.7 vs 46.5 (3/3), 47.8 vs 47.4 (3/3); 10 %: 73.9 vs 73.5 (2/3), 73.9 vs 74.4 (0/3) | exact | FT |
| 5 | 0.2 "The two chip tests show nothing or a small loss" | - | frozen: mean lower in 16 of 18, 0 at 3/3, 4 at 0/3; fine-tuned: 1 of 18 at 3/3 (SSL on ATRNet-STAR, FAIR-CSAR chips, 10 %: 44.1 vs 42.1), 3 at 0/3 | exact | FZ, FT |
| 6 | 0.3 "DINOSAR (2026)" | 2026 | see C3 | cannot verify (matches note) | note |
| 7 | 0.5 "Three checks" | 3 | experiments 1 to 3 in section 7 | exact | report |

### Section 1 table (brightness rule vs random crops, ATRNet-STAR test)

| # | Row, cell | Stated | Recomputed (raw means; per-repeat differences) | Verdict | Source |
|---|---|---|---|---|---|
| 8 | SARDet-100K frozen 1 % | 19.3 vs 16.2 (3/3) | 19.317 vs 16.229; +3.30, +3.15, +2.81 | exact | FZ |
| 9 | SARDet-100K frozen 3 % | 28.6 vs 23.5 (3/3) | 28.571 vs 23.485; +5.32, +4.73, +5.20 | exact | FZ |
| 10 | SARDet-100K frozen 10 % | 39.1 vs 33.7 (3/3) | 39.107 vs 33.691; +5.13, +5.78, +5.33 | exact | FZ |
| 11 | FAIR-CSAR frozen 1 % | 19.8 vs 17.6 (3/3) | 19.778 vs 17.559; +2.01, +2.50, +2.14 | exact | FZ |
| 12 | FAIR-CSAR frozen 3 % | 28.9 vs 25.9 (3/3) | 28.895 vs 25.908; +2.24, +2.87, +3.85 | exact | FZ |
| 13 | FAIR-CSAR frozen 10 % | 39.5 vs 36.2 (3/3) | 39.528 vs 36.152; +3.36, +3.00, +3.76 | exact | FZ |
| 14 | SARDet-100K fine-tuned 1 % | 26.1 vs 23.3 (3/3) | 26.117 vs 23.254; +4.04, +1.78, +2.77 | exact | FT |
| 15 | SARDet-100K fine-tuned 3 % | 48.7 vs 46.6 (3/3) | 48.715 vs 46.549 -> 48.7 vs 46.5; +3.58, +1.43, +1.49 | rounding-only (R1) | FT |
| 16 | SARDet-100K fine-tuned 10 % | 73.9 vs 73.5 (2/3) | 73.903 vs 73.486; +1.13, +0.15, -0.03 | exact | FT |
| 17 | FAIR-CSAR fine-tuned 1 % | 25.9 vs 24.1 (3/3) | 25.939 vs 24.101; +1.53, +1.79, +2.20 | exact | FT |
| 18 | FAIR-CSAR fine-tuned 3 % | 47.8 vs 47.4 (3/3) | 47.771 vs 47.373; +0.66, +0.44, +0.09 | exact | FT |
| 19 | FAIR-CSAR fine-tuned 10 % | 73.9 vs 74.4 (0/3) | 73.944 vs 74.437; -0.46, -0.62, -0.40 | exact | FT |
| 20 | ATRNet-STAR frozen 1 % | 30.7 vs 30.3 (2/3) | 30.654 vs 30.326; -0.01, +0.19, +0.80 | exact | FZ |
| 21 | ATRNet-STAR frozen 3 % | 43.0 vs 43.1 (1/3) | 42.977 vs 43.053; +0.67, -0.35, -0.55 | exact | FZ |
| 22 | ATRNet-STAR frozen 10 % | 56.3 vs 56.5 (1/3) | 56.252 vs 56.502; -0.63, +0.38, -0.51 | exact | FZ |
| 23 | ATRNet-STAR fine-tuned 1 % | 35.7 vs 34.7 (3/3) | 35.703 vs 34.697; +0.61, +0.84, +1.56 | exact | FT |
| 24 | ATRNet-STAR fine-tuned 3 % | 56.5 vs 56.7 (1/3) | 56.528 vs 56.731; +0.59, -0.56, -0.65 | exact | FT |
| 25 | ATRNet-STAR fine-tuned 10 % | 77.4 vs 77.8 (0/3) | 77.431 vs 77.833; -0.50, -0.29, -0.41 | exact | FT |
| 26 | "of 18 frozen comparisons none is higher in 3/3 and 4 are lower in 3/3" | 18; 0; 4 | 18; 0; 4 (SARDet-100K chips: SSL on SARDet-100K 10 %, SSL on FAIR-CSAR 3 % and 10 %; FAIR-CSAR chips: SSL on FAIR-CSAR 10 %) | exact | FZ |
| 27 | "SSL on FAIR-CSAR, SARDet-100K chips, 10 % labels: 90.2 vs 91.4, 0/3" | same | 90.186 vs 91.441; -2.06, -1.04, -0.67 | exact | FZ |

### Section 2

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 28 | "Of 180 ... comparisons" | 180 | 3 finders x (frozen 27 + fine-tuned 27 + detection 6) = 180 | exact | FZ, FT |
| 29 | "16 are solid ..., 16 are likely, and 148 are noise" | 16 / 16 / 148 | 16 / 16 / 148 with the rule in `1_ledger.md` section 4 (1 of the 16 solid and 6 of the 16 likely are negative: finder lower than random crops) | exact | FZ, FT |
| 30 | "repeat-to-repeat spread of about 0.5 points" | about 0.5 | see R5 | rounding-only (R5) | FZ, FT |
| 31 | Plain DINO vs ImageNet start: "frozen 27 of 27 comparisons in 3/3" | 27 of 27 | 27 of 27 | exact | FZ |
| 32 | "fine-tuned 27 of 33 in 3/3, none in 0/3" | 27 of 33; 0 | 27 at 3/3, 3 at 2/3, 3 at 1/3, 0 at 0/3 (all six on the SARDet-100K chip test) | exact | FT |
| 33 | "ATRNet-STAR test, fine-tuned, 1 %: SSL on ATRNet-STAR 34.7, on SARDet-100K 23.3, on FAIR-CSAR 24.1, no SSL 20.7" | 34.7 / 23.3 / 24.1 / 20.7 | 34.697 / 23.254 / 24.101 / 20.697 | exact | FT |
| 34 | "26.1 vs 23.3 and 25.9 vs 24.1 (3/3)" | same | same as rows 14, 17 | exact | FT |
| 35 | Strength of that row: "solid, small" | solid | see W2 | WRONG (W2) | FT |
| 36 | "73.9 vs 73.5 (2/3), 73.9 vs 74.4 (0/3), 77.4 vs 77.8 (0/3)" | same | same as rows 16, 19, 25 | exact | FT |
| 37 | Brightness vs DINOSAR map, frozen, SSL on SARDet-100K: "19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6" | same | 19.317 vs 19.909 (0/3); 28.571 vs 29.307 (0/3); 39.107 vs 39.627 (0/3) | exact | FZ |
| 38 | "(brightness behind in 9 of 9 pairs)" | 9 of 9 | 9 of 9 | exact | FZ |
| 39 | "tie with SSL on FAIR-CSAR" | - | 19.8 vs 19.4 (2/3); 28.9 vs 29.0 (1/3); 39.5 vs 39.6 (2/3) | exact | FZ |
| 40 | "a tie within about half a point" | about 0.5 | see R6 | rounding-only (R6) | FZ |
| 41 | SARMAE: "frozen, SSL on SARDet-100K, 10 %: 34.5 vs random 33.7" | same | 34.458 vs 33.691 (3/3) | exact | FZ |
| 42 | "with SSL on ATRNet-STAR lower than random (54.7 vs 56.5, 0/3)" | same (10 %) | 54.736 vs 56.502 (0/3), 10 % labels; also 0/3 at 1 % (29.7 vs 30.3) and 3 % (41.9 vs 43.1) | exact | FZ |
| 43 | Detection: "18.0 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 mAP (3/3 each)" | same | 18.046 vs 17.645 (3/3); 23.304 vs 22.806 (3/3); 30.282 vs 29.282 (3/3) | exact | FT |
| 44 | "consistent but under 1 point" | under 1 | see W1 | WRONG (W1) | FT |
| 45 | "The two chip tests: no gain, lean slightly negative when frozen" | - | see row 5 | exact | FZ, FT |
| 46 | "frozen, 10 %: random 33.7, brightness 39.1, SSL on ATRNet-STAR 56.5" | same | 33.691, 39.107, 56.502 | exact | FZ |
| 47 | "about a quarter of the gap (SARDet-100K)" | about 1/4 | (39.107 - 33.691) / (56.502 - 33.691) = 0.237 | exact | FZ |
| 48 | "about a sixth (FAIR-CSAR)" | about 1/6 | (39.528 - 36.152) / (56.502 - 36.152) = 0.166 | exact | FZ |
| 49 | "all 432 fine-tune scores ... match the tracker" | 432 | 432 read from raw folders (ATRNet-STAR test 117, SARDet-100K chips 117, FAIR-CSAR chips 117, detection 81; no-SSL runs included) | exact | FT |
| 50 | "(largest difference 0.005)" | 0.005 | 0.00497 | exact | FT, tracker |
| 51 | "169 score comparisons: 158 exact, 11 rounding-only, 0 wrong" | same | see C1 | cannot verify (matches note) | note |

### Section 3

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 52 | Item 1: "23.3 / 46.6 / 73.5" | same | 23.254 / 46.549 / 73.486 -> 23.3 / 46.5 / 73.5 | rounding-only (R2) | FT |
| 53 | "vs no SSL 20.7 / 43.2 / 72.0 (3/3 each)" | same | 20.697 / 43.207 / 71.998; 3/3, 3/3, 3/3 | exact | FT |
| 54 | "The older runs gave 17.8 / 41.9 / 72.3" | same | 17.763 / 41.850 / 72.277 -> 17.8 / 41.8 / 72.3 | rounding-only (R3) | FT (older runs) |
| 55 | "enlarged small pictures to 512 px and used fixed-pixel windows" | 512 px | older SSL config: `resize_rule: detector_512`, `zoom_range`; clean recipe: "cut from the ORIGINAL picture" (`CropPlacement/README.md` line 13, area-scale crops 0.4 to 1.0 and 0.05 to 0.4) | exact | run_info of older run, README |
| 56 | Item 2: "+9.4 points" | 9.4 | older object-crop model 27.168 minus older plain DINO 17.763 = 9.41 | exact | FT (older runs) |
| 57 | "(27.2 older, 26.1 clean)" | same | 27.168; 26.117 | exact | FT |
| 58 | "The clean comparison is 26.1 vs 23.3" | same | row 14 | exact | FT |
| 59 | Item 3: "k-NN 11.78 to 19.76 and linear probe 19.87 to 22.84" | same | see C2 | cannot verify (matches note) | note |
| 60 | Item 4: "six fine-tunes" for P4 | 6 | 6 (random crops and brightness rule, SSL on SARDet-100K, 1 % labels, 3 repeats) | exact | PRED, FT |
| 61 | "finished on the cluster 41 to 56 minutes before the predictions were committed" | 41 to 56 min | run finish times 10:11:49 to 10:26:14 on 2026-12-04; commit 7f526ecc at 11:07:36: 41 min 22 s to 55 min 47 s (assumes cluster and PC clocks in the same time zone) | exact | FT `run_info.json`, GIT |
| 62 | "the scores reached the PC three days later" | 3 days | first commit holding detection outputs: 93a45e7a, 2026-12-07 11:07:38 | exact | GIT |
| 63 | "P1 to P3 and P6 were written before their results existed" | - | P1 to P4 committed 2026-12-04 11:07:36 (P1b 11:29:41); SSL on ATRNet-STAR runs finished 14:37:26 to 14:52:31 that day; their fine-tunes started 2026-12-07 12:49. P6 note committed 2026-12-04 16:10:19; first commit of the looks results 2026-12-05 16:31:31 | exact | GIT, SSL, FT |
| 64 | "For P5 the per-source scores were already in the repository" | - | its six fine-tunes finished 2026-12-03 19:21 to 20:34; their 6 `eval_test_clean/metrics.json` files are in commit 36f05ad7, 2026-12-04 10:24:56, before the P5 note (16:10:19) | exact | GIT, FT |
| 65 | "5 held, 3 failed" | 5; 3 | held: P1 (35.7 vs 34.7, +1.0 < 1.8), P2 (35.7 vs 34.7, +1.0 < 2.5), P4 (18.0 vs 17.6), P6a (5.39 vs 4.86, 3/3), P6b (89.0 vs 88.7). Failed: P1b (+1.0, not 1.8 to 2.8), P3 (33.2 vs 34.7, -1.5), P5 (gain +0.86 on big-drop sources vs +0.94 on small-drop sources) | exact | FT, LK, PRED |
| 66 | Item 5: "69.6 % vs 53.1 %" (SSL on SARDet-100K) | same | 69.6 vs 53.1 (3/3) | exact | LK |
| 67 | "72.2 vs 70.8 (2/3) for SSL on FAIR-CSAR" | same | 72.2 vs 70.8 (2/3) | exact | LK |
| 68 | "79.7 vs 90.8 (0/3) for SSL on ATRNet-STAR" | same | 79.7 vs 90.8 (0/3) | exact | LK |
| 69 | "The share of response inside boxes rises with placement in every pair" | every pair | brightness rule 27 of 27 pairs (3 tests x 3 SSL datasets x 3 repeats); DINOSAR map 27 of 27; SARMAE 13 of 27 | exact for the brightness rule and the DINOSAR map; not true for SARMAE | LK |
| 70 | Item 6: "no solarization" | - | `solarization_p: 0.0` in all 36 SSL configs | exact | SSL |
| 71 | "a 4,096-output head" | 4,096 | `out_dim: 4096` in all 36 | exact | SSL |
| 72 | "an ImageNet start" | - | `initialization.kind: imagenet` in all 36 | exact | SSL |
| 73 | Item 7: "every one of its 94,034 pictures has a labeled object" | 94,034; all | 94,034 pictures; pictures without a labeled object: 0 | exact | MEAS |

### Section 4

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 74 | "after epoch 1 28.7 vs 22.1" | same | 28.67 vs 22.12 | exact | HIST |
| 75 | "after epoch 12 66.8 vs 66.5" | same | 66.79 vs 66.50 | exact | HIST |
| 76 | "after epoch 30 71.5 vs 72.0" | same | 71.50 vs 71.96 | exact | HIST |
| 77 | "agree at 1 % labels (+0.88)" | +0.88 | +0.8835 (24 scene-SSL models, SSL-dataset-and-repeat mean removed) | exact | FZ, FT |
| 78 | "not at all at 10 % (+0.02)" | +0.02 | +0.0348 from raw scores; +0.0217 with tracker 2-decimal scores | rounding-only (R4) | FZ, FT |
| 79 | "weak for SSL on FAIR-CSAR" | - | SSL on FAIR-CSAR, 10 % labels, validation: epoch 1 29.4 vs 27.2, epoch 12 68.1 vs 68.0, epoch 30 73.5 vs 73.3 | exact | HIST |
| 80 | "12.3 % plain-background small crops vs 40.7 % on SARDet-100K and 34.7 % on FAIR-CSAR" | same | 12.29; 40.66; 34.70 | exact | MEAS |
| 81 | "The brightness rule finds a spot on 92.5 % of chips" | 92.5 % | 60,492 of 65,387 = 92.51 % | exact | MEAS |
| 82 | "Across the 9 combinations (3 datasets x 3 finders)" | 9 | 9 | exact | MEAS, FZ |
| 83 | "(rank agreement +0.87)" | +0.87 | Spearman +0.867 at 1 %, 3 % and 10 % labels (frozen, ATRNet-STAR test) | exact | MEAS, FZ |
| 84 | "only about 5 distinct levels" | about 5 | see C5 | cannot verify (matches note) | MEAS, note |
| 85 | "the one test inside a dataset (P5) failed" | - | row 65 | exact | FT |
| 86 | "(loss 0.59 vs 0.87)" | same | final-epoch DINO loss, SSL on SARDet-100K, mean of 3: brightness rule 0.588, random crops 0.866 (lower in 27 of 27 placed runs) | exact | SSL |
| 87 | "It marks 5 spots on almost every picture" | - | see R7 | rounding-only (R7) | MEAS |
| 88 | "only 19.1 % of them sit on a labeled object (brightness rule 41.8 %, SARDet-100K)" | same | 19.12 %; 41.79 % | exact | MEAS |
| 89 | "vehicle about an eighth of the chip" | about 1/8 | median box share 12.60 % of the 128 x 128 chip over the 29,284 test chips (mean 17.56 %) | exact | ATR (XML files) |
| 90 | "A 2026 preprint" | 2026 | see C3 | cannot verify (matches note) | note |

### Section 5

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 91 | Story 1: DINOSAR "tested frozen only" | - | see W3 | WRONG per note (cannot recompute) | note |
| 92 | "a 7-million-picture mixed pool" | 7 million | see C4 | cannot verify (matches note) | note |
| 93 | "40.7 % (SARDet-100K), 34.7 % (FAIR-CSAR), against 12.3 % on ATRNet-STAR chips" | same | row 80 | exact | MEAS |
| 94 | "brightness rule (51 seconds for all of SARDet-100K)" | 51 | 51 | exact | SPOT |
| 95 | "the DINOSAR map (54 seconds)" | 54 | 54 | exact | SPOT |
| 96 | "SARMAE, 16,271 seconds" | 16,271 | 16,271 | exact | SPOT |
| 97 | "39.1 vs 33.7 ... and 39.5 vs 36.2 ... at 10 % labels, 3/3, same at 1 % and 3 %" | same | rows 8 to 13 | exact | FZ |
| 98 | "26.1 vs 23.3 and 25.9 vs 24.1 at 1 % labels (3/3); nothing at 10 %" | same | rows 14, 17, 16, 19 | exact | FT |
| 99 | "optical work since 2021" | 2021 | see C3 | cannot verify (matches note) | note |
| 100 | "3 repeats with different label draws and SSL seeds, three label amounts, four tests" | 3; 3; 4 | splits 1 to 3 with SSL seeds 0 to 2; 3 amounts; 4 tests | exact | SSL, FT |
| 101 | "(5 held, 3 failed)" | same | row 65 | exact | FT, LK |
| 102 | "60 to 110 extra labeled chips out of 652 ..., an estimate" | 60 to 110 | see R8 | rounding-only (R8) | FT |
| 103 | "out of 652" | 652 | 652 labeled chips at 1 % in repeat 1; 653 in repeats 2 and 3 | exact | FT `manifests.json` |
| 104 | Story 2: "frozen 27 of 27, fine-tuned 27 of 33" | same | rows 31, 32 | exact | FZ, FT |
| 105 | "own chips 34.7 vs scenes 23.3 / 24.1 vs no SSL 20.7, fine-tuned 1 %" | same | row 33 | exact | FT |
| 106 | "rank models the same at 1 % labels and differently at 10 %" | - | rows 77, 78 | exact | FZ, FT |
| 107 | "2026-11-13" (sponsors) | date | `claude_log.md` lines 775 and 823 | exact | project log |
| 108 | "23.3 vs 20.7" | same | 23.254 vs 20.697 (3/3) | exact | FT |
| 109 | "(800 vs 652 chips on ATRNet-STAR)" | 800; 652 | validation 800; training 652 (653 in repeats 2 and 3) | exact | FT `manifests.json`, FZ |
| 110 | Story 3: "behind the DINOSAR map in 9 of 9 pairs ..., by about half a point" | 9 of 9; 0.5 | 9 of 9; see R6 | exact; rounding-only (R6) | FZ |
| 111 | "(51 vs 54 seconds)" | same | 51; 54 | exact | SPOT |

### Section 7

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 112 | "None of the 36 SSL models is on the PC" | 36; none | 36 SSL run folders; 0 weight files in them and 0 `.pth` files anywhere under `CropPlacement/` | exact | SSL, file search |
| 113 | Exp. 1: "the 24 scene-SSL models" | 24 | 2 scene datasets x 4 placements x 3 repeats = 24 | exact | SSL |
| 114 | "The 10 MSTAR vehicle types ... (3,671 training and 3,203 test chips)" | 10; 3,671; 3,203 | 10 class folders with `HB*.tif`; 3,671 in `train`, 3,203 in `test` | exact | ATR |
| 115 | Exp. 4 "under 10 GPU-hours"; exp. 6 "about 3 GPU-hours per condition" | - | see C6, C7 | cannot verify | FT |
| 116 | Exp. 5 "about 3 GPU-hours" | about 3 | 24 scene-SSL models fine-tuned at 10 % labels: 2.93 hours | exact | FT `train_minutes` |
| 117 | Exp. 7: "harmful (17.8) to helpful (23.3, no SSL 20.7)"; exp. 7 and 8: "about 22 GPU-hours per variant" | 17.8; 23.3; 20.7; 22 | 17.763; 23.254; 20.697. Three repeats of a clean SSL run on SARDet-100K: 21.2 to 21.6 GPU-hours (FAIR-CSAR 22.4 to 22.6; ATRNet-STAR 21.1 to 21.4). See the note under the "Cannot verify" table about the older recipe | exact | FT, SSL `cost.gpu_hours` |
| 118 | Exp. 10: "Detection for SSL on ATRNet-STAR ... about 24 GPU-hours" | about 24 | no detection entries for SSL on ATRNet-STAR exist; 36 fine-tunes x mean 40.6 minutes (the 72 finished detection fine-tunes) = 24.4 hours | exact | FT `train_minutes` |

### Section 8 and 9

| # | Report text | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|---|
| 119 | "(26.1 vs 23.3 at 1 %)" | same | row 14 | exact | FT |
| 120 | "3/3 in 25 of 26 and 23 of 26 condition groups at 1 % labels" | 25 of 26; 23 of 26 | 25 of 26 (SSL on SARDet-100K; exception woodland background, 20.3 vs 19.0, 2/3) and 23 of 26 (SSL on FAIR-CSAR; exceptions large vehicles, bare soil, viewing direction 90 to 134 degrees, each 2/3). These are fine-tuned scores, and the 26 groups leave out the 40 vehicle types (with them: 35 of 66 for each scene dataset). At 3 % labels: 22 of 26 and 9 of 26. At 10 % labels: 8 of 26 and 3 of 26 | exact | SIT |
| 121 | "Effects quoted as solid are several times the repeat spread" | several times | frozen ATRNet-STAR test: mean differences 2.2 to 5.4 against a pooled SD of 0.50 to 0.57 (4 to 10 times); fine-tuned 1 %: 2.86 / 0.84 = 3.4 times (SSL on SARDet-100K), 1.84 / 0.84 = 2.2 times (SSL on FAIR-CSAR) | exact for frozen; about 2 to 3 times for fine-tuned 1 % | FZ, FT |
| 122 | "(800 validation vs 652 training chips on ATRNet-STAR)" | same | row 109 | exact | FT |
| 123 | Section 9 | no new numbers | - | - | - |

## TL;DR

- **What we tested and why.** Every number in the paper-case report was rebuilt from the raw run folders, the frozen
  probe file, the crop measurements, the SSL logs, the dataset folder and the git history, to see whether the report
  can be trusted as written.
- **What we found.** The scores are right. One last digit is off in two places (46.6 should be 46.5; 41.9 should be
  41.8), and one rank agreement is +0.03, not +0.02. Three small statements are wrong as worded: detection gain at
  10 % labels is 1.0 point, not "under 1 point"; the fine-tuned 1 % gain with SSL on FAIR-CSAR (25.9 vs 24.1) is
  "likely", not "solid", under the report's own rule; and "DINOSAR tested frozen only" disagrees with the earlier
  audit note (its page also has a detection table).
- **How good or bad.** Good. Nothing changes a headline or the verdict of the report.
- **What is next.** Fix the items listed at the top (W1 to W3, R1 to R8) before the report is shared.
