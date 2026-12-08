# Numbers audit of the three candidate stories (agent: audit, 2026-12-07)

Files audited: `story_A_fix.md`, `story_B_study.md`, `story_C_when_why.md` in this folder.
Job: check FACTS only, not arguments. Every entry of each claims table and every number in the story text
was recomputed from the raw sources. The other agents' notes (`1_ledger.md` and so on) were used only to look up a
definition (how "repeat noise" is defined) or to see which literature items the literature note itself marks as
unverified. They were not used as a source of truth.

Label convention in this note: everything in a "recomputed" column is MEASURED by my own scripts from the named
source, unless it is marked INFERRED or SPECULATION. Scores are means of 3 repeats. "x/3" = number of repeats
in which the first model of the comparison is higher.

## 0. Bottom line

- MEASURED: I found **no wrong score** in any of the three stories. 169 score comparisons ("first vs second, x/3")
  were rebuilt from the raw run folders and the frozen probe file: 158 exact, 11 rounding-only, 0 wrong.
- MEASURED: all crop-content shares, spot statistics, response measures, condition-group counts, SSL run facts,
  learning-curve numbers, tallies, sign tests and gap shares reproduce.
- **Three statements are wrong as worded** (the numbers behind them are right):
  1. Timing of prediction P4 (all three stories). The six detection fine-tunes that P4 is judged on had already
     finished on the cluster 41 to 56 minutes before the prediction file was committed. See section 2.1.
  2. "DINOSAR shows its crop result frozen only / no fine-tuned comparison" (stories B and C; story A in a
     weaker form). The same public results page has a SARDet-100K detection table with a random-crop DINO entry
     (54.22 AP) next to DINOSAR (55.28 AP). See section 2.2.
  3. Story B, section 5: "every model scored on 4 tests". The 12 models with SSL on ATRNet-STAR have no detection
     score. See section 2.3.
- A list of rounding-only items is in section 3, and of items I could not verify in section 4.

Verdict counts over the claims-table entries (one primary verdict per entry, counted by script from the tables
in sections 6 to 8):

| Story | Entries | exact | rounding-only | WRONG (wording) | cannot verify |
|---|---|---|---|---|---|
| A | 55 | 43 | 9 | 2 | 1 |
| B | 58 | 40 | 10 | 2 | 6 |
| C | 66 | 50 | 8 | 2 | 6 |

## 1. How I checked, and the sources

Helper scripts and their outputs are in `scratch/audit/` under this folder.

| Key used below | Raw source | Script |
|---|---|---|
| FP | `CropPlacement/outputs/frozen_probe/frozen_probe.csv` (351 lines; ATRNet-STAR: column `test_accuracy`; chip tests: `test_mean_per_class_accuracy`) | `aud.py`, `check_scores.py` |
| RAW-ATR | `SARDet_to_ATR/outputs/finetune/*/eval_test/metrics.json` (field `overall_accuracy`) | `aud.py` |
| RAW-CHIP | `SARDet_chips/outputs/finetune/*/eval_test_clean/metrics.json` and `FAIR_chips/outputs/finetune/*/eval_test_clean/metrics.json` (field `mean_per_class_accuracy`) | `aud.py` |
| RAW-DET | `CropPlacement/outputs/finetune/*/eval_best_test/metrics.json` (field `map`); no-SSL reference: `SARDet/baseline_SARDet/outputs/finetune/*` | `aud.py` |
| TR | `tracker/data/{classification,chips,fair_chips,detection}.json` (cross-check and page rounding only) | `aud.py` |
| ME | `CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.json` | `check_measure.py` |
| LK | `CropPlacement/outputs/analysis/looks_per_model.csv` | `check_measure.py` |
| SIT | `CropPlacement/outputs/analysis/situations.json` | `check_measure.py` |
| SSL | `CropPlacement/outputs/ssl/*/run_info.json` and `history.csv` | `check_measure.py` |
| HIST | `SARDet_to_ATR/outputs/finetune/*/history.csv` (validation accuracy per epoch) | `check_measure.py` |
| PRB | `CropPlacement/outputs/probes/*/probe_results.json` | `check_measure.py` |
| XML | ATRNet-STAR test `.xml` box files plus `SARDet_to_ATR/outputs/finetune/*/eval_test/predictions.csv` | `check_offset.py` |
| VER | `CropPlacement/outputs/verify/report.md`, `CropPlacement/outputs/tests_report.json`, `CropPlacement/README.md` | read; `check_integrity.py` |
| GIT | read-only `git log` of the repo, and the `finished` times in the run records | read |
| PRED | `CropPlacement/PREDICTIONS_2026-12-04.md`, `_note2.md`, `_note3.md` | read |
| WEB | public DINOSAR repository page `docs/results.md`, fetched 2026-12-07 through a page-summarizing tool (no private information was sent) | none |

Rounding convention of the project pages (read in `tracker/web/finetune.js` and `frozen.js`): a score is the mean
of 3 repeats rounded to 1 decimal, half up; the tracker stores each fine-tuned accuracy rounded to 2 decimals first.
I computed every fine-tuned comparison twice: from the unrounded raw values and with the page convention. A number
that matches only under the page convention is marked "rounding-only".

Integrity checks (all MEASURED, `aud.py`, `check_integrity.py`):

- 432 fine-tuned scores rebuilt from the raw run folders; largest difference to the tracker value 0.00497 points.
- 351 frozen probe lines; each backbone fingerprint in FP equals the fingerprint recorded by the fine-tunes of
  the same SSL model and repeat (0 mismatches). Some fine-tune records carry no fingerprint field.
- 396 fine-tunes of SSL models (108 ATRNet-STAR + 108 SARDet-100K chips + 108 FAIR-CSAR chips + 72 detection).
- `CropPlacement/outputs/verify/report.md`: 36 of 36 SSL runs, 396 of 396 fine-tunes, 27 of 27 placed runs, 0 failed
  checks. `tests_report.json`: 21 entries, all pass.
- 432 of 432 fine-tune run records carry `git.uncommitted_changes: true` (story B says this; A and C do not).
- Fine-tune recipe of all 117 ATRNet-STAR fine-tunes (108 of SSL models + 9 with no SSL): 30 epochs, batch 64,
  AdamW, learning rate 0.0005, weight decay 0.01, cosine schedule. The no-SSL run and the SSL-model run differ only
  in the starting weights (config comparison, 10 % labels).

## 2. Statements that are WRONG as worded

### 2.1 Timing of the predictions (A section 10 and A:L2; B:Q1 "written before results" and section 10; C section 4 and C:P0)

MEASURED (GIT):

- Prediction file with P1 to P4: commit `7f526ecc`, 2026-12-04 11:07:36 -0500. Note 2 (P1b): 11:29. Note 3 (P5, P6):
  16:10. Frozen probe results: commit of 2026-12-07 15:50. These times match C:P0 exactly.
- P4 is judged on six detection fine-tunes (SSL on SARDet-100K, 1 % labels, random crops and brightness rule, 3
  repeats). Their run records give finish times of 2026-12-04 10:11:49 to 10:26:14, which is 41 to 56 minutes
  BEFORE the commit. 19 of the 72 detection fine-tunes had finished before 11:07. The detection results reached the
  PC repository on 2026-12-07 at 11:07 (commit `93a45e7a`).
- P1 to P3: the SSL runs on ATRNet-STAR finished 14:37 to 14:52 on 2026-12-04 and their fine-tunes ran on 2026-12-07,
  so "committed before the result existed" is correct for P1, P1b, P2, P3.
- P6: first commit of the response-measure code is 2026-12-05 16:31, after note 3. Correct.
- P5: its six fine-tunes finished 2026-12-03 19:21 to 20:34, and their per-source accuracies were in the repository
  from 10:24 on 2026-12-04 (commit `36f05ad7`), before note 3 (16:10). Only the grouping into "big-drop" and
  "small-drop" sources was new. Story C words this correctly; stories A and B do not.

Verdict: "committed before the results existed" is WRONG for P4 and loose for P5. What the data support is
"committed before these results were collected to the PC and looked at". That nobody had seen the P4 scores on
the cluster cannot be verified from files. INFERRED: cluster clock and PC clock are in the same time zone (both
in Pittsburgh); if not, the 41 to 56 minutes change.

### 2.2 "DINOSAR reports the frozen side only" (B section 3, B section 9, B:L1; C section 2, C section 9, C:L1; A section 9, A:L1)

MEASURED (WEB, through a summarizing tool, wording to be rechecked by a person): the public results page has

- the crop ablation table (ViT-S/16, UniSAR-7M, 5 epochs, frozen evaluation on ATRNet-STAR 40 classes):
  random-crop DINO 11.78 (k-NN, k = 1), 13.30 (k-NN, k = 5), 19.87 (linear probe); full content-aware method 19.76,
  21.98, 22.84. This matches the stories.
- a table "Object detection: SARDet-100K, 1x schedule" with "Random-crop DINO (UniSAR-7M)" at 54.22 AP and
  "DINOSAR-B/16 (UniSAR-7M)" at 55.28 AP. `4_literature.md` line 115 quotes the same two numbers.

So "the crop ablation table is frozen only" is correct, but "it shows no fine-tuned comparison of the two" (B),
"DINOSAR shows its crop result frozen only" and "reports the frozen side only" (C) are not supported: a detection
comparison of random-crop DINO against the content-aware model is on the same page, on the same detection dataset
this project uses. Cannot verify from the page: whether the detector's backbone is frozen, and which backbone the
random-crop entry uses. No story quotes 54.22 vs 55.28. This matters for the novelty wording, not for our scores.

