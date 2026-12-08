# Story A, "problem and fix": random crops waste views on SAR scene archives, and a label-free brightness rule that only moves the crops fixes part of it

Written 2026-12-07 by the agent "story_A_fix". This is the case for a paper, not the paper.
Evidence used: the five notes of the first team (`1_ledger.md`, `2_where_it_helps.md`, `3_why.md`, `4_literature.md`,
`5_history.md` in this folder) and my own re-computation of every score I quote from the raw files
(`scratch/story_A_fix/verify_claims.py`, output in `scratch/story_A_fix/verify_claims_output.txt`). My re-computation
agrees with the ledger in every score and every x/3 I use. Only the clean CropPlacement runs (2026-12-03 on) count as
evidence; anything older is named as background.

Labels: **MEASURED** = read from a file or computed by a script on files (source in the claims table at the end);
**INFERRED** = logic from measured facts; **SPECULATION** = not tested.
Convention: a score is the mean of the 3 repeats rounded to 1 decimal; "A vs B (x/3)" means A is the first-named model,
B the second, and A is higher in x of the 3 repeats (same split, same labeled images). Ids in square brackets point
to the claims table.

## Does this lens hold up? Short verdict first

It holds only in a narrow form. **INFERRED** from everything below:

- The problem is real and measured: on scene archives published DINO spends 35 to 41 % of its small crops on plain
  background [D1].
- The fix works in one clearly defined setting: SSL on a scene archive (SARDet-100K or FAIR-CSAR), then recognizing
  vehicles on ATRNet-STAR. The gain is clear for frozen features at every label amount and after fine-tuning with 1 %
  labels (and 3 % from SARDet-100K), and it is gone after fine-tuning with 10 % labels [R1 to R4].
- The fix is not better than the published DINOSAR content map used the same way [R9], it does nothing when the SSL
  images are already object chips [N1, N2], and it does nothing or costs a little on the two chip tests [N4 to N6].
- So a paper that says "we propose a new method that beats the state of the art" is not supported. A paper that
  says "we isolate crop position on SAR, show how much plain DINO wastes, show that the simplest possible label-free
  rule recovers the gain of a published content map and beats a large model's attention, and map exactly where this
  helps a compact model and where it does not" is supported. That is the version written below.

Direct answer to the student's question ("it helps more than DINO when SSL is on another dataset and the test is
ATRNet-STAR? does it also hold when SSL is on a different other dataset? why?"): **MEASURED** yes for both scene
archives, with the test on ATRNet-STAR [R1 to R4]. No when SSL is on ATRNet-STAR itself [N1]. No for the other
dataset pairs (the two chip tests) [N4 to N6]. So the accurate wording is "from scene archives to vehicle recognition
on ATRNet-STAR", not "cross-dataset" in general. The "why" is in section 7.

---

## 1. One-sentence claim

On SAR scene archives, published DINO with random crops spends about 35 to 41 % of its small crops on plain background;
moving the very same crops (same sizes, same counts, same compute) onto at most 5 bright spots found by a label-free,
CFAR-like rule gives a MobileNetV2 whose frozen features recognize ATRNet-STAR vehicles 2 to 5 points better from two
independent scene archives (3/3 repeats at every label amount), and 2 to 3 points better after fine-tuning with 1 %
labels; the gain disappears after fine-tuning with 10 % labels, is absent when the SSL images are already object chips,
and is absent on two chip classification tests.

## 2. The problem and why it matters

- **Background (INFERRED from the literature note, sections C1, C2, C6).** DINO and its relatives learn by making
  several random crops of one picture agree. This was designed on photos where one object fills most of the frame, so
  almost any crop shows the object. Published optical work says the recipe is weaker on scene pictures
  (Purushwalkam and Gupta 2020; Mishra et al., TMLR 2022), and published fixes move the crops toward objects
  (ContrastiveCrop, CVPR 2022; Object-Aware Cropping, TMLR 2022). A counter-view exists: Van Gansbeke et al.
  (NeurIPS 2021) found scene data no worse than object data after fine-tuning. Small networks are known to be
  sensitive to how the small crops are handled (SSLight, ICLR 2023).
- **Why SAR makes it sharper (INFERRED).** The large unlabeled SAR collections are scene archives: sea, fields, towns,
  with small bright targets. Labeled target chips are scarce and costly. The natural plan, and the one the sponsors
  asked for on 2026-11-13 (`5_history.md`, section b), is: run SSL on a big public scene archive, then use the model
  for target recognition on another dataset with few labels.
- **Who cares (INFERRED; applications are not tested by us).** Groups who must put a compact model on limited
  hardware and have few labels: vehicle recognition with 1 % labels, one frozen backbone shared by several small
  task heads, adding a class without retraining the backbone, nearest-neighbor retrieval. The literature note (C4)
  lists published statements that frozen features are the purer test of what SSL learned (Inkawhich 2025) and are
  needed where the extractor cannot be updated. **SPECULATION:** the "cannot fine-tune on the device" argument is
  weaker for a MobileNetV2 than for a large ViT, because fine-tuning it takes minutes [K2].
- **What is at stake for a compact model (MEASURED).** SSL on scenes helps the compact model on ATRNet-STAR, but far
  less than SSL on ATRNet-STAR's own chips: frozen probe at 10 % labels, SSL on SARDet-100K with random crops 33.7,
  SSL on ATRNet-STAR with random crops 56.5, no SSL 19.2 [B3, B4]. The question of this paper is how much of that
  distance is caused by where the crops land, and whether a free rule can close it.

## 3. What current methods do, and what happens when we use them (baseline evidence)

All **MEASURED**; MobileNetV2 from ImageNet; DINO exactly as published (2 large crops of 40 to 100 % of the picture,
8 small crops of 5 to 40 %); 3 repeats.

- **Plain DINO on scene archives does help.** ATRNet-STAR test, fine-tuned, random crops (plain DINO) vs no SSL
  (ImageNet start): SSL on SARDet-100K 23.3 vs 20.7, 46.6 vs 43.2, 73.5 vs 72.0 at 1 / 3 / 10 % labels (3/3 each);
  SSL on FAIR-CSAR 24.1 vs 20.7, 47.4 vs 43.2, 74.4 vs 72.0 (3/3 each) [B1, B2]. Frozen probe: SSL on SARDet-100K
  16.2 vs 10.1, 23.5 vs 13.9, 33.7 vs 19.2; SSL on FAIR-CSAR 17.6 vs 10.1, 25.9 vs 13.9, 36.2 vs 19.2 (3/3 each) [B3].
  So the paper must NOT say "scene SSL hurts". That older finding came from a non-published crop recipe and did not
  hold in the clean runs (`5_history.md`, section 0).
- **But it stays far from SSL on the target's own chips.** SSL on ATRNet-STAR with random crops: frozen 30.3 / 43.1 /
  56.5, fine-tuned 34.7 / 56.7 / 77.8 [B4]. From scene archives the frozen scores are 16.2 to 17.6 / 23.5 to 25.9 /
  33.7 to 36.2 [B3].
- **The published SAR answer is a learned or hand-built content map on a large ViT.** DINOSAR (Tang et al., Int. J.
  Digital Earth 2026) places crops with a gradient content map plus several extra rules, on ViT-S/B with 7 million
  tiles, and reports the crop effect for frozen features only (its ablation, ViT-S/16, ATRNet-STAR 40 classes:
  k-NN 11.78 with random crops vs 19.76 with content-aware crops; linear probe 19.87 vs 22.84) [L1]. In the pages
  the literature agent could open it shows no position-only control, no fine-tuned crop comparison, no compact model,
  no scene-only pool, and no report of where it does not help (`4_literature.md`, section 2; the journal article
  itself could not be opened).
