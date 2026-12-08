# Project history and what is still valid (agent: history, 2026-12-07)

Purpose: say which earlier results the paper may still lean on, which were overturned by the clean runs, and what a
reviewer could attack. Read-only work. Every number below was read from a file or computed by a script on those files.

Labels: **MEASURED** (file given), **INFERRED** (logic from measured facts), **SPECULATION**.

Scripts I wrote (they only read files):
- `research_notes/Paper case 2026-12-07/scratch/history/clean_table.py` -> `clean_table.txt` (all clean fine-tuned scores, per repeat, with x/3, from `tracker/data/{classification,chips,fair_chips,detection}.json`)
- `.../scratch/history/older_table.py` -> `older_table.txt` (every older and clean method in the tracker data, 3-repeat means)
- `.../scratch/history/costs_and_frozen.py` -> `costs_and_frozen.txt` (fine-tune minutes, frozen-probe x/3 from `CropPlacement/outputs/frozen_probe/frozen_probe.csv`)

Convention everywhere: score = mean of 3 repeats rounded to 1 decimal, at 1 % / 3 % / 10 % labels; "x/3" = repeats in
which the first score is higher. "Clean" = the CropPlacement runs from 2026-12-03 on. "Older" = everything before.

---

## 0. The three things the coordinator must know first

1. **The older headline "SSL on SARDet-100K scenes transfers below the ImageNet start" did NOT hold in the clean runs.**
   MEASURED (`tracker/data/classification.json`, fine-tuned, ATRNet-STAR test):
   - Older plain DINO, SSL on SARDet-100K (older crop recipe): 17.8 / 41.9 / 72.3 vs no SSL 20.8 / 43.4 / 71.7 (below at 1 % and 3 %).
   - Clean plain DINO (published crops), SSL on SARDet-100K: 23.3 / 46.6 / 73.5 vs no SSL 20.7 / 43.2 / 72.0 (3/3 at every label amount).
   The same reversal on the FAIR-CSAR chip test (`tracker/data/fair_chips.json`): older 22.7 / 27.7 / 36.8 vs no SSL
   24.9 / 29.2 / 39.6 (below); clean 26.9 / 32.6 / 42.3 vs 24.9 / 29.2 / 39.6 (3/3 each).
   And on detection (`tracker/data/detection.json`, mAP x 100): older plain DINO 16.0 / 21.6 / 28.3 vs no SSL
   15.7 / 21.3 / 28.5 (null); clean plain DINO 17.6 / 22.8 / 29.3 vs 15.7 / 21.3 / 28.5 (3/3 each).
   INFERRED: the negative transfer and the detection null belonged to the older "plain DINO" recipe, which was not the
   published one. MEASURED difference of the recipes (`SARDet/shared/ssl_common.json`, `SARDet/DESIGN.md` section 4,
   `research_notes/verification_2026-12-01/VERIFICATION_LIST.md` item 9): older = every picture resized so its longer
   side is 512 px (77 % of SARDet-100K pictures are about 256 px and were enlarged about 2x), then fixed-pixel windows
   (224 px and 96 px, zoom 0.75 to 1.33); clean = published DINO, crops as a share of the ORIGINAL picture's area
   (large 40 to 100 %, small 5 to 40 %). Two things changed together (crop size policy and the enlargement step), so
   which one caused the reversal is not separated. No single-variable test exists.
   Consequence: every older claim built on "scene SSL hurts" (the archive decides the sign, object-placed crops repair
   it, the pool composition study) loses its premise. Do not put it in the paper as a finding about DINO. It can only be
   reported as "a non-standard crop recipe produced negative transfer, the published recipe did not".

2. **The size of the placement gain shrank a lot once the baseline was the published recipe.**
   MEASURED (same file, fine-tuned, ATRNet-STAR test, SSL on SARDet-100K, 1 % labels):
   - Older: object-only crops on bright regions 27.2 vs older plain DINO 17.8 (and vs its size-matched random control 20.9).
   - Clean: brightness rule 26.1 vs random crops (plain DINO) 23.3 (3/3).
   INFERRED: the brightness-placed model ends at about the same level in both recipes (27.2 older, 26.1 clean); most of
   the older "+9.4" was a weak baseline. The sign of the placement effect held, the size did not.

3. **One older observation was re-tested by the clean runs and held almost exactly: the frozen gap grows with labels
   while the fine-tuned gap shrinks.**
   MEASURED older (`../Independent_Study_For_agents/FINAL_HYPOTHESIS.md` section 1, in-domain DINO vs ImageNet start on
   ATRNet-STAR): frozen +20 / +28 / +37 points, fine-tuned +14 / +12 / +6.
   MEASURED clean (SSL on ATRNet-STAR, random crops vs no SSL, ATRNet-STAR test): frozen probe 30.3 vs 10.1, 43.1 vs 13.9,
   56.5 vs 19.2 (`CropPlacement/outputs/frozen_probe/frozen_probe.md`); fine-tuned 34.7 vs 20.7, 56.7 vs 43.2, 77.8 vs 72.0
   (`tracker/data/classification.json`), all 3/3.
   This matters for the paper: "fine-tuning with more labels washes out what SSL added" was seen twice, a month apart,
   with two DINO recipes. It is the same pattern now claimed for crop placement.