### 2.3 Story B, section 5: "every model scored on 4 tests at 3 label amounts"

MEASURED: detection was not run for the 12 models with SSL on ATRNet-STAR. 432 = 351 classification fine-tune
scores + 81 detection scores (9 model kinds x 9). B's own entries A6 and G7 say this correctly; only the sentence in
section 5 is wrong.

## 3. Rounding-only items (no verdict changes)

| Where | Stated | Recomputed | Note |
|---|---|---|---|
| A:B1, B:G1, B:D1, B:D3, A:R3, B:C2, C:B1, C:R6 | ATRNet-STAR test, fine-tuned, 3 % labels, SSL on SARDet-100K, random crops: 46.6 | raw mean 46.549, page mean 46.5500 | 46.5 from unrounded values, 46.6 with the page convention |
| B:G5, B:D5 | FAIR-CSAR chip test, fine-tuned, 3 % labels, SSL on ATRNet-STAR, random crops: 33.4 | raw mean 33.350 | 33.3 or 33.4 |
| A:N5 | FAIR-CSAR chip test, fine-tuned, 3 % labels, SSL on SARDet-100K, brightness rule 32.7 vs random crops 32.6 (2/3) | raw means 32.649 vs 32.616 | 32.6 vs 32.6 from unrounded values |
| A:R7, B:C6, C:N8, P4 in all three | detection, 1 % labels, SSL on SARDet-100K, brightness rule 18.1 vs random crops 17.6 (3/3) | raw means 18.046 vs 17.645 | unrounded difference 0.40, not 0.5 |
| A:R3, A:R4 | per-repeat differences +2.76, +1.78, +0.45 | +2.77, +1.79, +0.44 from raw values | last digit |
| A:R5, B:A9, C:R8 | repeat noise, frozen, ATRNet-STAR test: 0.51 / 0.56 / 0.57 | 0.50 / 0.57 / 0.57 (0.5043, 0.5654, 0.5688) | A's ratio "2.01 / 0.51 = 3.9" becomes 4.0 |
| B:A9 | repeat noise, fine-tuned: ATRNet-STAR 0.84 / 0.96 / 0.66; FAIR-CSAR chips 1.49 / 1.80 / 1.75 | 0.84 / 0.96 / 0.65 (0.66 with tracker values); 1.49 / 1.80 / 1.74 | last digit |
| B:E3, C:M8 | rank agreement frozen vs fine-tuned: SARDet-100K chip test 10 % labels +0.53; inside scene archives 10 % labels +0.02 | +0.54 and +0.03 from raw values; +0.53 and +0.02 from tracker values | last digit |
| B:E4 | lead after epoch 1: 6.6 (28.7 vs 22.1) | unrounded lead 6.5 | difference of rounded means |
| C:I3 | validation chips, frozen, SSL on SARDet-100K, brightness rule vs random crops: 19.2 vs 15.2, 26.2 vs 21.9, 35.6 vs 31.2 | exact means 19.25 vs 15.25, 26.25 vs 21.875, 35.625 vs 31.25 (3/3 each) | page convention gives 19.3 vs 15.3, 26.3 vs 21.9, 35.6 vs 31.3 |
| A:K2, C:C1 vs B:A4 | ATRNet-STAR fine-tune minutes 1.6 / 2.7 / 7.5 (A, C) vs 1.6 / 2.8 / 7.6 (B) | 1.64 / 2.75 / 7.52 with the 9 no-SSL runs; 1.64 / 2.77 / 7.56 for the fine-tunes of the 36 SSL models | both right for their population; 2.75 is a rounding edge |
| C:M9 | labeled images "653, 1,963, 6,542"; "roughly 300, 900 and 3,000" weight updates | per repeat 652 / 653 / 653, 1,961 / 1,962 / 1,963, 6,542 / 6,543 / 6,542; updates 330 / 930 / 3,090 (last partial batch kept) | C mixes repeats and rounds the updates down; A:M7 has the exact values |
| A:FX2, A:E-cost, C:C1 vs B:A3 | SSL run "7.0 to 7.8 hours" (A, C) vs "6.9 to 7.6 GPU-hours" (B) | wall time 417.83 to 467.01 minutes (6.96 to 7.78 h); field `cost.gpu_hours` 6.907 to 7.593, sum 260.8 | A and C use wall hours and then call the multiples "GPU-hours" |

## 4. Items I could not verify

| Where | Statement | Why |
|---|---|---|
| A:L2, B:Q1, C:P0 | nobody had seen the detection scores when P4 was committed | no file can show this; the runs had finished (section 2.1) |
| A:L1, C:L1, `4_literature.md` | DINOSAR trained on 7,047,666 tiles; ablation is a "mean of 3 runs" | the results page I fetched says "UniSAR-7M" and shows plus-minus values; it does not give the tile count or the number of runs |
| B:L2 | the published frozen scores 60.79 / 44.12 / 45.25 "use all labels" | the three numbers are on the page (linear probe); the page does not use the words "all labels" in what the tool returned |
| B:L3, and C section 9 text | smallest published SSL model with ATRNet-STAR numbers is DINOSAR ViT-S, 21.4 M parameters | marked "earlier check" in the literature note; not reopened by anyone today |
| B:L4, C:L5 | Shaya (2026): 63.3 % accuracy with the vehicle region zeroed out | not opened by me |
| C:L2, C:L3, C:L4 | Van Gansbeke et al. 53.0 vs 53.0 AP; Inkawhich about 36 vs about 4 points; Object-Aware Cropping 58.6 vs 49.8 and 68.0 vs 67.5; ContrastiveCrop 64.89 vs 64.40 | not opened by me; they match `4_literature.md`. The literature note says the evaluation mode of the OpenImages number is "not stated outright" |
| A section 11, C section 9 | Zhu et al., "Coarse Is Better?" | the literature note opened the abstract only, its numbers come from an earlier check, venue not shown; C has no claim id for it |
| A:L2, B:L6, C section 9 | venues and years of Purushwalkam and Gupta, MAE, CAST, SARATR-X and others | the literature note marks several venues as unconfirmed |
| A:L2, B:L7, C:L6 | IGARSS 2027 deadline around 10 or 11 January 2027 | third-party listing only; all three stories carry this caveat |
| A:L2, B:L7 | sponsors' request of 2026-11-13 | from `5_history.md`; meeting notes not opened by me |
| A:E-cost, B:X1, C section 13 | "about 3 GPU-hours", "under 10 GPU-hours", "50 to 60 GPU-hours", "45 to 48 GPU-hours", CPU-hour figures | planning estimates copied from `5_history.md` and `3_why.md`; they match those notes but are not measurements |
| C:M12 | the 4,000 pictures of the source-dataset probe are "validation scenes" | `probe_results.json` gives `n_images` 4000; I did not confirm which split they come from |
| C section 13 | "about 37,000 chips" | not a stored number; 29,284 test + 800 validation + 6,542 labeled = 36,626 (INFERRED) |
| B:W6 | 663 of 29,284 test chips have no near-copy in training | the heading of `PaperChecks/outputs/paired_stats.md` says "663 chips, 40 classes"; I did not recount from images |

## 5. Other flags

### 5.1 Numbers or facts in the text that are missing from the story's claims table

- Story C: the Zhu et al. paper and the "smallest SSL model is DINOSAR ViT-S, 21.4 M" statement (section 9) have no
  claim id. Newell and Deng and MAE are cited under [L2, L3], which are the ids of other papers.
- Story B: "0 differences in the ledger check" and "all run records say uncommitted changes" (section 12) have no
  claim id. The second is true (432 of 432, MEASURED).
- Story A: nothing material. "9 of 9" detection pairs is implied by A:R7 and is correct (per-repeat differences
  +0.06, +0.56, +0.59; +0.86, +0.51, +0.12; +0.83, +1.38, +0.79).
- All three stories: the published detection comparison 54.22 vs 55.28 AP (section 2.2) is in `4_literature.md`
  and in none of the stories.

### 5.2 Comparisons that give a bare difference without both scores

- Story A, section 1 (one-sentence claim): "2 to 5 points better" (frozen) and "2 to 3 points better" (fine-tuned,
  1 % labels). The scores are in A:R1 to R4 (for example frozen, 10 % labels, SSL on SARDet-100K: 39.1 vs 33.7).
- Story A, section 6: "+2.01 to +5.78", "mean +3.7", "+1.2" appear without scores. Recomputed: 18 of 18 frozen
  paired differences positive, +2.01 to +5.78; mean over the 6 SSL-model pairs +3.70 frozen and +1.20 fine-tuned.
- Story A:R0 and story B:C6: detection gain "0.5 to 1.0" mAP points. These are differences of rounded means
  (18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3). Unrounded: 0.40, 0.50, 1.00.
- Story B, section 4: "roughly 2 to 4 points ... 1 to 2 mAP" and "lead of 6.6 points".
- Story C: "+2.01" (smallest frozen paired difference) and "+1.3 to +1.6". The second is 8.5 points of
  plain-background crops removed times 0.152 to 0.187 points per point = 1.29 to 1.59. It is a multiplication by
  the range of four ratios, not a fitted line, although C:M5 calls it "a line through the scene sets".

### 5.3 Statements about published papers that the literature note marks as unverified

