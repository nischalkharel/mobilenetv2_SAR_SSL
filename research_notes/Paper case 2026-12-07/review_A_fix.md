# Hostile review of story A ("problem and fix"): random crops waste views, a brightness rule fixes part of it

Written 2026-12-07 by the agent "reviewer_A_fix". Reviewed file: `research_notes/Paper case 2026-12-07/story_A_fix.md`.
Read-only work. My scripts and their outputs are in `research_notes/Paper case 2026-12-07/scratch/reviewer_A_fix/`
(`rederive.py` -> `rederive_out.txt`, `rederive2.py` -> `rederive2_out.txt`, `sowhat.py` -> `sowhat_out.txt`).

Labels: **MEASURED** = read from a file or computed by my scripts on files (source given); **INFERRED** = logic from
measured facts; **SPECULATION** = not tested. Scores are means of the 3 repeats; "A vs B (x/3)" means A is the
first-named model and is higher in x of the 3 repeats. Ratings: FATAL / MAJOR / MINOR.

---

## 0. Verdict in ten lines

1. **The numbers are right.** I rebuilt more than 70 of the story's numbers from the raw files. No score, no x/3 and
   no crop share is wrong. Three statements about facts (not scores) are wrong, see section 1.
2. **The data support a narrow descriptive claim, and the story mostly says so.** Frozen features for ATRNet-STAR
   vehicles are better when DINO's crops are placed on bright spots during SSL on SARDet-100K or FAIR-CSAR. That part
   I could not break.
3. **The "problem and fix" lens is the wrong lens for this evidence (FATAL for the lens, not for the data).** The
   "fix" is not new, not better and not cheaper than the published DINOSAR content map, which is also a hand-written,
   label-free filter (it took 54 seconds on SARDet-100K against 51 for the brightness rule in our own files). The
   frozen direction and even its size are already published (DINOSAR's own ablation: linear probe 19.87 with random
   crops vs 22.84 with content-aware crops).
4. **The "problem" (wasted crops) is not shown to be the cause.** After the fix, SSL on SARDet-100K has fewer
   plain-background small crops (7.3 %) than plain DINO on ATRNet-STAR chips (12.3 %), yet its frozen score is 39.1 vs
   56.5 at 10 % labels. So waste is at most a small part of the distance the story uses as motivation.
5. **One alternative explanation that the story declares ruled out is not ruled out.** The rule puts the bright spot
   in the middle half of every crop; at least 85.9 % of ATRNet-STAR test vehicles sit in that same middle band of the
   chip. "Training views now look like ATRNet-STAR chips" explains the gain on this one test and the null on the two
   chip tests as well as "less waste" does.
6. **The "so what" answer is weak.** After fine-tuning with 1 % labels the gain equals about 60 to 90 extra labeled
   chips out of 652 (INFERRED by interpolation). Anyone who has 1 % labels on ATRNet-STAR also has the other 99 %
   unlabeled, and SSL on those chips gives 34.7 against 26.1.
7. **Both SSL pools are detection benchmarks, not raw archives.** Every one of the 94,034 SARDet-100K pictures has a
   labeled object. "Large unlabeled SAR scene archives" is not what was tested.
8. Fair venue today: IGARSS 4-page paper, as a controlled study. GRSL: borderline to reject today. TGRS / JSTARS: no.
9. After the cheapest fixes (rewording, reading the DINOSAR article, the CPU checks, a second vehicle test set): solid
   IGARSS, GRSL possible if the second test set and the vehicle-only check come out positive.
10. Best use of this story: fold it into the "controlled study" framing. Do not submit it as "we propose a fix".

---

## 1. Numbers I re-derived, and mismatches

All from raw files, not from the ledger or the tracker. "Match" means equal after rounding to the story's decimals.