- **The "use a big model to find objects" answer.** We tried it as a crop finder: SARMAE (ViT-B) attention. It
  needs a 1.36 GB model and 16,271 seconds to map the SARDet-100K pool [FX3], and it helps much less than the free
  rule (section 6).

## 4. What we saw, what we realized, and why (the diagnosis, with data)

- **We counted what the training crops actually show (MEASURED).** For every picture of each pool we replayed the
  exact crops training cuts (seed 0, first epoch) and sorted each crop by the labeled boxes and a bright-cluster test.
  Share of the 8 small crops that show plain background with random crops: SARDet-100K 40.7 %, FAIR-CSAR 34.7 %,
  ATRNet-STAR 12.3 %. For the 2 large crops the share is much smaller: 8.4 %, 19.1 %, 0.1 % [D1]. On SARDet-100K only
  4.5 % of random small crops have a labeled object in the center [D2].
- **What we realized (INFERRED).** The waste is a property of the archive, not of DINO: scenes waste about three
  times as many small crops as chips do. The student network sees all 10 crops, the teacher only the 2 large ones, so
  on scenes a large part of the student's work is matching an empty patch to a large view. A compact network has
  little capacity to spare for that.
- **A prediction followed and was written down before the result existed (MEASURED).** If waste is what matters, then
  SSL on ATRNet-STAR chips (least waste) should gain the least from moving crops. Prediction P1 said: fine-tuned, 1 %
  labels, brightness rule minus random crops below 1.8 points. Result: 35.7 vs 34.7 (3/3), a difference of 1.0. P1
  held [P1]. (It was a generous prediction; a zero effect also passes. See section 10.)
- **Caution on the count itself (MEASURED).** "No object" is judged against labeled boxes. On FAIR-CSAR 12,737 of
  19,036 tiles have no labeled object at all, so its object shares are too low and its numbers are not comparable
  with the other two pools [D4]. And "plain background" is defined with a brightness test, the same kind of signal
  the rule uses (weak point 9).

## 5. The fix (the contribution)

- **The rule (MEASURED from `CropPlacement/README.md`).** From the picture's intensity alone: smooth, keep the top
  2 % brightest connected regions, drop tiny ones, keep those that stand out from a surrounding ring by at least 3
  standard deviations (the CFAR idea from radar detection), keep at most 5 per picture [FX0]. No labels, no model, no
  training; it is a one-time pass over the pictures (its run time is not recorded in the files I read). Each crop's SIZE is drawn exactly as in published DINO; only its POSITION changes: one spot is drawn in
  proportion to its strength and the crop is placed so the spot lies in its middle part. A picture with no spot keeps
  random placement (11.1 % of SARDet-100K pictures, 16.7 % of FAIR-CSAR tiles, 7.5 % of ATRNet-STAR chips) [D5].
- **What does not change (MEASURED).** Number of crops, crop size distribution (the crop code is tested against
  torchvision's with 200,000 draws per picture shape, and placement is tested to leave sizes unchanged) [FX1], training
  steps, optimizer, and cost: all 36 SSL runs took 418 to 467 minutes on the same GPU type with a 9.19 GB peak [FX2].
  Because of this, plain DINO is at once the baseline and the control: any difference is caused by position.
- **What the rule does to the crops (MEASURED).** Plain-background small crops, random vs brightness rule:
  SARDet-100K 40.7 % to 7.3 %, FAIR-CSAR 34.7 % to 16.4 %, ATRNet-STAR 12.3 % to 3.8 %. On SARDet-100K small crops
  with a labeled object in the center go from 4.5 % to 15.5 %, and with a whole labeled object off-center from 28.5 %
  to 55.8 % [D1, D2, D3].
- **The contribution in one line (INFERRED).** Not a new family of method (content-aware crops exist), but the
  minimal version of it, with position isolated by design, tested against two other spot finders under one rule,
  on a compact CNN, scored both frozen and fine-tuned, with the places where it fails reported.

## 6. What it achieved

All **MEASURED**. Each entry: brightness rule vs random crops (plain DINO) of the same SSL images, (x/3).

| Test, mode | SSL on | 1 % labels | 3 % labels | 10 % labels | Id |
|---|---|---|---|---|---|
| ATRNet-STAR test, frozen probe (overall accuracy) | SARDet-100K | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) | R1 |
| ATRNet-STAR test, frozen probe | FAIR-CSAR | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) | R2 |
| ATRNet-STAR test, fine-tuned (overall accuracy) | SARDet-100K | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) | R3 |
| ATRNet-STAR test, fine-tuned | FAIR-CSAR | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) | R4 |
| SARDet-100K detection, fine-tuned (mAP x 100) | SARDet-100K | 18.1 vs 17.6 (3/3) | 23.3 vs 22.8 (3/3) | 30.3 vs 29.3 (3/3) | R7 |
| SARDet-100K detection, fine-tuned | FAIR-CSAR | 17.3 vs 17.2 (1/3) | 22.4 vs 22.7 (0/3) | 30.2 vs 30.0 (3/3) | R7 |

How strong each line is:

- **Frozen probe, both scene archives: solid.** All 18 paired differences (2 archives x 3 label amounts x 3 repeats)
  are positive, from +2.01 to +5.78 points, while the repeat noise of one paired difference on this test is about 0.5
  to 0.6 points [R5]. The honest count of independent evidence is 6 pairs of SSL models (2 archives x 3 repeats): the
  brightness-rule model is higher in 6 of 6, mean difference +3.7 points; an exact sign test on 6 of 6 gives
  p = 0.031 [R5]. The validation set (800 chips, used only to choose the classifier strength) shows the same gap, for example SSL on
  FAIR-CSAR at 10 % labels 37.5 vs 33.5 (3/3) [R12].
- **Fine-tuned, 1 % labels: holds.** 26.1 vs 23.3 (3/3) and 25.9 vs 24.1 (3/3) [R3, R4]; the ledger files the
  first as solid and the second as likely. Over the 6 SSL-model pairs, averaged over label amounts, 6 of 6 are higher,
  mean +1.2 points [R5].
- **Fine-tuned, 3 % labels: holds from SARDet-100K (48.7 vs 46.6, 3/3), tiny from FAIR-CSAR (47.8 vs 47.4, 3/3 but
  each repeat under 0.7 points)** [R3, R4].
- **Fine-tuned, 10 % labels: no gain.** 73.9 vs 73.5 (2/3) from SARDet-100K; from FAIR-CSAR the placed model is
  slightly LOWER, 73.9 vs 74.4 (0/3) [R3, R4].
- **Detection: small and only same-archive.** 0.5 to 1.0 mAP points when SSL and detection both use SARDet-100K
  (9 of 9 repeat pairs up, one of them by only +0.06); nothing from FAIR-CSAR [R7]. Detection after SSL on ATRNet-STAR
  is not run. Treat as a supporting observation, not a headline.
- **Breadth on the ATRNet-STAR test (fine-tuned, 1 % labels).** The gain is 3/3 in 25 of 26 condition groups (radar
  band, polarization, look-down angle, viewing direction, background, vehicle size) with SSL on SARDet-100K and in
  23 of 26 with SSL on FAIR-CSAR; no group is 0/3 [R11]. No list of "vehicle types that gain" survives between the
  two archives (`2_where_it_helps.md`, section c), so none should be reported.
- **In proportion.** The rule closes 22 to 26 % (SSL on SARDet-100K) and 17 % (SSL on FAIR-CSAR) of the frozen gap
  between scene-archive SSL and SSL on ATRNet-STAR itself [R6]. It fixes part of the problem, as the title says.