- DINOSAR: facts come from the repository pages; the journal article was not read (HTTP 403). Unqualified
  sentences in story C section 2 ("None of them reports how many crops are actually empty", "Nobody states the
  boundaries", "does not report where its crops do not help") and section 9 are stronger than what was checked.
- "Smallest SSL model with ATRNet-STAR numbers": earlier check only. B:L3 says so; B section 2 and C section 9 do not.
- Zhu et al.: abstract only, earlier-check numbers, venue not shown.
- Mishra et al. OpenImages number: evaluation mode "not stated outright".
- Venues unconfirmed for several optical papers; IGARSS date third-party only.

### 5.4 Things a reader of the run records may ask about (not errors in the stories)

- The no-SSL reference runs for the chip tests and for detection are older than the clean study: SARDet-100K chip
  test 2026-11-19 and 11-20, FAIR-CSAR chip test 2026-11-22, detection 2026-11-13 and 11-14 (ATRNet-STAR: 2026-12-03).
  MEASURED for one pair per test (10 % labels, repeat 1): the recorded settings differ only in the starting
  weights (plus the data folder location for detection). I did not compare the code versions. Every "plain DINO vs
  no SSL" comparison on the chip tests and on detection (B:G3 to G7, C:N7) leans on these older references.
- The SSL run records of the clean study still carry the inherited field `views.resize_rule: detector_512` from
  `SARDet/shared/ssl_common.json`. `CropPlacement/README.md` and `CropPlacement/pictures.py` say crops are cut from
  the original picture with no 512 px step, and no `.py` file under `CropPlacement` reads that field (grep).
  INFERRED: the field is unused in the clean runs. I did not trace the code path end to end.

## 6. Story A, claims table

| Claim id | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|
| A:B1 | ATRNet-STAR test, fine-tuned, SSL on SARDet-100K, random crops vs no SSL: 23.3 vs 20.7, 46.6 vs 43.2, 73.5 vs 72.0 (3/3 each) at 1 / 3 / 10 % labels | identical with the page convention; 46.6 is a rounding edge (raw mean 46.549) | rounding-only | RAW-ATR, TR |
| A:B2 | same, SSL on FAIR-CSAR: 24.1 vs 20.7, 47.4 vs 43.2, 74.4 vs 72.0 (3/3 each) | identical | exact | RAW-ATR |
| A:B3 | frozen probe: SSL on SARDet-100K 16.2 vs 10.1, 23.5 vs 13.9, 33.7 vs 19.2; SSL on FAIR-CSAR 17.6 vs 10.1, 25.9 vs 13.9, 36.2 vs 19.2 (3/3 each) | identical | exact | FP |
| A:B4 | SSL on ATRNet-STAR, random crops vs no SSL: frozen 30.3 / 43.1 / 56.5 vs 10.1 / 13.9 / 19.2; fine-tuned 34.7 / 56.7 / 77.8 vs 20.7 / 43.2 / 72.0 (3/3 each) | identical | exact | FP, RAW-ATR |
| A:D1 | plain-background share, random crops: small crops 40.7 / 34.7 / 12.3 %, large crops 8.4 / 19.1 / 0.1 % (SARDet-100K / FAIR-CSAR / ATRNet-STAR); ratios 3.3 and 2.8; 65,387 chips | identical; ratios 3.31 and 2.82; pictures 94,034 / 19,036 / 65,387 | exact | ME |
| A:D2 | SARDet-100K small crops, random vs brightness rule: object in center 4.5 vs 15.5 %; whole object off-center 28.5 vs 55.8 % | identical | exact | ME |
| A:D3 | plain-background small crops after placement: brightness rule 7.3 / 16.4 / 3.8 %; DINOSAR map 8.3 / 16.5 / 6.5 %; SARMAE 27.3 / 29.7 / 11.6 % | identical | exact | ME |
| A:D4 | 12,737 of 19,036 FAIR-CSAR tiles have no labeled object | identical | exact | ME |
| A:D5 | pictures with no brightness spot 11.1 / 16.7 / 7.5 %; spots on a labeled object on SARDet-100K: brightness rule 41.8 %, SARMAE 19.1 %; SARMAE 5 spots on 85.9 % of SARDet-100K pictures | identical | exact | ME |
| A:FX0 | recipe: 2 large crops of 40 to 100 % area, 8 small of 5 to 40 %; rule: top 2 %, 3 standard deviations, at most 5 spots, spot in the middle part of the crop, no labels | matches the README and the crop settings stored in the run records (0.4 to 1.0, 0.05 to 0.4, 8 small crops, spot offset range 0.25 to 0.75) | exact | VER, SSL |
| A:FX1 | crop code equals torchvision's in tests with 200,000 draws; all tests pass | README says 200,000 draws per shape; `tests_report.json` has 21 entries, all pass | exact | VER |
| A:FX2 | SSL wall time 418 to 467 minutes (7.0 to 7.8 hours), 36 runs; peak GPU memory 9.19 GB in all 36 | 417.83 to 467.01 minutes (6.96 to 7.78 h); 9.19 GB in all 36 | exact | SSL |
| A:FX3 | SARMAE model file 1.36 GB; 16,271 s to map the SARDet-100K pool | both figures are in `claude_log.md` lines 1097 and 1284 | exact | `claude_log.md` |
| A:R1 | frozen, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops: 19.3 vs 16.2 (+3.30, +3.15, +2.81); 28.6 vs 23.5 (+5.32, +4.73, +5.20); 39.1 vs 33.7 (+5.13, +5.78, +5.33); 3/3 each | identical, including the per-repeat differences | exact | FP |
| A:R2 | same, SSL on FAIR-CSAR: 19.8 vs 17.6 (+2.01, +2.50, +2.14); 28.9 vs 25.9 (+2.24, +2.87, +3.85); 39.5 vs 36.2 (+3.36, +3.00, +3.76); 3/3 each | identical | exact | FP |
| A:R3 | fine-tuned, SSL on SARDet-100K, brightness rule vs random crops: 26.1 vs 23.3 (3/3; +4.04, +1.78, +2.76); 48.7 vs 46.6 (3/3; +3.58, +1.43, +1.49); 73.9 vs 73.5 (2/3; +1.13, +0.15, -0.03) | identical with the page convention; raw values give +2.77 for the third repeat at 1 % and 46.5 for the random-crop mean at 3 % | rounding-only | RAW-ATR, TR |
| A:R4 | same, SSL on FAIR-CSAR: 25.9 vs 24.1 (3/3; +1.53, +1.78, +2.20); 47.8 vs 47.4 (3/3; +0.66, +0.45, +0.09); 73.9 vs 74.4 (0/3; -0.46, -0.62, -0.40) | identical with the page convention; raw values give +1.79 and +0.44 | rounding-only | RAW-ATR, TR |
| A:R5 | 18 of 18 frozen paired differences positive, +2.01 to +5.78; noise 0.51 to 0.57; 6 of 6 pairs, mean +3.7 frozen and +1.2 fine-tuned; sign test p = 0.031 | 18 of 18, +2.01 to +5.78; noise 0.50 / 0.57 / 0.57; 6 of 6 and 6 of 6, means +3.70 and +1.20; p = 0.03125 | rounding-only | FP, RAW-ATR |
| A:R0 | differences of rounded means: frozen 3.1, 5.1, 5.4 and 2.2, 3.0, 3.3; fine-tuned 1 % labels 2.8 and 1.8; detection 0.5, 0.5, 1.0 | identical as differences of rounded means; unrounded detection differences 0.40, 0.50, 1.00 | rounding-only | arithmetic |
| A:R6 | share of the frozen gap closed: SSL on SARDet-100K 22 / 26 / 24 %; SSL on FAIR-CSAR 17 / 17 / 17 % | 21.9 / 26.0 / 23.7 % and 17.4 / 17.4 / 16.6 % | exact | FP |
| A:R7 | detection, brightness rule vs random crops: SSL on SARDet-100K 18.1 vs 17.6 (3/3; +0.06, +0.56, +0.59), 23.3 vs 22.8 (3/3), 30.3 vs 29.3 (3/3); SSL on FAIR-CSAR 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3) | identical with the page convention; 18.1 is a rounding edge (raw mean 18.046) | rounding-only | RAW-DET, TR |
| A:R8 | frozen, DINOSAR map vs random crops: SSL on SARDet-100K 19.9 vs 16.2, 29.3 vs 23.5, 39.6 vs 33.7; SSL on FAIR-CSAR 19.4 vs 17.6, 29.0 vs 25.9, 39.6 vs 36.2 (3/3 each) | identical | exact | FP |
| A:R9 | frozen, brightness rule vs DINOSAR map: SSL on SARDet-100K 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each); SSL on FAIR-CSAR 19.8 vs 19.4 (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) | identical | exact | FP |
| A:R10 | frozen, SARMAE vs random crops: SSL on SARDet-100K 16.5 vs 16.2 (2/3), 24.7 vs 23.5 (3/3), 34.5 vs 33.7 (3/3); SSL on FAIR-CSAR 18.7 vs 17.6, 27.2 vs 25.9, 37.7 vs 36.2 (3/3 each) | identical (18.7 is the mean 18.750, a rounding edge) | exact | FP |
| A:R11 | 3/3 higher in 25 of 26 condition groups (SSL on SARDet-100K) and 23 of 26 (SSL on FAIR-CSAR); none 0/3 | identical; the group not at 3/3 with SSL on SARDet-100K is woodland background (2/3) | exact | SIT |
| A:R12 | validation chips, frozen, SSL on FAIR-CSAR, 10 % labels, brightness rule vs random crops: 37.5 vs 33.5 (3/3) | 37.5000 vs 33.5417 (3/3) | exact | FP |
| A:N1 | frozen, SSL on ATRNet-STAR, brightness rule vs random crops: 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3) | identical | exact | FP |
| A:N2 | fine-tuned, SSL on ATRNet-STAR: 35.7 vs 34.7 (3/3; +0.61, +0.84, +1.56), 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3) | identical | exact | RAW-ATR |
| A:N3 | SARMAE vs random crops, SSL on ATRNet-STAR: frozen 29.7 vs 30.3, 41.9 vs 43.1, 54.7 vs 56.5 (0/3 each); fine-tuned 1 % labels 33.2 vs 34.7 (0/3) | identical | exact | FP, RAW-ATR |
| A:N4 | SARDet-100K chip test, SSL on SARDet-100K, brightness rule vs random crops: frozen 78.1 vs 78.3 (1/3), 87.1 vs 87.7 (1/3), 92.3 vs 92.8 (0/3); fine-tuned 83.3 vs 82.8 (2/3), 92.2 vs 92.6 (0/3), 97.1 vs 97.1 (2/3) | identical | exact | FP, RAW-CHIP |
| A:N5 | FAIR-CSAR chip test, SSL on SARDet-100K: frozen 24.0 vs 24.4 (1/3), 26.6 vs 26.8 (2/3), 34.0 vs 33.7 (2/3); fine-tuned 27.1 vs 26.9, 32.7 vs 32.6, 42.4 vs 42.3 (2/3 each) | identical with the page convention; 32.7 is a rounding edge (raw mean 32.649, so 32.6 vs 32.6 unrounded) | rounding-only | FP, RAW-CHIP, TR |
| A:N6 | frozen, SSL on FAIR-CSAR, brightness rule vs random crops: SARDet-100K chip test 84.0 vs 85.7 (0/3) at 3 %, 90.2 vs 91.4 (0/3) at 10 %; FAIR-CSAR chip test 32.5 vs 34.4 (0/3) at 10 % | identical | exact | FP |
| A:N7 | fine-tuned, 10 % labels, brightness rule vs random crops: 73.9 vs 74.4 (0/3) SSL on FAIR-CSAR; 77.4 vs 77.8 (0/3) SSL on ATRNet-STAR | identical | exact | RAW-ATR |
| A:N8 | 18 frozen chip-test comparisons, brightness rule vs random crops: 0 are 3/3 higher, 4 are 0/3 | 18 comparisons: 0 at 3/3, 3 at 2/3, 11 at 1/3, 4 at 0/3 | exact | FP |
| A:N9 | FAIR-CSAR chip test, overall accuracy, fine-tuned, SSL on SARDet-100K, brightness rule vs random crops: 46.1 vs 44.5 (2/3), 53.5 vs 51.1 (3/3), 62.2 vs 60.9 (3/3) | identical. The frozen probe does not show it: 45.6 vs 44.9 (2/3), 51.9 vs 51.9 (2/3), 56.0 vs 55.9 (1/3) | exact | RAW-CHIP, FP |
| A:M1 | response share in the vehicle box, brightness rule vs random crops: 27.5 vs 24.4 % (3/3) SSL on SARDet-100K, 27.7 vs 24.9 % (3/3) SSL on FAIR-CSAR; strongest response in the box 69.6 vs 53.1 % (3/3), 72.2 vs 70.8 % (2/3); boxes cover 16.99 % | identical; 1,000 chips | exact | LK |
| A:M2 | SSL on ATRNet-STAR: share in box 34.4 vs 32.9 % (3/3); strongest response in box 79.7 vs 90.8 % (0/3) | identical | exact | LK |
| A:M3 | rank agreement over 9 combinations: drop in plain-background small crops about +0.87 (ledger 0.88); rise in object crops +0.47 | +0.867 at each of the 3 label amounts; +0.883 when the gain is averaged over label amounts; object crops +0.467 | exact | ME, FP |
| A:M4 | validation curves, SSL on SARDet-100K, brightness rule vs random crops, 10 % labels: epoch 1 28.7 vs 22.1, epoch 12 66.8 vs 66.5, epoch 30 71.5 vs 72.0; mean lead +3.4, +0.6, -0.3. 1 % labels: +3.1, +4.3, +3.7 | identical (+3.42, +0.63, -0.30; +3.12, +4.26, +3.70) | exact | HIST |
| A:M5 | vehicle box covers the chip center in 64.7 % of 29,284 test chips; fine-tuned, 1 % labels, SSL on SARDet-100K, brightness rule vs random crops: 29.3 vs 26.4 (3/3) where it does, 20.4 vs 17.5 (3/3) where it does not | 64.69 % (18,944 and 10,340 chips); 29.3 vs 26.4 (3/3); 20.4 vs 17.5 (3/3) | exact | XML |
| A:M6 | final DINO loss, brightness rule vs random crops: 0.59 vs 0.87, 0.39 vs 1.03, 0.65 vs 1.35 | 0.588 vs 0.866, 0.393 vs 1.027, 0.646 vs 1.355 | exact | SSL |
| A:M7 | weight updates about 330 / 930 / 3,090; 652 / 1,961 / 6,542 labeled images, batch 64, 30 epochs | identical for repeat 1 (the other repeats have 653, 1,962 or 1,963, 6,543 or 6,542 images; same update counts) | exact | FP, RAW-ATR |
| A:M8 | 10 % labels: best frozen scene-archive model 39.6 vs no SSL fine-tuned 72.0; brightness rule from SARDet-100K 39.1 frozen vs 73.9 fine-tuned | identical (DINOSAR map: 39.627 from SARDet-100K, 39.557 from FAIR-CSAR) | exact | FP, RAW-ATR |
| A:P1 | fine-tuned, 1 % labels, SSL on ATRNet-STAR, brightness rule vs random crops: 35.7 vs 34.7 (3/3), predicted below 1.8 | identical; threshold as written in the prediction file | exact | RAW-ATR, PRED |
| A:P1b | same numbers; predicted between 1.8 and 2.8; failed | identical | exact | RAW-ATR, PRED |
| A:P2 | DINOSAR map vs random crops: 35.7 vs 34.7 (3/3), predicted below 2.5 | identical | exact | RAW-ATR, PRED |
| A:P3 | SARMAE vs random crops: 33.2 vs 34.7 (0/3), predicted between -1.0 and +1.0 | identical | exact | RAW-ATR, PRED |
| A:P4 | detection, SSL on SARDet-100K, 1 % labels, brightness rule vs random crops: 18.1 vs 17.6 (3/3) | 18.1 vs 17.6 with the page convention (raw 18.046 vs 17.645, 3/3). The six runs had finished before the prediction was committed (section 2.1) | rounding-only | RAW-DET, GIT |
| A:P5 | SARDet-100K chip test, fine-tuned, 1 % labels, SSL on SARDet-100K: big-drop sources 95.6 vs 94.8 (3/3); small-drop sources 91.4 vs 90.4 (2/3) | identical (11,339 and 12,358 chips) | exact | SIT |
| A:P6 | SARDet-100K test scenes, frozen, SSL on SARDet-100K, brightness rule vs random crops: 5.4 vs 4.9 % (3/3); 89.0 vs 88.7 % (2/3) | identical | exact | LK |
| A:C1 | 36 of 36 SSL runs; 0 failed checks; 396 of 396 fine-tunes; 27 of 27 placed runs; 432 scores rebuilt, largest difference 0.005; 351 frozen entries fingerprint-matched | identical; largest difference 0.00497; 351 of 351 fingerprints match | exact | VER, RAW, FP |
| A:K2 | ATRNet-STAR fine-tune minutes 1.6 / 2.7 / 7.5 | 1.64 / 2.75 / 7.52 including the 9 no-SSL runs; 1.64 / 2.77 / 7.56 without them | rounding-only | RAW-ATR, TR |
| A:L1 | DINOSAR crop ablation: k-NN 11.78 vs 19.76; linear probe 19.87 vs 22.84; frozen only; about 7 million tiles (7,047,666); ViT-S/16, 5 epochs, mean of 3 runs | the four scores, ViT-S/16, 5 epochs and "UniSAR-7M" are on the page. Not on the page I fetched: 7,047,666 and "3 runs". "Frozen only" holds for the ablation table but the page also has a detection table, 54.22 vs 55.28 AP (section 2.2) | WRONG (wording) | WEB |
| A:L2 | background items: sponsors' request; predictions committed 2026-12-04, frozen probe committed 2026-12-07; Shaya arXiv number; IGARSS date; publication years | commit dates are correct. The story text built on it ("before the results existed") is wrong for P4 (section 2.1). The rest was not opened by me | WRONG (wording) | GIT |
| A:E-cost | 21 to 23 GPU-hours = 3 x 7.0 to 7.8; 28 to 31 = 4 x 7.0 to 7.8; other figures are estimates from the notes | arithmetic is right (21.0 to 23.4; 28.0 to 31.2) but 7.0 to 7.8 is wall time; with `cost.gpu_hours` (6.907 to 7.593) it is 20.7 to 22.8 and 27.6 to 30.4. The estimates are not measurements | cannot verify | SSL |