| Story id | Story says | My value | My source | Match |
|---|---|---|---|---|
| R1 | Frozen, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops: 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7 (3/3 each) | 19.3 vs 16.2 (+3.30, +3.15, +2.81); 28.6 vs 23.5 (+5.32, +4.73, +5.20); 39.1 vs 33.7 (+5.13, +5.78, +5.33) | `CropPlacement/outputs/frozen_probe/frozen_probe.csv` | yes |
| R2 | Same, SSL on FAIR-CSAR: 19.8 vs 17.6, 28.9 vs 25.9, 39.5 vs 36.2 (3/3 each) | same; per repeat +2.01, +2.50, +2.14; +2.24, +2.87, +3.85; +3.36, +3.00, +3.76 | same | yes |
| R8 | DINOSAR map vs random crops, frozen: 19.9 / 29.3 / 39.6 (SARDet-100K), 19.4 / 29.0 / 39.6 (FAIR-CSAR), 3/3 each | same | same | yes |
| R9 | Brightness rule vs DINOSAR map: SARDet-100K 0/3, 0/3, 0/3; FAIR-CSAR 2/3, 1/3, 2/3 | same; SARDet-100K per repeat -0.04, -0.61, -1.12; -0.20, -1.00, -1.01; -0.37, -0.69, -0.50 | same | yes |
| R10 | SARMAE vs random crops, frozen: 16.5 vs 16.2 (2/3), 24.7 vs 23.5, 34.5 vs 33.7; FAIR-CSAR 18.7, 27.2, 37.7 (3/3) | same | same | yes |
| N1, N3 | SSL on ATRNet-STAR, frozen: brightness 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3); SARMAE 29.7, 41.9, 54.7 (0/3 each) | same | same | yes |
| B3, B4 | No SSL frozen 10.1 / 13.9 / 19.2; SSL on ATRNet-STAR frozen 30.3 / 43.1 / 56.5 | same | same | yes |
| R12 | Validation set, SSL on FAIR-CSAR, 10 % labels: 37.5 vs 33.5 (3/3) | 37.5 vs 33.5 (3/3); all six validation comparisons are 3/3 | same, column `val_accuracy` | yes |
| R6 | Share of the frozen gap closed: 22 / 26 / 24 % and 17 / 17 / 17 % | same | same | yes |
| R5 | 6 SSL-model pairs, mean +3.7 frozen and +1.2 fine-tuned | +3.70 frozen; +1.20 fine-tuned (pairs: 2.92, 1.12, 1.41, 0.58, 0.54, 0.63) | csv and raw run folders | yes |
| R3 | Fine-tuned, SSL on SARDet-100K: 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3) | 26.1 vs 23.3; 48.7 vs 46.5; 73.9 vs 73.5; same x/3 and per-repeat differences | `SARDet_to_ATR/outputs/finetune/*cp_*/eval_test/metrics.json` (117 runs read) | yes (46.5 from unrounded scores, 46.6 with the pages' 2-decimal convention, as the ledger already notes) |
| R4 | Fine-tuned, SSL on FAIR-CSAR: 25.9 vs 24.1 (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3) | same | same | yes |
| N2 | Fine-tuned, SSL on ATRNet-STAR: 35.7 vs 34.7 (3/3), 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3) | same | same | yes |
| B1, B2 | Plain DINO vs no SSL fine-tuned: 23.3 / 46.6 / 73.5 and 24.1 / 47.4 / 74.4 vs 20.7 / 43.2 / 72.0 (3/3) | same | same | yes |
| R7 | Detection, SSL on SARDet-100K: 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each); FAIR-CSAR 1/3, 0/3, 3/3 | 18.0 vs 17.6 (+0.06, +0.56, +0.59); 23.3 vs 22.8; 30.3 vs 29.3; FAIR-CSAR same | `CropPlacement/outputs/finetune/*/eval_best_test/metrics.json` (72 runs) | yes (18.0 unrounded, 18.1 with the pages' convention) |
| N4, N5, N6, N8 | Chip tests, frozen and fine-tuned, all entries; tally 0 of 18 are 3/3 and 4 are 0/3 | all entries reproduced; tally 0 and 4 of 18 | csv; `SARDet_chips/outputs/finetune`, `FAIR_chips/outputs/finetune` (108 runs each) | yes |
| N9 | FAIR-CSAR chip test, overall accuracy, fine-tuned: 46.1 vs 44.5 (2/3), 53.5 vs 51.1 (3/3), 62.2 vs 60.9 (3/3) | same | `eval_test_clean/metrics.json` | yes |
| D1, D2, D3 | Plain-background small crops 40.7 / 34.7 / 12.3 % random; 7.3 / 16.4 / 3.8 % brightness; 8.3 / 16.5 / 6.5 % DINOSAR map; 27.3 / 29.7 / 11.6 % SARMAE; large crops 8.4 / 19.1 / 0.1 %; SARDet-100K object in center 4.5 to 15.5 %, whole object 28.5 to 55.8 % | same | `CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.json` | yes |
| D4, D5 | 12,737 of 19,036 FAIR-CSAR tiles without a labeled object; no-spot pictures 11.1 / 16.7 / 7.5 %; spots on labeled objects 41.8 % vs 19.1 %; SARMAE 5 spots on 85.9 % | same (10,448 of 94,034; 3,175 of 19,036; 4,895 of 65,387; 80,782 of 94,034) | same | yes |
| M1, M2 | Response inside the vehicle box 27.5 vs 24.4 % (3/3), 27.7 vs 24.9 % (3/3); strongest response in the box 69.6 vs 53.1 % (3/3), 72.2 vs 70.8 % (2/3); SSL on ATRNet-STAR 34.4 vs 32.9 % (3/3), 79.7 vs 90.8 % (0/3) | same | `CropPlacement/outputs/analysis/looks_per_model.csv` | yes |
| M4 | Validation accuracy while fine-tuning, SSL on SARDet-100K, 10 % labels: 28.7 vs 22.1, 66.8 vs 66.5, 71.5 vs 72.0; leads +3.4, +0.6, -0.3; 1 % labels +3.1, +4.3, +3.7 | same | `history.csv` of the raw runs | yes |
| M6, FX2 | Final SSL loss 0.59 vs 0.87, 0.39 vs 1.03, 0.65 vs 1.35; wall time 418 to 467 minutes; 9.19 GB | same (417.8 to 467.0 minutes over 36 runs) | `CropPlacement/outputs/ssl/*/history.csv`, `run_info.json` | yes |
| R11 | 3/3 in 25 of 26 condition groups (SSL on SARDet-100K) and 23 of 26 (SSL on FAIR-CSAR), none 0/3 | same | `CropPlacement/outputs/analysis/situations.json` | yes |
| P6 | 5.4 vs 4.9 % (3/3); 89.0 vs 88.7 % (2/3) | same | `looks_per_model.csv` | yes |
| M3 | Rank agreement about +0.87 (ledger 0.88) | 0.88 by hand from the 9 rows of `1_ledger.md` section 8a | arithmetic | yes |
| L1 | DINOSAR ablation: k-NN 11.78 vs 19.76, linear probe 19.87 vs 22.84, frozen only | same on the DINOSAR repository page `docs/results.md`, which I fetched again today (also k = 5: 13.30 vs 21.98) | public page | yes |

Not re-derived by me: M5 (I used the other agent's cached box file, not the raw `.xml` files), K2, FX3, C1.

**Statements of fact in the story that are wrong or misleading (MEASURED):**

1. Section 3: "The published SAR answer is a learned or hand-built content map on a large ViT." The DINOSAR content
   map is hand-built and reads no labels and no network: log-ratio gradient of local means, multiplied by the local
   mean (our port: `GradientRegions/content_map.py`, line `mags.append(np.sqrt(gx * gx + gy * gy) * mean_map)`; the
   public file `content_aware_crop.py`, fetched today, says the same). "Learned" must go.
2. Section 12, weak point 9: "the DINOSAR gradient map, which is not a brightness map". It is weighted by local
   brightness on purpose (same code line). So it does not protect the waste measure against circularity.
3. Section 5: the run time of the rule "is not recorded in the files I read". It is recorded:
   `CropPlacement/outputs/spots/brightness_sardet_summary.json` has `"seconds": 51`; the DINOSAR map file has 54; the
   SARMAE file has 16,271. (Caveat: this field is written by `CropPlacement/make_spots.py` at the end of the run; I
   did not check whether a resumed run adds its earlier time.) The point for the story: the published map costs the
   same as the brightness rule.
4. Section 3: "DINO exactly as published". MEASURED from `CropPlacement/README.md` and the SSL `config.json`: no
   solarization, head output 4,096, weight decay 0.04 constant, teacher momentum 0.9995, batch 64, ImageNet start.
   INFERRED (from the public `main_dino.py` defaults as I recall them; recheck): published defaults are solarization
   0.2 on the second large crop, head output 65,536, weight decay 0.04 rising to 0.4, momentum 0.996, random start.
   Only the cropping recipe (2 crops of 40 to 100 %, 8 crops of 5 to 40 %) is as published.

---

## 2. Claim by claim: does it follow from the data?

| # | Claim in the story | Follows? | Why |
|---|---|---|---|
| 1 | Plain DINO spends 35 to 41 % of small crops on plain background on the two scene pools | Yes as a count, with two caveats | MEASURED: the share moves with the bright-cluster size used to define "plain": SARDet-100K 34.1 / 40.7 / 45.6 % at 8 / 16 / 32 pixels, FAIR-CSAR 28.5 / 34.7 / 41.2 % (`measure/*.json`, field `sensitivity`). One seed, first epoch, split-1 pool only for ATRNet-STAR. Give the range, not one number |
| 2 | This is "waste", a problem | Not shown | See section 3, point A. "Waste" is a name the story gives the count, not a measured harm |
| 3 | Moving the crops gives better frozen features for ATRNet-STAR vehicles from both pools | Yes | 18 of 18 paired differences positive, +2.01 to +5.78; validation set agrees; mean per-class accuracy agrees (19.1 vs 16.0, 28.4 vs 23.2, 39.0 vs 33.5 for SSL on SARDet-100K). Solid for this one test |
| 4 | 2 to 3 points better after fine-tuning with 1 % labels | Yes, small | 26.1 vs 23.3 (3/3) and 25.9 vs 24.1 (3/3). Fine-tune seed is fixed at 0 in every run, so run-to-run noise of fine-tuning is not sampled |
| 5 | The gain disappears with 10 % labels | Understated | MEASURED: brightness rule minus random crops at 10 % labels, fine-tuned, over the 3 pools: 7 of 9 repeat pairs negative, mean -0.16; all three finders: 23 of 27 negative, mean -0.36. "Disappears and leans slightly negative" is the accurate wording |
| 6 | Absent when SSL is on ATRNet-STAR chips | Yes for frozen. Fine-tuned at 1 % labels it is 35.7 vs 34.7 (3/3), which the story reports | Note: the "breadth" count at 1 % is 3/3 in 19 of 26 condition groups for this "null" pool too (my count from `situations.json`), so the breadth count does not separate a real effect from a noise-level one |
| 7 | Absent on two chip tests | Understated | MEASURED: frozen, brightness rule minus random crops, both chip tests, 3 pools, 3 label amounts: 37 of 54 paired differences negative, mean -0.60 points; 0 comparisons 3/3 higher, 4 comparisons 0/3. "Absent to slightly negative for frozen features" |
| 8 | The free rule equals the published map | Mostly | From SARDet-100K the rule is behind in 9 of 9 pairs (19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6); "within about half a point" should read "0.5 to 0.7 points behind, 9 of 9 pairs". From FAIR-CSAR level. And "published map" means our port of the map under our 5-spot rule, not DINOSAR's crop sampler |
| 9 | It beats a large model's attention | Only for this way of using it | The 5-spot rule (top 2 %, stand-out from a ring) was built for intensity maps. On an attention map it returns the maximum of 5 spots on 85.9 % of SARDet-100K pictures. That is a mismatch of the rule and the map, not evidence about the model |
| 10 | Mechanism: fewer empty views | Not established (the story says so in section 7, points 7 to 11) | But the title, the one-sentence claim and the TL;DR still say "waste ... fix" |
| 11 | "It is not a look-at-the-middle habit" | Does not follow | Section 3, point C |
| 12 | "Fine-tuning erases the gain because the labeled data re-teaches it" (labeled MEASURED) | The curves are measured; the "because" is INFERRED; and only SSL on SARDet-100K is shown | MEASURED: with SSL on FAIR-CSAR at 10 % labels the frozen gap is 39.5 vs 36.2, but the lead in validation accuracy during fine-tuning is only +0.7 (epochs 1 to 5), -0.2 (6 to 15), +0.4 (16 to 30); epoch 1: 29.4 vs 27.2. The "head start" picture is much weaker for the second pool and the story leaves that out |

---

## 3. Alternative explanations the story did not rule out

**A. "Waste" is not the main reason scene SSL trails chip SSL, by the story's own measure (MAJOR).**
MEASURED: plain-background small crops are 7.3 % for SSL on SARDet-100K with the brightness rule and 12.3 % for
SSL on ATRNet-STAR with random crops (`measure/sardet.json`, `measure/atrnet.json`). Frozen probe, 10 % labels: 39.1
vs 56.5 (`frozen_probe.csv`). INFERRED: a pool with less "waste" than the chip pool is still 17 points behind it, so
the motivation sentence in section 2 ("how much of that distance is caused by where the crops land") has its answer
already: about a quarter at most (22 to 26 % and 17 %), and the rest is not about crops. The paper cannot present
wasted crops as "the" problem of scene SSL.

**B. Shared anchor, easier task (the story admits this one).** MEASURED: final SSL loss 0.59 vs 0.87, 0.39 vs 1.03,
0.65 vs 1.35. With FAIR-CSAR the pool is seen 500 times and at most 5 fixed spots per tile anchor all 10 crops, so the
views repeat far more than with random crops. Not separable from "fewer empty crops" today.

**C. Layout match with ATRNet-STAR chips (MAJOR, and the story says it is ruled out).**
MEASURED: the rule places the spot inside the middle 25 to 75 % of the crop's width and height
(`CropPlacement/README.md`, `spot_offset_range`). MEASURED: in the ATRNet-STAR test set the vehicle box center is
within 32 pixels of the chip center (that is, surely inside the middle 25 to 75 % band of a 128-pixel chip) in 85.9 %
of the 29,284 chips, and within 45.3 pixels (the band's corner) in 99.5 % (my computation on
`scratch/why/atr_test_geom.npz`, built by the "why" agent from the `.xml` boxes). The story's test (M5) splits chips
by "box covers the exact center point or not" (64.7 % vs 35.3 %). INFERRED: nearly all the "off-center" chips of that
split are still inside the band the placed crops train on, so "off-center vehicles gain the same" is exactly what a
layout habit would also produce. The placed views (a bright blob in the middle half, clutter around it, blob about a
tenth of the view) look like ATRNet-STAR chips (vehicle a median 12.6 % of the chip) and unlike the two chip tests
(object fills most of the chip, per `3_why.md` H5). This one explanation covers the gain on ATRNet-STAR and the null
on both chip tests. It is not tested. Fewer than 0.5 % of test chips lie outside the band, so the existing data
cannot test it; the re-cut experiment (tight and wide chips, `3_why.md` H5) can.

**D. BatchNorm averages and input statistics (the story admits it, but its defense covers one pool).** The defense
"the placed model still leads after epoch 1" is 28.7 vs 22.1 for SSL on SARDet-100K. For SSL on FAIR-CSAR it is 29.4
vs 27.2 at epoch 1 and +0.7 over epochs 1 to 5, against a frozen gap of 39.5 vs 36.2. INFERRED: for the second pool a
large part of the frozen gap does not show up as a head start, which is what a statistics or read-out effect would
look like. Not tested.

**E. The gain may sit in the background, not the vehicle.** MEASURED: response inside the vehicle box rises from
24.4 to 27.5 % where the box is 16.99 % of the chip, a modest shift, and this measure does not track accuracy: the
ImageNet start has 25.66 % with a frozen score of 19.2, against 24.4 % and 33.7 for plain DINO from SARDet-100K;
SARMAE from FAIR-CSAR lowers the share (24.0 vs 24.9 %) and still gains (37.7 vs 36.2) (`looks_per_model.csv`,
`frozen_probe.csv`). The story quotes only the cases where the measure agrees. With a published report that this test
scores 63.3 % with the vehicle zeroed out (Shaya, as quoted in `4_literature.md`; not opened by me), the
vehicle-only and background-only check is required, not optional.

**F. Same-dataset contradiction (not drawn in the story).** MEASURED: SSL on SARDet-100K with crops placed on its
objects does not help a frozen classifier tell SARDet-100K's own objects apart: 78.1 vs 78.3 (1/3), 87.1 vs 87.7
(1/3), 92.3 vs 92.8 (0/3). If the mechanism were "more of the SSL signal is about objects", this is where it should
show first. The story lists the result as a boundary and gives a guess for it (SPECULATION, its point 10).

**G. Linear read-out only.** One layer, one classifier type, a regularization grid whose chosen value is scattered
(MEASURED: for SSL on SARDet-100K with random crops at 1 % labels the three repeats chose 0.001, 0.00001 and
0.000001). No nearest-neighbor score. The story lists this as E1.

---

## 4. Missing baselines and controls

| # | Missing | Why a reviewer asks | Rating | Cost |
|---|---|---|---|---|
| 1 | A second fine-grained target test set | Everything positive is one test set | MAJOR | Frozen probe only, a few CPU hours once the 36 backbone files are on the PC (they are not there now: `CropPlacement/outputs/ssl/*/` holds no `.pth`) |
| 2 | Vehicle-only and background-only ATRNet-STAR chips; tight and wide re-cuts | Points C and E above | MAJOR | A few CPU hours, same condition |
| 3 | Random-anchor control: the same placement code with spots at random positions (same number of spots per picture) | Separates "what the crops show" from "all ten crops share an anchor". Cleaner than the story's E6(a), because it keeps the anchoring and removes the content | MAJOR | 3 SSL runs on SARDet-100K, about 21 to 23 GPU-hours (7.0 to 7.8 hours per run, MEASURED) |
| 4 | Plain DINO with a simpler change of the crop sizes (for example larger small crops) | If empty small crops are the problem, enlarging them is an even simpler fix. The project's own history shows the crop recipe moves this test by several points (older recipe 17.8 vs published recipe 23.3 at 1 % labels, `5_history.md` section 0). Position-only isolates position; it does not show position is the best lever | MAJOR for a "fix" paper, MINOR for a study | 3 SSL runs, about 21 to 23 GPU-hours |
| 5 | Random crops trained longer (for example 1.5 times the steps) | If 40 % of small crops are "wasted", the direct test is whether plain DINO catches up with more steps | MINOR | 3 runs, about 32 to 35 GPU-hours |
| 6 | SSL that includes unlabeled target chips (mixed pool, or scene SSL followed by chip SSL), with and without placement | The use case with 1 % labels has the other 99 % unlabeled. MEASURED: SSL on ATRNet-STAR with random crops gives 34.7 / 56.7 / 77.8 fine-tuned against 26.1 / 48.7 / 73.9 for the brightness rule from SARDet-100K. The sponsors asked for the mixed pool on 2026-11-13 (`5_history.md` section b); never run | MAJOR for the "who cares" section | 6 SSL runs, about 42 to 47 GPU-hours |
| 7 | The published DINOSAR crop sampler itself, not only its map under our rule | "Equals the published method" needs the published method | MINOR (reword instead) | Code port plus 3 runs |
| 8 | A raw archive pool | MEASURED: 0 of 94,034 SARDet-100K pictures lack a labeled object; 86.2 % of random large crops and 46.5 % of random small crops there already contain a labeled object or part of one. FAIR-CSAR tiles are closer to an archive (12,737 of 19,036 tiles without a labeled object) and there the gain is smaller (2.2 to 3.3 points vs 3.1 to 5.4) and 61.6 % of placed small crops are "bright, no labeled object" | MAJOR for the motivation, fixable by rewording | Rewording: free |
| 9 | Larger reference model, second backbone, CPU cost table | "Compact" is the setting, not a tested variable (the story says so) | MAJOR above GRSL | The story's E8 |
| 10 | Fine-tune seeds; more SSL seeds | Effects under 2 points | MINOR for IGARSS | The story's E7 |

---

## 5. Cherry-picking: results left out or shown one-sided

1. **Learning curves only for SSL on SARDet-100K.** For SSL on FAIR-CSAR the early lead at 10 % labels is +0.7
   (section 2, row 12). MEASURED.
2. **Breadth only at 1 % labels.** MEASURED from `situations.json`: at 10 % labels with SSL on FAIR-CSAR the
   brightness rule is lower in all 3 repeats in 14 of 26 condition groups and higher in all 3 in 3; with SSL on
   SARDet-100K higher in all 3 in 8 of 26. The 26 groups share the same 3 model pairs, so 25 of 26 is not 25 pieces of
   evidence either way.
3. **"Only 4.5 % of random small crops have a labeled object in the center"** (section 4). MEASURED: 46.5 % of random
   small crops on SARDet-100K contain a labeled object or part of one (4.5 + 28.5 + 13.5), and the teacher's two large
   crops do in 86.2 %. The sentence picks the least favorable category.
4. **Response maps.** The story gives the cases that agree and one that does not (SSL on ATRNet-STAR). It omits the
   ImageNet start and SARMAE from FAIR-CSAR (point E above), and that for SSL on FAIR-CSAR the DINOSAR map does not
   raise "strongest response in the box" at all (70.6 vs 70.8 %) while gaining as much as the brightness rule.
5. **Label equivalent.** `3_why.md` computed that the frozen gain equals 1.3 to 1.8 times the labels. The story
   leaves it out. My fine-tuned version (INFERRED, log-linear interpolation between the measured 1 % and 3 % scores,
   `sowhat_out.txt`): 26.1 equals random crops at about 1.14 times the labels (about 92 extra chips out of 652) for SSL
   on SARDet-100K; 25.9 equals about 1.09 times (about 58 chips) for SSL on FAIR-CSAR.
6. **Fine-tuned share of the gap to SSL on ATRNet-STAR.** The story gives the frozen share (17 to 26 %). Fine-tuned
   it is 25 / 21 / 9 % for SSL on SARDet-100K and 17 / 4 / -15 % for SSL on FAIR-CSAR at 1 / 3 / 10 % labels
   (arithmetic on the re-derived means).

The story is otherwise unusually open about its nulls and failed predictions. I found no hidden negative score.

---

## 6. Statistics

- **Adequate for the narrow frozen claim.** 6 pairs of SSL models, all positive, smallest per-repeat difference
  +2.01 against a pooled repeat noise near 0.5 (`1_ledger.md` section 4). MINOR caveats: the 6 pairs share the same 3
  labeled splits and one test set, so they are not fully independent; the sign test (p = 0.031) and the choice of the
  frozen probe as headline were both made after seeing the data (the story says so).
- **Thin for everything fine-tuned.** Fine-tune seed fixed; 3 repeats; SSL on FAIR-CSAR at 3 % labels is 47.8 vs
  47.4 with per-repeat +0.66, +0.45, +0.09. The story words this correctly.
- **Detection.** 9 of 9 pairs up, one by +0.06. The three label amounts reuse the same 3 SSL models, so this is 3
  independent pairs. Supporting observation only; the story says so.
- **Rank agreement +0.87 over 9 points.** Three pools, shared controls, two of the three finders are both
  brightness-weighted filters that end with nearly the same crops. It is one contrast (those two vs SARMAE) repeated
  in three pools, plus a pool effect. It should not appear as a number in an abstract.
- **Predictions.** P1 and P2 pass with a zero effect; the headline was not predicted; P5, the only within-dataset
  dose test, failed. The story says all of this. Correct wording is already in its section 10.

---

## 7. Novelty, checked against `4_literature.md` and the DINOSAR pages

| Story's "new" item | My judgment |
|---|---|
| 1. Measured count of crop content on SAR pools | New as a measurement, small. Depends on a threshold (section 2, row 1) and on labels that are incomplete for FAIR-CSAR |
| 2. Position-only test on SAR | Plausibly new. But nobody on the team has read the DINOSAR article (the journal page returned an error to the literature agent; all DINOSAR facts come from its repository). Whether its random-crop baseline used the same crop sizes is unknown. Do not write "for the first time" until the article is read. On optical data ContrastiveCrop already did position-only |
| 3. Frozen and fine-tuned on the same models | New for crop placement in SAR; the general pattern is textbook (Newell and Deng; MAE; Inkawhich, per `4_literature.md` C4). A confirmation, not a finding |
| 4. A free rule equals the published map and beats a large model's attention | Weak. The published map is also free and label-free, costs the same (54 vs 51 seconds on SARDet-100K) and is slightly ahead from SARDet-100K (9 of 9 pairs). "Two cheap brightness-weighted filters tie" is the accurate content. The SARMAE half is one mismatched way of using that model |
| 5. Boundaries (chip pool, chip tests) | New in SAR, expected from optical work (Mishra et al.: large gains on scene data, small on object-centered data). Useful, honest, not a headline |
| 6. Compact CNN | The setting, not a result; one backbone |

Net: the frozen result is an independent replication of DINOSAR's ablation with a tighter control, on a small CNN,
with the same size of effect (theirs: linear probe 19.87 vs 22.84; ours: for example 28.9 vs 25.9). The parts that
are ours are the control, the fine-tuned view and the boundaries. That is a study, not a fix.

---

## 8. The "so what" attack, and the story's answer

The attack: the gain is 2 to 5 points on frozen scores of 16 to 40 %, on a test where plain fine-tuning with no SSL
reaches 72.0 at 10 % labels; after fine-tuning it is 2 to 3 points at 1 % labels and zero or slightly negative at
10 %.

The story's answer has three parts. My judgment of each:

1. *"Frozen features matter for shared backbones, adding classes, retrieval."* Not tested (the story marks it
   INFERRED), and the story itself notes that fine-tuning a MobileNetV2 takes minutes. No retrieval or
   nearest-neighbor number exists. **Weak.**
2. *"The 1 % label fine-tuned gain."* Real but small: about 60 to 90 extra labeled chips' worth (section 5, item 5).
   And the setting is odd: whoever has 652 labeled ATRNet-STAR chips normally has unlabeled ones too, and SSL on them
   gives 34.7 against 26.1. The gain matters only for a user with a few hundred target chips in total and no more.
   That user exists (new sensor, new site), but then the right experiment is a target set that is actually that small,
   which is not run. **Partly holds, narrow.**
3. *"The frozen probe is a measurement of what SSL put into the features, and telling readers there is no gain at
   10 % labels is useful."* This is the honest answer and it is fine for a short study paper. It is not an answer for
   a method paper. **Holds only under the study framing.**

One more thing the answer leaves out: the fix is not free of cost on the other tests. Frozen chip scores lean down
(37 of 54 pairs, mean -0.60) and fine-tuned ATRNet-STAR at 10 % labels leans down (7 of 9 pairs). A general-purpose
backbone is slightly worse with the fix outside the one test where it helps.

---

## 9. Issue list with ratings and fixes

| # | Issue | Rating | Fix |
|---|---|---|---|
| 1 | The "fix" is not new, not better, not cheaper than the published, equally label-free DINOSAR map; frozen direction and size already published | FATAL for the "problem and fix / method" lens; not fatal for the data | Rewording: present as a controlled study and replication. No experiment makes the rule a new method |
| 2 | One target test set carries every positive result | MAJOR | Second vehicle test set, frozen probe (a few CPU hours after copying the backbones) |
| 3 | Layout-match explanation not ruled out; section 7 point 4 claims it is | MAJOR | Rewording now; tight and wide re-cuts plus vehicle-only and background-only chips (a few CPU hours) |
| 4 | "Waste" presented as the problem; by the story's own count it explains at most about a quarter of the distance to chip SSL and the cause is not isolated | MAJOR | Retitle and reword (free); random-anchor control (about 21 to 23 GPU-hours) |
| 5 | "So what": small after fine-tuning; target-chip SSL beats it by 8.6 points at 1 % labels; no use-case experiment | MAJOR | Rewording (study framing); optional mixed-pool runs (about 42 to 47 GPU-hours); nearest-neighbor score on existing models (CPU) |
| 6 | Pools are detection benchmarks, not raw archives; "scene archive" and "large unlabeled collections" overreach | MAJOR | Rewording, with the counts from section 4, row 8 |
| 7 | DINOSAR article never read; novelty and "first time" claims rest on a repository page | MAJOR | Read the article (free) |
| 8 | "DINO exactly as published" | MAJOR (easy) | Rewording: "published multi-crop recipe", list the deviations |
| 9 | Mechanism evidence shown for one pool; "MEASURED ... because" heading | MAJOR | Add the FAIR-CSAR curves; relabel as INFERRED |
| 10 | BatchNorm averages and linear-probe robustness untested | MAJOR for a frozen headline | The story's E1 and E2 (CPU) |
| 11 | No simpler crop-size baseline; no larger model; one backbone | MAJOR above GRSL, MINOR for IGARSS | Section 4, rows 4 and 9 |
| 12 | SARMAE comparison uses a spot rule built for intensity maps | MINOR | Restrict the sentence |
| 13 | Plain-background share depends on a threshold; one seed, one epoch | MINOR | Report the 8 / 16 / 32 pixel range |
| 14 | Breadth count and rank agreement oversold as support | MINOR | Reword or drop |
| 15 | 10 % label and chip-test results lean negative, described as "gone" / "absent" | MINOR | Reword |
| 16 | Three wrong factual statements (section 1) | MINOR each, but a reviewer who knows DINOSAR will catch the first two at once | Reword |

---

## 10. Venue

- **Today, as written (INFERRED):** IGARSS 4-page paper: would pass, if retitled as a controlled study. IEEE GRSL:
  borderline to reject; reviewers will ask for a second target, the vehicle-only check, the published article read
  and cited correctly, and a reason to care beyond frozen scores. TGRS / JSTARS and any main-track venue: no.
- **After the cheapest fixes** (all rewording in section 11; read the DINOSAR article; E1 and E2; vehicle-only,
  background-only and re-cut chips; second vehicle test set; all CPU-level once the backbones are copied): solid
  IGARSS whatever the outcomes. GRSL becomes realistic only if the second test set shows the gain and the gain
  survives with the background filled. If the gain turns out to live in the background or the layout, the paper is
  an IGARSS negative-result note.
- **TGRS / JSTARS** would additionally need the random-anchor control, a larger reference model and second backbone,
  more seeds, and a use case where the gain survives fine-tuning. Under the "fix" lens I do not see it getting there,
  because issue 1 has no experimental cure.

---

## 11. Sentences that must be changed or deleted

Quoted from `story_A_fix.md`; "->" gives accurate wording.

1. Title, "random crops waste views on SAR scene archives, and a label-free brightness rule that only moves the
   crops fixes part of it" -> "On two SAR detection datasets, 35 to 41 % of published DINO's small crops show plain
   background; moving the crops onto bright spots improves frozen features for ATRNet-STAR vehicle recognition."
   Drop "waste" and "fixes" as statements of cause.
2. Section 0 and TL;DR, "show that the simplest possible label-free rule recovers the gain of a published content
   map" -> "show that a brightness rule and the published DINOSAR content map, both hand-written label-free filters
   of equal cost, give the same gain within 0.7 points (the published map is ahead in 9 of 9 pairs from SARDet-100K)."
3. Section 1, "the gain disappears after fine-tuning with 10 % labels ... and is absent on two chip classification
   tests" -> "after fine-tuning with 10 % labels there is no gain (7 of 9 repeat pairs across the three pools are
   slightly lower); on two chip tests there is none, and frozen scores lean slightly lower (37 of 54 pairs)."
4. Section 1, "from two independent scene archives" -> "from two SSL pools built from detection datasets
   (SARDet-100K, where every picture contains a labeled object, and FAIR-CSAR tiles)".
5. Section 2, "The large unlabeled SAR collections are scene archives ... The natural plan ..." -> keep as
   motivation but add: "We did not test a raw archive; both pools are curated detection datasets."
6. Section 2, "The question of this paper is how much of that distance is caused by where the crops land, and
   whether a free rule can close it." -> add the answer in the same place: "about a quarter at most for frozen
   features (17 to 26 %), although the placed SARDet-100K pool has fewer plain-background crops (7.3 %) than the chip
   pool (12.3 %)."
7. Section 3, "DINO exactly as published" -> "DINO with the published multi-crop recipe; other settings differ from
   the published defaults (no solarization, head output 4,096, constant weight decay, ImageNet start)."
8. Section 3, "The published SAR answer is a learned or hand-built content map on a large ViT." -> "The published
   SAR answer (DINOSAR) places crops with a hand-built, label-free ratio-gradient content map; it was shown on ViT-S
   and ViT-B." Delete "learned".
9. Section 4, "On SARDet-100K only 4.5 % of random small crops have a labeled object in the center" -> add "46.5 %
   contain a labeled object or part of one, and 86.2 % of the large crops do."
10. Section 4, "A compact network has little capacity to spare for that." -> delete, or mark SPECULATION (one
    backbone, no capacity test).
11. Sections 1, 4 and 5, every "40.7 %" style single figure -> add "(34 to 46 % depending on the bright-cluster size
    of 8 to 32 pixels; one seed, first epoch)".
12. Section 5, "its run time is not recorded in the files I read" -> "51 seconds for SARDet-100K per
    `brightness_sardet_summary.json`; the DINOSAR map took 54 seconds, the SARMAE map 16,271."
13. Section 6, "the free rule equals the published map within about half a point (slightly behind from
    SARDet-100K)" -> "0.5 to 0.7 points behind in 9 of 9 pairs from SARDet-100K, level from FAIR-CSAR".