- **Against the other two finders (frozen probe, ATRNet-STAR test, each vs random crops).** DINOSAR map: SSL on
  SARDet-100K 19.9 vs 16.2, 29.3 vs 23.5, 39.6 vs 33.7; SSL on FAIR-CSAR 19.4 vs 17.6, 29.0 vs 25.9, 39.6 vs 36.2
  (3/3 each) [R8]. SARMAE attention: SSL on SARDet-100K 16.5 vs 16.2 (2/3), 24.7 vs 23.5 (3/3), 34.5 vs 33.7 (3/3);
  SSL on FAIR-CSAR 18.7 vs 17.6, 27.2 vs 25.9, 37.7 vs 36.2 (3/3 each) [R10]. Brightness rule vs DINOSAR map
  directly: SSL on SARDet-100K 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each); SSL on FAIR-CSAR 19.8 vs 19.4
  (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) [R9]. So: the free rule equals the published map within about half a
  point (slightly behind from SARDet-100K), and both are clearly ahead of the large model's attention used this way.

## 7. Why it happens (mechanism)

What is supported:

1. **MEASURED. The crops change a lot on scenes and little on chips** [D1, D3] (section 5).
2. **MEASURED. Finders that change the crops the same way give the same gain; a finder that changes them less gives
   less.** The brightness rule and the DINOSAR map find spots differently but end with nearly the same crop contents
   (plain background 7.3 vs 8.3 % on SARDet-100K, 16.4 vs 16.5 % on FAIR-CSAR) and nearly the same scores [D3, R8,
   R9]. SARMAE puts the maximum of 5 spots on 85.9 % of SARDet-100K pictures with only 19.1 % of its spots on a
   labeled object (brightness rule: 41.8 %), leaves 27.3 % plain-background crops, and gains little [D3, D5, R10].
   Over the 9 combinations (3 pools x 3 finders) the drop in plain-background small crops ranks the frozen gain with a
   rank correlation of about +0.87; the rise in object crops ranks it worse (+0.47) [M3]. **INFERRED:** what the
   crops show matters, not which finder made them. Limits: the 9 points are about 5 distinct levels in 3 clusters,
   share controls, and are a correlation.
3. **MEASURED. The frozen models respond more on the vehicle.** ATRNet-STAR test chips (1,000 pictures, boxes cover
   16.99 % of a chip), share of the model's response inside the vehicle box, brightness rule vs random crops: SSL on
   SARDet-100K 27.5 vs 24.4 % (3/3), strongest response inside the box in 69.6 vs 53.1 % of pictures (3/3); SSL on
   FAIR-CSAR 27.7 vs 24.9 % (3/3), 72.2 vs 70.8 % (2/3) [M1].
4. **MEASURED. It is not a "look at the middle" habit.** The vehicle box covers the chip center in only 64.7 % of the
   29,284 test chips, and the fine-tuned gain at 1 % labels (SSL on SARDet-100K) is the same size where it does
   (29.3 vs 26.4, 3/3) and where it does not (20.4 vs 17.5, 3/3) [M5].
5. **MEASURED. Fine-tuning erases the gain because the labeled data re-teaches it: the placed model is a head
   start.** Validation accuracy during fine-tuning, SSL on SARDet-100K, brightness rule vs random crops, mean of 3
   repeats. With 10 % labels: epoch 1 28.7 vs 22.1; epoch 12 66.8 vs 66.5; epoch 30 71.5 vs 72.0; mean lead +3.4
   (epochs 1 to 5), +0.6 (6 to 15), -0.3 (16 to 30). With 1 % labels the lead never closes: +3.1, +4.3, +3.7 [M4].
   **INFERRED:** the fine-tune makes about 330, 930 and 3,090 weight updates at 1 / 3 / 10 % labels [M7]; the lead
   shrinks in step with the number of updates. This also matches published general findings that frozen and
   fine-tuned rankings diverge as labels grow (Newell and Deng 2020; Inkawhich 2025, per `4_literature.md` C4).
6. **MEASURED. When little is wasted there is nothing to gain.** SSL on ATRNet-STAR: 12.3 % plain-background small
   crops to begin with, and no frozen gain (30.7 vs 30.3, 2/3; 43.0 vs 43.1, 1/3; 56.3 vs 56.5, 1/3) [D1, N1].

What is NOT established (say so in the paper):

7. **Fewer empty views, or all views sharing one anchor?** **MEASURED:** the DINO training loss ends much lower with
   placed crops (SSL on SARDet-100K 0.59 vs 0.87; FAIR-CSAR 0.39 vs 1.03; ATRNet-STAR 0.65 vs 1.35) [M6]. Placing
   all 10 crops near the same few spots also makes the views overlap more, which is a second change bundled with
   "fewer empty crops". The present runs cannot separate the two. **SPECULATION** either way until the control in
   section 13 (E6) is run.
8. **"More response on the vehicle" is not sufficient by itself.** **MEASURED:** with SSL on ATRNet-STAR the
   brightness rule raises the response share in the box (34.4 vs 32.9 %, 3/3) with no accuracy gain, and its
   strongest response lands in the box LESS often (79.7 vs 90.8 % of pictures, 0/3) [M2].
9. **Little waste and same-dataset SSL are mixed up.** ATRNet-STAR is the only low-waste pool and the only pool that
   is the test's own dataset. **INFERRED:** "nothing to fix" and "same-dataset SSL already learned the vehicle"
   cannot be told apart with the present runs.
10. **Why the chip tests do not benefit** is open. **SPECULATION** (best current reading, `3_why.md` H2): those tests
    can be solved partly from surroundings and sensor signature, which object-focused features carry slightly less of.
11. **A BatchNorm statistics effect on the frozen number is not excluded.** The frozen probe uses the averages stored
    during SSL. **INFERRED** against it being the main cause: during fine-tuning those averages are replaced within
    the first epoch and the placed model still leads after epoch 1 (28.7 vs 22.1 at 10 % labels) [M4]. Not tested
    directly (E2).

## 8. Where it applies and where it does not

Applies (**MEASURED**):

- SSL images are scenes or large tiles with many empty regions (two independent archives), the test is fine-grained
  vehicle recognition on ATRNet-STAR, and either the backbone stays frozen (any label amount tested) or it is
  fine-tuned with about 1 % labels (3 % from SARDet-100K) [R1 to R4].
- Same-archive detection on SARDet-100K, by 0.5 to 1.0 mAP points [R7].

Does not apply (**MEASURED**):

- **SSL on ATRNet-STAR chips.** Frozen: 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3) [N1]. Fine-tuned:
  35.7 vs 34.7 (3/3) at 1 %, 56.5 vs 56.7 (1/3) at 3 %, 77.4 vs 77.8 (0/3) at 10 % [N2]. About one point at 1 % labels
  fine-tuned, not clear of noise, then slightly negative.
- **SARDet-100K chip test (6 classes).** SSL on SARDet-100K, frozen: 78.1 vs 78.3 (1/3), 87.1 vs 87.7 (1/3),
  92.3 vs 92.8 (0/3); fine-tuned: 83.3 vs 82.8 (2/3), 92.2 vs 92.6 (0/3), 97.1 vs 97.1 (2/3) [N4].
- **FAIR-CSAR chip test (22 classes, mean per-class accuracy).** SSL on SARDet-100K, frozen: 24.0 vs 24.4 (1/3),
  26.6 vs 26.8 (2/3), 34.0 vs 33.7 (2/3); fine-tuned: 27.1 vs 26.9, 32.7 vs 32.6, 42.4 vs 42.3 (2/3 each) [N5].
- **A small cost in places.** Frozen probe with SSL on FAIR-CSAR: SARDet-100K chip test 84.0 vs 85.7 (0/3) at 3 % and
  90.2 vs 91.4 (0/3) at 10 %; FAIR-CSAR chip test 32.5 vs 34.4 (0/3) at 10 % [N6]. Fine-tuned ATRNet-STAR test at 10 %
  labels: 73.9 vs 74.4 (0/3) from FAIR-CSAR and 77.4 vs 77.8 (0/3) from ATRNet-STAR [N7]. Over the 18 chip-test
  comparisons of the brightness rule, frozen: none is 3/3 higher and 4 are 0/3 [N8].