Notes on story A: A:FX3 rests on the handoff log, not on a run record. The literature list under A's table
(ContrastiveCrop, Object-Aware Cropping and so on) carries no numbers and was not reopened by anyone today.

## 7. Story B, claims table

| Claim id | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|
| B:A1 | 36 SSL models; steps 146,900 / 148,500 / 147,024 to 147,168; passes 100 / 500 / 144; 2 large + 8 small crops; head output 4096, no solarization, batch 64; up to 5 spots | identical (36 of 36 completed; solarization probability 0.0; head output 4096; batch 64) | exact | SSL, VER |
| B:A2 | pool sizes 94,034 / 19,036 / 65,387 | identical | exact | ME |
| B:A3 | 6.9 to 7.6 A100 GPU-hours per run; 9.19 GB; 260.8 GPU-hours for 36 runs | `cost.gpu_hours` 6.907 to 7.593; 9.19 GB in all 36; sum 260.8 | exact | SSL |
| B:A4 | fine-tune minutes, fine-tunes of the 36 SSL models: ATRNet-STAR 1.6 / 2.8 / 7.6; SARDet-100K chips 4.9 / 8.6 / 22.1; FAIR-CSAR chips 1.8 / 2.1 / 3.5; detection 24.7 / 35.8 / 61.3 | 1.64 / 2.77 / 7.56; 4.92 / 8.62 / 22.07; 1.80 / 2.10 / 3.54; 24.67 / 35.79 / 61.34 | exact | raw `run_info.json` |
| B:A5 | classification model 2,275,112 parameters; detection model 10,658,497, backbone 2,223,872 | identical | exact | raw `run_info.json` |
| B:A6 | 432 fine-tune scores (351 + 81) within 0.005 of the raw folders; 351 frozen scores; 36 of 36; 396 fine-tunes; detection after SSL on ATRNet-STAR not run (12 combinations, 36 fine-tunes) | identical (largest difference 0.00497; 108 + 108 + 108 + 72 = 396) | exact | RAW, FP, VER |
| B:A7 | 30 epochs, batch 64, AdamW, learning rate 0.0005, weight decay 0.01, cosine, fine-tune seed 0 | identical in all 117 ATRNet-STAR fine-tune configs (`train.seed` 0) | exact | raw `config.json` |
| B:A8 | 652 labeled chips at 1 % (repeat 1; 1,961; 6,542), 800 validation chips, 29,284 test chips, 40 types; FAIR-CSAR chip test 22 types; SARDet-100K chip test 6 types | identical (6,542 / 652 = 10.03; 22 and 6 classes counted in the raw metrics files; 40 vehicle types in SIT) | exact | FP, RAW-CHIP, SIT |
| B:A9 | repeat noise: fine-tuned ATRNet-STAR 0.84 / 0.96 / 0.66; frozen ATRNet-STAR 0.51 / 0.56 / 0.57; fine-tuned FAIR-CSAR chips 1.49 / 1.80 / 1.75; largest 2.48 | 0.84 / 0.96 / 0.65; 0.50 / 0.57 / 0.57; 1.49 / 1.80 / 1.74; largest 2.48 (fine-tuned SARDet-100K chip test, 1 %) | rounding-only | FP, RAW |
| B:A10 | SARMAE model file 1.36 GB; 16,271 s | both in `claude_log.md` lines 1097 and 1284 | exact | `claude_log.md` |
| B:A11 | brightness rule vs random crops, ATRNet-STAR test: 6 of 6 pairs frozen and 6 of 6 fine-tuned, p = 0.031; plain DINO vs no SSL 6 of 6 on ATRNet-STAR, FAIR-CSAR chip test and detection | identical; p = 0.03125; on the SARDet-100K chip test plain DINO vs no SSL is 5 of 6 | exact | FP, RAW |
| B:B1 | no SSL, fine-tuned: ATRNet-STAR 20.7 / 43.2 / 72.0; SARDet-100K chips 81.0 / 91.4 / 96.5; FAIR-CSAR chips 24.9 / 29.2 / 39.6; detection 15.7 / 21.3 / 28.5 | identical | exact | RAW |
| B:B2 | no SSL, frozen: ATRNet-STAR 10.1 / 13.9 / 19.2; SARDet-100K chips 65.9 / 75.7 / 83.1; FAIR-CSAR chips 18.0 / 20.6 / 26.6 | identical | exact | FP |
| B:G1 | plain DINO vs no SSL, ATRNet-STAR, fine-tuned: 23.3 vs 20.7, 46.6 vs 43.2, 73.5 vs 72.0; 24.1 vs 20.7, 47.4 vs 43.2, 74.4 vs 72.0; 34.7 vs 20.7, 56.7 vs 43.2, 77.8 vs 72.0; 3/3 in all nine | identical with the page convention; 46.6 is a rounding edge | rounding-only | RAW-ATR, TR |
| B:G2 | same, frozen: 16.2 vs 10.1, 23.5 vs 13.9, 33.7 vs 19.2; 17.6 vs 10.1, 25.9 vs 13.9, 36.2 vs 19.2; 30.3 vs 10.1, 43.1 vs 13.9, 56.5 vs 19.2; 3/3 in all nine | identical | exact | FP |
| B:G3 | SARDet-100K chip test, fine-tuned: SSL on SARDet-100K 82.8 vs 81.0 (2/3), 92.6 vs 91.4 (3/3), 97.1 vs 96.5 (3/3); SSL on FAIR-CSAR 80.7 vs 81.0 (1/3), 91.8 vs 91.4 (2/3), 96.9 vs 96.5 (2/3); SSL on ATRNet-STAR 80.9 vs 81.0 (1/3), 90.9 vs 91.4 (1/3), 97.3 vs 96.5 (3/3) | identical | exact | RAW-CHIP |
| B:G4 | SARDet-100K chip test, frozen: 78.3 vs 65.9, 87.7 vs 75.7, 92.8 vs 83.1; 74.6 vs 65.9, 85.7 vs 75.7, 91.4 vs 83.1; 74.1 vs 65.9, 84.5 vs 75.7, 90.4 vs 83.1; 3/3 in all nine | identical | exact | FP |
| B:G5 | FAIR-CSAR chip test, fine-tuned: 26.9 vs 24.9, 32.6 vs 29.2, 42.3 vs 39.6; 28.2 vs 24.9, 33.5 vs 29.2, 43.3 vs 39.6; 29.3 vs 24.9, 33.4 vs 29.2, 42.1 vs 39.6; 3/3 in all nine | identical with the page convention; 33.4 is a rounding edge (raw mean 33.350) | rounding-only | RAW-CHIP, TR |
| B:G6 | FAIR-CSAR chip test, frozen: 24.4 vs 18.0, 26.8 vs 20.6, 33.7 vs 26.6; 24.5 vs 18.0, 27.2 vs 20.6, 34.4 vs 26.6; 23.8 vs 18.0, 26.3 vs 20.6, 35.0 vs 26.6; 3/3 in all nine | identical | exact | FP |
| B:G7 | detection: SSL on SARDet-100K 17.6 vs 15.7, 22.8 vs 21.3, 29.3 vs 28.5; SSL on FAIR-CSAR 17.2 vs 15.7, 22.7 vs 21.3, 30.0 vs 28.5; 3/3 in all six; SSL on ATRNet-STAR not run | identical | exact | RAW-DET |
| B:G8 | plain DINO vs no SSL: frozen 27 of 27 at 3/3; fine-tuned 27 of 33 at 3/3, 3 at 2/3, 3 at 1/3, none 0/3; the six not at 3/3 are all on the SARDet-100K chip test | identical | exact | FP, RAW |
| B:G9 | differences of rounded means: ATRNet-STAR 2.6, 3.4, 1.5 and 3.4, 4.2, 2.4; FAIR-CSAR chip test 2.0, 3.4, 2.7; 3.3, 4.3, 3.7; 4.4, 4.2, 2.5; detection 1.9, 1.5, 0.8 and 1.5, 1.4, 1.5 | identical as differences of the rounded means | exact | arithmetic |
| B:D1 | fine-tuned, plain DINO, SSL on ATRNet-STAR vs SSL on SARDet-100K: 34.7 vs 23.3, 56.7 vs 46.6, 77.8 vs 73.5; vs SSL on FAIR-CSAR: 34.7 vs 24.1, 56.7 vs 47.4, 77.8 vs 74.4 (3/3 each) | identical with the page convention; 46.6 is a rounding edge | rounding-only | RAW-ATR, TR |
| B:D2 | same, frozen: 30.3 vs 16.2, 43.1 vs 23.5, 56.5 vs 33.7; 30.3 vs 17.6, 43.1 vs 25.9, 56.5 vs 36.2 (3/3 each) | identical | exact | FP |
| B:D3 | SSL on FAIR-CSAR vs SSL on SARDet-100K, plain DINO: fine-tuned 24.1 vs 23.3 (2/3), 47.4 vs 46.6 (2/3), 74.4 vs 73.5 (3/3); frozen 17.6 vs 16.2, 25.9 vs 23.5, 36.2 vs 33.7 (3/3 each); 19,036 vs 94,034 pictures | identical with the page convention; 46.6 is a rounding edge | rounding-only | RAW-ATR, FP, ME |
| B:D4 | SARDet-100K chip test, plain DINO: frozen SSL on SARDet-100K vs SSL on FAIR-CSAR 78.3 vs 74.6, 87.7 vs 85.7, 92.8 vs 91.4 (3/3 each); vs SSL on ATRNet-STAR 78.3 vs 74.1, 87.7 vs 84.5, 92.8 vs 90.4 (3/3 each); fine-tuned vs SSL on FAIR-CSAR 82.8 vs 80.7 (1/3), 92.6 vs 91.8 (3/3), 97.1 vs 96.9 (2/3) | identical | exact | FP, RAW-CHIP |
| B:D5 | FAIR-CSAR chip test, SSL on FAIR-CSAR vs SSL on ATRNet-STAR, plain DINO: fine-tuned 28.2 vs 29.3 (1/3), 33.5 vs 33.4 (1/3), 43.3 vs 42.1 (2/3); frozen 24.5 vs 23.8 (2/3), 27.2 vs 26.3 (1/3), 34.4 vs 35.0 (0/3) | identical with the page convention; 33.4 is a rounding edge (raw 33.459 vs 33.350) | rounding-only | RAW-CHIP, FP, TR |
| B:D6 | detection, SSL on SARDet-100K vs SSL on FAIR-CSAR, plain DINO: 17.6 vs 17.2 (3/3), 22.8 vs 22.7 (3/3), 29.3 vs 30.0 (0/3) | identical | exact | RAW-DET |
| B:M1 | plain-background small crops (large crops in brackets): random 40.7 (8.4), 34.7 (19.1), 12.3 (0.1) %; brightness rule 7.3, 16.4, 3.8 %; DINOSAR map 8.3, 16.5, 6.5 %; SARMAE 27.3, 29.7, 11.6 % | identical | exact | ME |
| B:M2 | 12,737 of 19,036 tiles have no labeled object | identical | exact | ME |
| B:M3 | ATRNet-STAR random small crops with the vehicle in the middle: 40.4 % | identical | exact | ME |
| B:C1 | frozen, brightness rule vs random crops: SSL on SARDet-100K 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7; SSL on FAIR-CSAR 19.8 vs 17.6, 28.9 vs 25.9, 39.5 vs 36.2; 3/3 in all six | identical | exact | FP |
| B:C2 | fine-tuned: SSL on SARDet-100K 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3); SSL on FAIR-CSAR 25.9 vs 24.1 (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3) | identical with the page convention; 46.6 is a rounding edge | rounding-only | RAW-ATR, TR |
| B:C3 | SSL on ATRNet-STAR, brightness rule vs random crops: frozen 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3); fine-tuned 35.7 vs 34.7 (3/3), 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3) | identical | exact | FP, RAW-ATR |
| B:C4 | the other finders (24 comparisons: DINOSAR map frozen 19.9 / 29.3 / 39.6 and 19.4 / 29.0 / 39.6; brightness rule vs DINOSAR map; SARMAE vs random crops frozen in all three pools; SARMAE fine-tuned with SSL on ATRNet-STAR 33.2 vs 34.7, 56.1 vs 56.7, 77.2 vs 77.8, 0/3 each) | all 24 identical | exact | FP, RAW-ATR |
| B:C5 | chip tests, finder vs random crops: fine-tuned 54 comparisons, 3 at 3/3, 10 at 0/3; frozen 54, 3 at 3/3, 13 at 0/3; examples 78.1 vs 78.3 (1/3), 90.0 vs 91.4 (0/3), 32.5 vs 34.4 (0/3) | identical (fine-tuned: 3 / 24 / 17 / 10 at 3/3, 2/3, 1/3, 0/3; frozen: 3 / 15 / 23 / 13) | exact | FP, RAW-CHIP |
| B:C6 | detection, brightness rule vs random crops: SSL on SARDet-100K 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each, 9 of 9 pairs); SSL on FAIR-CSAR 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3); gain 0.5 to 1.0 mAP | identical with the page convention; 9 of 9; unrounded gains 0.40, 0.50, 1.00 | rounding-only | RAW-DET, TR |
| B:C7 | brightness rule vs no SSL, fine-tuned: SSL on SARDet-100K 26.1 vs 20.7, 48.7 vs 43.2; SSL on FAIR-CSAR 25.9 vs 20.7, 47.8 vs 43.2 (3/3 each) | identical | exact | RAW-ATR |
| B:C8 | share recovered: fine-tuned 25 / 21 / 10 % and 17 / 4 / -15 %; frozen 22 / 26 / 24 % and 17 / 17 / 17 % | 25.0 / 21.3 / 9.6 % and 17.3 / 4.3 / -14.5 %; 21.9 / 26.0 / 23.7 % and 17.4 / 17.4 / 16.6 % | exact | RAW-ATR, FP |
| B:E1 | fine-tuned higher than frozen in 351 of 351 cases | identical | exact | RAW, FP |
| B:E2 | 10 % labels, SSL on SARDet-100K, plain DINO vs no SSL: frozen 33.7 vs 19.2, fine-tuned 73.5 vs 72.0; SARDet-100K chip test 1 %: frozen 78.3 vs 65.9 (3/3), fine-tuned 82.8 vs 81.0 (2/3); brightness model 39.1 frozen, 73.9 fine-tuned | identical | exact | FP, RAW |
| B:E3 | rank agreement frozen vs fine-tuned, 13 model kinds: ATRNet-STAR +0.95 / +0.95 / +0.85; SARDet-100K chips +0.42 / +0.37 / +0.53; FAIR-CSAR chips -0.05 / +0.23 / +0.71; inside the scene archives +0.88 / +0.72 / +0.02 | identical from tracker values; from raw values the two last-digit cases are +0.54 and +0.03 | rounding-only | FP, RAW, TR |
| B:E4 | validation curves, random crops vs brightness rule, 10 % labels: 22.1 vs 28.7 after epoch 1 (lead 6.6), 66.5 vs 66.8 after epoch 12, 72.0 vs 71.5 after epoch 30; 1 % labels mean lead 3.1, 4.3, 3.7 | identical; unrounded lead after epoch 1 is 6.5 | rounding-only | HIST |
| B:E5 | label equivalents: 34.7 = no SSL at about 2.0 %; 56.7 = about 5.3 %; 23.3 = about 1.1 %; 24.1 = about 1.2 %; 26.1 and 25.9 = about 1.3 % | 1.98, 5.28, 1.13, 1.18, 1.30, 1.29 (log-scale interpolation between the three no-SSL means; INFERRED quantity, as B says) | exact | RAW-ATR |
| B:W1 | response in the vehicle box, random crops vs brightness rule, SSL on SARDet-100K: 24.4 vs 27.5 % (3/3); strongest response in the box 53.1 vs 69.6 % (3/3); box covers 16.99 %; 1,000 chips | identical | exact | LK |
| B:W2 | rank correlation +0.87 (drop in plain-background small crops) and +0.47 (rise in object crops), 9 points | +0.867 and +0.467 | exact | ME, FP |
| B:W3 | box covers the chip center in 64.7 % of 29,284 test chips; random crops vs brightness rule: 17.5 vs 20.4 where it does not, 26.4 vs 29.3 where it does (3/3 each) | 64.69 %; identical scores | exact | XML |
| B:W4 | 3/3 in 25 of 26 condition groups, fine-tuned, 1 % labels, SSL on SARDet-100K | identical | exact | SIT |
| B:W6 | 663 of 29,284 test chips have no near-copy among the training chips | the heading in `PaperChecks/outputs/paired_stats.md` says 663 chips; not recounted from images | cannot verify | `paired_stats.md` |
| B:Q1 | predictions "written before results": P1 35.7 vs 34.7; P1b fails; P2 35.7 vs 34.7; P3 33.2 vs 34.7 (0/3); P4 18.1 vs 17.6 (3/3); P5 95.6 vs 94.8 and 91.4 vs 90.4; P6a 5.4 vs 4.9 % (3/3); P6b 89.0 vs 88.7 %; 5 of 8 held | all scores identical; 5 held and 3 failed is correct. "Before results" is wrong for P4 and loose for P5 (section 2.1) | WRONG (wording) | RAW, SIT, LK, GIT |
| B:H1 | older runs: 17.8 / 41.9 / 72.3 vs 20.8 / 43.4 / 71.7; clean 23.3 / 46.6 / 73.5 vs 20.7 / 43.2 / 72.0; older recipe enlarged pictures to 512 px | scores identical (older means 17.760, 41.850, 72.277 vs 20.750, 43.420, 71.727). The 512 px statement matches the field `resize_rule: detector_512` in `SARDet/shared/ssl_common.json` | exact | TR, config |
| B:L1 | DINOSAR ablation: linear probe 19.87 vs 22.84, ViT-S, frozen; "no fine-tuned comparison" | the two scores are on the page; the page also has a detection table with random-crop DINO 54.22 AP vs DINOSAR 55.28 AP (section 2.2) | WRONG (wording) | WEB |
| B:L2 | published frozen scores: DINOSAR ViT-B 60.79, SARATR-X 44.12, SARMAE 45.25 (linear probe, all labels) | the three scores are on the page as linear-probe results; "all labels" not confirmed | cannot verify | WEB |
| B:L3 | smallest published SSL model with ATRNet-STAR numbers: DINOSAR ViT-S, 21.4 M | earlier check only | cannot verify | none |
| B:L4 | Shaya (2026): 63.3 % with the vehicle region zeroed out | not opened by me | cannot verify | none |
| B:L6 | papers named, no numbers | not opened by me | cannot verify | none |
| B:L7 | sponsor meeting 2026-11-13; IGARSS around 10 or 11 January 2027 | not opened by me; third-party listing only | cannot verify | none |
| B:X1 | cost estimates: 3 x about 7 = about 22 GPU-hours; 13 x 3 x 12.0 minutes = about 8 GPU-hours; 12 x (24.7 + 35.8 + 61.3) minutes = about 24 GPU-hours; estimates from the notes | arithmetic right (468 minutes = 7.8 hours; 1,461.6 minutes = 24.4 hours). The other figures are planning estimates, not measurements | exact | arithmetic |