---

## a) Timeline: each earlier study, its question, its headline, and its status today

Status words: **HELD** = re-tested in the clean runs and held; **DID NOT HOLD** = re-tested and overturned;
**OLD ONLY** = never re-tested, older recipe only.

All older scores: MEASURED from `tracker/data/*.json` via `older_table.py` unless another file is named. All clean scores:
MEASURED via `clean_table.py`. Fine-tuned unless "frozen" is written.

| When | Study and question | Older headline (1 / 3 / 10 % labels) | Status today, with the clean numbers |
|---|---|---|---|
| Oct 12 to Nov 1 | SSL on ATRNet-STAR chips, then ATRNet-STAR test. Does SAR SSL beat the ImageNet start for the same MobileNetV2? Which of DINO, LeJEPA, SparK? | No SSL 20.8 / 43.4 / 71.7; DINO 35.1 / 55.9 / 77.6; LeJEPA 36.2 / 56.6 / 75.5; SparK 24.7 / 50.3 / 74.6 | DINO: **HELD**. Clean random crops (plain DINO), SSL on ATRNet-STAR: 34.7 / 56.7 / 77.8 vs no SSL 20.7 / 43.2 / 72.0, 3/3 each. LeJEPA and SparK: **OLD ONLY** |
| Nov 8 to 13 | Independent multi-agent study plus a DINO variant centered per acquisition-condition group (scene, band, depression, azimuth sector). Why does the compact model learn the picture and not the vehicle? | Variant 40.8 / 60.1 / 78.6 vs DINO 35.1 / 55.9 / 77.6; scrambled-group control equal to DINO; without the azimuth field no gain (`claude_log.md` 2026-11-11) | **OLD ONLY**, parked. Needs the target's azimuth, which the sponsors called "effectively a label" (memory `meeting-2026-11-13-feedback.md`). The frozen-vs-fine-tuned pattern from this study **HELD** (section 0, point 3) |
| Nov 11 to 17 | SARDet-100K detection with DINO, LeJEPA, SparK. Does the ranking carry to detection? | mAP x 100: no SSL 15.7 / 21.3 / 28.5; DINO 16.0 / 21.6 / 28.3; LeJEPA 16.8 / 21.5 / 27.6; SparK 16.4 / 21.9 / 29.2 ("null") | DINO: **DID NOT HOLD**. Clean plain DINO, SSL on SARDet-100K: 17.6 / 22.8 / 29.3 vs no SSL 15.7 / 21.3 / 28.5, 3/3 each. SSL on FAIR-CSAR: 17.2 / 22.7 / 30.0, 3/3 each. LeJEPA, SparK: **OLD ONLY** |
| Nov 17 | SSL on SARDet-100K scenes, ATRNet-STAR test (what the sponsors asked for) | DINO 17.8 / 41.9 / 72.3; LeJEPA 12.3 / 32.8 / 64.6; SparK 22.7 / 48.0 / 73.9; no SSL 20.8 / 43.4 / 71.7 ("scene SSL transfers below ImageNet, only SparK carries over") | DINO: **DID NOT HOLD** (23.3 / 46.6 / 73.5 vs 20.7 / 43.2 / 72.0, 3/3 each). LeJEPA and SparK from scene pools: **OLD ONLY**, and they used the same older fixed-pixel view recipe, so their sign is not trustworthy either (INFERRED) |
| Nov 18 to 19 | "Object-only crops": drop DINO's two large crops, use 18 small crops cut around bright regions; size-matched random-window control | SSL on SARDet-100K, ATRNet-STAR test: object-only 27.2 / 49.0 / 73.7; its control 20.9 / 45.4 / 72.7; older DINO 17.8 / 41.9 / 72.3 | The recipe itself: **OLD ONLY**. The question "does placing crops on bright structure help transfer to ATRNet-STAR": **HELD in sign, smaller in size**: clean brightness rule 26.1 / 48.7 / 73.9 vs random 23.3 / 46.6 / 73.5 (3/3, 3/3, 2/3) |
| Nov 18 to 19 | "Dropped scene views": keeping the two large crops next to the object crops loses the gain | Scene plus object 20.2 / 45.7 / 73.4 vs object-only 27.2 / 49.0 / 73.7 | **OLD ONLY**. The clean design keeps DINO's two large crops by decision (memory `rerun-design-decisions-2026-12-01.md`), and the brightness rule still reaches 26.1 at 1 %, so "the large crops must be dropped" is not supported by the clean runs (INFERRED) |
| Nov 19 | Same on the ATRNet-STAR chip pool | Object-only 32.0 / 54.5 / 75.7 vs DINO same engine 34.0 / 56.3 / 77.3 ("hurts on chips") | "No gain when SSL is on ATRNet-STAR itself": **HELD**: clean brightness 35.7 / 56.5 / 77.4 vs random 34.7 / 56.7 / 77.8 (3/3, 1/3, 0/3). "Hurts by about 2": **DID NOT HOLD** as a placement effect (it was the object-only recipe) |
| Nov 19 to 20 | Detection with object-only crops and the control | Object-only 17.3 / 22.7 / 29.8; control 17.5 / 22.9 / 29.6; no SSL 15.7 / 21.3 / 28.5 ("crop size helps detection, placement does not") | Re-tested, **changed**: clean, SSL on SARDet-100K, brightness 18.1 / 23.3 / 30.3 vs random 17.6 / 22.8 / 29.3, 3/3 each. SSL on FAIR-CSAR: 17.3 / 22.4 / 30.2 vs 17.2 / 22.7 / 30.0 (1/3, 0/3, 3/3). So a small same-dataset placement gain of 0.5 to 1.0 mAP points now exists, none across datasets. Caution in section e (fine-tune seed) |
| Nov 20 | SARDet-100K chip test | Everything within noise of no SSL 81.0 / 91.4 / 96.5 ("too easy") | Placement null: **HELD** (clean, SSL on SARDet-100K: brightness 83.3 / 92.2 / 97.1 vs random 82.8 / 92.6 / 97.1; 2/3, 0/3, 2/3). SSL vs no SSL fine-tuned: small (82.8 / 92.6 / 97.1 vs 81.0 / 91.4 / 96.5; 2/3, 3/3, 3/3). New in the clean runs: frozen, SSL helps a lot here (mean per-class 78.3 / 87.7 / 92.8 vs 65.9 / 75.7 / 83.1, 3/3 each, `frozen_probe.md`) |
| Nov 20 to 22 | Window-size sweep (32 to 512 px random windows) | ATRNet-STAR test at 1 %: 18.3 (32 px) to 22.6 (256 px), vs older DINO 17.8 | **OLD ONLY**. Its reading (the crop recipe matters more than where crops go) agrees with section 0 point 1 (INFERRED) |
| Nov 22 | SARMAE attention as the region finder | SSL on SARDet-100K, ATRNet-STAR test: SARMAE regions 25.3 / 49.0 / 73.5 vs brightness rule 27.2 / 49.0 / 73.7; SARMAE's size-matched control 18.4 / 42.5 / 72.5 | "SARMAE is not better than the simple rule": **HELD** (clean 23.4 / 47.2 / 73.3 vs brightness 26.1 / 48.7 / 73.9). "SARMAE placement beats random": **DID NOT HOLD from SARDet-100K** (23.4 vs random 23.3 at 1 %, 2/3), held from FAIR-CSAR at 1 % only (25.4 vs 24.1, 3/3; 3 %: 47.9 vs 47.4, 1/3; 10 %: 73.7 vs 74.4, 0/3). See section e for why the SARMAE setting is weak evidence |
| Nov 22 to 25 | FAIR-CSAR as second dataset: SSL on its own tiles, FAIR-CSAR chip test | No SSL 24.9 / 29.2 / 39.6; DINO (500 passes) 27.3 / 32.9 / 43.6; object-only 28.6 / 34.0 / 43.7; its control 28.8 / 32.9 / 41.5 | "Same-dataset SSL helps": **HELD** (clean random 28.2 / 33.5 / 43.3 vs 24.9 / 29.2 / 39.6, 3/3 each). "Placement adds little or nothing within FAIR-CSAR": **HELD** and slightly negative (clean brightness 27.8 / 32.8 / 41.9 vs random 28.2 / 33.5 / 43.3; 2/3, 1/3, 0/3) |
| Nov 23 | SSL on SARDet-100K, FAIR-CSAR chip test | DINO 22.7 / 27.7 / 36.8 (below no SSL 24.9 / 29.2 / 39.6); object-only 26.6 / 31.9 / 40.9 "repairs it" | **DID NOT HOLD**: clean random 26.9 / 32.6 / 42.3 (above no SSL, 3/3 each); brightness 27.1 / 32.7 / 42.4 vs random (2/3, 2/3, 2/3): no repair needed, no clear placement gain |
| Nov 26 | SSL on FAIR-CSAR tiles, ATRNet-STAR test | DINO 22.6 / 47.5 / 74.2 vs no SSL 20.7 / 43.4 / 71.7; object-only 26.8 / 50.0 / 74.7; its control 23.9 / 48.8 / 74.0 | "FAIR-CSAR transfers positively": **HELD** (clean random 24.1 / 47.4 / 74.4 vs 20.7 / 43.2 / 72.0, 3/3 each). Placement: **HELD at 1 % only** (clean brightness 25.9 vs 24.1, 3/3; 3 %: 47.8 vs 47.4, 3/3; 10 %: 73.9 vs 74.4, 0/3) |
| Nov 26 | "The archive decides the sign of plain scene SSL" (SARDet-100K negative, FAIR-CSAR positive) | See the two entries above | **DID NOT HOLD**: both archives are positive with published crops |
| Nov 26 to 27 | Pool composition: plain DINO on dense / sparse / land / sea / random-half subsets of SARDet-100K | Every subset 15.6 to 17.4 at 1 % (all below no SSL 20.7); "content curation does not change the sign" | **OLD ONLY**, and its premise is gone. Do not cite as support. One piece survives as background: the random half matched the whole pool within about a point (17.4 vs 17.8 at 1 %), a first hint that pool size is not the driver, but under the older recipe |
| Nov 27 | DINOSAR gradient map as the finder | SSL on SARDet-100K, ATRNet-STAR test: 26.6 / 49.9 / 74.2 vs brightness 27.2 / 49.0 / 73.7 ("ties") | **HELD**: clean DINOSAR map 25.8 / 48.8 / 73.6 vs brightness 26.1 / 48.7 / 73.9 (SSL on SARDet-100K); 26.7 / 47.7 / 73.9 vs 25.9 / 47.8 / 73.9 (SSL on FAIR-CSAR). Frozen probe agrees: 19.9 / 29.3 / 39.6 vs 19.3 / 28.6 / 39.1 (SSL on SARDet-100K) |
| Nov 11, 19 | Response maps: where frozen models respond | Older (`memory/regionssl-study.md`): on ATRNet-STAR chips, peak inside the vehicle box: older DINO from SARDet-100K 17 to 19 %, object-only 56 to 62 %, ImageNet start 47 % | Direction **HELD**, baseline did not: clean (`CropPlacement/outputs/analysis/looks.md`, 1,000 test chips) random 53.1 %, brightness 69.6 % (3/3), DINOSAR map 75.0 % (3/3), SARMAE 55.1 % (2/3), ImageNet start 48.0 %. "Plain DINO looks at objects less than ImageNet" survives only weakly on SARDet-100K test scenes (response inside boxes 4.9 % vs 6.06 %; peak in a box 29.3 % vs 32.6 %), not on chips |
| Nov 29 | Free checks on older runs: test chips with no near-copy in training (663 chips), paired statistics | Conclusions held on the 663 chips (`PaperChecks/outputs/paired_stats.md`, dated Nov 29) | **NOT re-run on the clean runs** (MEASURED: zero clean methods in `PaperChecks/outputs/*.md`). Needs a rerun, no GPU |
| Nov 29 to Dec 1 | "Grid fill": LeJEPA and SparK on FAIR-CSAR tiles, finders on the ATRNet-STAR pool, all classification tests | For example SSL on FAIR-CSAR, ATRNet-STAR test: LeJEPA 22.1 / 43.5 / 69.9, SparK 22.0 / 47.4 / 73.9 | **OLD ONLY** |
| Dec 1 to 7 | Clean study (CropPlacement) | See `clean_table.txt` and `costs_and_frozen.txt` | Current evidence. 36 of 36 SSL runs, 396 of 432 fine-tunes, every cleanliness check passes (`CropPlacement/outputs/verify/report.md`); detection for SSL on ATRNet-STAR not run |

