# Research status, 2026-11-27: what we have, what it shows, what is missing

One document, updated in place when something changes. The numbers come from the tracker (`tracker/`, conclusions
c01 to c15 in `tracker/web/conclusions.js`); every experiment is named SSL-dataset / FINETUNE-dataset /
TEST-dataset / technique. Accuracies are mean per-class accuracy on the test set unless said otherwise, averaged
over three splits (each split = its own labeled draw and its own SSL seed), at 1 / 3 / 10 % of the labels.

## 1. The question and the setting

Can a compact network (MobileNetV2, 2.2 M backbone parameters, ImageNet start) learn useful SAR features from
unlabeled SAR imagery, and what kind of self-supervised training makes that work when the unlabeled images are big
scenes and the task is small object chips? Everything below is MobileNetV2 fine-tuned end to end on a small labeled
set after SSL; the comparison is always against the same network fine-tuned straight from ImageNet weights.

Datasets and protocols (all built, leakage-checked, manifests committed):

| dataset | used as | what we cut | notes |
|---|---|---|---|
| ATRNet-STAR SOC-40 | labeled chips (40 vehicle classes), plus an unlabeled chip pool | 128-px chips, official test set | validation = 800 chips; near-duplicates of validation removed from the SSL pool |
| SARDet-100K | unlabeled scene pool (94,034 scenes), detection labels, and chips cut from its boxes (6 classes) | full scenes at 512 px; 128-px chips | the chip test turned out too easy (c09) |
| FAIR-CSAR-V1.0 SL | unlabeled 1 m scene pool (19,036 unique tiles) and chips (22 fine-grained classes) | 512-px native tiles; one chip per physical object | slices overlap 50 %, de-duplicated; validation slices out of the pool; test never in the pool |

Methods implemented and run (all share one SSL recipe: 100 epochs on the SARDet / ATRNet pools, batch 64, same
views, same optimizer; the FAIR runs at 100 and at 500 epochs):

- Plain DINO, LeJEPA, SparK (three different SSL families, one recipe).
- CondDINO (DINO centred per acquisition-metadata group).
- RegionDINO: DINO's views cut around label-free bright regions proposed by a pixel rule (Felzenszwalb on
  brightness). Two modes (scene+object, object-only), each with a random-window control that keeps the window
  sizes and randomizes the places.
- ViewScale: the object-only recipe with fixed-size random windows (32 / 64 / 128 / 256 / 512 px).
- TeacherRegions: the object-only recipe with regions proposed by a frozen SAR foundation model (SARMAE ViT-B
  attention) instead of the pixel rule, with a size-matched random control.
- GradientRegions: the object-only recipe with regions from DINOSAR's ratio-gradient content map (the published
  content-aware-crop recipe), with a size-matched random control; both pools.
- PoolComposition: plain DINO on five fixed subsets of the SARDet pool (dense / sparse by label-free bright area, a
  random half, land / sea by source), matched to the whole pool's steps and warmup, tested on ATRNet chips.

Evaluations: ATRNet chip classification (SSL on ATRNet chips = in-domain; SSL on SARDet scenes = cross-dataset);
SARDet detection (Faster R-CNN, mAP@0.5:0.95); SARDet chip classification; FAIR-CSAR chip classification (SSL on
FAIR tiles = same dataset; SSL on SARDet scenes = cross-dataset). Plus frozen-backbone response maps on chips and
scenes (where the network looks).

Scale of what exists: 114 completed SSL runs, 576 fine-tune results (249 ATRNet classification, 111 detection, 108
SARDet chips, 126 FAIR chips), about 830 A100 GPU-hours on CRC. Tooling: one SSL engine shared by every method,
CRC job scripts with self-resuming chains, a local results tracker with per-experiment pop-ups, conclusions and a
glossary, run records with code commit, data hashes and cost per run.

## 2. What each experiment showed

