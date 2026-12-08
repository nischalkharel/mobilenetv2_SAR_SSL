# Review of story C ("when and why"), by reviewer_C_when_why, 2026-12-07

Reviewed file: `research_notes/Paper case 2026-12-07/story_C_when_why.md`.
Role: hostile but fair reviewer (SAR and self-supervised learning). Goal: try to refute the story.

Labels: **MEASURED** = read from a file or computed by my scripts on files (path given). **INFERRED** = logic on measured facts. **SPECULATION** = a guess.
Convention as on the project pages: score = mean of the 3 repeats, "a vs b (x/3)" = first-named score, second-named score, number of repeats in which the first is higher. I always name the placed-crop model first and random crops (plain DINO) second unless stated.
My scripts (read-only on the repo): `research_notes/Paper case 2026-12-07/scratch/reviewer_C_when_why/rc1_frozen.py` to `rc11_timing.py`; their printed outputs are the `*_out.txt` files in the same folder.

---

## 0. Verdict in short

1. **The numbers are right.** I re-derived about 60 of the story's numbers from the raw files (frozen-probe CSV, raw fine-tune run folders, crop-measure JSON files, response CSV, SSL histories, test-chip XML boxes, read-only git log). I found **no wrong number**. Three small differences are rounding or definition choices (section 1).
2. **The story is honest about most of its weak points, but its headline sentence and its "explained" part are stronger than its own evidence.** The problems are omissions and wording, not arithmetic:
   - It says the gain is "absent" outside the stated conditions. MEASURED: outside them placement is slightly but consistently **worse** in several places (fine-tuned with 10 % labels: lower in 18 of 18 repeats when SSL is on FAIR-CSAR or on ATRNet-STAR; frozen chip tests: lower in 5 or 6 of the 6 independent SSL-model pairs). That is a trade-off, not an absence.
   - It calls the readout boundary ("visible frozen and with 1 to 3 % labels, gone after fine-tuning with 10 %") "MEASURED and explained". MEASURED: that pattern holds on the ATRNet-STAR test only. In SARDet-100K detection the gain is **largest** at 10 % labels (30.3 vs 29.3, 3/3), and on the FAIR-CSAR chip test in overall accuracy the gain appears **fine-tuned and not frozen**, the reverse pattern. The story leaves both out of its readout argument.
   - Each of the three "when" conditions rests on **one unreplicated contrast that is confounded with at least two other factors**. The story concedes this in section 0 and section 12, then states the conditions as conditions anyway in section 1 and section 11.
   - The "dose" evidence (rank correlation +0.87) is much weaker than it looks (section 4, point A3).
3. **Is anything fatal?** For the fallback form the story itself proposes ("a controlled re-test: what a compact model gains, where, and why fine-tuning hides it on ATRNet-STAR"), nothing is fatal after rewording. For the "when and why with boundaries" form, the single target test is fatal above conference level until a second target is run.
4. **Fairest venue today:** IGARSS (4 pages) or a remote-sensing workshop, with the rewording in section 11. IEEE GRSL: I would expect major revision or rejection today. After the cheapest fixes (rewording, the existing-data tables in section 9, the CPU-only checks, and fine-tune recipe checks of a few GPU hours): a defensible GRSL letter if the second-target check is positive.

---

## 1. Numbers I re-derived myself

All MEASURED. "OK" means my number equals the story's number after the project's rounding.