## 8. Story C, claims table

| Claim id | Stated | Recomputed | Verdict | Source |
|---|---|---|---|---|
| C:D1 | published DINO, 2 large crops (40 to 100 %) and 8 small (5 to 40 %); 146,900 and 148,500 steps | identical; `tests_report.json` (which C did not open) has 21 entries, all pass | exact | SSL, VER |
| C:D2 | at most 5 spots per picture, no labels, brightness finder uses intensity only | matches the README; the SSL manifest copied into the detection fine-tune record I opened says `labels_used: none` | exact | VER, RAW-DET |
| C:D3 | 36 SSL models; 94,034 scenes; 19,036 tiles; 40 vehicle types | identical | exact | SSL, ME, SIT |
| C:K1 | plain-background small crops, random crops vs brightness rule: 40.7 vs 7.3 %, 34.7 vs 16.4 %, 12.3 vs 3.8 % | identical | exact | ME |
| C:K2 | large crops, random: 8.4 / 19.1 / 0.1 % | identical | exact | ME |
| C:K3 | DINOSAR map 8.3 / 16.5 / 6.5 %; SARMAE 27.3 / 29.7 / 11.6 % | identical | exact | ME |
| C:K5 | SARMAE: 5 spots on 85.9 % of SARDet-100K pictures and 96.7 % of FAIR-CSAR tiles; 19.1 % and 4.3 % of spots on a labeled object | identical | exact | ME |
| C:K6 | 12,737 of 19,036 | identical | exact | ME |
| C:K7 | brightness rule on ATRNet-STAR chips: 92.5 % of chips get a spot; 79.4 % of vehicles have a spot | identical | exact | ME |
| C:K8 | other bright-cluster sizes, random crops vs brightness rule, SARDet-100K: 8 px 34.1 vs 3.8 %; 32 px 45.6 vs 11.6 %; 16 px 40.7 vs 7.3 % | identical | exact | ME |
| C:B1 | fine-tuned, random crops vs no SSL: 23.3 vs 20.7, 46.6 vs 43.2, 73.5 vs 72.0; 24.1 vs 20.7, 47.4 vs 43.2, 74.4 vs 72.0 (3/3 each) | identical with the page convention; 46.6 is a rounding edge | rounding-only | RAW-ATR, TR |
| C:B2 | frozen: 16.2 vs 10.1, 23.5 vs 13.9, 33.7 vs 19.2; 17.6 vs 10.1, 25.9 vs 13.9, 36.2 vs 19.2 (3/3 each) | identical | exact | FP |
| C:B3 | random crops: frozen 10 % labels 33.7 / 36.2 / 56.5; fine-tuned 1 % labels 23.3 / 24.1 / 34.7 (SSL on SARDet-100K / FAIR-CSAR / ATRNet-STAR) | identical | exact | FP, RAW-ATR |
| C:H1 | older runs, 1 % labels: 17.8 vs 20.8 | 17.760 vs 20.750 | exact | TR |
| C:R1 | frozen, SSL on SARDet-100K, brightness rule vs random crops: 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7 (3/3 each) | identical | exact | FP |
| C:R2 | frozen, SSL on FAIR-CSAR: 19.8 vs 17.6, 28.9 vs 25.9, 39.5 vs 36.2 (3/3 each) | identical | exact | FP |
| C:R3 | frozen, DINOSAR map vs random crops: 19.9 vs 16.2, 29.3 vs 23.5, 39.6 vs 33.7; 19.4 vs 17.6, 29.0 vs 25.9, 39.6 vs 36.2 (3/3 each) | identical | exact | FP |
| C:R4 | frozen, brightness rule vs DINOSAR map: 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each; DINOSAR map ahead by 0.5 to 0.7); 19.8 vs 19.4 (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) | identical; differences of rounded means 0.6, 0.7, 0.5 | exact | FP |
| C:R5 | frozen, SARMAE vs random crops: 16.5 vs 16.2 (2/3), 24.7 vs 23.5 (3/3), 34.5 vs 33.7 (3/3); 18.7 vs 17.6, 27.2 vs 25.9, 37.7 vs 36.2 (3/3 each) | identical; 18.7 is the mean 18.750, as C notes | exact | FP |
| C:R6 | fine-tuned, brightness rule vs random crops: 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3); 25.9 vs 24.1 (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3) | identical with the page convention; 46.6 is a rounding edge | rounding-only | RAW-ATR, TR |
| C:R7 | 6 of 6 SSL-model pairs higher, frozen and fine-tuned; p = 0.031 | 6 of 6 (frozen pair means +2.54 to +4.59) and 6 of 6 (fine-tuned +0.54 to +2.92); p = 0.03125 | exact | FP, RAW-ATR |
| C:R8 | smallest frozen paired difference +2.01 (SSL on FAIR-CSAR, 1 % labels, repeat 1); pooled noise 0.5 to 0.6; about four times the noise | +2.01, same place; noise 0.50 / 0.57 / 0.57; ratio 4.0 | exact | FP |
| C:R9 | share of the frozen distance closed at 10 % labels: 24 % and 17 % | 23.7 % and 16.6 % | exact | FP |
| C:N1 | frozen, SSL on ATRNet-STAR: brightness rule vs random crops 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3); DINOSAR map at 10 % 55.8 vs 56.5 (0/3) | identical | exact | FP |
| C:N2 | fine-tuned, SSL on ATRNet-STAR: 35.7 vs 34.7 (3/3), 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3) | identical | exact | RAW-ATR |
| C:N3 | SARMAE vs random crops, SSL on ATRNet-STAR: frozen 29.7 vs 30.3, 41.9 vs 43.1, 54.7 vs 56.5 (0/3 each); fine-tuned 1 % 33.2 vs 34.7 (0/3) | identical | exact | FP, RAW-ATR |
| C:N4 | frozen, SSL on SARDet-100K, brightness rule vs random crops: SARDet-100K chips 78.1 vs 78.3 (1/3), 87.1 vs 87.7 (1/3), 92.3 vs 92.8 (0/3); FAIR-CSAR chips 24.0 vs 24.4 (1/3), 26.6 vs 26.8 (2/3), 34.0 vs 33.7 (2/3) | identical | exact | FP |
| C:N5 | frozen, SSL on FAIR-CSAR, SARDet-100K chip test, 10 % labels: DINOSAR map 90.0 vs random crops 91.4 (0/3); brightness rule 90.2 vs 91.4 (0/3) | identical (per-repeat differences of the DINOSAR map: -1.14, -1.72, -1.60) | exact | FP |
| C:N6 | 18 frozen chip-test comparisons: 0 at 3/3, 4 at 0/3 | identical | exact | FP |
| C:N7 | frozen, 10 % labels, random crops (SSL on SARDet-100K) vs no SSL: SARDet-100K chips 92.8 vs 83.1; FAIR-CSAR chips 33.7 vs 26.6 | identical (3/3 each) | exact | FP |
| C:N8 | detection, brightness rule vs random crops: 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each); 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3); SSL on ATRNet-STAR not run (12 combinations) | identical with the page convention; 18.1 is a rounding edge | rounding-only | RAW-DET, TR |
| C:N9 | 10 % labels: best cross-dataset frozen score 39.6; no SSL fine-tuned 72.0; brightness rule, SSL on SARDet-100K 39.1 frozen vs 73.9 fine-tuned | identical | exact | FP, RAW-ATR |
| C:M1 | response share inside the vehicle box, brightness rule vs random crops: 27.5 vs 24.4 % (3/3); 27.7 vs 24.9 % (3/3); 34.4 vs 32.9 % (3/3) | identical | exact | LK |
| C:M2 | response share in labeled boxes higher than the random-crop partner: brightness rule 27 of 27; DINOSAR map 27 of 27; SARMAE 13 of 27 | identical | exact | LK |
| C:M3 | strongest response inside the box: 69.6 vs 53.1 % (3/3); 72.2 vs 70.8 % (2/3); 79.7 vs 90.8 % (0/3) | identical | exact | LK |
| C:M4 | rank correlation over 9 variants: +0.87 at each label amount; over the 6 scene variants +0.89, +0.83, +0.83; object crops +0.47 | +0.867, +0.867, +0.867; +0.886, +0.829, +0.829; +0.467 | exact | ME, FP |
| C:M5 | frozen gain per point of plain-background crops removed 0.15 to 0.19 at 3 % and 10 % labels; "a line through the scene sets predicts about +1.3 to +1.6" for the 8.5 points on ATRNet-STAR chips | ratios 0.152 to 0.187 (at 1 % labels 0.092 to 0.121, not quoted by C); 8.5 x 0.152 = 1.29 and 8.5 x 0.187 = 1.59. This is a multiplication by the range of four ratios, not a fitted line (INFERRED quantity) | exact | ME, FP |
| C:M6 | frozen, SSL on FAIR-CSAR vs SSL on SARDet-100K: random crops 17.6 vs 16.2, 25.9 vs 23.5, 36.2 vs 33.7; brightness rule 19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1 (within 0.5 points) | identical; differences 0.5, 0.3, 0.4 | exact | FP |
| C:M7 | validation curves, brightness rule vs random crops: SSL on SARDet-100K 10 % labels 28.7 vs 22.1, 66.8 vs 66.5, 71.5 vs 72.0, lead +3.4, +0.6, -0.3; 1 % labels +3.1, +4.3, +3.7; SSL on FAIR-CSAR 10 % labels epoch 1 29.4 vs 27.2, lead +0.7 | identical (+0.72 for the last one) | exact | HIST |
| C:M8 | rank agreement inside the scene archives: +0.88, +0.72, +0.02 | +0.88, +0.72 and +0.03 from raw values (+0.02 from tracker values) | rounding-only | FP, RAW, TR |
| C:M9 | weight updates "roughly 300, 900 and 3,000"; labeled images 653, 1,963, 6,542 | updates 330 / 930 / 3,090; labeled images per repeat 652 / 653 / 653, 1,961 / 1,962 / 1,963, 6,542 / 6,543 / 6,542 (C mixes repeats) | rounding-only | FP, RAW-ATR |
| C:M10 | box covers the chip center in 64.7 % of 29,284 test chips; brightness rule vs random crops 29.3 vs 26.4 (3/3) and 20.4 vs 17.5 (3/3) | 64.69 %; identical scores. From the raw `.xml` files, not from the other agent's cached box file | exact | XML |
| C:M11 | final DINO loss lower in 27 of 27 placed runs; 0.59 vs 0.87 (SARDet-100K); 0.65 vs 1.35 (ATRNet-STAR) | 27 of 27 (each placed run against the random-crop run of the same repeat); 0.588 vs 0.866; 0.646 vs 1.355 | exact | SSL |
| C:M12 | source-dataset probe, brightness rule vs random crops: 96.0 vs 96.8 % (0/3); 94.5 vs 95.2 % (0/3); 4,000 SARDet-100K validation scenes | scores and 4,000 identical; that they are validation scenes was not confirmed by me | exact | PRB |
| C:M13 | ATRNet-STAR vehicle box covers a median 12.6 % of the chip; chip tests use a square window of 1.5 times the longer box side (at least 64 px) | median 12.60 % (mean 17.56 %); chip rule as stated in the `chip_rule` fields | exact | XML, TR |
| C:M14 | fine-tuned gain by vehicle size, brightness rule vs random crops: small 20.1 vs 17.2; medium 21.1 vs 18.9; large 37.2 vs 33.7 (3/3 each) | identical | exact | SIT |
| C:M15 | 3/3 in 25 of 26 groups (SSL on SARDet-100K) and 23 of 26 (SSL on FAIR-CSAR) | identical (with SSL on ATRNet-STAR it is 19 of 26, not quoted by C) | exact | SIT |
| C:P0 | "predictions were committed before the results they concern"; times 11:07, 11:29, 16:10 on 2026-12-04; frozen probe 2026-12-07 15:50 | the four times are exact. The statement is wrong for P4 (runs finished 10:11 to 10:26 that morning) and partly for P5 (section 2.1) | WRONG (wording) | GIT |
| C:P1 | P1 held, P1b failed: 35.7 vs 34.7 (3/3), difference +1.0 | identical; thresholds as in the prediction files | exact | RAW-ATR, PRED |
| C:P2 | DINOSAR map 35.7 vs random crops 34.7 (3/3) | identical | exact | RAW-ATR |
| C:P3 | SARMAE 33.2 vs random crops 34.7 (0/3) | identical | exact | RAW-ATR |
| C:P4 | detection: brightness rule 18.1 vs random crops 17.6 (3/3; +0.06, +0.56, +0.59) | identical with the page convention (raw 18.046 vs 17.645) | rounding-only | RAW-DET, TR |
| C:P5 | big-drop sources 95.6 vs 94.8 (3/3); small-drop sources 91.4 vs 90.4 (2/3) | identical (mean gains +0.86 and +0.94) | exact | SIT |
| C:P6 | P6a 5.4 vs 4.9 % (3/3); ImageNet start 6.1 %; boxes cover 3.3 %; P6b 89.0 vs 88.7 % (2/3) | identical (6.06 and 3.27) | exact | LK |
| C:I1 | 432 fine-tune scores, 0 mismatches; 351 frozen probe lines | identical (largest difference 0.00497) | exact | RAW, TR, FP |
| C:I2 | 36 of 36 SSL runs; 0 failures in every listed check; best epoch picked on validation only | as printed in the report | exact | VER |
| C:I3 | validation chips, frozen, SSL on SARDet-100K, brightness rule vs random crops: 19.2 vs 15.2, 26.2 vs 21.9, 35.6 vs 31.2 (3/3 each) | exact means 19.25 vs 15.25, 26.25 vs 21.875, 35.625 vs 31.25 (3/3 each); page convention 19.3 vs 15.3, 26.3 vs 21.9, 35.6 vs 31.3 | rounding-only | FP |
| C:L1 | DINOSAR: linear probe 22.84 vs 19.87; ViT-S, 5 epochs, "frozen only"; 7 million mixed tiles | scores, ViT-S/16, 5 epochs and "UniSAR-7M" are on the page; "frozen only" overlooks the detection table, 54.22 vs 55.28 AP (section 2.2) | WRONG (wording) | WEB |
| C:L2 | Van Gansbeke et al.: VOC detection 53.0 vs 53.0 AP | not opened by me | cannot verify | none |
| C:L3 | Inkawhich 2025: about 36 points apart frozen, about 4 after fine-tuning | not opened by me | cannot verify | none |
| C:L4 | Object-Aware Cropping 58.6 vs 49.8 and 68.0 vs 67.5; ContrastiveCrop 64.89 vs 64.40 | not opened by me | cannot verify | none |
| C:L5 | Shaya 2026: 63.3 % | not opened by me | cannot verify | none |
| C:L6 | IGARSS 2027 deadline around 10 or 11 January 2027 | third-party listing only | cannot verify | none |
| C:C1 | SSL run 417.83 to 467.01 wall minutes; fine-tune 1.6 / 2.7 / 7.5 minutes; 0 backbone files under `CropPlacement/outputs/ssl` on the PC; folders `EOC_*` and `SOC_50classes` exist | wall minutes identical; minutes 1.64 / 2.75 / 7.52 (with the no-SSL runs); 0 `.pth` files found; five `EOC_*` folders and `SOC_50classes` found | rounding-only | SSL, RAW-ATR, folder listing |
| C:G1, G2 | speculations, no numbers | nothing to recompute; they are labeled as speculation by C | cannot verify | none |
| C:W4, W8 | 3 repeats; a single 3/3 cannot go below p = 0.25 (two-sided sign test) | p = 0.25; fine-tune seed 0 in all 117 ATRNet-STAR fine-tune configs | exact | arithmetic, raw `config.json` |