| experiment (SSL / FINETUNE / TEST / technique) | 1 % | 3 % | 10 % | reading | conclusion |
|---|---|---|---|---|---|
| none / ATRNet / ATRNet / ImageNet start | 20.7 | 43.4 | 71.7 | the baseline | c01 |
| ATRNet chips / ATRNet / ATRNet / DINO | 35.1 | 55.9 | 77.6 | in-domain SSL helps a lot at 1 % | c01 |
| ATRNet chips / ATRNet / ATRNet / LeJEPA | 36.2 | 56.6 | 75.5 | ties DINO | c01 |
| ATRNet chips / ATRNet / ATRNet / SparK | 24.7 | 50.3 | 74.6 | weakest in-domain | c01 |
| ATRNet chips / ATRNet / ATRNet / CondDINO | 40.8 | 60.1 | 78.6 | +5.7 over DINO, but uses metadata; controls = DINO | c02 (parked) |
| SARDet scenes / ATRNet / ATRNet / DINO | 17.8 | 41.8 | 72.3 | scene SSL transfers WORSE than ImageNet | c03 |
| SARDet scenes / ATRNet / ATRNet / LeJEPA | 12.2 | 32.8 | 64.6 | much worse | c03 |
| SARDet scenes / ATRNet / ATRNet / SparK | 22.7 | 48.0 | 73.9 | the only plain method that carries over | c03 |
| SARDet scenes / ATRNet / ATRNet / RegionDINO object-only | 27.2 | 49.0 | 73.7 | +9.4 / +7.1 / +1.4 over DINO; best cross-dataset result | c04 |
| SARDet scenes / ATRNet / ATRNet / random windows (control) | 20.9 | 45.4 | 72.7 | a third of the gain: placement matters here | c04 |
| SARDet scenes / ATRNet / ATRNet / RegionDINO scene+object | 20.2 | 45.7 | 73.4 | keeping the scene views loses most of the gain | c05 |
| ATRNet chips / ATRNet / ATRNet / RegionDINO object-only | 32.0 | 54.5 | 75.7 | on a chip pool the object views hurt (-2) | c06 |
| SARDet scenes / ATRNet / ATRNet / ViewScale 32 to 512 px | 18.3 to 22.6 | 42.6 to 46.8 | 72.3 to 73.6 | window size matters up to 256 px; the region-placed row stays 5 points above | c10 |
| SARDet scenes / ATRNet / ATRNet / teacher (SARMAE) regions | 25.3 | 49.0 | 73.5 | = brightness rule; its size-matched control 18.4 | c11 |
| SARDet scenes / SARDet / SARDet / detection, no SSL (mAP) | 15.7 | 21.3 | 28.5 | the baseline | c08 |
| SARDet scenes / SARDet / SARDet / detection, RegionDINO object-only | 17.3 | 22.7 | 29.8 | +1.6 / +1.4 / +1.2 mAP, first method above a point | c08 |
| SARDet scenes / SARDet / SARDet / detection, random windows (control) | 17.5 | 22.9 | 29.6 | the same: for detection the crop size is the win, not placement | c08 |
| SARDet scenes / SARDet / SARDet / detection, DINO, LeJEPA, SparK, CondDINO | 15.9 to 16.8 | 21.5 to 21.9 | 27.6 to 29.2 | within a point of no SSL | c08, c02 |
| SARDet scenes / SARDet chips / SARDet chips / all methods | 80.4 to 83.6 | 90.2 to 92.1 | 96.5 to 97.3 | saturated, null | c09 |
| none / FAIR / FAIR / ImageNet start | 24.9 | 29.2 | 39.6 | a hard test (22 classes) | c12 |
| FAIR tiles / FAIR / FAIR / DINO, 500 epochs | 27.3 | 32.9 | 43.6 | same-dataset scene SSL helps: +2.4 / +3.8 / +4.0 | c12 |
| FAIR tiles / FAIR / FAIR / RegionDINO object-only, 500 epochs | 28.6 | 34.0 | 43.7 | within a point of DINO | c12 |
| FAIR tiles / FAIR / FAIR / random windows (control), 500 epochs | 28.8 | 32.9 | 41.5 | object-only beats it only at 10 % (+2.2) | c12 |
| FAIR tiles / FAIR / FAIR / teacher (SARMAE) regions, 500 epochs | 28.5 | 33.8 | 43.7 | = brightness rule again; its control 25.0 / 31.4 / 40.8 | c12 |
| SARDet scenes / FAIR / FAIR / DINO | 22.7 | 27.7 | 36.8 | cross-dataset scene SSL hurts again (-2 to -3) | c12 |
| SARDet scenes / FAIR / FAIR / RegionDINO object-only | 26.6 | 31.9 | 40.9 | repairs it: +3.9 / +4.2 / +4.1 over DINO, every split | c12 |
| SARDet scenes / FAIR / FAIR / random windows (control) | 25.8 | 29.2 | 40.7 | here the control gets most of it (placement +0.8 / +2.7 / +0.2 per-class, +3 to +5 overall) | c12 |
| FAIR tiles / ATRNet / ATRNet / DINO, 500 epochs | 22.6 | 47.5 | 74.2 | from THIS scene pool plain DINO transfers BETTER than no SSL (+1.8 / +4.1 / +2.4, 9 of 9 pairs): negative transfer is SARDet-specific | c13 |
| FAIR tiles / ATRNet / ATRNet / RegionDINO object-only, 500 epochs | 26.8 | 49.9 | 74.7 | +4.2 / +2.5 / +0.5 over DINO (9 of 9); equal to the SARDet-pool object-only row | c13 |
| FAIR tiles / ATRNet / ATRNet / random windows (control), 500 epochs | 23.9 | 48.8 | 74.0 | placement +2.8 / +1.2 / +0.7 (9 of 9); smaller than from SARDet (+6.3 / +3.6 / +1.0) but the same sign everywhere | c13 |
| FAIR tiles / ATRNet / ATRNet / teacher (SARMAE) regions, 500 epochs | 26.4 | 49.6 | 74.4 | = brightness rule (fifth tie); its size-matched control 23.0 / 47.7 / 73.7 | c13 |
| FAIR tiles / SARDet chips / SARDet chips / all five backbones | 81.0 to 82.5 | 90.6 to 92.8 | 96.7 to 97.2 | saturated, null, like every other backbone | c13, c09 |
| SARDet scenes / ATRNet / ATRNet / gradient-map (DINOSAR) regions | 26.6 | 49.9 | 74.2 | = brightness rule (-0.6 / +1.0 / +0.5); its size-matched control 20.1 / 44.5 / 72.3 | c14 |
| FAIR tiles / ATRNet / ATRNet / gradient-map regions, 500 epochs | 27.6 | 49.9 | 74.5 | = brightness rule (+0.8 / 0.0 / -0.1); its control 23.5 / 47.3 / 73.8 | c14 |
| FAIR tiles / FAIR / FAIR / gradient-map regions, 500 epochs | 28.9 | 34.0 | 44.7 | = brightness rule (+0.3 / 0.0 / +1.0); its control 26.3 / 31.2 / 41.4; overall accuracy ties the teacher row (49.3 vs 49.4 / 56.4 / 64.5) | c14 |
| SARDet scenes / SARDet chips / SARDet chips / gradient-map regions (both pools) | 80.6 to 81.8 | 91.2 to 91.9 | 97.0 to 97.1 | saturated, null | c14, c09 |
| SARDet dense / sparse / random half / land / sea scenes / ATRNet / ATRNet / plain DINO, matched steps | 15.6 to 17.4 | 40.3 to 42.9 | 72.0 to 72.2 | every subset within about 2 points of the whole pool (17.8 / 41.8 / 72.3), all below no SSL at 1 % on every split, at 3 % clearly only the sparse half; dense - sparse +1.3 / +2.0 / -0.2, land - sea -0.6 / -1.9 / +0.1 | c15 |