- **Fine-tuning with 10 % labels, anywhere** [R3, R4, N7].
- **Detection across archives** (SSL on FAIR-CSAR, detection on SARDet-100K) [R7].
- **The large model's attention as a finder on chips is harmful.** SSL on ATRNet-STAR, SARMAE vs random crops:
  frozen 29.7 vs 30.3, 41.9 vs 43.1, 54.7 vs 56.5 (0/3 each); fine-tuned 33.2 vs 34.7 (0/3) at 1 % [N3].

One lead that is NOT a result (**MEASURED**, post hoc second metric): on the FAIR-CSAR chip test, fine-tuned, SSL on
SARDet-100K, overall accuracy (instead of mean per-class accuracy) is higher with the brightness rule: 46.1 vs 44.5
(2/3), 53.5 vs 51.1 (3/3), 62.2 vs 60.9 (3/3) [N9]. The frozen probe shows no such gain. Do not claim it.

Failed predictions (**MEASURED**, written before the results): P1b (the "more object crops" measure predicted a gain
between 1.8 and 2.8 points for SSL on ATRNet-STAR; measured 1.0), P3 (SARMAE on ATRNet-STAR predicted between -1.0 and
+1.0; measured 33.2 vs 34.7, a difference of -1.5), P5 (inside SARDet-100K, sources with the biggest drop in empty
crops were predicted to gain more on the chip test; measured 95.6 vs 94.8 for big-drop sources against 91.4 vs 90.4
for small-drop sources, so not larger) [P1b, P3, P5]. P5 was the only direct test of "more waste removed, more gain"
inside one dataset, and it failed.

## 9. What is new, what is old, what is an addition to existing work

Based on `4_literature.md` (that agent opened the pages; I re-fetched only the DINOSAR results page today).

Old (do not claim):

- Content-placed DINO crops improve frozen SAR features on ATRNet-STAR: published by DINOSAR (Tang et al. 2026),
  frozen only [L1].
- Moving crop positions toward objects while keeping the size sampling: ContrastiveCrop (Peng et al., CVPR 2022), on
  optical object-centered data.
- Bigger gains on scene data than on object-centered data: Mishra et al. (TMLR 2022); Purushwalkam and Gupta (2020).
- Frozen-feature gains that shrink or vanish after fine-tuning with more labels: Newell and Deng (CVPR 2020),
  He et al. (MAE), Inkawhich (2025) for SAR.
- Small networks are sensitive to how small crops are handled: SSLight (Tan et al., ICLR 2023).

New, as far as the literature agent could find (searches of 2026-12-07; **INFERRED**, a search cannot prove absence):

1. A measured count of what DINO's random crops show on SAR archives, per dataset and per crop type [D1].
2. A position-only test on SAR: same sizes, counts and compute, scene-only SSL pools, test on another dataset.
3. The same models scored frozen AND fine-tuned at three label amounts, showing where the crop gain survives
   fine-tuning (1 % labels) and where it does not (10 %), with the learning curves that explain it [R1 to R4, M4].
4. Three spot finders under one rule: a free brightness rule equals the published content map and beats a large SAR
   model's attention [R8, R9, R10].
5. The boundaries: no gain from a chip pool, none on two chip tests, small costs listed [N1 to N8].
6. All of it on a compact CNN (MobileNetV2). **INFERRED:** "compact" is the setting of the study, not a tested
   variable; we have one backbone.

Addition to existing work (the accurate framing): an independent, more tightly controlled confirmation of DINOSAR's
frozen result on a compact CNN, extended with a simpler finder, a fine-tuned evaluation, a second scene archive, and
the map of where it stops working.

## 10. Other aspects tested (controls, predictions, cleanliness)

- **Control by design (MEASURED).** Random crops are both baseline and control; crop sizes and counts are identical
  and tested [FX1]; same steps and cost [FX2].
- **Two more finders under the same spot rule** (DINOSAR map, SARMAE attention) [R8, R10].
- **Three SSL pools** (two scene archives, one chip pool) and **four tests** (three classification tests, one
  detection test), **two evaluation modes**, **three label amounts**, **3 repeats** that change the labeled images and
  the SSL seed together.
- **Predictions written before the results** (committed 2026-12-04, before the SSL-on-ATRNet-STAR, detection and
  model-response results). Held: P1 (35.7 vs 34.7, difference 1.0, below 1.8), P2 (DINOSAR map 35.7 vs 34.7,
  below 2.5), P4 (detection 18.1 vs 17.6, at least as high), P6a (share of response inside labeled boxes on
  SARDet-100K test scenes 5.4 vs 4.9 %, 3/3), P6b (object vs empty crop told apart from frozen features 89.0 vs
  88.7 %, 2/3, "at least as well") [P1, P2, P4, P6]. Failed: P1b, P3, P5 (section 8). **INFERRED:** P1, P2, P4 and
  P6b were easy to pass; the frozen linear-probe gain, now the headline, was NOT among the predictions. Wording for
  the paper: "pre-specified predictions for the boundary experiments, 5 held and 3 failed", never "pre-registered
  study".
- **Cleanliness (MEASURED).** `CropPlacement/outputs/verify/report.md`: 36 of 36 SSL runs finished, every listed check
  passed with 0 failures (same settings except crop positions in 36 of 36; trained with the measured spot file in 27
  of 27; best epoch picked on validation only and the right SSL model loaded in 396 of 396 fine-tunes). The ledger
  agent rebuilt 432 fine-tuned scores from the raw run folders (largest difference to the tracker 0.005 points) and
  matched the backbone fingerprint of all 351 frozen-probe entries [C1].
- **Probe sanity (MEASURED).** Same labeled images, validation and test sets as the fine-tunes; classifier strength
  chosen on validation; the validation set shows the same gap [R12].

## 11. Why it matters

- **INFERRED, practical.** For someone preparing a compact SAR model from a public scene archive, the rule is free
  (no labels, no extra model, no extra training time [FX2]) and never needs the 1.36 GB model that the attention
  finder needs [FX3]. It gives better frozen features for vehicle recognition and a better start when labels are
  about 1 %. With 10 % labels and full fine-tuning it gives nothing, and the paper should say so plainly; that saves
  readers from expecting a gain they will not get.
- **INFERRED, scientific.** It turns a vague statement ("random crops may miss the target") into a number per
  archive, isolates position from crop size for the first time on SAR, and shows that the simplest rule is enough,
  which agrees with the optical finding that coarse object cues suffice (`4_literature.md`, C3).
- **INFERRED, honest scale.** Frozen accuracy is low in absolute terms: the best frozen scene-archive model reaches
  39.6 at 10 % labels, while plain fine-tuning with no SSL reaches 72.0 [M8]. The frozen probe is a measurement of
  what SSL put into the features, not the recommended way to deploy.

## 12. Weak points a reviewer will hit, with the best defense

1. **One target test.** The whole positive result is ATRNet-STAR. Defense: two independent scene archives, 6 of 6
   SSL-model pairs, 25 of 26 condition groups. For generality: **no defense yet** (E4).
2. **Not better than DINOSAR, and the frozen direction is published.** Defense: we do not claim a better finder; we
   claim the position-only control, the simpler rule, the fine-tuned evaluation, the boundaries, the compact model.
   A reviewer who wants a new method will still call it incremental. Note also: our "DINOSAR map" is its content map
   under our spot rule, not its full crop sampler.
3. **The gain vanishes after fine-tuning with 10 % labels, and frozen accuracy is low** (39.1 frozen vs 73.9
   fine-tuned for the same model [M8]). Defense: the 1 % label fine-tuned gain (26.1 vs 23.3; 25.9 vs 24.1), the
   learning-curve explanation, and the frozen probe presented as a measurement. Whether a gentler fine-tune keeps
   the gain: **no defense yet** (E5).
