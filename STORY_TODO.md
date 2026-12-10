# Story to-do (Nischal's 7-step outline, 2026-12-10)

Model: MobileNetV2 from ImageNet. Test: ATRNet-STAR, 1 / 3 / 10 % labels, 3 repeats. Only clean runs count.
Scores below are test accuracy in %, written as 1 % / 3 % / 10 % labels. "Frozen" = network not trained again, only
a straight-line classifier on top. Tick a box when its numbers are on the tracker page.

## 1. ImageNet start, no SSL

- [x] Fine-tuned: 20.7 / 43.2 / 72.0
- [x] Frozen: 10.1 / 13.9 / 19.2

## 2. SSL on ATRNet-STAR's own chips, each technique

- [x] DINO: fine-tuned 34.7 / 56.7 / 77.8, frozen 30.3 / 43.1 / 56.5
- [x] Early runs (October, 100 epochs instead of 144, same SSL seed in every repeat, fine-tuned only):
      DINO 35.1 / 55.9 / 77.6, LeJEPA 36.2 / 56.6 / 75.5, SparK 24.6 / 50.3 / 74.6
- [x] Decided 2026-12-10: use clean runs only. The early runs above stay as a side note, not in the main table
- [ ] LeJEPA and SparK, clean reruns at 144 epochs: 6 SSL runs on CRC (built, not run)
- [ ] Fine-tune and frozen test of both (scripts ready)

## 3. SSL on other datasets, tested on ATRNet-STAR, next to no SSL

- [x] DINO, SSL on SARDet-100K: fine-tuned 23.3 / 46.5 / 73.5, frozen 16.2 / 23.5 / 33.7
- [x] DINO, SSL on FAIR-CSAR: fine-tuned 24.1 / 47.4 / 74.4, frozen 17.6 / 25.9 / 36.2
- [ ] LeJEPA, SSL on SARDet-100K and on FAIR-CSAR: 6 runs (built, not run)
      (November runs exist but used our own fixed-window crops, not the published crop recipe, so they do not count)
- [ ] SparK, SSL on SARDet-100K and on FAIR-CSAR: 6 runs (built, not run)
- [ ] Fine-tune and frozen test of those 12 networks
- [ ] One chart: no SSL, own chips, SARDet-100K, FAIR-CSAR, for all three techniques

## 4. Why: what the crops actually show

- [x] Crop count, DINO, all three datasets (five labels)
- [x] Crop count, LeJEPA and SparK, SARDet-100K (94,034 pictures) and ATRNet-STAR chips (65,387)
- [x] Three-way count (at least 50 % of one box / part of an object / no object) for both datasets
- [x] Example pictures with every crop framed (7 pictures)
- [ ] Same count on FAIR-CSAR (19,036 tiles): one short CRC job, run first
- [ ] Put the three-way table and 2 example pictures on the tracker page
- [ ] Say it plainly: wasted crops are mostly a DINO small-crop effect; one contributor, not the whole reason

## 5. Brightness rule: crops moved onto bright spots

- [x] DINO with brightness rule, crop count before and after
- [x] DINO with brightness rule, SSL on SARDet-100K: frozen 19.3 / 28.6 / 39.1, fine-tuned 26.1 / 48.7 / 73.9
- [x] DINO with brightness rule, SSL on FAIR-CSAR: frozen 19.8 / 28.9 / 39.5, fine-tuned 25.9 / 47.8 / 73.9
- [x] LeJEPA with brightness rule: crop count before and after
- [ ] LeJEPA with brightness rule, SSL on SARDet-100K and FAIR-CSAR: 6 runs (built, not run)
- [ ] SparK: no crop-level version (its one large crop already holds an object). Decide: skip, or try a patch-level version

## 6. How the brightness rule fared against the original techniques

- [x] DINO, frozen, SSL on SARDet-100K: 33.7 random crops against 39.1 brightness rule (10 % labels)
- [x] DINO, frozen, SSL on FAIR-CSAR: 36.2 against 39.5
- [x] DINO, fine-tuned: small (73.5 against 73.9, and 74.4 against 73.9)
- [x] DINO on own chips: no change (56.5 against 56.3 frozen)
- [x] Against other spot finders: brightness 39.1, DINOSAR content map 39.6, SARMAE attention 34.5, random 33.7
- [ ] LeJEPA: random crops against brightness rule (after the runs of step 5)

## 7. SSL against labels

- [x] First round: labeled chips never reach SSL; detector on all SARDet-100K pictures comes close (31.0 against 33.7)
- [ ] Detector at the other seven label shares: 12 CRC jobs (ready)
- [ ] Frozen test job, then re-read the detector curve
- [ ] Equal-training-length control for chips (not built; needs step count and shares)

## Not in the outline, needed for a paper

- [ ] Frozen against fine-tuned: say where the gain shows and where it washes out
- [ ] DINOSAR named as prior work for content-aware crops
- [ ] One large SAR model on our label sets (reference for "compact")
- [ ] Onboard cost table (size, CPU time, memory)
- [ ] Second vehicle test set (MSTAR)