Response maps (c07): on full scenes the ImageNet weights are the most object-focused backbone (peak in a box 36 %),
plain DINO spreads over the scene (8 to 11 %), object-only brings it back (29 to 33 %); on chips the object-only
backbone peaks in the vehicle box 56 to 62 % of the time against 17 to 19 % for plain DINO.

## 3. The story as it stands, claim by claim

1. **Strong.** SSL on in-domain chips gives a compact model a large gain when labels are scarce (21 -> 35 % at 1 %
   labels on ATRNet). One dataset, three methods, three splits.
2. **Revised 2026-11-26: it depends on the pool.** Plain SSL on the SARDet-100K scene archive transfers to object
   chips worse than no SSL (ATRNet: -3 for DINO, -8 for LeJEPA; FAIR chips: -2 to -3 for DINO), but plain DINO on
   the FAIR-CSAR tiles transfers to ATRNet chips BETTER than no SSL (+1.8 / +4.1 / +2.4, every split). So the sign
   of plain scene SSL is set by what the pool contains (SARDet: nine detection sets mixed, mostly ships on open
   water; FAIR-CSAR: 1 m Gaofen-3 imagery of airports, ports, cities), not by "scenes versus chips". The response
   maps (SARDet pool only) still show plain DINO spreading over the background. Measured 2026-11-26
   (`RegionSSL/pool_hit_rate.py`, DINO's own windows against the method's label-free bright regions): on SARDet a
   global view is background-only 27 % of the time and a local view 42 %, with the ship-at-sea sources (39 % of the
   pool) at 45 to 81 %; on all 19,036 FAIR tiles 13 % and 20 % (the SARDet land subset alone: 14 % and 27 %).
   Annotated objects go the other way (32 % of SARDet global views hold an object, 10 % of FAIR's). **Tested
   directly 2026-11-27 (c15), at most a minor factor:** plain DINO on the SARDet subsets with the fewest empty views (dense:
   2.5 / 11 %; land: 14 / 27 %, FAIR's level) transfers like the whole pool and below no SSL (dense 16.9 / 42.3 /
   72.0, land 15.8 / 40.6 / 72.1 vs whole 17.8 / 41.8 / 72.3, no SSL 20.7 / 43.4 / 71.7), the sea subset is no worse
   than the land one, the emptiest (sparse) half is only 2.2 / 1.6 below the whole pool, and a random half equals
   the whole. So the empty-view share is a difference between the two archives and at most a minor part of the
   cause; whatever hurts plain DINO on SARDet is shared by all five of its parts (open candidates: the mix of nine
   sensors and resolutions from 0.1 to 25 m, and the 78 % of pool images that are 256-px pictures upscaled to 512 px
   before views are cut, against FAIR's native 512-px tiles). Claim 2 now reads: the archive decides the sign of plain view-matching SSL (DINO; SparK transfers
   positively from the same archive, +1.9 / +4.6 / +2.2), content curation of the archive does not change it for
   DINO, object-sized views on bright structure do (object-only on the same whole pool:
   27.2 / 49.0 / 73.7). Caveat: FAIR backbones had 500 epochs on 19k tiles, SARDet backbones 100 to 254 epochs on
   37k to 94k scenes; steps matched, repetitions per image not.
3. **Strong, three pool-to-test pairs.** Cutting DINO's views around label-free bright regions (RegionDINO
   object-only) gives the best cross-dataset result from both scene pools: SARDet -> ATRNet +9.4 / +7.1 / +1.4 over
   DINO, FAIR -> ATRNet +4.2 / +2.5 / +0.5, SARDet -> FAIR chips +3.9 / +4.2 / +4.1; positive on every split of all
   three (27 of 27 pairs). Where the test is ATRNet chips, object-only also beats its size-matched random-window
   control on 18 of 18 pairs (placement +6.3 / +3.6 / +1.0 from SARDet, +2.8 / +1.2 / +0.7 from FAIR); on the FAIR
   chip test the control gets most of the gain in mean per-class accuracy. Honest statement: the small
   object-sized views are the robust part everywhere; placement adds a clear, consistent amount on top when the
   test is ATRNet, and the amount is larger from the pool where plain DINO fails (SARDet). The method removes the
   pool dependence in claim 2: object-only is above no SSL from both pools, plain DINO only from one.