4. **The frozen headline was chosen after the fine-tuned result looked small.** Defense: say it openly; the probe
   used validation for its one setting and the validation set shows the same gap; 18 of 18 paired differences are
   positive. It remains post hoc.
5. **Three repeats, shared controls, fine-tune seed fixed at 0.** Defense: frozen differences are about 4 to 10 times
   the repeat noise [R5]; 6 independent pairs. For the fine-tuned and detection effects under 2 points:
   **no defense yet** beyond 3/3 (E7).
6. **Mechanism not isolated** (fewer empty views vs shared anchor; BatchNorm averages). Defense: indirect only
   (section 7, points 7 and 11). **No defense yet** (E2, E6).
7. **ATRNet-STAR rewards background.** The literature note cites Shaya (arXiv 2611.21827) reporting high accuracy on
   this test with the vehicle removed. Is our gain on the vehicle? Defense: the placed models respond more inside the
   vehicle box (27.5 vs 24.4 %) and off-center vehicles gain the same [M1, M5]. A direct vehicle-only and
   background-only test: **no defense yet** (E3).
8. **Two chip tests show nothing or a small cost, and we cannot say why.** Defense: reported as a boundary; those
   tests are noisier. Explanation: **no defense yet** (E3).
9. **The waste measure and the fix use the same kind of signal.** "Plain background" is defined with a brightness
   test, and the rule moves crops to bright places, so part of the drop is true by construction (my point,
   **INFERRED**). Defense: the label-only categories move too on SARDet-100K (object in center 4.5 to 15.5 %, whole
   object 28.5 to 55.8 %), and the DINOSAR gradient map, which is not a brightness map, gives the same drop (40.7 to
   8.3 %) [D2, D3]. On FAIR-CSAR the labels are too incomplete to make this defense [D4].
10. **"Compact" is not tested.** One backbone, no larger model through the same pipeline, no CPU latency or memory
    table (`5_history.md`, Q4). **No defense yet** (E8).
11. **The test set steered the project since October.** Defense: the predictions for the boundary experiments;
    model selection inside each run uses validation only. Partial.
12. **Pools differ in size, passes and picture size.** Defense: every claim is a within-pool comparison of crop
    positions; we make no claim that one archive is better than the other.
13. **The SARMAE comparison is one way of using SARMAE** (last-block attention through our 5-spot rule; its own
    pretraining data include SARDet-100K per `5_history.md`). Defense: restrict the sentence to "attention from this
    model, used this way".
14. **The no-SSL references for the chip tests and detection are November runs.** Affects only "SSL vs no SSL" on
    those tests, not any brightness-vs-random comparison (`1_ledger.md`, section 2).

## 13. Optional small experiments that would strengthen it

Costs: one SSL run takes 7.0 to 7.8 GPU-hours [FX2]; one ATRNet-STAR fine-tune takes 1.6 / 2.7 / 7.5 minutes at
1 / 3 / 10 % labels [K2]. CPU-hour figures are the first team's estimates (**SPECULATION** on cost). None is run.
Experiments E1 to E4 need the 36 backbone files on the PC or a short cluster job; none trains a backbone.

| # | Experiment | What it tests | Rough cost | Result that helps | Result that hurts |
|---|---|---|---|---|---|
| E1 | Rerun the frozen probe saving per-picture predictions, the full classifier-strength grid, and a nearest-neighbor score | Robustness of the headline; lets the frozen gain be split by condition; nearest-neighbor matches DINOSAR's table | One probe rerun, no training | Gap holds at every setting and with nearest neighbor | Gap depends on the classifier setting |
| E2 | Recompute BatchNorm averages on unlabeled ATRNet-STAR chips for both models, then probe | Weak point 6 (statistics match vs better filters) | About 1 CPU hour | Gap stays | Gap shrinks a lot: the frozen claim weakens to "partly a statistics effect" |
| E3 | Frozen probe on edited ATRNet-STAR chips: vehicle kept and background filled; background kept and vehicle filled. Same on SARDet-100K chips | Weak points 7 and 8 | A few CPU hours | Lead survives with background filled and vanishes with the vehicle filled; chip tests solvable from background | Lead lives in the background |
| E4 | Frozen probe (and 1 % fine-tune) on a second fine-grained target set, for example MSTAR if on disk, or ATRNet-STAR's other official test settings | Weak point 1, the largest | A few CPU hours for the probe; fine-tunes are minutes each | Same sign from both archives: the claim becomes "scene archive to vehicle recognition" on two targets | No gain: the claim stays "on ATRNet-STAR" and the venue stays low |
| E5 | Fine-tune at 10 % labels with a much lower backbone learning rate, or train the classifier first and then fine-tune (brightness and random, 2 archives, 3 repeats) | Weak point 3: is the washout a property of the fine-tune recipe? | 12 short fine-tunes, about 3 GPU-hours with a small sweep (`5_history.md`) | Gain kept at 10 %: the fix becomes a practical recipe | Still washed out: confirms the boundary, no harm |
| E6 | One archive (SARDet-100K), 3 repeats each: (a) random crops but redraw a small crop with no bright spot (no anchoring); (b) crops placed AWAY from spots | Weak point 6: "fewer empty views" vs "shared anchor"; gives a real dose-response | About 21 to 23 GPU-hours per variant | (a) matches the brightness rule and (b) falls below plain DINO: waste is the cause | (a) stays at plain DINO: the mechanism is the shared anchor, and the title "wasted crops" must change |
| E7 | Two more SSL seeds for random crops and the brightness rule on one scene archive, or extra fine-tune seeds on existing models | Weak point 5 | About 28 to 31 GPU-hours for 4 SSL runs; fine-tune seeds under 10 GPU-hours (`5_history.md`) | Same effect sizes | Fine-tuned 3 % and detection effects fade |
| E8 | One public large SAR model scored frozen on our label sets, plus a CPU latency and size table for MobileNetV2 vs that model | Weak point 10 | A few GPU-hours plus about a day of code (`5_history.md`) | Compact model with placed crops is within reach at a fraction of the cost | Large model far ahead: "compact" becomes a constraint only |

Order I would run them in: E2, E1, E3, E4 (all cheap, and E4 decides the venue), then E5, then E6.

## 14. Honest verdict

- **Today, with no new experiment (INFERRED).** A 4-page IGARSS paper is supported: measured crop waste,
  position-only fix, frozen and fine-tuned tables, three finders, boundaries. An IEEE GRSL letter is borderline:
  the content fits, but a GRSL reviewer will likely ask for a second target or the vehicle-only check and for a
  large-model reference. (The literature note lists an IGARSS 2027 submission date around 10 or 11 January 2027
  from third-party sites; not verified.)
- **As a method paper specifically, the lens is weak above that level.** The rule does not beat the published map,
  the fine-tuned gain is gone at 10 % labels, and there is one target test. IEEE TGRS or JSTARS is not supported
  today. A main-track vision or machine-learning venue is not supported.
- **What would raise it.** To a solid GRSL letter: E1 to E4 with helpful outcomes (all CPU-level). To TGRS or
  JSTARS: in addition E5 keeping the gain at 10 % labels (turns it into a recipe), E6 pinning the cause, E8 and a
  second backbone or SSL method, more repeats. Even then it is better presented as a controlled study with a
  minimal recipe than as "a new method".
- **Fallback if E4 fails (no gain on a second target):** a short paper titled around the measurement and the
  negative results: how much published DINO wastes on SAR scene archives, that fixing it changes frozen features on
  one vehicle benchmark, and that fine-tuning erases it. That is still an honest IGARSS paper.

---

## CLAIMS TABLE