Answer to the specific list in the brief:
- "SSL on SARDet-100K scenes transfers below the ImageNet start to ATRNet-STAR": DID NOT HOLD (23.3 / 46.6 / 73.5 vs 20.7 / 43.2 / 72.0, 3/3 each, fine-tuned; frozen 16.2 / 23.5 / 33.7 vs 10.1 / 13.9 / 19.2, 3/3 each).
- "Object-only crops": OLD ONLY. Size-matched controls: no longer needed by design (clean crops have identical sizes), older controls OLD ONLY. Dropped scene views: OLD ONLY, not supported by clean runs.
- Pool composition: OLD ONLY, premise gone. FAIR-CSAR transfer: HELD. Detection null: DID NOT HOLD for plain DINO.
- LeJEPA / SparK: OLD ONLY everywhere. Attention maps: direction HELD, older baseline numbers not.

---

## b) What the sponsors and advisor asked for, and whether the clean results answer it

Sources: memory `meeting-2026-11-13-feedback.md`, `TODO.md` sections 5 and 10 (meetings of 2026-10-19 and 2026-11-02),
`CLAUDE.md` section 4 (2026-10-02). No meeting after 2026-11-13 is recorded in the log or memory (MEASURED: folder
`../Biweekly_nischal_ngc/` holds 10_19, 11_2, 11_13 only).