| # | Story claim (id) | My re-derivation | Source I used | Result |
|---|---|---|---|---|
| 1 | R1: frozen, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops: 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7 (3/3 each) | 19.32 vs 16.23, 28.57 vs 23.48, 39.11 vs 33.69 (3/3 each) | `CropPlacement/outputs/frozen_probe/frozen_probe.csv` | OK |
| 2 | R2: same, SSL on FAIR-CSAR: 19.8 vs 17.6, 28.9 vs 25.9, 39.5 vs 36.2 (3/3 each) | 19.78 vs 17.56, 28.90 vs 25.91, 39.53 vs 36.15 (3/3 each) | same | OK |
| 3 | R3: DINOSAR map vs random crops, 6 comparisons, 3/3 each | 19.91, 29.31, 39.63 vs 16.23, 23.48, 33.69; 19.44, 29.02, 39.56 vs 17.56, 25.91, 36.15; 3/3 each | same | OK |
| 4 | R4: brightness rule vs DINOSAR map, SSL on SARDet-100K 0/3 at each label amount | 0/3, 0/3, 0/3 (per repeat -0.04 to -1.12) | same | OK |
| 5 | R5: SARMAE vs random crops incl. 16.5 vs 16.2 (2/3) and the 18.75 rounding edge | 16.53 vs 16.23 (2/3); 18.75 vs 17.56 (3/3) | same | OK |
| 6 | N1: SSL on ATRNet-STAR, brightness rule vs random crops, frozen: 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3) | 30.65 vs 30.33 (2/3), 42.98 vs 43.05 (1/3), 56.25 vs 56.50 (1/3) | same | OK |
| 7 | N3: SARMAE, SSL on ATRNet-STAR, frozen 0/3 at each amount | 29.71 vs 30.33, 41.93 vs 43.05, 54.74 vs 56.50 (0/3 each) | same | OK |
| 8 | N4: frozen chip tests, SSL on SARDet-100K (six comparisons) | 78.10 vs 78.31 (1/3), 87.08 vs 87.66 (1/3), 92.33 vs 92.80 (0/3); 24.05 vs 24.43 (1/3), 26.62 vs 26.76 (2/3), 34.03 vs 33.75 (2/3) | same (mean per-class accuracy) | OK |
| 9 | N5: frozen, SSL on FAIR-CSAR, SARDet-100K chip test, 10 %: DINOSAR map 90.0 vs 91.4 (0/3); brightness rule 90.2 vs 91.4 (0/3) | 89.96 vs 91.44 (0/3); 90.19 vs 91.44 (0/3) | same | OK |
| 10 | N6: 18 frozen chip comparisons of the brightness rule: 0 are 3/3, 4 are 0/3 | 0 and 4 | same | OK |
| 11 | N7: frozen, random crops vs no SSL on chip tests: 92.8 vs 83.1; 33.7 vs 26.6 | 92.80 vs 83.08; 33.75 vs 26.62 | same | OK |
| 12 | I3: validation chips, 19.2 vs 15.2, 26.2 vs 21.9, 35.6 vs 31.2 (3/3 each) | 19.25 vs 15.25, 26.25 vs 21.88, 35.62 vs 31.25 (3/3 each) | same, column `val_accuracy` | OK (rounding edges) |
| 13 | R6: fine-tuned, SSL on SARDet-100K: 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3) | 26.12 vs 23.25, 48.71 vs 46.55, 73.90 vs 73.49; 3/3, 3/3, 2/3 | raw `SARDet_to_ATR/outputs/finetune/*cp_*/eval_test/metrics.json` (not the tracker) | OK |
| 14 | R6: fine-tuned, SSL on FAIR-CSAR: 25.9 vs 24.1 (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3) | 25.94 vs 24.10, 47.77 vs 47.37, 73.94 vs 74.44; 3/3, 3/3, 0/3 | same | OK |
| 15 | N2: fine-tuned, SSL on ATRNet-STAR: 35.7 vs 34.7 (3/3), 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3) | 35.70 vs 34.70, 56.53 vs 56.73, 77.43 vs 77.83; 3/3, 1/3, 0/3 | same | OK |
| 16 | B1: random crops vs no SSL, fine-tuned (6 comparisons, 3/3) | 23.25 vs 20.70, 46.55 vs 43.21, 73.49 vs 72.00; 24.10, 47.37, 74.44 vs the same; 3/3 each | same | OK |
| 17 | K1: plain-background small crops, random vs brightness rule: 40.7 vs 7.3; 34.7 vs 16.4; 12.3 vs 3.8 % | 40.7 vs 7.3; 34.7 vs 16.4; 12.3 vs 3.8 | `CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.json` | OK |
| 18 | K2: large crops, random: 8.4, 19.1, 0.1 % | 8.4, 19.1, 0.1 | same | OK |
| 19 | K3: DINOSAR map 8.3 / 16.5 / 6.5; SARMAE 27.3 / 29.7 / 11.6 % | same values | same | OK |
| 20 | K5: SARMAE 5 spots on 85.9 % and 96.7 % of pictures; 19.1 % and 4.3 % of spots on a labeled object | 85.9, 96.7; 19.1, 4.3 | same | OK |
| 21 | K6, K7: 12,737 of 19,036 tiles without a labeled object; 92.5 % of chips get a spot, 79.4 % of vehicles have one | 12,737; 92.5; 79.4 | same | OK |
| 22 | K8: other cluster sizes, 34.1 vs 3.8 (8 px), 45.6 vs 11.6 (32 px) | 34.1 vs 3.8; 45.6 vs 11.6 | `sardet.json`, field `sensitivity` | OK |
| 23 | M1: response share in the vehicle box, 27.5 vs 24.4, 27.7 vs 24.9, 34.4 vs 32.9 (3/3 each) | 27.54 vs 24.39, 27.71 vs 24.93, 34.43 vs 32.92 (3/3 each) | `CropPlacement/outputs/analysis/looks_per_model.csv` | OK |
| 24 | M2: 27 of 27 (brightness rule), 27 of 27 (DINOSAR map), 13 of 27 (SARMAE) | 27, 27, 13 | same | OK |
| 25 | M3: strongest response in the box 69.6 vs 53.1 (3/3), 72.2 vs 70.8 (2/3), 79.7 vs 90.8 (0/3) | 69.60 vs 53.10, 72.17 vs 70.77, 79.67 vs 90.80; 3/3, 2/3, 0/3 | same | OK |
| 26 | M4: rank correlation +0.87 (9 variants), +0.89 / +0.83 / +0.83 (6 scene variants), +0.47 (object crops) | +0.87, +0.87, +0.87; +0.89, +0.83, +0.83; +0.47 only with "object in center + whole object"; with "any part of a labeled object" I get +0.72, +0.80, +0.80 | measure JSON + frozen CSV | OK, but definition-dependent (section 4, A3) |
| 27 | M7: validation curves, SSL on SARDet-100K, 10 %: 28.7 vs 22.1, 66.8 vs 66.5, 71.5 vs 72.0; leads +3.4, +0.6, -0.3; 1 %: +3.1, +4.3, +3.7; SSL on FAIR-CSAR 10 %: 29.4 vs 27.2, +0.7 | identical (+3.42, +0.63, -0.30; +3.12, +4.26, +3.70; 29.4 vs 27.2, +0.72) | raw `history.csv` of every run folder | OK |
| 28 | M8: rank agreement frozen vs fine-tuned +0.88, +0.72, +0.02 | +0.88, +0.72, +0.03 | frozen CSV + raw metrics | OK (third value differs by 0.01, rounding of inputs) |
| 29 | M10, M13: box covers chip center in 64.7 % of 29,284 chips; median box area 12.6 %; fine-tuned 1 %, 29.3 vs 26.4 (3/3) and 20.4 vs 17.5 (3/3) | 64.7 %; 12.6 %; 29.3 vs 26.4 (3/3); 20.4 vs 17.5 (3/3) | ATRNet-STAR test `.xml` files read directly (not the cached file) + raw `predictions.csv` | OK |
| 30 | M11: final DINO loss lower in 27 of 27; 0.59 vs 0.87; 0.65 vs 1.35 | 27 of 27; 0.588 vs 0.866; 0.646 vs 1.355 | `CropPlacement/outputs/ssl/*/history.csv` | OK |
| 31 | M12: source-dataset probe 96.0 vs 96.8 (0/3); 94.5 vs 95.2 (0/3) | 95.97 vs 96.78 (0/3); 94.53 vs 95.22 (0/3) | `CropPlacement/outputs/probes/*/probe_results.json` | OK |
| 32 | M14: by vehicle size 20.1 vs 17.2, 21.1 vs 18.9, 37.2 vs 33.7 (3/3 each) | 20.08 vs 17.19, 21.10 vs 18.90, 37.24 vs 33.74 (3/3 each) | `CropPlacement/outputs/analysis/situations.json` | OK |
| 33 | M15: 3/3 in 25 of 26 groups (SSL on SARDet-100K), 23 of 26 (SSL on FAIR-CSAR), 1 % labels | 25 of 26; 23 of 26 | same | OK |
| 34 | P5: 95.6 vs 94.8 (3/3) and 91.4 vs 90.4 (2/3) | 95.64 vs 94.78 (3/3); 91.38 vs 90.44 (2/3) | same | OK |
| 35 | P6: 5.4 vs 4.9 (3/3); ImageNet start 6.1; object vs empty 89.0 vs 88.7 (2/3) | 5.39 vs 4.86 (3/3); 6.06; 89.0 vs 88.7 (2/3) | `looks_per_model.csv`, `looks.md` | OK |
| 36 | N8: detection, SSL on SARDet-100K 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each); SSL on FAIR-CSAR 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3) | 18.05 vs 17.65, 23.30 vs 22.81, 30.28 vs 29.28 (3/3 each); 17.29 vs 17.23 (1/3), 22.40 vs 22.70 (0/3), 30.24 vs 30.00 (3/3) | `tracker/data/detection.json` | OK |
| 37 | R7: 6 of 6 pairs frozen and fine-tuned | frozen pair means 29.21 vs 24.63, 28.77 vs 24.22, 29.01 vs 24.56, 29.60 vs 27.07, 29.21 vs 26.42, 29.38 vs 26.13; fine-tuned 50.07 vs 47.16, 49.51 vs 48.39, 49.15 vs 47.74, 49.12 vs 48.54, 49.04 vs 48.50, 49.50 vs 48.87 | frozen CSV, raw metrics | OK |
| 38 | R8: smallest frozen paired difference +2.01 | +2.01 (SSL on FAIR-CSAR, 1 %, repeat 1); pooled SD of the brightness-rule differences alone: 0.43 points | frozen CSV | OK |
| 39 | R9: 24 % and 17 % of the frozen distance closed | 23.7 % and 16.6 % | frozen CSV | OK |
| 40 | P0: git times 11:07, 11:29, 16:10 on 2026-12-04; frozen probe 2026-12-07 15:50 | 11:07:36, 11:29:41, 16:10:19; 15:50:29 | read-only `git log` | OK, but see point C1 below |
| 41 | C1: SSL wall time 417.83 to 467.01 minutes; fine-tune 1.6 / 2.7 / 7.5 minutes | 417.83 to 467.01; means 1.64 / 2.75 / 7.52 | `CropPlacement/outputs/ssl/*/run_info.json`; `tracker/data/classification.json` field `train_minutes` | OK |