Sources: FP = `CropPlacement/outputs/frozen_probe/frozen_probe.csv`; CL = `tracker/data/classification.json`;
CH = `tracker/data/chips.json`; FC = `tracker/data/fair_chips.json`; DT = `tracker/data/detection.json`;
ME = `CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.json`; LK = `CropPlacement/outputs/analysis/looks_per_model.csv`;
VC = my script `research_notes/Paper case 2026-12-07/scratch/story_A_fix/verify_claims.py` (recomputes the entry
from the named file). All scores: mean of 3 repeats; settings are MobileNetV2 from ImageNet, published DINO.

| Id | Exact statement | Numbers (first vs second, x/3) | Setting | Source |
|---|---|---|---|---|
| B1 | Plain DINO from SARDet-100K beats no SSL | 23.3 vs 20.7 (3/3); 46.6 vs 43.2 (3/3); 73.5 vs 72.0 (3/3) | ATRNet-STAR test, fine-tuned, 1 / 3 / 10 % labels, random crops vs ImageNet start | CL, VC |
| B2 | Plain DINO from FAIR-CSAR beats no SSL | 24.1 vs 20.7 (3/3); 47.4 vs 43.2 (3/3); 74.4 vs 72.0 (3/3) | same, SSL on FAIR-CSAR | CL, VC |
| B3 | Same, frozen probe | SSL on SARDet-100K 16.2 vs 10.1; 23.5 vs 13.9; 33.7 vs 19.2. SSL on FAIR-CSAR 17.6 vs 10.1; 25.9 vs 13.9; 36.2 vs 19.2 (3/3 each) | ATRNet-STAR test, frozen probe, 1 / 3 / 10 % labels, random crops vs ImageNet start | FP, VC |
| B4 | SSL on ATRNet-STAR itself is far ahead | frozen 30.3 / 43.1 / 56.5 vs no SSL 10.1 / 13.9 / 19.2 (3/3 each); fine-tuned 34.7 / 56.7 / 77.8 vs 20.7 / 43.2 / 72.0 (3/3 each) | ATRNet-STAR test, random crops, SSL on ATRNet-STAR | FP, CL, VC |
| D1 | Plain-background share of crops with random crops | small crops: SARDet-100K 40.7 %, FAIR-CSAR 34.7 %, ATRNet-STAR 12.3 % (quoted in the text as "35 to 41 %" on scenes and "12 %" on chips; 40.7 / 12.3 = 3.3 and 34.7 / 12.3 = 2.8, quoted as "about three times"); large crops: 8.4 %, 19.1 %, 0.1 % | exact training crops, seed 0, first epoch, every picture of the pool (ATRNet-STAR: split-1 pool, 65,387 chips) | ME, VC |
| D2 | Object shares of small crops on SARDet-100K, random vs brightness rule | object in center 4.5 % vs 15.5 %; whole object off-center 28.5 % vs 55.8 % | same | ME, VC |
| D3 | Plain-background small crops after placement | brightness rule 7.3 / 16.4 / 3.8 %; DINOSAR map 8.3 / 16.5 / 6.5 %; SARMAE 27.3 / 29.7 / 11.6 % (SARDet-100K / FAIR-CSAR / ATRNet-STAR) | same | ME, VC |
| D4 | FAIR-CSAR labels are incomplete | 12,737 of 19,036 tiles have no labeled object | FAIR-CSAR SSL pool | ME, VC |
| D5 | Spot statistics | pictures with no brightness spot: 11.1 % (SARDet-100K), 16.7 % (FAIR-CSAR), 7.5 % (ATRNet-STAR); spots on a labeled object, SARDet-100K: brightness rule 41.8 %, SARMAE 19.1 %; SARMAE gives 5 spots on 85.9 % of SARDet-100K pictures | spot files of each pool | ME, VC |
| FX0 | The recipe and the rule | published DINO: 2 large crops of 40 to 100 % of the picture's area, 8 small crops of 5 to 40 %; rule: top 2 % brightest regions, stand-out of at least 3 standard deviations from a surrounding ring, at most 5 spots per picture, spot placed in the middle part of the crop, no labels read | all 36 SSL runs | `CropPlacement/README.md` |
| FX1 | Crop sizes and counts identical to published DINO | crop code equals torchvision's in tests with 200,000 draws per picture shape; placement leaves the size distribution unchanged; all tests pass | `CropPlacement/tests.py` | `CropPlacement/outputs/tests_report.json`, `CropPlacement/README.md` |
| FX2 | Same SSL cost for every placement | wall time 418 to 467 minutes (7.0 to 7.8 hours) over all 36 runs; peak GPU memory 9.19 GB in all 36 | SSL runs, A100 | `CropPlacement/outputs/ssl/*/run_info.json`, VC |
| FX3 | Cost of the SARMAE finder | model file 1.36 GB; 16,271 s to map the SARDet-100K pool | PC GPU, per the handoff log (background record) | `claude_log.md` lines 1097 and 1284 |
| R1 | Brightness rule vs random crops, SSL on SARDet-100K, frozen | 19.3 vs 16.2 (3/3; +3.30, +3.15, +2.81); 28.6 vs 23.5 (3/3; +5.32, +4.73, +5.20); 39.1 vs 33.7 (3/3; +5.13, +5.78, +5.33) | ATRNet-STAR test, frozen probe, 1 / 3 / 10 % labels | FP, VC |
| R2 | Same, SSL on FAIR-CSAR | 19.8 vs 17.6 (3/3; +2.01, +2.50, +2.14); 28.9 vs 25.9 (3/3; +2.24, +2.87, +3.85); 39.5 vs 36.2 (3/3; +3.36, +3.00, +3.76) | same | FP, VC |
| R3 | Brightness rule vs random crops, SSL on SARDet-100K, fine-tuned | 26.1 vs 23.3 (3/3; +4.04, +1.78, +2.76); 48.7 vs 46.6 (3/3; +3.58, +1.43, +1.49); 73.9 vs 73.5 (2/3; +1.13, +0.15, -0.03) | ATRNet-STAR test, fine-tuned, 1 / 3 / 10 % labels | CL, VC |
| R4 | Same, SSL on FAIR-CSAR | 25.9 vs 24.1 (3/3; +1.53, +1.78, +2.20); 47.8 vs 47.4 (3/3; +0.66, +0.45, +0.09, each under 0.7); 73.9 vs 74.4 (0/3; -0.46, -0.62, -0.40) | same | CL, VC |
| R5 | Strength of the pooled evidence | 18 of 18 frozen paired differences positive, +2.01 to +5.78; repeat noise of one paired difference 0.51 to 0.57 points (frozen, ATRNet-STAR test; quoted as "about 0.5 to 0.6"; 2.01 / 0.51 = 3.9 and 5.78 / 0.57 = 10.1, quoted as "about 4 to 10 times the noise"); 6 of 6 SSL-model pairs higher, mean +3.7 frozen and +1.2 fine-tuned; exact two-sided sign test for 6 of 6: p = 0.031 | ATRNet-STAR test, both scene archives, brightness rule vs random crops; pair = one repeat of one archive, averaged over label amounts | FP, CL, VC; noise and p from `1_ledger.md` section 5 |
| R0 | Ranges used in the one-sentence claim and summaries (differences of the rounded means of R1 to R4 and R7) | frozen: 3.1, 5.1, 5.4 (SSL on SARDet-100K) and 2.2, 3.0, 3.3 (SSL on FAIR-CSAR), quoted as "2 to 5 points"; fine-tuned 1 % labels: 2.8 and 1.8, quoted as "2 to 3 points"; detection with SSL on SARDet-100K: 0.5, 0.5, 1.0 mAP points, quoted as "0.5 to 1.0" | as in R1 to R4, R7 | arithmetic on R1 to R4, R7 |
| R6 | Share of the frozen gap to SSL on ATRNet-STAR (random crops) closed by the brightness rule | SSL on SARDet-100K 22 / 26 / 24 %; SSL on FAIR-CSAR 17 / 17 / 17 % | ATRNet-STAR test, frozen probe, 1 / 3 / 10 % labels | FP, VC |
| R7 | Detection, brightness rule vs random crops | SSL on SARDet-100K 18.1 vs 17.6 (3/3; +0.06, +0.56, +0.59); 23.3 vs 22.8 (3/3); 30.3 vs 29.3 (3/3). SSL on FAIR-CSAR 17.3 vs 17.2 (1/3); 22.4 vs 22.7 (0/3); 30.2 vs 30.0 (3/3) | SARDet-100K detection, mAP x 100, fine-tuned, 1 / 3 / 10 % labels | DT, VC |
| R8 | DINOSAR map vs random crops, frozen | SSL on SARDet-100K 19.9 vs 16.2; 29.3 vs 23.5; 39.6 vs 33.7. SSL on FAIR-CSAR 19.4 vs 17.6; 29.0 vs 25.9; 39.6 vs 36.2 (3/3 each) | ATRNet-STAR test, frozen probe | FP, VC |
| R9 | Brightness rule vs DINOSAR map, frozen | SSL on SARDet-100K 19.3 vs 19.9 (0/3); 28.6 vs 29.3 (0/3); 39.1 vs 39.6 (0/3). SSL on FAIR-CSAR 19.8 vs 19.4 (2/3); 28.9 vs 29.0 (1/3); 39.5 vs 39.6 (2/3) | ATRNet-STAR test, frozen probe | FP, VC |
| R10 | SARMAE vs random crops, frozen | SSL on SARDet-100K 16.5 vs 16.2 (2/3); 24.7 vs 23.5 (3/3); 34.5 vs 33.7 (3/3). SSL on FAIR-CSAR 18.7 vs 17.6; 27.2 vs 25.9; 37.7 vs 36.2 (3/3 each) | ATRNet-STAR test, frozen probe | FP, VC |
| R11 | Breadth over imaging conditions | 3/3 higher in 25 of 26 condition groups (SSL on SARDet-100K) and 23 of 26 (SSL on FAIR-CSAR); none 0/3 | ATRNet-STAR test, fine-tuned, 1 % labels, brightness rule vs random crops | `CropPlacement/outputs/analysis/situations.json` via `scratch/where/situ.py` (`2_where_it_helps.md`, section c) |
| R12 | The validation set shows the same frozen gap | 37.5 vs 33.5 (3/3) | ATRNet-STAR validation (800 chips), frozen probe, SSL on FAIR-CSAR, 10 % labels, brightness rule vs random crops | FP, VC |
| N1 | No frozen gain with SSL on ATRNet-STAR | 30.7 vs 30.3 (2/3); 43.0 vs 43.1 (1/3); 56.3 vs 56.5 (1/3) | ATRNet-STAR test, frozen probe, brightness rule vs random crops | FP, VC |
| N2 | Fine-tuned, SSL on ATRNet-STAR | 35.7 vs 34.7 (3/3; +0.61, +0.84, +1.56); 56.5 vs 56.7 (1/3); 77.4 vs 77.8 (0/3) | ATRNet-STAR test, fine-tuned, brightness rule vs random crops | CL, VC |
| N3 | SARMAE placement hurts with SSL on ATRNet-STAR | frozen 29.7 vs 30.3; 41.9 vs 43.1; 54.7 vs 56.5 (0/3 each); fine-tuned 1 % labels 33.2 vs 34.7 (0/3) | ATRNet-STAR test, SARMAE vs random crops | FP, CL, VC |
| N4 | SARDet-100K chip test, SSL on SARDet-100K | frozen 78.1 vs 78.3 (1/3); 87.1 vs 87.7 (1/3); 92.3 vs 92.8 (0/3). Fine-tuned 83.3 vs 82.8 (2/3); 92.2 vs 92.6 (0/3); 97.1 vs 97.1 (2/3) | mean per-class accuracy, brightness rule vs random crops, 1 / 3 / 10 % labels | FP, CH, VC |
| N5 | FAIR-CSAR chip test, SSL on SARDet-100K | frozen 24.0 vs 24.4 (1/3); 26.6 vs 26.8 (2/3); 34.0 vs 33.7 (2/3). Fine-tuned 27.1 vs 26.9; 32.7 vs 32.6; 42.4 vs 42.3 (2/3 each) | mean per-class accuracy, brightness rule vs random crops | FP, FC, VC |
| N6 | Small frozen costs with SSL on FAIR-CSAR | SARDet-100K chip test 84.0 vs 85.7 (0/3) at 3 %, 90.2 vs 91.4 (0/3) at 10 %; FAIR-CSAR chip test 32.5 vs 34.4 (0/3) at 10 % | frozen probe, mean per-class accuracy, brightness rule vs random crops | FP, VC |
| N7 | Slightly lower after fine-tuning with 10 % labels | 73.9 vs 74.4 (0/3) SSL on FAIR-CSAR; 77.4 vs 77.8 (0/3) SSL on ATRNet-STAR | ATRNet-STAR test, fine-tuned, brightness rule vs random crops | CL, VC |
| N8 | Chip-test tally, frozen | of 18 comparisons (2 chip tests x 3 pools x 3 label amounts): 0 are 3/3 higher, 4 are 0/3 | brightness rule vs random crops, frozen probe | FP (`2_where_it_helps.md` tally; the 4 are visible in VC output) |
| N9 | Post hoc second metric (a lead, not a result) | 46.1 vs 44.5 (2/3); 53.5 vs 51.1 (3/3); 62.2 vs 60.9 (3/3) | FAIR-CSAR chip test, overall accuracy, fine-tuned, SSL on SARDet-100K, brightness rule vs random crops | FC (field `overall`), VC |
| M1 | Placed models respond more on the vehicle | share of response in the box: 27.5 vs 24.4 % (3/3) SSL on SARDet-100K, 27.7 vs 24.9 % (3/3) SSL on FAIR-CSAR; strongest response in the box: 69.6 vs 53.1 % of pictures (3/3), 72.2 vs 70.8 % (2/3); boxes cover 16.99 % of a chip | 1,000 ATRNet-STAR test chips, frozen models, brightness rule vs random crops | LK, VC |
| M2 | More response in the box without a gain | share in box 34.4 vs 32.9 % (3/3); strongest response in box 79.7 vs 90.8 % (0/3) | same chips, SSL on ATRNet-STAR, brightness rule vs random crops | LK, VC |
| M3 | Rank agreement between crop change and frozen gain | drop in plain-background small crops: about +0.87 (the ledger computes 0.88); rise in object crops: +0.47 | 9 combinations (3 pools x 3 finders), ATRNet-STAR test, frozen probe; descriptive, points not independent | `2_where_it_helps.md` section a (`scratch/where/dose.py`), `1_ledger.md` section 8a |
| M4 | Head start during fine-tuning | 10 % labels: epoch 1 28.7 vs 22.1; epoch 12 66.8 vs 66.5; epoch 30 71.5 vs 72.0; mean lead +3.4 (epochs 1 to 5), +0.6 (6 to 15), -0.3 (16 to 30). 1 % labels: mean lead +3.1, +4.3, +3.7 | validation accuracy (800 chips) by epoch, ATRNet-STAR fine-tunes, SSL on SARDet-100K, brightness rule vs random crops, mean of 3 repeats | CL (field `val_curve`), VC |
| M5 | Not a center habit | vehicle box covers the chip center in 64.7 % of 29,284 test chips; gain where it does 29.3 vs 26.4 (3/3), where it does not 20.4 vs 17.5 (3/3) | ATRNet-STAR test, fine-tuned, 1 % labels, SSL on SARDet-100K, brightness rule vs random crops | ATRNet-STAR test `.xml` boxes and `eval_test/predictions.csv` via `scratch/why/t8_offset.py` (I re-ran it) |
| M6 | DINO loss ends lower with placed crops | 0.59 vs 0.87 (SARDet-100K); 0.39 vs 1.03 (FAIR-CSAR); 0.65 vs 1.35 (ATRNet-STAR) | final-epoch SSL loss, brightness rule vs random crops, mean of 3 repeats | `CropPlacement/outputs/ssl/*/history.csv`, VC |
| M7 | Number of fine-tune weight updates | about 330 / 930 / 3,090 at 1 / 3 / 10 % labels (652 / 1,961 / 6,542 labeled images, batch 64, 30 epochs) | ATRNet-STAR fine-tunes | FP (column `n_train`), `SARDet_to_ATR/config_finetune.json` as read by `3_why.md` H7 |
| M8 | Frozen scores are low next to fine-tuning | best frozen scene-archive model 39.6 vs no SSL fine-tuned 72.0; same model 39.1 frozen vs 73.9 fine-tuned | ATRNet-STAR test, 10 % labels; DINOSAR map from either archive (39.6); brightness rule from SARDet-100K (39.1, 73.9) | FP, CL, VC |
| P1 | Prediction P1 held | 35.7 vs 34.7 (3/3), difference 1.0, predicted below 1.8 | ATRNet-STAR test, fine-tuned, 1 % labels, SSL on ATRNet-STAR, brightness rule vs random crops | `CropPlacement/PREDICTIONS_2026-12-04.md`, CL, VC |
| P1b | Prediction P1b failed | same numbers; predicted between 1.8 and 2.8 | same | `CropPlacement/PREDICTIONS_2026-12-04_note2.md`, CL |
| P2 | Prediction P2 held | DINOSAR map 35.7 vs 34.7 (3/3), predicted below 2.5 | same setting, DINOSAR map vs random crops | PREDICTIONS file, CL, VC |
| P3 | Prediction P3 failed | 33.2 vs 34.7 (0/3), difference -1.5, predicted between -1.0 and +1.0 | same setting, SARMAE vs random crops | PREDICTIONS file, CL, VC |
| P4 | Prediction P4 held | 18.1 vs 17.6 (3/3), predicted at least as high | SARDet-100K detection, SSL on SARDet-100K, 1 % labels | PREDICTIONS file, DT, VC |
| P5 | Prediction P5 failed | big-drop sources 95.6 vs 94.8 (3/3); small-drop sources 91.4 vs 90.4 (2/3); predicted a larger gain for big-drop sources | SARDet-100K chip test, fine-tuned, 1 % labels, SSL on SARDet-100K, share of the group's chips classified right | `CropPlacement/PREDICTIONS_2026-12-04_note3.md`; `1_ledger.md` section 6 |
| P6 | Predictions P6a and P6b held | P6a: 5.4 vs 4.9 % (3/3); P6b: 89.0 vs 88.7 % (2/3) | SARDet-100K test scenes, frozen models, SSL on SARDet-100K, brightness rule vs random crops | LK, `CropPlacement/outputs/analysis/looks.md`, VC (P6a) |
| C1 | Cleanliness | 36 of 36 SSL runs; 0 failed checks; 396 of 396 fine-tunes pass each test check; 27 of 27 placed runs used the measured spot file; 432 fine-tuned scores rebuilt from raw runs, largest difference 0.005 points; 351 frozen entries fingerprint-matched | clean runs | `CropPlacement/outputs/verify/report.md`; `1_ledger.md` section 2 |
| K2 | Fine-tune time | 1.6 / 2.7 / 7.5 minutes per ATRNet-STAR fine-tune at 1 / 3 / 10 % labels | A100 | `tracker/data/classification.json` (field `train_minutes`) as summarized in `5_history.md` section d |
| L1 | DINOSAR's own crop ablation (published, not ours) | k-NN (k = 1) 11.78 with random crops vs 19.76 with content-aware crops; linear probe 19.87 vs 22.84; frozen only; trained on about 7 million tiles (7,047,666 per `4_literature.md`) | ViT-S/16, 5 epochs, ATRNet-STAR 40 classes, mean of 3 runs | DINOSAR repository `docs/results.md` (fetched 2026-12-07 through a page-summarizing tool; recheck wording before citing) |
| L2 | Background items quoted from the other notes, not rechecked by me | sponsors' request of 2026-11-13 (SSL on SARDet-100K, then test on ATRNet-STAR); predictions committed 2026-12-04, frozen-probe results committed 2026-12-07; Shaya, arXiv 2611.21827; IGARSS 2027 submission around 10 or 11 January 2027 (third-party listing, unverified); publication years of the cited optical papers (2020 to 2023) and of Inkawhich (2025) | background | `5_history.md` section b; `4_literature.md` sections 3 (C7) and 5 |
| E-cost | Cost figures in section 13 | 21 to 23 GPU-hours = 3 runs x 7.0 to 7.8 hours; 28 to 31 GPU-hours = 4 runs x 7.0 to 7.8 hours; "about 3 GPU-hours" and "under 10 GPU-hours" are estimates from `5_history.md` section d; CPU-hour figures are estimates from `3_why.md` section 8 | not run | arithmetic on FX2; `5_history.md`; `3_why.md` |