| Ask | Who, when | Answered by clean runs? |
|---|---|---|
| SSL on SARDet-100K (bigger, more varied), then test on ATRNet-STAR | Brittany, 2026-11-13 | **Yes.** Fine-tuned: 23.3 / 46.6 / 73.5 vs no SSL 20.7 / 43.2 / 72.0 (3/3 each). It helps, but far less than SSL on ATRNet-STAR itself: 34.7 / 56.7 / 77.8 |
| Watch resolution, input size and cropping; tiling and downsampling as options | Brittany, 2026-11-13 | **Partly.** The clean runs cut crops from the original picture (no enlargement step) and that alone flipped the SARDet-100K result (section 0). Tiling and downsampling: not tested in the clean recipe |
| One SSL pool with both datasets ("jam it all in") | Joey, 2026-11-13 | **No.** Never run in any recipe |
| Tighter attention on the target; report the share of attention inside the box | Brittany, 2026-11-13 | **Yes, measured.** ATRNet-STAR test chips, SSL on SARDet-100K: response inside the vehicle box 24.4 % random vs 27.5 % brightness (3/3); peak in the box 53.1 % vs 69.6 % (3/3) (`looks.md`). Modest on mass, clear on peak |
| A second use case beyond vehicle recognition | Joey, 2026-11-13 | **Yes.** FAIR-CSAR chips (22 types), SARDet-100K chips and detection. Placement shows no clear gain on the two chip tests |
| Azimuth is effectively a label; band and depression are knowable | Brittany, Joey, 2026-11-13 | The metadata-conditioned variant is parked for that reason. Not in the clean study |
| An x-ray or medical DINO model as a better start than ImageNet | Brittany, 2026-11-13 | **No.** Never tried |
| Seeds should redraw the data split; wide label amounts | Joey, 2026-10-19 | **Yes** (3 splits, 1 / 3 / 10 %) |
| Cost of the gain: GPU memory, training time; model size and inference cost | Joey, Brittany, 2026-10-19 and 11-02 | **Partly.** MEASURED: each clean SSL run 7.0 to 7.8 A100 hours, 9.19 GB peak (`CropPlacement/outputs/ssl/*/run_info.json`). Placement costs nothing extra at SSL time for the brightness rule and the DINOSAR map; SARMAE needs a 1.36 GB model and hours of map computation (`claude_log.md` 2026-12-02: 16,271 s for SARDet-100K on the PC GPU). No CPU latency table |
| Second compact architecture (EfficientNet, MobileViT) | Joey, lab, 2026-10-19 and 11-02 | **No** |
| Larger batch for DINO | Joey, 2026-11-02 | **No** (batch 64 everywhere) |
| Generalization across depression, aspect, band, polarization, scene (the EOC splits) | Brittany, 2026-10-19 | **No** as a held-out test. `CropPlacement/outputs/analysis/situations.md` only splits the standard test by these conditions |
| Novelty check of the literature | Chris, 2026-11-02 | **Yes** (`reports/SAR SSL novelty check.md`, 2026-11-25), but it was written against the older results; its "novel" list leans on the negative transfer that did not hold |
| Combine DINO, LeJEPA, SparK ideas | Joey, twice | **No** |