Cost multiples under C's table (21 to 23, 28 to 31, 84 to 94, 42 to 47, 56 to 62 "GPU hours"): the arithmetic on
7.0 to 7.8 is right (21.0 to 23.4; 28.0 to 31.2; 84.0 to 93.6; 42.0 to 46.8; 56.0 to 62.4), but 7.0 to 7.8 is wall time.

## 9. Disagreements between the three stories

1. Fine-tune minutes on ATRNet-STAR: 2.7 and 7.5 (A, C) vs 2.8 and 7.6 (B). Different sets of runs; both right.
2. SSL run length: 7.0 to 7.8 hours (A, C; wall time) vs 6.9 to 7.6 GPU-hours (B; the `cost` field).
3. Labeled images: 652 / 1,961 / 6,542 (A, B; repeat 1) vs 653 / 1,963 / 6,542 (C; mixed repeats).
4. Weight updates: 330 / 930 / 3,090 (A) vs "roughly 300, 900, 3,000" (C). The measured values are A's.
5. Validation-chip check: C quotes 19.2 vs 15.2 and so on with a different rounding than the pages.
6. P5 timing: C says only the grouped breakdown was new; A and B call P5 a prediction made before the result.
7. Detection gain "0.5 to 1.0" (A, B) is from rounded means; C quotes the scores only.
8. Published model ablation: A says "mean of 3 runs" and gives the tile count; B and C do not. None of the three
   mentions the published detection numbers.