Literature statements without numbers (ContrastiveCrop, Object-Aware Cropping, Purushwalkam and Gupta, Van Gansbeke
et al., Newell and Deng, MAE, Inkawhich, SSLight, Shaya) are taken from `4_literature.md`; I did not reopen those
pages. Several are dated 2026 and should be rechecked before citing.

## Doubts I want the coordinator to see

1. The lens "method paper" is the weakest framing of this evidence: the fix equals, and from SARDet-100K is
   slightly behind, the published DINOSAR map [R9]. The paper is stronger as a controlled study with a minimal
   recipe.
2. One target test. Everything positive is ATRNet-STAR.
3. The frozen headline is post hoc and its mechanism is not isolated (shared anchor vs fewer empty views; BatchNorm
   averages).
4. The waste measure shares its signal with the fix (weak point 9); only the SARDet-100K label-based shares and the
   DINOSAR-map result protect against circularity.
5. The validation-set numbers of the frozen probe that `3_why.md` quotes for SSL on SARDet-100K differ from mine by
   0.1 in two entries (rounding of values ending in 5); I quote only an entry where both agree [R12].

## TL;DR in plain words

- **What we tested and why.** Whether published DINO wastes its crops on empty background when the SSL images are
  SAR scenes, and whether simply moving the same crops onto bright spots (no labels, no extra cost) gives a compact
  model better features.
- **What we found.** It does waste them (35 to 41 % of small crops on scenes vs 12 % on chips), and the fix gives
  clearly better frozen features for ATRNet-STAR vehicles from both scene archives (for example 28.6 vs 23.5 and
  28.9 vs 25.9 at 3 % labels, 3/3) and a 2 to 3 point gain after fine-tuning with 1 % labels (26.1 vs 23.3; 25.9 vs
  24.1). After fine-tuning with 10 % labels the gain is gone (73.9 vs 73.5; 73.9 vs 74.4). Nothing on the two chip
  tests, nothing when SSL is already on chips. The free rule equals the published DINOSAR map and beats a large
  model's attention.
- **How good or bad for the story.** Good enough for a short, honest paper (IGARSS level, GRSL with a few cheap
  checks). Not a strong method paper: the rule is not better than what is published, the gain shows on one test set,
  and fine-tuning with more labels removes it.
- **What is next.** Four CPU-level checks (BatchNorm averages, nearest-neighbor and per-picture frozen scores,
  vehicle-only and background-only chips, a second vehicle test set). The second test set decides how far the
  paper can go.