---

## c) The original research questions (`CLAUDE.md` section 2)

**Q1. For the same small architecture, which training method gives the most useful SAR features?**
- Clean answer exists only inside DINO (four crop placements). Across methods: OLD ONLY. Older, SSL on ATRNet-STAR,
  ATRNet-STAR test: DINO 35.1 / 55.9 / 77.6, LeJEPA 36.2 / 56.6 / 75.5, SparK 24.7 / 50.3 / 74.6 (MEASURED,
  `tracker/data/classification.json`). INFERRED: these three used the same splits and the same fine-tune settings as the
  clean runs (the clean fine-tune config says it is byte-for-byte the older one; fresh no-SSL 20.7 / 43.2 / 72.0 vs
  older 20.8 / 43.4 / 71.7), so they are usable as background for "SSL on in-domain chips helps with three different
  methods". The older DINO there used small crops of 15 to 40 % of the area, not the published 5 to 40 %.
- **Open** in the strict clean sense: LeJEPA and SparK were never run next to published DINO on the scene pools.

**Q2. Does extra SAR SSL beat the ImageNet start?** **Clean answer: yes.**
- MEASURED (`clean_table.txt`): plain DINO vs no SSL wins 3/3 in 27 of 33 fine-tuned comparisons, 2/3 in 3, 1/3 in 3,
  never 0/3. The six that are not 3/3 are all on the SARDet-100K chip test.
- ATRNet-STAR test, fine-tuned: SSL on ATRNet-STAR 34.7 / 56.7 / 77.8; SSL on FAIR-CSAR 24.1 / 47.4 / 74.4; SSL on
  SARDet-100K 23.3 / 46.6 / 73.5; no SSL 20.7 / 43.2 / 72.0.
- Frozen probe, ATRNet-STAR test: 30.3 / 43.1 / 56.5; 17.6 / 25.9 / 36.2; 16.2 / 23.5 / 33.7; no SSL 10.1 / 13.9 / 19.2
  (all 3/3, `frozen_probe.csv`).
- The gain is largest with few labels and when the SSL images come from the test dataset.

**Q3. Are benefits consistent across classification, detection and segmentation?**
- Classification on three datasets and detection on one: plain DINO beats no SSL 3/3 everywhere except parts of the
  SARDet-100K chip test. Detection, SSL on SARDet-100K: 17.6 / 22.8 / 29.3 vs 15.7 / 21.3 / 28.5 mAP x 100.
- Placement is NOT consistent: clear only on the ATRNet-STAR test after SSL on a scene pool (and small on SARDet-100K
  detection after SSL on SARDet-100K).
- **Open:** segmentation (never built); detection for SSL on ATRNet-STAR (not run); detection on a second dataset.

**Q4. How close can compact models get to larger references, and what do they save (CPU latency, memory, storage)?**
- **Open.** No larger SAR model was fine-tuned on these splits, no CPU latency or memory table exists
  (`RESEARCH_STATUS.md` section 4, `memory/novelty-check-2026-11-25.md` item 2). Only SSL training cost is recorded.
  A paper titled around "compact models" has no measured compact-vs-large comparison today.

---

## d) Unfinished or proposed experiments, with rough cluster cost

Measured unit costs (A100, `CropPlacement/outputs/ssl/*/run_info.json` and `train_minutes` in `tracker/data/*.json`):
one published-DINO SSL run 7.0 to 7.8 GPU-hours, 9.19 GB; so one new SSL variant on one pool with 3 repeats is about
22 GPU-hours. One fine-tune, mean minutes at 1 / 3 / 10 % labels: ATRNet-STAR 1.6 / 2.7 / 7.5; SARDet-100K chips
4.9 / 8.6 / 22.1; FAIR-CSAR chips 1.8 / 2.1 / 3.5; detection 24.7 / 35.8 / 61.3. LeJEPA / SparK SSL on SARDet-100K: 15 / 16
GPU-hours per run (`research_notes/milestones_2026-11-28/ideas_experiments.md`). Storage: `/ihome` quota 75 GB, filled
once (2026-11-30, all 18 running jobs died); 18.3 GB free on 2026-12-07, a detection launch wants 20 GB
(`claude_log.md`). Cluster walltime: 1 day short, 3 days normal (memory `pitt-crc-cluster.md`).