14. Section 6 and TL;DR, "both are clearly ahead of the large model's attention used this way" / "beats a large
    model's attention" -> "ahead of SARMAE attention passed through a spot rule that was designed for intensity maps
    (it returns the maximum of 5 spots on 85.9 % of pictures)".
15. Section 6, "Breadth ... 25 of 26 condition groups" -> add "the groups share the same three model pairs; at 10 %
    labels with SSL on FAIR-CSAR the rule is lower in all repeats in 14 of 26 groups".
16. Section 7 point 2, "INFERRED: what the crops show matters, not which finder made them." -> "Two
    brightness-weighted filters give the same crops and the same gain; this does not separate crop content from
    shared anchoring."
17. Section 7 point 4, heading "It is not a 'look at the middle' habit." -> "A strict center habit is unlikely, but a
    layout habit is not ruled out: the rule trains on spots in the middle half of the crop, and at least 85.9 % of
    test vehicles lie in the middle half of the chip." Move it to the "not established" list.
18. Section 7 point 5, "MEASURED. Fine-tuning erases the gain because the labeled data re-teaches it" -> "MEASURED
    (curves), INFERRED (reading): with SSL on SARDet-100K the placed model starts ahead and is caught by epoch 12 at
    10 % labels. With SSL on FAIR-CSAR the early lead is only +0.7 points although the frozen gap is 3.3."