**Mismatches found: none.** Three remarks:
- The "+0.47" for object crops (row 26) is true only for one definition of "object crop" (section 4, A3).
- The pooled noise of 0.5 to 0.6 in R8 comes from all finders; for the brightness rule alone in the two scene pools I get 0.43. Same conclusion.
- Several means sit on rounding edges (19.25, 15.25, 26.25, 31.25 in row 12; 17.65 and 18.05 in row 36). No verdict changes.

---

## 2. Claim by claim: does it follow from the data?

| Story claim | Follows? | Comment |
|---|---|---|
| Frozen gain on the ATRNet-STAR test from both scene pools, brightness rule and DINOSAR map | **Yes.** MEASURED, 18 of 18 repeat-level comparisons per finder, smallest difference +2.01 | The one solid result. |
| Fine-tuned gain at 1 % labels from both scene pools | **Yes, modest.** 26.1 vs 23.3 and 25.9 vs 24.1 (3/3 each) | Fine-tune seed never varied; one recipe. |
| Fine-tuned gain "at 1 to 3 % labels" | **Only half.** SSL on SARDet-100K at 3 %: 48.7 vs 46.6 (3/3; per repeat +3.58, +1.43, +1.49). SSL on FAIR-CSAR at 3 %: 47.8 vs 47.4 (3/3; per repeat +0.66, +0.44, +0.09), which the ledger files under noise | Must say "1 % (both scene pools), 3 % (SSL on SARDet-100K only)". |
| "Gone" or "zero" at 10 % labels fine-tuned | **Understated.** See section 3, item 1: slightly negative in 18 of 18 repeats in two pools | Reword to "none, and slightly lower in two of three pools". |
| Part B: readout boundary "MEASURED and explained" | **Measured on one test; explanation inferred; contradicted elsewhere.** Section 3, items 2 and 3 | The learning curves are measured. "Because labeled training re-learns it" is INFERRED. |
| Part A: gain goes with the share of empty crops removed | **Pattern only, and weak.** Section 4, A3 | The story says "cause not proven"; I add that the pattern itself is fragile. |
| Brightness rule "gives the same gain as" the DINOSAR map | **Not as an equivalence.** With SSL on SARDet-100K the DINOSAR map is ahead in 9 of 9 repeat-level comparisons (0/3 at each label amount, by 0.04 to 1.12 points) | 3 repeats cannot show equivalence. Say "within about 0.7 points; the DINOSAR map is never behind with SSL on SARDet-100K". |
| No gain when SSL is on ATRNet-STAR chips | **Frozen: yes. Fine-tuned at 1 %: no.** 35.7 vs 34.7 (3/3) for the brightness rule and 35.7 vs 34.7 (3/3) for the DINOSAR map | "Absent" in the headline sentence is wrong for the readout the predictions were written for. |
| No gain on the two chip tests | **Frozen and mean per-class: yes, with a small cost.** Fine-tuned in overall accuracy: a gain appears on the FAIR-CSAR chip test (section 3, item 3) | Metric-dependent boundary; must be disclosed. |
| Link 2: "frozen models respond more to objects, everywhere" | **Partly.** The measure is the length of the last feature vector on a coarse grid inside labeled boxes. No control for bright non-objects; the "object vs bright empty" probe is flat (SARDet-100K scenes: 89.0 vs 88.8, 1/3, `looks.md`); the ImageNet start has a higher share (6.1 %) than both SSL-on-SARDet-100K models (5.4 % and 4.9 %) | Say "more of the response falls inside labeled boxes". Not shown to be object-specific rather than brightness-specific. |
| Link 4 defense against the BatchNorm objection | **Holds for SSL on SARDet-100K only.** Section 4, A4 | |
| "Predictions were committed before the results they concern" | **Not verifiable for P4.** Section 6, C1 | |
| Section 8, item 1: "The finder itself works on these chips ... there was simply little to fix" | **Not shown.** MEASURED: only 53.9 % of brightness spots on ATRNet-STAR chips lie on the vehicle (`atrnet.json`), "bright, no labeled object" small crops rise from 1.4 % to 6.1 %, and the placed model's strongest response lands on the vehicle less often (79.7 vs 90.8 %, 0/3) | An equally good reading: the rule is noisier on these chips. The why note said so; the story dropped it. |
| Section 8, item 5: SARMAE fails "because only 19.1 % and 4.3 % of its spots lie on a labeled object" | **Selective.** The same figure for the brightness rule is 41.8 % and 7.5 %, for the DINOSAR map 39.5 % and 7.3 % (`sardet.json`, `fair_tiles.json`) | On FAIR-CSAR 4.3 vs 7.5 % explains nothing. The better description is "its spots are not on bright structure". Also not said: SARMAE's own training set includes SARDet-100K (`5_history.md`, section e, point 7; background, not checked by me). |

---

## 3. Results the story left out or played down (all MEASURED by me)

1. **Fine-tuned with 10 % labels, placement is slightly worse, not equal, in two of three pools.** ATRNet-STAR test, placed vs random crops:
   - SSL on FAIR-CSAR: brightness rule 73.9 vs 74.4 (0/3), SARMAE 73.7 vs 74.4 (0/3), DINOSAR map 73.9 vs 74.4 (0/3).
   - SSL on ATRNet-STAR: brightness rule 77.4 vs 77.8 (0/3), SARMAE 77.2 vs 77.8 (0/3), DINOSAR map 77.0 vs 77.8 (0/3).
   - SSL on SARDet-100K: 73.9 vs 73.5 (2/3), 73.3 vs 73.5 (1/3), 73.6 vs 73.5 (1/3).
   - Count: placed is higher in 4 of 27 repeat-level comparisons; in the two pools above it is lower in 18 of 18. By condition group (SSL on FAIR-CSAR, 10 % labels, brightness rule): 0/3 in 14 of 26 groups, 3/3 in 3 (`situations.json`).
   - Source: raw run folders, script `rc2_finetune.py`. The why note (`3_why.md`, section 1) reported this; the story only shows the brightness rule line and calls the gain "zero".
   - Why it matters: "catch-up" predicts equality, not a reversal. A reversal fits "placed features give something up", which is the story's own speculation G1.