| # | Experiment | State | Rough cost | Source |
|---|---|---|---|---|
| 1 | Detection for the 12 models with SSL on ATRNet-STAR (prediction P4 is only judged for SSL on SARDet-100K so far) | Launcher ready, blocked by `/ihome` space | 36 fine-tunes, about 24 GPU-hours (INFERRED from the mean minutes above) | `claude_log.md` 2026-12-07 |
| 2 | Paired statistics and the "663 test chips with no near-copy" check on the CLEAN runs | Scripts exist for older runs | No GPU | `PaperChecks/` |
| 3 | Gentler fine-tune (lower backbone learning rate) to keep the frozen gain | Proposed 2026-12-07 | About 3 GPU-hours for a small recipe sweep on existing models | `claude_log.md`, `ideas_experiments.md` list 2 item 1 |
| 4 | Extra fine-tune seeds on the headline comparisons (fine-tune seed is 0 everywhere) | Proposed | ATRNet-STAR: under 10 GPU-hours | `ideas_experiments.md` list 1 item 1 |
| 5 | A test that changes the empty-background share on purpose, plus a label-free "wasted crops" measure | Proposed 2026-12-04, not built | About 22 GPU-hours per new pool variant | memory `crop-waste-novelty.md` |
| 6 | Why the two chip tests do not benefit | Proposed 2026-12-07, analysis first | No GPU for the analysis | `claude_log.md` |
| 7 | Which change removed the negative transfer: published crops on the enlarged 512 px frame vs older windows on original pictures | Not proposed anywhere yet (my suggestion, see section 0) | About 22 GPU-hours per variant plus under 1 GPU-hour of ATRNet-STAR fine-tunes | INFERRED |
| 8 | Equal numbers of SSL images per pool | To-do since 2026-11-27 | About 22 GPU-hours per pool and placement | memory `controlled-image-counts-todo.md` |
| 9 | A public SAR foundation model fine-tuned on the same 1 / 3 / 10 % splits, with parameters and CPU latency | Not built | A few GPU-hours plus about a day of code | `novelty-check-2026-11-25.md`, `ideas_experiments.md` list 1 item 4 |
| 10 | DINOSAR's full crop recipe on MobileNetV2 as a direct baseline | Offered 2026-12-01, declined "not now" | About 22 GPU-hours per pool | `novelty-check-2026-11-25.md` |
| 11 | LeJEPA and SparK next to published DINO on the scene pools | Not planned | About 45 to 48 GPU-hours per method and pool | INFERRED from the unit costs |
| 12 | Second compact architecture | Sponsor ask since 2026-10-19 | About 50 to 60 GPU-hours plus code | `ideas_experiments.md` list 1 item 10 |
| 13 | Placement "ladder": labeled boxes as an upper bound, bright-but-not-object, random-but-never-empty | Proposed 2026-11-28 for the older recipe | About 22 GPU-hours per step in the clean recipe | `ideas_experiments.md` list 1 item 3 |
| 14 | Combined pool (SARDet-100K plus FAIR-CSAR, or plus ATRNet-STAR) | Sponsor ask, never run | About 22 GPU-hours per placement | memory `meeting-2026-11-13-feedback.md` |
| 15 | Held-out operating conditions on ATRNet-STAR (scene, depression) | To-do since October; current SSL pools contain most of those test images | Fine-tunes only for cross-dataset models, about 3 GPU-hours per condition | `TODO.md` section 7 |
| 16 | Segmentation task | Planned in `CLAUDE.md`, never started | Unknown | `CLAUDE.md` |
| 17 | Frozen k-nearest-neighbor score | "Not run" | Small | `claude_log.md` 2026-11-29 |

Dropped or parked (do not revive without a reason): blind 2 x 2 tiles of SARDet-100K, shadow-based SSL, down-sampled
FAIR-CSAR pool, single-source SAR-AIRcraft pool probe (its purpose was to explain the negative transfer, which is gone).

---

## e) What a reviewer could call a confound or a leak in the clean pipeline

Ordered by how much I think each one threatens the headline claim (frozen probe, ATRNet-STAR test, SSL on a scene pool,
brightness rule above random crops).

1. **The frozen probe became the headline after the fine-tuned result looked small.** MEASURED order of events
   (`claude_log.md` 2026-12-07): fine-tune report first (brightness 3/3 above random in 10 of 33 comparisons, 3/3 below
   in 6), frozen probe written and run afterwards. The predictions written beforehand covered fine-tuned scores (P1 to
   P5) and what frozen models look at (P6); no prediction covered the frozen linear-probe score. So the strongest number in
   the story is post hoc. It is still a clean measurement (36 of 36 models hash-checked, L2 chosen on validation), and the
   frozen-vs-fine-tuned pattern had been seen a month earlier on other runs (section 0 point 3), which helps. Say this
   openly in the paper.