19. Section 7 point 3, add the two counter-cases (ImageNet start 25.66 % response in the box with frozen 19.2;
    SARMAE from FAIR-CSAR 24.0 vs 24.9 % with frozen 37.7 vs 36.2).
20. Section 9 item 4, "a free brightness rule equals the published content map and beats a large SAR model's
    attention" -> as in items 2 and 14 above; do not list it as a main novelty.
21. Section 11, "the rule is free (no labels, no extra model, no extra training time) and never needs the 1.36 GB
    model" -> add "the same is true of the published DINOSAR map".
22. Section 11, "isolates position from crop size for the first time on SAR" -> "as far as we could find; the
    DINOSAR article itself has not been read by us".
23. Section 12 weak point 9, "the DINOSAR gradient map, which is not a brightness map" -> "the DINOSAR map is also
    weighted by local brightness, so only the label-based shares on SARDet-100K (object in center 4.5 to 15.5 %,
    whole object 28.5 to 55.8 %) defend against circularity".
24. Section 11 and section 2 "Who cares": add one sentence: "A user with unlabeled target chips should run SSL on
    them instead (34.7 vs 26.1 at 1 % labels, fine-tuned)."
25. Section 14, "An IEEE GRSL letter is borderline" -> keep, but add that the "method" framing lowers the odds and
    the study framing raises them.