4. **Medium.** Same-dataset scene SSL helps a hard chip test once trained long enough (+2.4 / +3.8 / +4.0 on FAIR
   at 500 epochs; the 100-epoch runs showed only the 10 % gain). There, placement is worth about 2 points at 10 %
   and nothing below.
5. **Medium.** Crop size and placement are two separate effects: small views help detection and transfer alike
   (control = object-only on detection; ViewScale curve rises to 256 px); placement matters only when the test is
   object chips cut from a different dataset.
6. **Strong, two alternative finders, nine test-pool pairs.** Neither a 1.3 GB SAR foundation model (SARMAE
   attention; ATRNet transfer from both pools, SARDet detection, SARDet chips, FAIR chips) nor the published
   content-aware-crop map (DINOSAR's ratio-gradient map, c14; ATRNet transfer from both pools, FAIR chips, SARDet
   chips) beats the brightness rule as the region finder on the tests that can separate methods: every comparison is
   within about a point of the mean (the teacher -1.9 at 1 % from the SARDet pool), even though the gradient map centres on annotated objects four times as often as the rule (23 vs 6 %) and the teacher finds
   more objects on FAIR (41 vs 34 %). On the ATRNet chip test every finder beats its own size-matched random control by 3 to 7 points at 1 %
   (gradient: 27 of 27 pairs on the three informative tests; teacher 9 of 9 FAIR -> ATRNet); on FAIR chips the rule
   does not (-0.2 at 1 %) while the other two do. The method stays cheap and teacher-free, and the ported content
   map (not DINOSAR's full recipe) is a baseline row, not a rival.
7. **Bounds.** Object views do not help when the SSL images are already chips (c06). SARDet's own chips are too easy
   to separate methods (c09). CondDINO is a real but metadata-dependent effect (c02), a side section at most.

## 4. Is this enough for the master's thesis?

Yes, on content. A thesis needs a clear question, a controlled protocol, a method, ablations, more than one
dataset, negative results explained, and reproducibility. All of that exists:

| thesis chapter | what fills it | state |
|---|---|---|
| Background and related work | SSL families (DINO / LeJEPA / SparK), SAR foundation models (SARATR-X, SARMAE), object-centric SSL in optical vision | literature review NOT written; only one paper in `Papers/`. This is the biggest writing gap |
| Data and protocol | three datasets, leakage controls, splits, label budgets, metrics | done; `preprocessing_dataset/SUBSETS.md`, `SARDet/DESIGN.md`, `FAIR_chips/DESIGN.md`, `datasets/` |
| Baseline study | A0 vs DINO / LeJEPA / SparK in-domain, CondDINO | done (c01, c02) |
| The transfer problem | scene SSL vs chips, response maps | done (c03, c07) |
| RegionDINO | method, both modes, controls, ViewScale, TeacherRegions, GradientRegions | done (c04, c05, c08, c10, c11, c14) |
| Second dataset | FAIR-CSAR same-dataset and cross-dataset; FAIR backbones on ATRNet and SARDet chips; the pool-composition test | done (c12, c13, c15) |
| Detection | SARDet detection suite | done for the main rows; ViewScale and teacher rows split 1 only |
| Cost | SSL cost per method is recorded (GPU-hours, peak memory, steps); detector MACs / CPU latency script exists | no per-method CPU inference table, no comparison against a larger reference model |
| Discussion and limits | c06, c09, the FAIR control nuance, equal-epoch caveats | material exists in DESIGN files and conclusions; not written as prose |

What the thesis does NOT have yet, in order of how much a committee would notice:

1. A written literature review and related-work positioning (object-centric SSL exists in optical vision, e.g.
   region- or object-level contrastive methods; the thesis must say what is new here: SAR, label-free brightness
   proposals, compact CNN, cross-dataset scene-to-chip transfer, the controls).
2. The second compact architecture (B0 / B1 in the original plan; sponsors asked for it on 2026-10-19). Nothing run.
3. A larger reference model (question 4 in CLAUDE.md: how close does the compact model get, and what does it save).
   Only MobileNetV2 has been trained; SARMAE was used as a proposer, never as a competitor.
4. Segmentation (in the original three-task plan). Not started; can be declared out of scope with the detection
   suite as the second task.
5. Operating-condition (EOC) generalization that Brittany asked for (depression angle, polarization, scene). The
   overlap check was done (TODO.md section 7), the study was not.

## 5. Is this enough for a conference paper?

The core result is paper-shaped: a label-free, teacher-free change to DINO's views that makes scene SSL transfer
to object chips on two dataset pairs, with controls that separate crop size from placement, a scale sweep, a
foundation-model proposer that does not help, and response maps as mechanism. The SHREC conference (January 2027,
Albuquerque) is the stated venue; a stronger venue would ask for the items below.

What a reviewer will ask for that we cannot answer today, ranked by how cheap the fix is:

| gap | why it matters | cost | status |
|---|---|---|---|
| A DINOSAR-style content-map proposer as a baseline | the published recipe must be in the table | 12 SSL runs, about 70 GPU-h | DONE 2026-11-27 (c14): ties the brightness rule on the three tests that can tell, beats its size-matched control 27 of 27; the map only was ported, not DINOSAR's full recipe |
| Transfer of the FAIR-trained backbones to ATRNet chips (SSL-FAIR / FINETUNE-ATRNet / TEST-ATRNet) and to SARDet chips | a second SCENE ARCHIVE for claim 3 | fine-tunes only, about 5 GPU-h | DONE 2026-11-26 (c13): claim 3 holds from both pools; claim 2 revised (pool-dependent) |
| Why the two pools differ for plain DINO | claim 2 is now "it depends on the pool"; a reviewer will ask what about the pool | diagnostic (2026-11-26): 27 % / 42 % of SARDet global / local views background-only, FAIR 13 % / 20 %. Causal test (2026-11-27, c15, about 105 GPU-h): plain DINO on dense / sparse / random-half / land / sea subsets, matched steps, tested on ATRNet | DONE, negative: no subset moves out of the whole-pool band (spread 2.2 / 2.7 / 0.3 points), all below no SSL at 1 % on every split (at 3 % clearly only the sparse half). The empty-view share is at most a minor part of the cause. Open candidates: sensor / resolution mix (0.1 to 25 m), 78 % of pool images being 256-px pictures upscaled to 512 px. Cheapest probe: plain DINO on the SAR-AIRcraft source alone (Gaofen-3, 1 m, native 512 px, 13,581 scenes), about 20 GPU-h |
| Second compact architecture on the key setting (no SSL, DINO, RegionDINO object-only; SSL on SARDet, test on ATRNet) | "is it MobileNetV2-specific?"; sponsor request | about 30 GPU-h SSL + fine-tunes | not started; candidates MobileNetV3, EfficientNet-B0 |
| A larger reference (ResNet-50 with the same recipe, or SARMAE fine-tuned on the same labeled sets) | "how close does the compact model get" | 1 to 2 SSL runs x 3 splits, or fine-tunes only for SARMAE | not started |
| CPU cost table (parameters, MACs, latency per chip) for MobileNetV2 vs the reference | the deployment argument of the whole project | hours on the PC | script exists for the detector only |
| Placement evidence on the FAIR chip test is weaker than on ATRNet | claim 3's "why" | the FAIR -> ATRNet rows now show placement +2.8 / +1.2 / +0.7 on 9 of 9 pairs, so the weak case is the FAIR chip TEST, not the FAIR pool; the reverse direction (SSL on ATRNet chips, test on SARDet / FAIR chips) would settle it | partly answered |
| Detection on split 2 and 3 for ViewScale and teacher rows | three splits everywhere | about 20 GPU-h | split 1 only |
| Related-work positioning against object-centric SSL in optical imagery and SAR SSL papers | novelty claim | reading and writing | not done |
| One final re-run of the paper's rows under one frozen protocol, with the fine-tune seed also varied | reviewers ask for seeds; fine-tune seed is fixed today | depends on the final table | planned (tracker to-do) |
| Resolution question (downsampled FAIR pool, 2 m per pixel) | sponsor concern from 2026-11-13 | 3 x 8 GPU-h for plain DINO | configs exist, not launched |

## 6. Recommended order from here

1. Done 2026-11-27: the pool-composition test (c15, negative: content curation does not change the sign) and the
   gradient-map finder (c14: ties the rule). The proposer question is closed. The archive-level cause of the SARDet
   pool's negative transfer is open; one single-source pool run (SAR-AIRcraft only: Gaofen-3, 1 m, native 512 px) is the cheapest probe if GPU time allows.
2. Write the related-work section now, in parallel with any runs; it decides how the method is named and framed.
3. Second compact architecture on the key setting (three methods, three splits).
4. CPU cost table and one larger reference model.
5. Then freeze the protocol and re-run the paper's final table with fine-tune seeds varied.
6. Optional, if time: downsampled pool, detection splits 2 and 3, EOC study, detection on FAIR.

## 7. Where things are

- Tracker: `python tracker/serve.py` (port 8765); pages: overview, story (the guided walk-through in plain words),
  classification, detection, chips, FAIR-CSAR, maps, conclusions, glossary, ideas.
- Study folders, each with `WHAT_IS_THIS.txt` and `DESIGN.md`: `Experiments/` (A0 to A3, CondDINO), `SARDet/`
  (detection suite), `SARDet_to_ATR/`, `RegionSSL/`, `ViewScale/`, `TeacherRegions/`, `GradientRegions/`,
  `PoolComposition/`, `SARDet_chips/`, `FAIR_chips/`.
- Datasets: `datasets/CANDIDATES.md`, `datasets/outputs/fair_csar_inventory.md`.
- Meeting notes: `../Biweekly_nischal_ngc/`, `../P3_weekly/`. Open items from meetings: `TODO.md` sections 5 to 7.
- Running log of every session: `claude_log.md`.