2. **Three repeats, and they are not three independent tests.** The 3 repeats share one test set; a repeat changes the
   SSL seed and the labeled draw together; the fine-tune seed is 0 in every run (MEASURED, `config.json` of
   `SARDet_to_ATR/outputs/finetune/*XA_cp_S2*`). The three label amounts of one repeat share one SSL model. "3/3" has a
   one-sided chance of 1 in 8 by luck, and about 99 finder-vs-random comparisons were looked at (33 per finder). The frozen
   ATRNet-STAR result (18 of 18 for brightness and DINOSAR map over two scene pools) is far beyond that; single 3/3 results
   elsewhere (for example detection, +0.5 to +1.0 mAP points) are not. The older reviewer note measured detection
   fine-tune noise at about one mAP point (`research_notes/milestones_2026-11-28/reviewer.md`, W2).

3. **The test set has been used to steer the design since October.** Every older study was scored on the same
   ATRNet-STAR test set, and the idea of placing crops on bright spots was chosen because of those test scores. Model
   selection inside each run uses validation only (MEASURED, `verify/report.md`: 396 of 396), but the research direction
   was selected on test. The predictions file limits this for the ATRNet-STAR pool and detection only.

4. **Near-copies between ATRNet-STAR train and test.** MEASURED on older runs: 28,621 of 29,284 test chips share an
   acquisition group with a training chip (`PaperChecks/outputs/paired_stats.md` section on 663 chips). Effects:
   (i) SSL on ATRNet-STAR sees unlabeled near-copies of test chips, SSL on SARDet-100K or FAIR-CSAR never does, so the
   "in-domain vs cross-dataset" gap is partly a near-copy effect; (ii) the test rewards recognizing a specific vehicle at
   a specific pose. The cross-dataset placement claim is not touched by (i). The check on the 663 clean chips was not
   rerun for the clean models.

5. **SSL pool vs test overlap, per pool** (all MEASURED from the design files):
   - SARDet-100K: pool = 94,034 official train pictures, 459 train pictures sharing content with validation or test
     removed (`SARDet_chips/DESIGN.md` line 68, `SARDet/DESIGN.md` lines 29 to 48). 132 of 136 HRSID scenes straddle
     the official splits and are kept as a benchmark property. The chip test uses the "clean" test list.
   - FAIR-CSAR: test scenes are separate acquisitions and never enter SSL; but validation objects' pixels also appear,
     unlabeled, in neighboring SSL tiles (50 % slice overlap), and 14 scenes show the same harbor on different dates,
     12 in training and 2 in test (`FAIR_chips/DESIGN.md` lines 112 to 118).
   - ATRNet-STAR: see point 4. The spot files for this pool were computed once for the union of the three splits' pools
     (68,087 chips), not per split (`claude_log.md` 2026-12-03); no labels involved.
   - Cross-dataset: no ATRNet-STAR picture is in SARDet-100K or FAIR-CSAR. SPECULATION: SARDet-100K contains Gaofen-3
     sources (SAR-AIRcraft, AIR_SARShip) and FAIR-CSAR is Gaofen-3; I found no check for shared scenes between them.

6. **Label use in spot finding.** MEASURED (`CropPlacement/README.md`): the spot rule reads no labels; boxes are read
   only by the measuring script. But one constant (drop spots under 20 % of the strongest) "was added after looking at
   example pictures", and the rule as a whole was designed after a month of older results on the same data. The
   "plain background" share (12.3 / 40.7 / 34.7 % for random small crops) uses labeled boxes to say "no object"; on
   FAIR-CSAR 12,737 of 19,036 tiles have no labeled object, so its shares are not comparable with the other two pools
   (`outputs/measure/fair_tiles.md`).

7. **SARMAE and the DINOSAR map are weak stand-ins on some pools.** MEASURED (`outputs/measure/*.md`): SARMAE hits the
   5-spot limit on 80,782 of 94,034 SARDet-100K pictures and 18,407 of 19,036 FAIR-CSAR tiles, with 19.1 % and 4.3 % of
   spots on labeled objects; its attention has an edge artifact that was only partly fixed (`claude_log.md` 2026-12-01,
   2026-12-03: 42.6 % of its ATRNet-STAR spots within 8 px of the edge vs 23.4 % by area). The DINOSAR map gives no spot
   on 39,276 of 65,387 ATRNet-STAR chips, so that setting is about 60 % plain DINO crops. And SARMAE's own pretraining
   set contains SARDet-100K (memory `next-studies-2026-11-20.md`). So "the simple rule matches or beats the expensive
   finders" is a statement about these implementations under one fixed spot rule, not about the methods in general.
   The DINOSAR "map" is only the content map, not DINOSAR's full crop recipe.