---

## Doubts about my own review

- Point C (layout match) is an untested alternative, not a finding. It rests on the cached box file of another agent.
- The published DINO defaults in section 1, item 4 are from my memory of the public code; recheck before writing.
- The "seconds" fields in the spot summaries may under-count if a run was resumed.
- Label-equivalent figures are interpolations between two measured label amounts, not measurements.
- I did not open the DINOSAR article either; I only re-fetched its repository pages.

## TL;DR in plain words

- **What I tested and why.** Whether the "we found a problem and fixed it" story survives a hostile reading. I
  rebuilt its numbers from the raw run files and looked for other explanations, missing comparisons and results left
  out.
- **What I found.** The numbers are all correct. The one strong result stands: frozen features for ATRNet-STAR
  vehicles are better from both pools (for example 28.6 vs 23.5 and 28.9 vs 25.9 at 3 % labels, 3/3). But the "fix"
  is the same idea, the same cost and the same size of gain as the already published DINOSAR map; "wasted crops" is
  not shown to be the cause and explains at most a quarter of the distance to SSL on the target chips; a simple
  "the training crops now look like ATRNet-STAR chips" reading is still open; and after fine-tuning the gain is worth
  about 60 to 90 extra labeled chips at 1 % labels and nothing at 10 %.
- **How good or bad for the story.** Bad for this lens. As a method paper it fails on novelty. As a careful
  controlled study with honest limits the same evidence is fine for a 4-page IGARSS paper.
- **What is next.** Reword as listed in section 11, read the DINOSAR article, and run the CPU checks (second vehicle
  test set, vehicle-only and background-only chips, tight and wide re-cuts, BatchNorm averages, nearest neighbor). If
  one GPU experiment is affordable, the random-anchor control (about 21 to 23 GPU-hours) is the one that decides
  whether "waste" may stay in the title.