2. **Detection contradicts the wash-out explanation.** SARDet-100K detection, SSL on SARDet-100K, brightness rule vs random crops: 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each). The difference of unrounded means grows with labels: +0.40, +0.49, +1.00 mAP points (`tracker/data/detection.json`). So "fine-tuning with more labels removes the gain" is a statement about ATRNet-STAR classification under one recipe, not about fine-tuning. The story lists detection as "one more positive result, small" and does not confront it with link 4.
   - Also left out: SARMAE, which removes few empty crops, gives the same detection gain at 1 % labels (18.2 vs 17.6, 3/3) and 29.8 vs 29.3 (3/3) at 10 %. So in detection there is no dose pattern.

3. **On the FAIR-CSAR chip test the pattern is reversed: nothing frozen, a gain fine-tuned (in overall accuracy).** SSL on SARDet-100K, brightness rule vs random crops:
   - Fine-tuned, overall accuracy: 46.1 vs 44.5 (2/3), 53.5 vs 51.1 (3/3), 62.2 vs 60.9 (3/3). DINOSAR map: 46.7 vs 44.5, 52.9 vs 51.1, 62.9 vs 60.9 (3/3 each).
   - Fine-tuned, mean per-class accuracy (the project's score): 27.1 vs 26.9 (2/3), 32.6 vs 32.6 (2/3), 42.4 vs 42.3 (2/3).
   - Frozen, overall accuracy: 45.6 vs 44.9 (2/3), 51.9 vs 51.9 (2/3), 56.0 vs 55.9 (1/3).
   - Source: raw `FAIR_chips/outputs/finetune/*/eval_test_clean/metrics.json`, `frozen_probe.csv` column `test_accuracy`, script `rc9_chips.py`. The why note (section 2) reported it as a hint; the story omits it.
   - Why it matters: (i) the target-side boundary depends on the metric; (ii) here the gain does not need a frozen readout and does not vanish at 10 % labels.

4. **Frozen chip tests: a small, fairly consistent cost.** Using the story's own statistic (the 6 independent SSL-model pairs of the two scene pools, each averaged over both chip tests and the three label amounts, mean per-class accuracy): the placed model is **lower** in 5 of 6 pairs for the brightness rule (pair differences -0.74, +0.66, -0.67, -1.81, -0.94, -0.63), 6 of 6 for SARMAE, 5 of 6 for the DINOSAR map. Clearest single cases, SSL on FAIR-CSAR, brightness rule vs random crops: FAIR-CSAR chip test at 10 % labels 32.5 vs 34.4 (0/3); SARDet-100K chip test 84.0 vs 85.7 (0/3) at 3 % and 90.2 vs 91.4 (0/3) at 10 %. Source: `frozen_probe.csv`, scripts `rc1_frozen.py`, `rc9_chips.py`.
   - The story counts "6 of 6" as p = 0.031 for its positive result. The same count for SARMAE on the chip tests is 6 of 6 negative. The story cannot use the statistic one way only.

5. **The dose ratio without the filter.** The story quotes "0.15 to 0.19 points per point of empty crops removed, for the two finders that work". With SARMAE included the ratio spans 0.06 (SSL on SARDet-100K: 13.4 points removed, 34.5 vs 33.7) to 0.31 (SSL on FAIR-CSAR: 5.0 points removed, 37.7 vs 36.2) at 10 % labels. The why note (H1, "Against") had these; the story filtered them out.

6. **What the brightness rule does on FAIR-CSAR is not "crops on objects".** MEASURED (`fair_tiles.json`): 7.5 % of its spots lie on a labeled object; small crops showing "bright, no labeled object" go from 49.8 % to 61.6 %, small crops touching any labeled object from 15.5 % to 22.1 %. The frozen gain there (39.5 vs 36.2) comes mostly from moving crops from plain background to bright unlabeled structure. Labels on FAIR-CSAR are incomplete, so the true object share is unknown. Any sentence that says "objects" for this pool is unsupported.

7. **The early lead with SSL on FAIR-CSAR is weak.** Validation accuracy after the first fine-tune epoch, brightness rule vs random crops: 6.2 vs 6.0 (1/3) at 1 % labels, 13.9 vs 12.4 (2/3) at 3 %, 29.4 vs 27.2 (3/3) at 10 %; after epoch 3 at 10 %: 50.4 vs 51.9 (1/3) (raw `history.csv`, script `rc10_early_epochs.py`, output `rc10_out.txt`). With SSL on SARDet-100K the lead is 3/3 after epoch 1 at every label amount (7.4 vs 5.1, 13.2 vs 7.4, 28.7 vs 22.1). The story mentions the small FAIR-CSAR lead as a "nuance" but still uses the SARDet-100K curve alone as its defense against the BatchNorm objection.

---

## 4. Alternative explanations the story did not rule out

**A1. Every "when" condition is one contrast, and each contrast changes several things at once.** INFERRED from the design.

| Condition in the story | The contrast behind it | What else differs in that contrast |
|---|---|---|
| Source side: scenes yes, chips no | 2 scene pools vs 1 chip pool | The chip pool is also the test's own dataset (story W4); its pictures are 128 px against about 256 px and 512 px (`5_history.md` section e point 8, not re-checked), so a "5 to 40 % of the area" crop is a different number of pixels and object scale; and 28,621 of 29,284 test chips share an acquisition group with a training chip (older measurement, `5_history.md` section e point 4, not re-run on the clean models), so SSL on ATRNet-STAR sees near-copies of test chips |
| Target side: ATRNet-STAR yes, two chip tests no | 1 test vs 2 tests | Metric (overall accuracy vs mean per-class accuracy; item 3 above shows it matters), number of classes (40 vs 6 vs 22), chip geometry, sensor, test noise (range of the random-crop frozen score over the 3 repeats: 0.2 to 1.9 points on ATRNet-STAR, 1.6 to 6.1 on SARDet-100K chips, 2.0 to 5.5 on FAIR-CSAR chips, taken from `3_why.md` H6, not re-run) |
| Readout side: 1 to 3 % labels yes, 10 % no | 3 label amounts under one fine-tune recipe | Number of weight updates (about 300, 900, 3,000), because epochs are fixed at 30. Label amount and training length are the same variable here. Whether a longer 1 % fine-tune erases the gain, or a shorter or gentler 10 % fine-tune keeps it, is untested |

The story names the first row (W4) and part of the third (experiment E7) but then writes all three as measured conditions in its one-sentence claim and in the "decision rule" of section 11.

**A2. All ten views share one anchor (story W5), and it is a bigger change than the story shows.** MEASURED (`sardet.json`): with the brightness rule 40.4 % of SARDet-100K pictures have exactly one spot and 11.1 % have none; with the DINOSAR map 55.5 % have one and 13.6 % none. For a one-spot picture every one of the 10 crops, the 2 large ones included, holds the same spot in its middle half (README placement rule). The large crops change too (plain background 8.4 % to 1.6 %). So for about half the pictures placement turns DINO into "ten views of one target". The final DINO loss drops in 27 of 27 runs. "Fewer empty crops" and "views forced to overlap on one bright thing" are not separated. The story admits this; I rate it MAJOR because the title and the word "why" depend on it.

**A3. The dose evidence is weaker than "+0.87" suggests.**
- Circular measure. "Plain background" is defined as "no labeled object and no bright cluster". The brightness rule and the DINOSAR gradient map place crops on bright structure by construction, so they must score well on a measure that counts bright clusters. The correlation then says "finders that seek brightness gain more on ATRNet-STAR", which fits "empty crops are wasteful" and equally fits "views centered on a bright compact scatterer resemble ATRNet-STAR chips". INFERRED.
- The contrast with "object crops" depends on the definition. With "object in center + whole object" the rank correlation is +0.47 (story). With "any part of a labeled object" it is +0.72, +0.80, +0.80 at 1 / 3 / 10 % labels (my script `rc6_misc2.py`). With 9 dependent points, +0.80 and +0.87 cannot be told apart. So "the empty-crop measure is the right yardstick and the object-crop measure is the wrong one" is not established.
- The same statistic is +0.80 where the story says there is no effect. Fine-tuned at 10 % labels, drop in plain-background crops vs gain over the 9 variants: +0.80 (gains between -0.85 and +0.42 points). It comes from the pool clusters alone. A statistic that reads +0.80 on noise cannot carry the mechanism.
- Inside each pool the "dose" has two levels: two tied finders and SARMAE. The between-pool order is confounded with everything in A1.
- The hypothesis was written after the scene-pool results were known. The prediction file itself lists the fine-tuned scene-pool gains and the places where the idea "does NOT fit yet" (`CropPlacement/PREDICTIONS_2026-12-04.md`). So 6 of the 9 points generated the idea; only the 3 ATRNet-STAR points are out of sample, and they pass in the weak sense of a null. Section 4 of the story (step 1, step 2, step 3) reads as if the idea came first.
- The only inside-one-dataset test (P5) failed.

**A4. BatchNorm averages and other probe choices (story W9).** The story's defense is that the placed model still leads after the first fine-tune epoch, when the averages have been replaced. MEASURED: true with SSL on SARDet-100K (3/3 at every label amount), weak with SSL on FAIR-CSAR (1/3 at 1 % labels, 2/3 at 3 %, 3/3 at 10 % with per-repeat +0.7, +1.3, +4.6). INFERRED: at 1 % labels one epoch is about 10 updates, so with PyTorch's default BatchNorm momentum of 0.1 only about two thirds of the stored average is replaced after epoch 1 (I did not check the momentum in the code). So for half of the headline (the FAIR-CSAR pool) the BatchNorm objection is open. The fine-tuned 1 % test result (25.9 vs 24.1, 3/3) shows something real survives; how much of the 39.5 vs 36.2 frozen gap is a statistics match is unknown.

**A5. Is the gain on the vehicle or on the background (story W11)?** Not ruled out. ATRNet-STAR is known to reward background (63.3 % with the vehicle region zeroed, per the literature note). The fine-tuned off-center check (M10) does not answer this, and there are no frozen per-picture predictions.

**A6. One fine-tune recipe.** 30 epochs, one learning rate 0.0005 for all weights, batch 64, seed 0, every run I checked reaching about 100 % training accuracy (raw `history.csv`, no SSL and the random-crop and brightness-rule models of both scene pools: final training accuracy 99.4 to 100.0 % at every label amount). Both the "gain at 1 %" and the "no gain at 10 %" could move with the recipe (linear probe first, smaller backbone learning rate, longer training at 1 %).

**A7. Test-set steering.** The crop-placement idea was selected over a month of work scored on this same ATRNet-STAR test set (story W12). The validation set repeats the frozen gain (row 12), which helps, but validation chips come from the same dataset.

---

## 5. Missing baselines and controls

| Missing | Why a reviewer wants it | Cost |
|---|---|---|
| A second vehicle or fine-grained target (other ATRNet-STAR settings, MSTAR) | One target test | CPU only, no training (story E1) |
| Vehicle-only and background-only test chips; tight and wide re-cuts | Is the gain on the vehicle; is "tightly cut" the reason for the chip nulls | CPU only (story E2) |
| k-nearest-neighbor score, full L2 grid, per-picture predictions, BatchNorm averages recomputed on target chips | Probe robustness; k-NN also matches the DINOSAR ablation protocol | CPU only (story E3) |
| "Redraw empty small crops" without anchoring | Separates A2 from "fewer empty crops" | 3 SSL runs, about 21 to 23 GPU hours (story E4) |
| **Oracle placement from the labeled boxes** (SARDet-100K has a labeled object in every picture, MEASURED: 0 of 94,034 pictures without one) | Upper bound; tests "objects" against "brightness" directly. Not in the story's list | 3 SSL runs, about 21 to 23 GPU hours |
| **Anti-placement** (crops kept away from spots) | If it falls below plain DINO the dose idea gains a second leg | part of story E5 |
| Fine-tune recipe checks: 1 % labels with 10 times the epochs; 10 % labels with a small backbone learning rate or probe-then-fine-tune; 2 extra fine-tune seeds | Separates label amount from training length; tells whether the 1 % gain and the 10 % null belong to the recipe | 12 models x 16 minutes, about 3 GPU hours, for the long 1 % runs; 12 x 7.5 minutes, about 1.5 GPU hours, for the 10 % variant; 2 seeds on the 12 scene-pool models, about 4.7 GPU hours (multiples of the measured 1.6 / 2.7 / 7.5 minutes) |
| A public SAR foundation model under the same protocol; a second backbone or SSL method | "Compact" is otherwise a setting, not a result | larger; needed only above letter level |
| The real DINOSAR crop sampler (not only its content map through the project's spot rule) | "Equal to DINOSAR" is otherwise a statement about a re-implementation | 3 to 6 SSL runs |
| Detection after SSL on ATRNet-STAR | 12 combinations missing | fine-tunes only |

---

## 6. Statistics and the predictions

- Three repeats; a repeat changes the SSL seed and the labeled images together; the fine-tune seed is 0 everywhere. The story says so (W8). The 6-pair sign test (p = 0.031) was chosen after seeing the data (the ledger says so; the story does not).
- Many comparisons were looked at: 3 finders x 11 pool-and-test pairs x 3 label amounts = 99 fine-tuned, and 3 x 9 x 3 = 81 frozen (count INFERRED from the design). Single "3/3" results (detection, the fine-tuned 1 % result with SSL on ATRNet-STAR) are within what chance gives.
- The frozen ATRNet-STAR result is beyond doubt as a difference between these 12 pairs of models (smallest difference +2.01 against a paired noise of about 0.4 to 0.6). What 3 repeats cannot give is its size to better than about a point, or any claim of equality (brightness rule vs DINOSAR map; "gone" at 10 %).
- **C1. The timing of P4.** MEASURED: the six detection runs that decide P4 (SSL on SARDet-100K, 1 % labels, random crops and brightness rule, 3 repeats) finished on the cluster between 10:11:49 and 10:26:14 on 2026-12-04 (`tracker/data/detection.json`, field `finished`); 19 of the 72 detection runs had finished before the prediction commit at 11:07:36 (read-only `git log`). The prediction file says nobody had seen any score. In its favor, MEASURED: the first commit that holds detection outputs is dated 2026-12-07 11:07:38 (commit 93a45e7a, `git log -- CropPlacement/outputs/finetune`), three days later, and author date, commit date and reflog of the prediction commit agree. So the claim is plausible, but for P4 the proof is "results not yet in the repository", not "runs not yet finished". The story's claim table says "Predictions were committed before the results they concern". For P4 the accurate wording is "before the results were collected; the runs themselves had finished 41 to 55 minutes earlier". Script: `rc11_timing.py`.
- Of the 8 predictions, the informative ones are P4 and P6a (held) and P1b, P3, P5 (failed). P1 and P2 pass with a zero effect; P6b passes as "not worse" (89.0 vs 88.7, 2/3). The headline frozen result was not predicted. The story says all of this; I only add that "5 held, 3 failed" should never be quoted without that sentence next to it.

---

## 7. Are the "new" parts new? (against `4_literature.md`; I did not open the papers)

| Story says new | My reading |
|---|---|
| A count of what DINO's crops show on SAR datasets | New as a number, small as a contribution. Van Gansbeke et al. did measure crop overlap on optical scenes (literature note C1), so "none of them reports how many crops are empty" needs that qualifier. The count also leans on labels and on a brightness threshold, and on FAIR-CSAR 12,737 of 19,036 tiles have no labeled object |
| Position-only design on SAR | New on SAR. ContrastiveCrop (CVPR 2022) is the optical precedent for changing only the position; the story says so |
| Frozen gain from content-placed crops on ATRNet-STAR | **Published** (DINOSAR: 22.84 vs 19.87). The story says so. Good |
| Frozen and fine-tuned on the same models | New for crop placement on SAR. The phenomenon is well known (Newell and Deng; Inkawhich for SAR) |
| Finder comparison | New, but "brightness rule equals DINOSAR map" concerns a re-implementation of the content map under the project's own spot rule, and the DINOSAR map is ahead in 9 of 9 with SSL on SARDet-100K |
| Boundaries | The pattern "scene data yes, object-centered data no" is published for optical data (Object-Aware Cropping: 58.6 vs 49.8 against 68.0 vs 67.5). The SAR boundaries here are each one contrast (A1) |
| "The smallest SSL model with ATRNet-STAR numbers in the literature is DINOSAR's ViT-S" | **Not safe.** The same literature note (C6, item 5) lists an 11 M SAR-SimCLR in Inkawhich's study, which is evaluated on ATRNet-STAR tasks, and marks the whole item "earlier check". Verify or delete |

INFERRED: the honest novelty is "a controlled, position-only replication of the DINOSAR crop idea on a compact CNN, with the fine-tuned side, a free finder that comes close, and the places where it does not help". That is a conference paper or a letter, not a new finding about SSL.

---

## 8. The "so what" attack

Attack: the gain mostly disappears after fine-tuning. Fine-tuning a MobileNetV2 takes minutes. The best frozen score is 39.6 %; fine-tuning from ImageNet with no SSL at all gives 72.0 %. Why should anyone care?

The story's answer (W7 and section 11): treat the frozen probe as a measurement of the features; lead the practical claim with the fine-tuned gain at 1 % labels; offer a decision rule and an evaluation warning.

My judgment of that answer:

1. **"A measurement of the features" is acceptable but then the paper is a measurement paper.** Its value is the warning, and the warning is the strongest "so what" here: a crop method judged frozen only (as in the closest published work) can show 39.1 vs 33.7 and give 73.9 vs 73.5 after fine-tuning with 10 % labels. That is defensible and useful. It is also a known phenomenon, so it supports a letter, not more.
2. **The fine-tuned 1 % claim is thin as a practical claim.** 26.1 vs 23.3 on a 40-class test is not an operating point anyone deploys; it rests on one recipe with one fine-tune seed (A6); and the story's own baseline table shows a far better option in the same setting: SSL on the target's own unlabeled chips gives 34.7 with plain random crops (fine-tuned, 1 % labels), against 26.1 (brightness rule, SSL on SARDet-100K) and at best 26.7 (DINOSAR map, SSL on FAIR-CSAR) for a cross-dataset placed model. A user who has target chips, labeled or not, should run SSL on them, and then placement does not help (frozen) or helps about 1 point at 1 % labels. The story never states the scenario in which the target chips are unavailable for SSL ("pretrain once, ship the backbone, target data arrives later and small"). Without that scenario the application case is empty. (The 34.7 itself is helped by near-copies between ATRNet-STAR training and test chips, per the history note, so the true distance is unknown.)
3. **The decision rule in section 11 is not supported.** "A third or more empty crops" is a threshold drawn between 12.3 % and 34.7 % with nothing in between and with the confounds of A1; "recognizing small targets" is one dataset.
4. **"It is free" is not quite true.** No extra compute, yes. But MEASURED there is a small cost on the chip tests frozen (section 3, item 4) and at 10 % labels fine-tuned in two pools (item 1). A practitioner pretraining one backbone for several tasks would want to know that.
5. **The story undersells its most practical positive.** In-domain detection keeps the gain at 10 % labels (30.3 vs 29.3, 3/3; DINOSAR map 30.4 vs 29.3, 3/3). It is small (the older reviewer note puts detection fine-tune noise near one mAP point) and SARMAE gains too, so it is not a headline. But it is the only place where the gain survives a realistic label amount, and it sits outside the story's "conditions".

Verdict on "so what": adequate for IGARSS or a workshop if the paper is framed as a controlled measurement plus an evaluation warning. Not adequate for a journal until the recipe checks (A6) and a second target exist.

---

## 9. Issue list with ratings and fixes

| # | Issue | Rating | Fix |
|---|---|---|---|
| 1 | One target test carries the whole positive result; every "when" condition is one confounded contrast (A1) | **FATAL** for a "when and why, with boundaries" paper above conference level. MAJOR for IGARSS | Now: reword section 1, section 0 table, section 11 (list in section 11 below). Then story E1 and E2 (CPU only). E6 (42 to 47 GPU hours) for the source side |
| 2 | Contrary evidence on the readout boundary left out: detection gain grows with labels; FAIR-CSAR chip test shows a fine-tuned gain in overall accuracy and none frozen; 10 % reversal in 18 of 18 | **MAJOR** | Existing data: add the three tables of section 3 (items 1 to 3); restrict link 4 and part B to "ATRNet-STAR classification under this recipe" |
| 3 | "Absent" hides a small consistent cost on the chip tests and at 10 % labels | **MAJOR** | Rewording plus the 6-pair count for the chip tests (section 3, item 4) |
| 4 | Dose evidence: circular measure, SARMAE filtered out, definition-dependent contrast with object crops, +0.80 on a null readout, idea built on 6 of the 9 points (A3) | **MAJOR** | Existing data: report all ratios (0.06 to 0.31), both object definitions, the fine-tuned correlations; build a label-free and brightness-free crop measure (for example local variance or entropy) from the existing crop coordinates. New: story E4 or E5 |
| 5 | Shared anchor not separated from fewer empty crops (A2) | **MAJOR** for the word "why" | Existing data: state the one-spot shares (40.4 % and 55.5 %). New: E4, oracle-box placement, anti-placement (3 SSL runs each, about 21 to 23 GPU hours each) |
| 6 | Fine-tune recipe: label amount equals training length; one seed; one learning rate (A6) | **MAJOR** for the readout claim and for "so what" | New, cheap: about 3 + 1.5 + 4.7 GPU hours (section 5) |
| 7 | Frozen probe technicalities; BatchNorm defense quoted from one pool (A4) | **MAJOR** until E3 is run | Story E3 (CPU only); meanwhile quote both pools |
| 8 | "So what": no scenario where target chips are unavailable for SSL; decision rule unsupported; "free" overstated | **MAJOR** | Rewording; add the in-domain comparison (34.7 vs 26.1) to the motivation honestly |
| 9 | Novelty: confirmation of DINOSAR and of optical patterns; "equals the DINOSAR map" is not an equivalence and concerns a re-implementation | **MAJOR** for any claim of a finding, MINOR if framed as a controlled re-test | Rewording; k-NN (E3) to sit beside DINOSAR's 11.78 vs 19.76 |
| 10 | Statistics: 3 repeats, post hoc pooled test, about 99 comparisons | **MAJOR** above conference level | Story E8 (56 to 62 GPU hours) or at least extra fine-tune seeds (minutes) |
| 11 | P4 timing (C1): the deciding runs had finished before the commit; results reached the repository three days later | MINOR | Rewording of P0 and of step 2 |
| 12 | Link 2 wording ("respond more to objects") without a brightness control; flat "object vs bright empty" probe not mentioned | MINOR | Rewording; add the flat probe number |
| 13 | "There was simply little to fix" for the chip pool; SARMAE "reason" (section 2 table) | MINOR | Rewording; add the 53.9 % and the 41.8 / 7.5 % comparison figures |
| 14 | "Published DINO, exactly": solarization is off, head output is 4,096, batch 64 (README) | MINOR | Say "DINO with the published crop recipe (2 + 8 crops, same area ranges); solarization off; settings in the README" |
| 15 | "Gap closed" (24 % and 17 %) uses SSL on ATRNet-STAR as yardstick, which is helped by near-copies of test chips | MINOR | Add the caveat or drop R9 |
| 16 | Narrative order in section 4 suggests the idea preceded the scene-pool results | MINOR | One sentence stating the true order |
| 17 | "Smallest SSL model with ATRNet-STAR numbers" (section 7 above) | MINOR | Verify or delete |
| 18 | Label on link 4 header ("MEASURED") covers an inferred cause | MINOR | "MEASURED curves, INFERRED cause" |

---

## 10. Venue level

- **Today, with only the rewording of section 11 and the existing-data tables:** IGARSS 2027 (4 pages) or a workshop (EarthVision, ML4RS, GeoCV): yes. The content is clean, controlled, and honest about nulls.
- **IEEE GRSL today:** I would recommend major revision or rejection: one target dataset with the effect, the central effect published by DINOSAR, three repeats, an unexplained boundary, probe technicalities open. The story's own "plausible but exposed" is slightly optimistic.
- **After the cheapest fixes** (rewording; tables of section 3; story E3, E2, E1 on CPU with predictions written first; the fine-tune recipe checks, about 9 GPU hours): GRSL becomes a fair target **if** E1 shows the gain on a second vehicle set and E3 leaves the gap intact. If E1 is null, the paper is "a controlled re-test on ATRNet-STAR" and stays at IGARSS or workshop level.
- **IEEE TGRS or JSTARS:** not without E4 or E5, E6, more repeats, a second backbone or SSL method, and public foundation-model references. I agree with the story.
- **Main-track vision or ML conference:** no.

---

## 11. Sentences that must be changed or deleted

Quoted from `story_C_when_why.md`; replacement in plain words.

1. Section 1, the one-sentence claim. Delete or replace these parts:
   - "improves the learned features only inside a measured set of conditions" -> "improved frozen accuracy on one target test (ATRNet-STAR vehicles) from two scene pools; the conditions below are what was run, not tested boundaries".
   - "the SSL images are large scenes where a third or more of the small random crops show plain background" -> "the SSL images were SARDet-100K scenes or FAIR-CSAR tiles (40.7 % and 34.7 % plain-background small crops); with SSL on ATRNet-STAR chips (12.3 %) there was no frozen gain; where the threshold lies, and whether it is the empty-crop share or the fact that the chips are the test's own dataset, is not known".
   - "the test is recognizing vehicles in cluttered chips from another dataset" -> "the test is ATRNet-STAR (the only one of three classification tests with the gain)". "Cluttered" and "tightly cut" put speculation G2 into a measured sentence.
   - "fine-tuned with about 1 to 3 % of the labels" -> "fine-tuned with 1 % labels (both scene pools) and 3 % labels (SSL on SARDet-100K only)".
   - "a label-free brightness rule gives the same gain as the published DINOSAR map" -> "a label-free brightness rule comes within about 0.7 points of our implementation of the DINOSAR content map, which is never behind with SSL on SARDet-100K (0/3 at each label amount)".
   - "outside them (SSL on object chips, tightly cut chip tests, fine-tuning with 10 % labels) the gain is absent" -> "outside them there is no gain and in places a small cost: frozen chip tests lower in 5 of 6 SSL-model pairs; fine-tuned at 10 % labels lower in 18 of 18 repeats with SSL on FAIR-CSAR or ATRNet-STAR; with SSL on ATRNet-STAR a gain of about 1 point remains fine-tuned at 1 % labels (35.7 vs 34.7, 3/3)".
   - "What is firm in that sentence: the conditions were all measured." -> delete. The scores were measured; the conditions are interpretations.
2. Section 0 table, part B: "MEASURED and explained" -> "MEASURED on the ATRNet-STAR test under one fine-tune recipe; explanation inferred from learning curves; the opposite trend in detection (gain largest at 10 % labels: 30.3 vs 29.3, 3/3) is not explained".
3. Section 0 table, part A: "The gain goes with the share of empty crops removed across 9 variants" -> add "(the same rank statistic is +0.80 fine-tuned at 10 % labels, where there is no effect; the 9 points are 3 pool clusters)".
4. Section 2, "There the gain is zero [R6]" -> "There it is zero to slightly negative (73.9 vs 73.5, 2/3; 73.9 vs 74.4, 0/3)".
5. Section 2, "None of them reports how many crops are actually empty." -> add "Van Gansbeke et al. measured crop overlap on optical scenes and found random crops rarely fail to overlap."
6. Section 4, step 2, "On 2026-12-04, before the runs with SSL on ATRNet-STAR and before detection had finished, the predictions were written and committed" -> add "The fine-tuned scene-pool results were already known and are what suggested the idea. The six detection runs that decide P4 had finished 41 to 55 minutes before the commit; their results were first committed on 2026-12-07."
7. Section 4, step 3, first bullet, "The rise in 'crops with an object' ranks it much worse (+0.47)" -> "+0.47 with 'object in center or at least half an object', +0.72 to +0.80 with 'any part of a labeled object'; with 9 dependent points these cannot be separated from +0.87". Also drop "This matches the written prediction pair" as support for the yardstick.
8. Section 4, step 4, "The gain is fully visible frozen, partly visible fine-tuned with 1 to 3 % labels, and gone at 10 %." -> add "on the ATRNet-STAR test"; see item 1.
9. Section 4, step 5, "The same models show nothing on the SARDet-100K chip test and the FAIR-CSAR chip test" -> "nothing frozen, and a small cost (lower in 5 of 6 pairs); fine-tuned, the FAIR-CSAR chip test shows a gain in overall accuracy (53.5 vs 51.1 and 62.2 vs 60.9, 3/3) and none in mean per-class accuracy".
10. Section 5, item 4, "a free, label-free brightness rule equals the published DINOSAR map" -> as in item 1. Section 9, "brightness rule equal to the DINOSAR map" -> same.
11. Section 5, item 5, "An explanation of why fine-tuning hides the gain" -> "learning curves that show the catch-up on the ATRNet-STAR test".
12. Section 6.4, add: "The detection gain grows with labels (+0.4, +0.5, +1.0 mAP points) and SARMAE gains as well (18.2 vs 17.6, 3/3, at 1 % labels), so detection follows neither the wash-out nor the dose pattern."
13. Section 7, link 2 heading, "The frozen models then respond more to objects, everywhere. MEASURED" -> "More of the frozen models' response falls inside labeled boxes. MEASURED. Whether this is object-specific or brightness-specific is not tested (object vs bright-empty probe: 89.0 vs 88.8, 1/3)".
14. Section 7, link 3, "for the two finders that work, the frozen gain per point of empty crops removed is close in both scene datasets (0.15 to 0.19 ...)" -> "0.15 to 0.19 for the brightness rule and the DINOSAR map, 0.06 and 0.31 for SARMAE".
15. Section 7, link 4 heading, "Fine-tuning hides the gain because labeled training re-learns it. MEASURED." -> "On the ATRNet-STAR test the placed model starts ahead and the random-crop model catches up (MEASURED curves, SSL on SARDet-100K). That labeled training re-learns the same thing is INFERRED." Add the 18 of 18 reversal.
16. Section 7, link 4, "INFERRED: with few updates the starting point survives; with many it is overwritten." -> add "Label amount and number of updates were not varied separately."
17. Section 7, last paragraph of link 4, "Fine-tuning replaces them within the first epoch, and the placed model still leads after epoch 1 (28.7 vs 22.1)." -> add "with SSL on SARDet-100K. With SSL on FAIR-CSAR the lead after epoch 1 is 6.2 vs 6.0 (1/3), 13.9 vs 12.4 (2/3), 29.4 vs 27.2 (3/3) at 1 / 3 / 10 % labels, so this defense is weak for that pool."
18. Section 8, "Applies (MEASURED): ... fine-tuned at 1 % and 3 % labels" -> "1 % (both pools), 3 % (SSL on SARDet-100K)".
19. Section 8, item 1, "The finder itself works on these chips ...; there was simply little to fix." -> "The rule finds 79.4 % of the vehicles, but only 53.9 % of its spots are on the vehicle and the placed model's strongest response is on the vehicle less often (79.7 vs 90.8 %, 0/3). Little to fix, a noisier finder on these chips, and the same-dataset effect cannot be told apart."
20. Section 8, item 5, "only 19.1 % and 4.3 % of them lie on a labeled object, so its crops stay close to random" -> add the brightness-rule figures (41.8 % and 7.5 %) and rest the reason on the plain-background shares (27.3 % and 29.7 %) instead.
21. Section 9, "The smallest SSL model with ATRNet-STAR numbers in the literature is DINOSAR's ViT-S" -> verify against Inkawhich (11 M SAR-SimCLR) or delete.
22. Section 9, "Explicit boundaries: no gain from a chip pool, none on tightly cut chip tests" -> "Reported nulls: ... (each a single contrast)".
23. Section 10, "Random crops use the same crop sizes ..." paragraph and claim D1, "Every SSL run is published DINO" -> "DINO with the published crop recipe; solarization off, head output 4,096, batch 64".
24. Section 11, first bullet ("A practical decision rule ... If it is scenes with a third or more empty crops and the goal is recognizing small targets ... place the crops") -> delete the rule, or mark it SPECULATION drawn from 3 pools and 1 target. Add the small costs.
25. Section 11, "Cost. The brightness rule adds no SSL compute" -> add "but a small measured cost on the two chip tests frozen and at 10 % labels fine-tuned".
26. Section 12, W8, "a smallest frozen difference about four times the repeat noise" -> fine; add "the pooled test was chosen after seeing the data".
27. Claims table, P0, "Predictions were committed before the results they concern" -> "before the results were collected (first detection commit 2026-12-07); the six runs deciding P4 had already finished on the cluster".
28. TL;DR, "Why fine-tuning hides it at 10 % labels is well explained by the learning curves." -> "is described by the learning curves for SSL on SARDet-100K on this one test; detection shows the opposite trend".

---

## 12. Doubts about my own review

- I did not run any model, so every alternative explanation in section 4 is INFERRED or SPECULATION until tested. I am saying they are not ruled out, not that they are true.
- The FAIR-CSAR overall-accuracy gain (section 3, item 3) is a second metric chosen after the fact; the project's convention is mean per-class accuracy. It is a counter-example to a boundary claim, not a positive result to advertise.
- The near-copy figure (28,621 of 29,284) and SARMAE's training set are from `5_history.md` and older runs; I did not re-check them.
- I did not open any paper; all literature statements are from `4_literature.md`.
- BatchNorm momentum 0.1 in point A4 is PyTorch's default, not read from the project code.

## TL;DR in plain words

- **What we tested and why.** Whether the "when and why" story survives a hostile reading: I rebuilt about 60 of its numbers from the raw files and looked for results it left out, other explanations, and wording that goes past the data.
- **What we found.** Every number checks out. The solid core is narrow and real: frozen features for ATRNet-STAR vehicles get better when DINO's crops are placed on bright spots during SSL on SARDet-100K or FAIR-CSAR (for example 39.1 vs 33.7 and 39.5 vs 36.2 at 10 % labels, 3/3). But the story's three "conditions" are each one comparison that changes several things at once; its "explained" part (fine-tuning washes the gain out) holds on that one test only and is contradicted by detection, where the gain is largest at 10 % labels (30.3 vs 29.3); "absent" hides small but consistent losses elsewhere; and the "more empty crops removed, more gain" pattern is weaker than +0.87 suggests.
- **How good or bad for the story.** Good enough for an honest IGARSS or workshop paper framed as a controlled re-test of the DINOSAR crop idea on a compact model, with the fine-tuned side and the nulls. Not yet a "when and why" paper: no boundary is replicated, and the "why" has two untested rivals (all views sharing one bright anchor; BatchNorm statistics).
- **What is next.** First reword the 28 sentences in section 11 and add the left-out tables (free). Then, with predictions written first: the CPU-only checks (second vehicle set, masked chips, k-NN and recomputed BatchNorm) and about 9 GPU hours of fine-tune recipe checks. Only then decide on the 21 to 23 GPU-hour SSL controls (redraw empty crops, oracle boxes, anti-placement).