8. **Pools differ in more than content.** MEASURED (`README.md`, run records): steps matched within 2 % (146,900 /
   148,500 / about 147,000) and batch 64, but 94,034 pictures x 100 passes vs 19,036 x 500 vs about 65,400 x 144; warm-up
   is 10 epochs in each, so different in steps; picture sizes differ (SARDet-100K mostly about 256 px, FAIR-CSAR 512 px
   tiles, ATRNet-STAR 128 px chips), so a "5 to 40 % of the area" crop is a very different number of pixels and a
   different object scale per pool. Any sentence comparing pools ("placement helps more from SARDet-100K than from
   FAIR-CSAR") carries all of these. Comparisons inside one pool (the four placements) do not.

9. **ImageNet start everywhere.** No random-start control, so nothing can be said about SSL without ImageNet. The
   frozen ImageNet reference is very low on ATRNet-STAR (10.1 / 13.9 / 19.2), which makes every frozen SSL gain look
   large; the placement comparison (brightness vs random) does not depend on it. SSL used fp16; an earlier check found
   wrong early gradients from the ImageNet start under reduced precision, judged harmless by epoch 100 but never
   measured on final accuracy (`claude_log.md` 2026-11-08).

10. **One fine-tune recipe.** 30 epochs, one learning rate 0.0005 for backbone and head, batch 64 (about 300 steps at
    1 % labels). "Fine-tuning washes the gain out" is true for this recipe only; a gentler recipe was never tried on the
    clean models.

11. **No-SSL references for three of the four tests are November runs.** ATRNet-STAR no-SSL was rerun on 2026-12-03 with
    the same script (20.7 / 43.2 / 72.0 vs older 20.8 / 43.4 / 71.7). SARDet-100K chips, FAIR-CSAR chips and detection use
    the November no-SSL runs; `verify/report.md` checks same images and same settings (396 of 396 pass). Run records say
    "uncommitted_changes: true"; the log attributes this to untracked output folders, not code edits.

12. **Metrics differ per test** (overall accuracy on ATRNet-STAR, mean per-class on the two chip tests, mAP for
    detection), and the SARDet-100K chip test is close to a source-recognition task (older finding: the source predicts
    the class at 94.7 %, memory `sardet-detection-suite.md`). A null there says little.

---

## Direct answer to the student's question in the request

"Does placement help more than plain DINO when SSL is on another dataset and the test is ATRNet-STAR, and does it also
hold when SSL is on a different other dataset?" MEASURED, both scene pools, ATRNet-STAR test:
- Frozen probe, brightness rule vs random crops: SSL on SARDet-100K 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7; SSL on
  FAIR-CSAR 19.8 vs 17.6, 28.9 vs 25.9, 39.5 vs 36.2; 3/3 in all six.
- Fine-tuned: SSL on SARDet-100K 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3); SSL on FAIR-CSAR 25.9 vs 24.1
  (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3).
- Not when SSL is on ATRNet-STAR itself (frozen 30.7 vs 30.3, 43.0 vs 43.1, 56.3 vs 56.5; 2/3, 1/3, 1/3).
- Not on the other two chip tests, from any pool; frozen, SSL on FAIR-CSAR at 10 % labels it is slightly worse (FAIR-CSAR
  chips 32.5 vs 34.4, 0/3; SARDet-100K chips 90.2 vs 91.4, 0/3).
So the effect is "two scene pools, one target test". It has not been shown on a second target test. That is the main
gap in generality.

---

## What the paper may still use from before the clean runs, and what it must drop

Usable as background (stated as older runs with a different crop recipe):
- SSL on in-domain chips helps with three different methods (DINO, LeJEPA, SparK); DINO part re-confirmed clean.
- Frozen gap grows, fine-tuned gap shrinks with labels (seen in October runs, re-seen clean).
- A simple brightness rule is not beaten by the DINOSAR content map (older and clean agree); SARMAE attention is not
  better (older and clean agree, with the caveats in e7).
- No gain from placement when the SSL pictures are already object chips (older and clean agree).
- The metadata-conditioned DINO variant as a side note only.

Must drop or reword:
- "Scene SSL transfers below ImageNet", "the archive decides the sign", "object crops repair negative transfer",
  "content curation does not change the sign", "SSL does nothing for detection": all tied to the older recipe.
- "+9.4 points from object crops": the clean number for the same question is 26.1 vs 23.3 at 1 % labels.
- "Placement does not matter for detection": the clean runs show a small same-dataset gain; neither version is solid.
- The 2026-11-25 novelty report's list of novel findings, until it is redone against the clean results.

A possibly useful new finding hiding in the history (INFERRED, needs one controlled run to claim): the crop-size policy
of "plain DINO" on mixed-resolution SAR archives can flip cross-dataset transfer from harmful to helpful (17.8 vs 23.3
at 1 % labels on the ATRNet-STAR test, no SSL 20.7 to 20.8). Experiment 7 in section d would separate the two changes.

## TL;DR in plain words

- What I checked: every earlier study against the clean runs.
- What I found: the clean runs overturned the project's older centerpiece (scene SSL hurting, and object crops repairing
  it by 9 points). With the published DINO crops, SSL helps from every pool on almost every test, and crop placement
  adds a smaller, narrower gain: clear only on the ATRNet-STAR test after SSL on a scene pool, strongest in the frozen
  probe.
- How good or bad for the story: bad for the older dramatic story, good for honesty. What survives is consistent
  across the older and clean runs (in-domain SSL helps, simple rule equals the fancy finders, frozen-vs-fine-tuned
  pattern), and that consistency is itself an argument.
- What is missing most: a second target test where placement helps, statistics on the clean runs, a gentler fine-tune,
  and anything at all on compact vs large models and CPU cost.