## 10. Limits of this audit

- I checked numbers, dates and wording of facts. I did not judge the arguments.
- "Repeat noise" follows the definition in `1_ledger.md` section 4 (pooled standard deviation of paired
  differences over all finder-vs-random comparisons of one mode, test and label amount, each comparison's own mean
  removed). A different definition would give different values.
- The published page was read through a summarizing tool, so exact wording should be rechecked by a person before
  anything is cited. The journal article itself was not read by anyone.
- Finish times come from the run records written on the cluster; I assume the cluster clock is in the same time
  zone as the PC commits (-0500).
- I did not rerun any model, probe or evaluation. Raw metrics files were taken as they are.

## TL;DR in plain words

- **What we tested and why.** Before anyone builds a paper on these three write-ups, every number in them was
  recomputed from the raw run folders, the frozen probe file, the crop-content measurements and the run records,
  without trusting the other agents' notes.
- **What we found.** No score is wrong. Out of 169 score comparisons, 158 match exactly and 11 differ only in the
  last rounded digit. The crop-waste shares, the "where the model responds" numbers, the tallies and the statistics
  all reproduce. Three sentences are wrong as worded: (1) prediction P4 was committed 41 to 56 minutes after its six
  detection runs had finished on the cluster, so "predicted before the result existed" is not true for P4 (true for
  P1 to P3 and P6; for P5 only the grouping was new); (2) the published content-aware crop paper's public results
  page also shows a detection comparison with random crops (54.22 vs 55.28 AP), so "they report frozen results
  only" is too strong; (3) story B says every model was scored on 4 tests, but detection was not run for SSL on
  ATRNet-STAR.
- **How good or bad for the story.** Good for the data: the experimental numbers can be quoted as they are, with
  a handful of rounding edges to tidy (46.6, 33.4, 32.7, 18.1, the noise values, the validation-chip scores).
  Mildly bad for two selling points: the "advance prediction" claim must be reworded for P4 and P5, and the
  novelty sentence about the published paper must mention its detection table.
- **What is next.** Fix the three wordings; pick one convention for run hours (wall time or GPU-hours), fine-tune
  minutes and labeled-image counts across the stories; have a person open the published results page and the
  article to confirm the detection table and the tile count; treat all other literature numbers as unverified until
  reopened.
