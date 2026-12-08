# Story C: "when and why" (candidate paper story, written 2026-12-07 by agent story_C_when_why)

Working title: **When does crop placement matter for DINO on SAR? A position-only study with a compact model, its boundaries, and the predictions that held and failed.**

This is the case for a paper, not the paper. Lens: the finding is an explanation with boundaries (when content-aware crops help and why), not a new method.

How to read this file:

- Labels: **MEASURED** = read from a file or computed by a script on files (source in the claims table). **INFERRED** = logic on measured facts. **SPECULATION** = a guess the data do not test.
- Convention (same as the project pages): a score is the mean of the 3 repeats rounded to 1 decimal; "a vs b (x/3)" means the first-named model scored a, the second b, and the first was higher in x of the 3 repeats (same split). I always name the finder first and random crops (plain DINO) second.
- Every number carries a claim id in square brackets, for example [R1]. The claims table at the end gives the exact statement, the setting and the source file for each id.
- Only the clean CropPlacement runs (2026-12-03 on) are used as evidence. Older runs are named as background where needed.
- What I re-checked myself: all scores, crop counts, response shares, learning curves, SSL losses, probe numbers and git times used below were recomputed from the raw files with `scratch/story_C_when_why/verify.py`, `verify2.py`, `verify3.py`, `verify4.py` (outputs `verify_out.txt`, `verify3_out.txt`); `check_numbers.py` confirms that every number in sections 0 to 14 also appears in the claims table. They agree with the five evidence notes. Numbers I took from a note without re-running its script are marked "note, not re-run" in the claims table.

## 0. Does this lens hold up? Short answer first

**Partly.** The explanation has three parts, and they are not equally proven.

| Part of the "when" | Status | Why |
|---|---|---|
| A. Source side: placement helps when the SSL images are scenes where many random crops are empty, not when they are already object chips | MEASURED pattern, cause not proven | The gain goes with the share of empty crops removed across 9 variants [M4], two finders that produce the same crops produce the same gain [R3, R4], and a gain smaller than any scene-pool gain was predicted in advance for the chip pool [P1, P2] (a weak test: a zero effect also passes). But "few empty crops" and "same dataset as the test" are the same pool [W4], and the only inside-one-dataset test of the idea failed [P5]. |
| B. Readout side: the gain is visible frozen and with 1 to 3 % labels, and gone after fine-tuning with 10 % labels | MEASURED and explained | Learning curves show a head start that labeled training catches up with [M7]; frozen and fine-tuned rankings agree at 1 % labels and not at 10 % [M8]. |
| C. Target side: the gain shows on ATRNet-STAR vehicle recognition and not on the two other chip tests | MEASURED, **not explained** | One target test out of three classification tests [N4, N5]. Two candidate reasons exist, neither is tested [G1, G2]. |

So the honest form of this story today is: **a controlled boundary study with a partly tested explanation**, not a proven rule. Sections 1 to 14 are written for that form. Section 14 says which small experiments would upgrade it to a rule, and what the fallback is if they fail.

---

## 1. One-sentence claim

For a compact model (MobileNetV2) trained with published DINO on SAR images, moving the crops onto bright spots (nothing else changed) improves the learned features only inside a measured set of conditions: the SSL images are large scenes where a third or more of the small random crops show plain background, the test is recognizing vehicles in cluttered chips from another dataset, and the features are used frozen or fine-tuned with about 1 to 3 % of the labels; inside these conditions a label-free brightness rule gives the same gain as the published DINOSAR map, and outside them (SSL on object chips, tightly cut chip tests, fine-tuning with 10 % labels) the gain is absent.

What is firm in that sentence: the conditions were all measured. What is not: the reason for the target condition is open, and the source condition has one confound.

## 2. The problem and why it matters

**Background in plain words.** Labeled SAR targets are scarce and costly, unlabeled SAR scenes are plentiful. The usual plan is self-supervised learning (SSL) on the unlabeled scenes, then a small labeled set for the task. The sponsors of this project also want compact models, because the model may have to run where compute is limited.

DINO, the SSL method used here, learns by making different crops of the same picture agree with each other. It cuts 2 large and 8 small crops at random places [D1]. This was designed on photos where one object fills the frame. A SAR scene is the opposite: mostly sea, fields or ground clutter, with a few small bright targets. So it is plausible that many random crops show nothing useful.

**What is known and what is not.**

- The worry is published, the count is not. DINOSAR (Tang et al., Int. J. Digital Earth 2026) builds content-aware crops for SAR and reports better frozen features on ATRNet-STAR (linear probe: content-aware 22.84 vs random crops 19.87, ViT-S, 5 epochs) [L1]. In optical work Mishra et al. (TMLR 2022) and Purushwalkam and Gupta (2020) make the same argument for scene pictures. None of them reports how many crops are actually empty.
- The literature disagrees on whether it matters. Van Gansbeke et al. (NeurIPS 2021) found that SSL on scene pictures is not worse than on object pictures after fine-tuning (VOC detection 53.0 vs 53.0 AP) [L2]. DINOSAR shows its crop result frozen only [L1].
- Nobody states the boundaries. DINOSAR uses one large mixed set of 7 million tiles, a ViT, a crop method that changes more than the position, one finder, and does not report where its crops do not help [L1].

**The gap.** A person who wants to pretrain a small SAR model cannot tell from the literature: Do I need content-aware crops for my archive? For my task? For my label budget? Do I need an expensive finder, or is a brightness threshold enough? This is a "when and why" question, and it needs a design where only the crop position changes.

**Who cares, and which applications.**

- Groups that pretrain on SAR scene archives (SARDet-100K, FAIR-CSAR style) and then recognize targets on a different sensor or dataset with very few labels (about 1 %).
- Uses where the backbone stays frozen: one shared backbone with several small task heads, adding a class without retraining, nearest-neighbor search or retrieval, hardware where only the head can be updated.
- Method developers: most SAR foundation-model papers rank methods by frozen probes. Whether a frozen gain survives fine-tuning decides if it is worth building on (Inkawhich 2025 reports one model pair about 36 points apart frozen and about 4 after full fine-tuning) [L3].
- It is **not** a deployment claim for the case "10 % labels and fine-tuning allowed". There the gain is zero [R6].

## 3. What current methods do and what happens when we use them (baseline evidence)

**Plain DINO, exactly as published, works.** MEASURED:

- Fine-tuned, ATRNet-STAR test, random crops (plain DINO) vs no SSL (ImageNet start): SSL on SARDet-100K 23.3 vs 20.7, 46.6 vs 43.2, 73.5 vs 72.0 at 1 / 3 / 10 % labels (3/3 each); SSL on FAIR-CSAR 24.1 vs 20.7, 47.4 vs 43.2, 74.4 vs 72.0 (3/3 each) [B1].
- Frozen probe, same test: SSL on SARDet-100K 16.2 vs 10.1, 23.5 vs 13.9, 33.7 vs 19.2; SSL on FAIR-CSAR 17.6 vs 10.1, 25.9 vs 13.9, 36.2 vs 19.2 (3/3 each) [B2].

So the paper must not say "the baseline fails". An older project result ("SSL on scenes transfers below ImageNet", 17.8 vs 20.8 at 1 % labels) came from a crop recipe that was not the published one and did not survive the clean runs [H1]. It is background only.

**But two things are visible in the baseline.**

1. A large distance to SSL on the target's own dataset. Frozen probe, 10 % labels, random crops: SSL on SARDet-100K 33.7 and SSL on FAIR-CSAR 36.2, against 56.5 for SSL on ATRNet-STAR itself. Fine-tuned, 1 % labels: 23.3 and 24.1 against 34.7 [B3].
2. Many empty crops, and the share depends on the dataset. MEASURED on the exact crops training cuts (every picture, seed 0, first epoch): share of the 8 small crops that show plain background (no labeled object, no bright cluster) with random placement: SARDet-100K 40.7 %, FAIR-CSAR 34.7 %, ATRNet-STAR 12.3 %. For the 2 large crops: 8.4 %, 19.1 %, 0.1 % [K1, K2].

**The existing content-aware answers** are the DINOSAR content map and, as an obvious alternative, the attention of a large SAR model (SARMAE). Both are included here as crop finders next to a simple brightness rule, under one common rule that turns any map into at most 5 spots per picture [D2].

## 4. What we saw, what we realized, and why (the diagnosis, with data)

**Step 1, what we saw.** The empty-crop share differs a lot between the three sets of SSL images (40.7 %, 34.7 %, 12.3 %) [K1]. A label-free brightness rule, with crop sizes, counts and compute unchanged, cuts it to 7.3 %, 16.4 %, 3.8 % [K1].

**Step 2, what we realized.** If empty crops are a real cost, then moving the crops should help most where most crops were empty, and little where few were. That is a statement that can fail. On 2026-12-04, before the runs with SSL on ATRNet-STAR and before detection had finished, the predictions were written and committed (git times in [P0]): the gain on the chip pool will be smaller than the smallest scene-pool gain (P1, P2), SARMAE will do nothing there (P3), detection will not be hurt (P4). Two more were added the same day before the breakdowns were run: inside SARDet-100K the sources with the most empty crops gain most (P5), and the placed model responds more inside object boxes (P6).

**Step 3, what the data said about the source side.** MEASURED, frozen probe, ATRNet-STAR test, 10 % labels:

| SSL images | Crops placed by | Plain-background small crops, random -> placed | Placed vs random crops (x/3) |
|---|---|---|---|
| SARDet-100K | brightness rule | 40.7 % -> 7.3 % | 39.1 vs 33.7 (3/3) |
| SARDet-100K | DINOSAR map | 40.7 % -> 8.3 % | 39.6 vs 33.7 (3/3) |
| SARDet-100K | SARMAE | 40.7 % -> 27.3 % | 34.5 vs 33.7 (3/3) |
| FAIR-CSAR | brightness rule | 34.7 % -> 16.4 % | 39.5 vs 36.2 (3/3) |
| FAIR-CSAR | DINOSAR map | 34.7 % -> 16.5 % | 39.6 vs 36.2 (3/3) |
| FAIR-CSAR | SARMAE | 34.7 % -> 29.7 % | 37.7 vs 36.2 (3/3) |
| ATRNet-STAR | brightness rule | 12.3 % -> 3.8 % | 56.3 vs 56.5 (1/3) |
| ATRNet-STAR | DINOSAR map | 12.3 % -> 6.5 % | 55.8 vs 56.5 (0/3) |
| ATRNet-STAR | SARMAE | 12.3 % -> 11.6 % | 54.7 vs 56.5 (0/3) |

Sources: [K1, K3, R1, R2, R3, R5, N1, N3].

- MEASURED: over these 9 variants the drop in empty small crops ranks the frozen gain with a rank correlation of +0.87 at each of the three label amounts (+0.83 to +0.89 over the 6 scene variants alone). The rise in "crops with an object" ranks it much worse (+0.47) [M4]. This matches the written prediction pair: P1 (empty-crop measure) held, P1b (object-crop measure) failed [P1].
- MEASURED: the brightness rule and the DINOSAR map find spots in different ways, end with almost the same crop contents (7.3 % vs 8.3 % and 16.4 % vs 16.5 % plain background), and give almost the same scores [K1, K3, R4]. SARMAE changes the crops little and gains little. INFERRED: what the crops show matters, not which finder made them.
- MEASURED: with random crops the two scene datasets differ on the frozen probe (SSL on FAIR-CSAR vs SSL on SARDet-100K: 17.6 vs 16.2, 25.9 vs 23.5, 36.2 vs 33.7). With brightness-rule crops they are within 0.5 points (19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1) [M6]. INFERRED, suggestive only: the dataset that wastes more crops starts lower and gains more.

**Step 4, the second realization: the readout decides whether you see it.** The same 36 models were scored frozen and fine-tuned. MEASURED, SSL on SARDet-100K, brightness rule vs random crops, ATRNet-STAR test: frozen 19.3 vs 16.2, 28.6 vs 23.5, 39.1 vs 33.7 (3/3 each); fine-tuned 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3) [R1, R6]. The gain is fully visible frozen, partly visible fine-tuned with 1 to 3 % labels, and gone at 10 %. Section 7 shows why with learning curves.

**Step 5, what we could not explain.** The same models show nothing on the SARDet-100K chip test and the FAIR-CSAR chip test [N4], and inside SARDet-100K the sources with more empty crops did not gain more (P5 failed) [P5]. So "empty crops removed" tells how much the features change, not which test profits.

## 5. The fix, or rather the contribution

There is no new method to sell: the DINOSAR map already exists and scores the same as our brightness rule [R4]. The contribution is the controlled answer to "when and why":

1. **A count of what DINO's crops show on three SAR datasets**, per crop type, against labeled boxes (not published before, see section 9).
2. **A position-only experiment.** Published DINO, 2 large + 8 small crops, identical crop sizes, counts and training steps; only the position changes. So random crops are both the baseline and the control [D1].
3. **A map of where placement helps and where it does not:** 3 sets of SSL images x 4 tests x 3 label amounts x frozen and fine-tuned, 3 repeats, 36 SSL models [D3].
4. **Finder equivalence:** a free, label-free brightness rule equals the published DINOSAR map; a large model's attention (SARMAE, used through the same spot rule) is worse [R3, R4, R5].
5. **An explanation of why fine-tuning hides the gain**, from the learning curves of the same runs [M7].
6. **Predictions written before the results**, reported with the ones that failed [P0 to P6].

## 6. What it achieved

All MEASURED. Finder named first, random crops (plain DINO) second.

**6.1 Frozen probe, ATRNet-STAR test (40 vehicle types, overall accuracy) [R1, R2, R3, R5]**

| SSL on | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) |
| SARDet-100K | DINOSAR map | 19.9 vs 16.2 (3/3) | 29.3 vs 23.5 (3/3) | 39.6 vs 33.7 (3/3) |
| SARDet-100K | SARMAE | 16.5 vs 16.2 (2/3) | 24.7 vs 23.5 (3/3) | 34.5 vs 33.7 (3/3) |
| FAIR-CSAR | brightness rule | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) |
| FAIR-CSAR | DINOSAR map | 19.4 vs 17.6 (3/3) | 29.0 vs 25.9 (3/3) | 39.6 vs 36.2 (3/3) |
| FAIR-CSAR | SARMAE | 18.7 vs 17.6 (3/3) | 27.2 vs 25.9 (3/3) | 37.7 vs 36.2 (3/3) |

**6.2 Fine-tuned, same models, same test [R6]**

| SSL on | Finder | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) |
| FAIR-CSAR | brightness rule | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) |

**6.3 How sure, and how big**

- The two scene datasets give 6 independent pairs of SSL models. The brightness rule is higher in 6 of 6 pairs frozen and 6 of 6 fine-tuned (each pair averaged over its three label amounts); an exact sign test on 6 of 6 gives p = 0.031 [R7]. With 3 repeats a single "3/3" can never go below p = 0.25, so the pooled count is the fair statistic [W8].
- The smallest single frozen difference of the brightness rule in the two scene pools is +2.01 points; the repeat noise of one paired difference there is about 0.5 to 0.6 points [R8].
- Proportion: at 10 % labels the brightness rule closes about a quarter (24 %) of the frozen distance between SSL on SARDet-100K and SSL on ATRNet-STAR itself, and about a sixth (17 %) for SSL on FAIR-CSAR [R9]. Useful, not a cure.
- Absolute level: the best cross-dataset frozen score at 10 % labels is 39.6; fine-tuning from ImageNet with no SSL at all reaches 72.0 [N9]. The frozen gain is a statement about the features, not a recipe for the highest accuracy.

**6.4 One more positive result, small:** SARDet-100K detection, SSL on SARDet-100K, brightness rule vs random crops: 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 mAP at 1 / 3 / 10 % labels (3/3 each) [N8]. Not seen with SSL on FAIR-CSAR (section 8).

## 7. Why it happens (mechanism)

A chain of five links. Each is labeled.

**Link 1. Placement changes what the crops show. MEASURED.** Plain-background small crops fall from 40.7 % to 7.3 % (SARDet-100K) and 34.7 % to 16.4 % (FAIR-CSAR) with the brightness rule [K1]. The result holds for other bright-cluster sizes in the measuring rule (SARDet-100K, random vs brightness rule: 34.1 % vs 3.8 % at 8 px, 45.6 % vs 11.6 % at 32 px) [K8].

**Link 2. The frozen models then respond more to objects, everywhere. MEASURED, and predicted in advance (P6a).** The share of the model's response that lies inside labeled boxes is higher for the brightness-rule model than for its random-crop partner in 27 of 27 model pairs (3 test sets x 3 sets of SSL images x 3 repeats); the same 27 of 27 for the DINOSAR map; SARMAE 13 of 27 [M2]. On ATRNet-STAR test chips, SSL on SARDet-100K: 27.5 % vs 24.4 % (3/3); SSL on FAIR-CSAR: 27.7 % vs 24.9 % (3/3) [M1]. On SARDet-100K test scenes (the P6a setting): 5.4 % vs 4.9 % (3/3) [P6].

This is not a habit of looking at the middle. MEASURED: the vehicle box covers the chip center in only 64.7 % of ATRNet-STAR test chips, and fine-tuned at 1 % labels (SSL on SARDet-100K) off-center vehicles gain as much as centered ones: 20.4 vs 17.5 (3/3) against 29.3 vs 26.4 (3/3) [M10].

Caution, MEASURED: "responds more to objects" is not enough to predict a score gain. With SSL on ATRNet-STAR the share also rises (34.4 % vs 32.9 %, 3/3) and the frozen score does not (56.3 vs 56.5, 1/3) [M1, N1]. And the ImageNet start has a larger share inside boxes on SARDet-100K scenes (6.1 %) than either SSL model [P6].

**Link 3. The size of the gain goes with the share of empty crops removed. MEASURED as a pattern, INFERRED as a cause.** Rank correlation +0.87 over 9 variants; for the two finders that work, the frozen gain per point of empty crops removed is close in both scene datasets (0.15 to 0.19 points per point at 3 % and 10 % labels) [M4, M5]. Limits: the 9 variants are about 5 distinct levels in 3 clusters, the three finders of one dataset share the same random-crop models, and a straight line through the scene datasets predicts about +1.3 to +1.6 for the brightness rule on ATRNet-STAR chips, where the measured result is 43.0 vs 43.1 (1/3) and 56.3 vs 56.5 (1/3) [M5, N1]. So the relation has a threshold, or something else is different there (link 5).

**Link 4. Fine-tuning hides the gain because labeled training re-learns it. MEASURED.** Validation accuracy during fine-tuning, SSL on SARDet-100K, brightness rule vs random crops (mean of 3 repeats):

- 10 % labels: 28.7 vs 22.1 after epoch 1, 66.8 vs 66.5 after epoch 12, 71.5 vs 72.0 after epoch 30. Mean lead +3.4 points in epochs 1 to 5, +0.6 in epochs 6 to 15, -0.3 in epochs 16 to 30 [M7].
- 1 % labels: the lead stays: +3.1, +4.3, +3.7 over the same three stretches [M7].
- The fine-tune makes roughly 300, 900 and 3,000 weight updates at 1 / 3 / 10 % labels (30 epochs, batch 64, one learning rate for all weights) [M9]. INFERRED: with few updates the starting point survives; with many it is overwritten.
- Among the 24 scene-pool models, the frozen and the fine-tuned ranking agree at 1 % labels (rank agreement +0.88), less at 3 % (+0.72), and not at all at 10 % (+0.02) [M8].
- A nuance the other notes did not state: with SSL on FAIR-CSAR the early lead at 10 % labels is small (29.4 vs 27.2 after epoch 1; mean lead +0.7 in epochs 1 to 5) even though the frozen gain there is 39.5 vs 36.2 [M7, R2]. The picture "head start, then catch-up" is clearest for SSL on SARDet-100K.

This link also answers one technical objection. The frozen probe uses the BatchNorm averages stored during SSL. Fine-tuning replaces them within the first epoch, and the placed model still leads after epoch 1 (28.7 vs 22.1). INFERRED: the frozen gain is not only a BatchNorm statistics effect. Not tested directly [W9].

**Link 5. What is not established.**

- **Fewer empty crops, or easier matching? Not separated.** MEASURED: the final DINO loss is lower with placed crops in 27 of 27 runs (SSL on SARDet-100K: brightness rule 0.59 vs random crops 0.87; SSL on ATRNet-STAR: 0.65 vs 1.35, with no downstream gain) [M11]. With at most 5 spots per picture, all ten crops share the same few anchors. That is a second change bundled with "fewer empty crops". One SSL variant would separate them (section 13, E4).
- **Little waste, or same dataset? Not separated.** ATRNet-STAR is the only set of SSL images with few empty crops, and also the only one that is the test's own dataset [W4].
- **Why not the two chip tests? Open.** Two candidate reasons:
  - **[G1] SPECULATION with indirect support: those tests can be solved partly from surroundings and sensor signature.** MEASURED hints: placed-crop models carry slightly less information about which source dataset a scene comes from (linear probe, SSL on SARDet-100K: brightness rule 96.0 % vs random crops 96.8 %, 0/3; SSL on FAIR-CSAR: 94.5 % vs 95.2 %, 0/3) [M12], and the frozen chip scores lean slightly negative (section 8).
  - **[G2] SPECULATION: geometry of the test picture.** MEASURED facts: an ATRNet-STAR vehicle covers a median 12.6 % of its chip, so most of the input is clutter the pooled feature has to ignore; the two chip tests cut a window of 1.5 times the object's longer side, so the object fills most of the input [M13]. Detection, the other test with a (small) gain, also has small objects in large pictures (boxes cover 3.3 % of a SARDet-100K test scene) [P6]. Against it, MEASURED: inside ATRNet-STAR, fine-tuned at 1 % labels, small, medium and large vehicles gain alike (20.1 vs 17.2, 21.1 vs 18.9, 37.2 vs 33.7, 3/3 each) [M14].
  - Both can be tested on a CPU with the existing models (section 13, E2).

## 8. Where it applies and where it does not

**Applies (MEASURED):** SSL on SARDet-100K scenes or FAIR-CSAR tiles, ATRNet-STAR vehicle test, frozen probe at every label amount, fine-tuned at 1 % and 3 % labels [R1, R2, R6]. On the fine-tuned models the gain is broad: at 1 % labels it is 3/3 in 25 of 26 condition groups (band, polarization, angle, direction, background, vehicle size) with SSL on SARDet-100K and 23 of 26 with SSL on FAIR-CSAR [M15].

**Does not apply (MEASURED nulls and negatives):**

1. **SSL on ATRNet-STAR chips themselves.** Frozen probe, brightness rule vs random crops: 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3). Fine-tuned: 35.7 vs 34.7 (3/3) at 1 %, 56.5 vs 56.7 (1/3), 77.4 vs 77.8 (0/3) [N1, N2]. So: nothing frozen, about 1 point fine-tuned at 1 % labels that does not stand clear of noise, slightly lower at 10 %. The finder itself works on these chips (92.5 % of chips get a spot, 79.4 % of vehicles have a spot on them) [K7]; there was simply little to fix.
2. **The SARDet-100K chip test and the FAIR-CSAR chip test.** Frozen probe, SSL on SARDet-100K, brightness rule vs random crops: SARDet-100K chips 78.1 vs 78.3 (1/3), 87.1 vs 87.7 (1/3), 92.3 vs 92.8 (0/3); FAIR-CSAR chips 24.0 vs 24.4 (1/3), 26.6 vs 26.8 (2/3), 34.0 vs 33.7 (2/3) [N4]. Over all 18 frozen chip comparisons of the brightness rule, none is 3/3 higher and 4 are 0/3 [N6]. One negative result is solid: frozen, SSL on FAIR-CSAR, SARDet-100K chip test, 10 % labels, DINOSAR map 90.0 vs random crops 91.4 (0/3); the brightness rule there 90.2 vs 91.4 (0/3) [N5]. This is not a ceiling and not a deaf test: SSL itself is clearly visible there (frozen, 10 % labels, random crops vs no SSL: 92.8 vs 83.1 on SARDet-100K chips, 33.7 vs 26.6 on FAIR-CSAR chips) [N7].
3. **Fine-tuning with 10 % labels.** ATRNet-STAR test: 73.9 vs 73.5 (2/3) with SSL on SARDet-100K, 73.9 vs 74.4 (0/3) with SSL on FAIR-CSAR [R6].
4. **Detection across datasets.** SSL on FAIR-CSAR, SARDet-100K detection: 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3) [N8]. Detection after SSL on ATRNet-STAR is not run (12 combinations missing) [N8].
5. **A large model's attention as finder.** SARMAE gains little from scenes (table 6.1) and is worse than random crops on ATRNet-STAR chips: frozen 29.7 vs 30.3, 41.9 vs 43.1, 54.7 vs 56.5 (0/3 each); fine-tuned at 1 % labels 33.2 vs 34.7 (0/3) [N3]. MEASURED reason on scenes: it puts the maximum of 5 spots on 85.9 % of SARDet-100K pictures and 96.7 % of FAIR-CSAR tiles, and only 19.1 % and 4.3 % of them lie on a labeled object, so its crops stay close to random [K5]. This is a statement about this way of using SARMAE, not about large models in general.
6. **The brightness rule is not better than the DINOSAR map.** Frozen, SSL on SARDet-100K: 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each, DINOSAR map ahead by 0.5 to 0.7 points). SSL on FAIR-CSAR they are level: 19.8 vs 19.4 (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) [R4].

**Predictions written in advance: 5 held, 3 failed [P0 to P6].**

| Prediction (short) | Result (MEASURED) | Verdict | How much it proves |
|---|---|---|---|
| P1: SSL on ATRNet-STAR, fine-tuned, 1 % labels: brightness-rule gain below +1.8 | 35.7 vs 34.7 (3/3), difference +1.0 | held | Weak: a zero effect also passes |
| P1b: the same gain lies between +1.8 and +2.8 (object-crop measure) | +1.0 | failed | Useful: the object-crop measure is the wrong yardstick |
| P2: the same with the DINOSAR map: below +2.5 | 35.7 vs 34.7 (3/3), +1.0 | held | Weak, same reason |
| P3: the same with SARMAE: between -1.0 and +1.0 | 33.2 vs 34.7 (0/3), -1.5 | failed | "Less waste" can explain a zero, not a loss; where the crops go matters too |
| P4: detection, SSL on SARDet-100K, 1 % labels: brightness rule not below random crops | 18.1 vs 17.6 (3/3), per repeat +0.06, +0.56, +0.59 | held | Thin at 1 %; the 3 % and 10 % results agree |
| P5: inside SARDet-100K, sources with more empty crops gain more (chip test, 1 % labels) | big-drop sources 95.6 vs 94.8 (3/3); small-drop sources 91.4 vs 90.4 (2/3) | failed | The only inside-one-dataset test of the idea; no dose effect detected |
| P6a: brightness-rule model responds more inside boxes, 3 of 3 | 5.4 % vs 4.9 % (3/3) | held | Clear |
| P6b: object vs empty crop told apart at least as well | 89.0 % vs 88.7 % (2/3) | held | Only as "not worse" |

Two honest remarks. First, the headline frozen result was **not** among the predictions; P1 to P5 were written for fine-tuned scores and P6 for response maps [P0]. Second, the record supports "smallest gain where the least is wasted" only in the weak sense of a null on ATRNet-STAR.

## 9. What is new, what is old, what is an addition to existing work

Citations are from the literature note (`4_literature.md`); I did not open the papers myself.

**Old (already published, we confirm it):**

- Content-placed DINO crops give better frozen SAR features on ATRNet-STAR than random crops: DINOSAR (Tang et al. 2026), linear probe 22.84 vs 19.87 [L1]. Our frozen gain is the same direction. It is an independent confirmation, not a discovery.
- Crop-position methods help more on scene pictures than on object-centered pictures: Mishra et al., Object-Aware Cropping (TMLR 2022), 58.6 vs 49.8 on an OpenImages subset against 68.0 vs 67.5 on ImageNet; Peng et al., ContrastiveCrop (CVPR 2022), 64.89 vs 64.40 on ImageNet [L4]. Our "gain from scenes, none from chips" is the SAR version of this pattern.
- Frozen-probe differences shrink or vanish after fine-tuning: Newell and Deng (CVPR 2020), He et al. (MAE), Van Gansbeke et al. (NeurIPS 2021), and for SAR Inkawhich (2025) [L2, L3].
- Coarse object hints are about as good as precise ones: Zhu et al., "Coarse Is Better?" (2023).

**New (not found in the literature search of 2026-12-07):**

- A measured count of what DINO's random crops show on SAR datasets, per dataset and crop type [K1, K2].
- A position-only design on SAR (identical sizes, counts, steps), with SSL on scenes only, tiles only, chips only, and tests on other datasets.
- The same models scored frozen and fine-tuned at three label amounts, with learning curves that show the catch-up. DINOSAR reports the frozen side only [L1].
- Three finders compared under one spot rule: brightness rule equal to the DINOSAR map, SARMAE attention worse [R3, R4, R5].
- Explicit boundaries: no gain from a chip pool, none on tightly cut chip tests [N1, N4].
- All of it on a compact CNN. The smallest SSL model with ATRNet-STAR numbers in the literature is DINOSAR's ViT-S (literature note).

**Addition to existing work:**

- To DINOSAR: a controlled re-test of its central idea that isolates position, adds the fine-tuned side, a second and third set of SSL images, the boundaries, and a free rule that matches its content map. Note: we use its content map through our spot rule, not its full crop sampler.
- To Van Gansbeke et al.: agreement after fine-tuning with enough labels (no difference at 10 %), and a qualification for frozen use and very few labels.
- Informal pre-specified predictions with failures reported. Rare in SAR work; not a registered report and not to be called pre-registration [P0].

## 10. Other aspects tested (controls, advance predictions, cleanliness)

- **Control built into the design.** Random crops use the same crop sizes, counts and steps as placed crops (tests in `CropPlacement/tests.py` check that placement leaves the size distribution unchanged). SSL length is matched in steps: 146,900 for SARDet-100K and 148,500 for FAIR-CSAR [D1].
- **Three finders, one spot rule,** so finder quality and crop content can be told apart [D2].
- **Three sets of SSL images** (94,034 scenes, 19,036 tiles, ATRNet-STAR chips), **four tests, three label amounts, two readouts, 3 repeats** [D3].
- **Cleanliness.** 432 fine-tune scores rebuilt from the raw run folders with 0 mismatches against the tracker; 351 frozen-probe lines, each using the same backbone file as its fine-tune run; `verify/report.md` lists 36 of 36 SSL runs and no failed check [I1, I2]. Model selection in every fine-tune uses validation only [I2].
- **The frozen probe agrees on validation data.** SSL on SARDet-100K, brightness rule vs random crops on the 800 validation chips: 19.2 vs 15.2, 26.2 vs 21.9, 35.6 vs 31.2 (3/3 each) [I3].
- **Center-prior check** (link 2) [M10].
- **Sensitivity of the empty-crop measure** to its bright-cluster size (link 1) [K8].
- **Predictions with git times** before the results they concern [P0].
- **Not done:** more than 3 repeats, separate fine-tune seeds (fixed at 0), k-nearest-neighbor score, per-picture frozen predictions, detection after SSL on ATRNet-STAR, the no-near-copy check on the clean runs, any larger model under the same protocol, any CPU cost table.

## 11. Why it matters

- **A practical decision rule, as far as it is proven.** Before pretraining DINO on a SAR archive, count the empty small crops (the measuring script exists). If the archive is object chips with few empty crops (12.3 % in our chip set), content-aware crops are not worth the effort. If it is scenes with a third or more empty crops and the goal is recognizing small targets with frozen features or about 1 % labels, place the crops; a brightness threshold is enough, no large model is needed [K1, R4].
- **A warning for evaluation.** A crop method judged by frozen probes only (as in the closest published work) can look clearly better and still give nothing after fine-tuning with 10 % labels: 39.1 vs 33.7 frozen against 73.9 vs 73.5 fine-tuned for the same models [R1, R6]. Papers should report both.
- **Cost.** The brightness rule adds no SSL compute and reads no labels [D2]. The expensive finder was the worst of the three.
- **For the compact-model question of this project:** a small CNN profits from the same content-aware idea that was shown for ViTs, under stated conditions. That is a supporting result, not a claim that small models profit more (one backbone only).

## 12. Weak points a reviewer will hit, with our best defense

| # | Weak point | Best defense today |
|---|---|---|
| W1 | **One target test.** The gain is shown on ATRNet-STAR only, 1 of 3 classification tests. | Two independent scene datasets give it (6 of 6 model pairs) [R7], and it is broad over imaging conditions [M15]. For generality to another target set: **no defense yet** (E1). |
| W2 | **The headline is post hoc.** The frozen probe was run after the fine-tuned gains looked small, and no prediction covered it. | Say so in the paper. It is a clean measurement that the validation set repeats [I3]; the direction matches a published result [L1]; the frozen-larger-than-fine-tuned pattern was seen a month earlier for SSL vs no SSL (history note). Write predictions before any new run (E0). |
| W3 | **The explanation failed its sharpest test (P5), plus P1b and P3.** | Reported openly. P5's weakness was written down in advance (object type changes with the source; the model trains on all sources at once). Still, inside one dataset no dose effect was found. Partial defense; a dose experiment is needed (E5). |
| W4 | **"Few empty crops" and "same dataset" are the same pool.** | **No defense yet** (E6). The paper may only say "no gain when SSL runs on the target's own chips". |
| W5 | **Fewer empty crops vs all crops sharing an anchor.** The SSL loss is lower in 27 of 27 placed runs [M11]. | **No defense yet** (E4). The paper can say "placement", not "removing empty crops", causes the gain. |
| W6 | **Why do the chip tests show nothing?** | Not a ceiling, not a deaf test [N7]. Cause: **no defense yet** (E2). |
| W7 | **Who uses a frozen model at 39.1 % when fine-tuning gives 73.9 %?** Fine-tuning a MobileNetV2 takes minutes. | Present the frozen probe as a measurement of the features, as the field does, and lead the practical claim with the fine-tuned gain at 1 % labels (26.1 vs 23.3 and 25.9 vs 24.1, 3/3 each) [R6]. The edge-device argument is weak for a model this small; do not lean on it. |
| W8 | **Three repeats; labels and SSL seed change together; fine-tune seed fixed at 0; finders share controls.** | Pooled count over 6 independent model pairs (p = 0.031) and a smallest frozen difference about four times the repeat noise [R7, R8]. Everything under 2 points should be called unproven. More repeats are cheap (E8). |
| W9 | **Frozen probe technicalities:** BatchNorm averages from SSL, scattered L2 choice, one layer, no k-NN. | The lead survives the first fine-tune epoch, when BatchNorm averages are replaced [M7]. Otherwise **no defense yet**; E3 is a few CPU jobs. |
| W10 | **DINOSAR already showed this, and your rule does not beat it.** | Agreed, and stated. The claim is the conditions and the reason, not a better method. The tie is a result: crop content, not the finder, decides. |
| W11 | **ATRNet-STAR rewards background** (Shaya 2026: 63.3 % accuracy with the vehicle region zeroed out) [L5]. Is the gain on the vehicle? | Response inside the vehicle box rises [M1]; off-center vehicles gain equally [M10]. Not sufficient; vehicle-only and background-only probes are needed (E2). |
| W12 | **The design was steered by the same test set since October;** one constant of the spot rule was set after looking at pictures. | The rule reads no labels; the comparison shares everything but position; the DINOSAR map, which we did not design, gives the same gain [R3]. |
| W13 | **The sets of SSL images differ in more than empty crops** (94,034 vs 19,036 pictures, picture size, passes). | All main comparisons are inside one set. Cross-set statements (step 3, last bullet) are marked suggestive. |
| W14 | **One backbone, one SSL method.** | **No defense yet.** "Compact" is the setting, not a tested variable. |
| W15 | **The FAIR-CSAR crop categories lean on incomplete labels** (12,737 of 19,036 tiles have no labeled object) [K6]. | "Plain background" also needs "no bright cluster", which is label-free, and the order of datasets and finders is stable under the sensitivity check [K8]. A fully label-free measure is still to be built. |

## 13. Optional small experiments that would strengthen it

Unit costs, MEASURED: one SSL run takes 7.0 to 7.8 hours on one A100 (417.83 to 467.01 wall minutes); one ATRNet-STAR fine-tune takes 1.6 / 2.7 / 7.5 minutes at 1 / 3 / 10 % labels [C1]. The 36 backbone files are on the cluster, not on the PC, so the CPU items need them copied or a short cluster job [C1]. CPU times below are not measured, so I give the workload instead of hours. Costs in GPU hours are multiples of the measured unit cost.

| # | Experiment | What it tests | Rough cost | Result that helps | Result that hurts |
|---|---|---|---|---|---|
| E0 | Write and commit predictions for E1 to E6 before running them | Repairs W2 | none | (makes any later result count as a test) | none |
| E1 | Frozen probe of the 24 scene-pool models on a second vehicle or fine-grained target: the other ATRNet-STAR settings already on disk (`EOC_scene`, `EOC_depression`, `EOC_azimuth`, `EOC_band`, `EOC_pol`), and MSTAR or another vehicle chip set if available | W1, target side | No SSL, no fine-tune. Feature extraction + linear probe | Placed above random in 3/3 from both scene datasets on a second vehicle set: the claim becomes "scene SSL to vehicle recognition" | Null on a second vehicle set: the claim shrinks to "on ATRNet-STAR" |
| E2 | Frozen probe on edited test chips: (a) vehicle box filled with surrounding texture, (b) everything outside the box filled, (c) ATRNet-STAR chips re-cut tight (1.5 times the box), (d) the two chip tests re-cut wide (3 times the box) | W6, W11, speculations G1 and G2 | Same kind of CPU job as E1, about 37,000 chips per version | Lead survives (b), vanishes in (a); a gain appears on wide chip-test cuts or shrinks on tight ATRNet-STAR cuts: the target condition becomes a tested statement | Lead lives in the background-only version: the gain is not about the vehicle, and the story changes |
| E3 | Rerun the frozen probe saving per-picture predictions, the full L2 grid and a k-nearest-neighbor score; once more with BatchNorm averages recomputed on unlabeled ATRNet-STAR chips | W9 | One probe rerun plus forward passes | Gap unchanged at every L2 value, with k-NN, and after recomputing BatchNorm | Gap shrinks strongly after recomputing BatchNorm: the frozen gain is partly a statistics match |
| E4 | SSL on SARDet-100K with random crops where an empty small crop is redrawn (no spots, no anchoring), 3 repeats, frozen probe | W5: fewer empty crops vs shared anchor | 3 SSL runs, about 21 to 23 GPU hours | Matches the brightness rule: "empty crops" is the cause | Stays near plain DINO: the cause is the shared anchor, and the "wasted crops" wording must go |
| E5 | Dose curve on one dataset: brightness rule on 25 %, 50 %, 75 % of the crops, plus crops placed away from the spots; frozen probe | W3: a dose test inside one dataset | 4 SSL variants; 1 repeat each about 28 to 31 GPU hours, 3 repeats about 84 to 94 | Score rises step by step with the placed share, and "away" falls below plain DINO | Flat or irregular: no dose relation, only an on/off effect |
| E6 | A low-waste set of SSL images that is not the target's dataset (for example SARDet-100K cut to object-centered tiles), random crops vs brightness rule, 3 repeats | W4: little waste vs same dataset | 6 SSL runs, about 42 to 47 GPU hours | No placement gain: supports "little to fix" | Clear gain: the ATRNet-STAR null was a same-dataset effect, and part A of the rule is wrong |
| E7 | Fine-tune at 10 % labels with a 10 times smaller backbone learning rate, or probe first and then fine-tune (random crops and brightness rule, 2 scene datasets, 3 repeats) | Whether the wash-out belongs to the fine-tune recipe | 12 fine-tunes of about 7.5 minutes | Lead survives: a usable recipe, and W7 weakens | Lead still gone: wash-out is robust (also a clean statement) |
| E8 | Two more repeats (new SSL seed and split) for random crops and brightness rule on both scene datasets, and extra fine-tune seeds | W8 | 8 SSL runs, about 56 to 62 GPU hours; fine-tunes minutes | Same sizes | Fine-tuned 1 % gain falls into noise (the frozen gain is unlikely to) |

Suggested order for this lens: E0, then E3, E2, E1 (no backbone training), then E4 or E5, then E6. E1 to E3 decide whether a letter is safe; E4 to E6 decide whether the word "rule" can be used.

## 14. Honest verdict

**Venue level supported today (no new experiments):**

- **IGARSS (4 pages): yes.** Crop counts, position-only design, frozen and fine-tuned tables, finder comparison, boundaries, predictions with failures. All exist and are clean. The literature note lists the IGARSS 2027 deadline as around 10 or 11 January 2027 from third-party sites, not checked on the official site.
- **A workshop at a vision or ML venue (EarthVision, ML4RS, GeoCV): plausible** as an analysis paper.
- **IEEE GRSL letter: plausible but exposed** on W1 (one target), W6 (unexplained chip tests) and W9 (probe technicalities). I would run E1 to E3 first; they need no backbone training.
- **IEEE TGRS or JSTARS: not today.** Needs E1, E2, one of E4 or E5, E6, more repeats, a second backbone or SSL method, public SAR foundation models under the same protocol, and a CPU cost table.
- **Main-track vision conference: not supported.** One SSL method, one backbone, one target with the gain, and the central effect is known in optical work.

**Does the lens hold?** As "an explanation with measured boundaries": yes, with part B (readout) solid, part A (source) supported but confounded, part C (target) observed and unexplained. As "a rule that predicts when placement helps": not yet. Its own advance tests give 5 held (2 of them easy to pass) and 3 failed, and it cannot yet say which test will profit.

**What would raise it:** E2 turning the target condition into a tested statement, E1 showing a second vehicle set, and E4 or E5 showing a dose relation inside one dataset. With those three positive, the "when and why" paper is a strong GRSL letter and a reasonable start for JSTARS.

**Fallback if they come out negative or are not run:** drop the words "rule" and "wasted crops cause". Title it as a controlled re-test: "Position-only crop placement for DINO on SAR: what a compact model gains, where, and why fine-tuning hides it". Claims: (1) crop counts per dataset; (2) frozen gain on ATRNet-STAR from two scene datasets, small fine-tuned gain at 1 to 3 % labels, none at 10 %; (3) brightness rule equals the DINOSAR map, SARMAE attention is worse; (4) no gain from a chip pool or on two chip tests; (5) the learning-curve explanation of the wash-out. Every one of these is MEASURED today. That is an IGARSS paper as it stands.

**Recommendation to the coordinator on this lens.** Use "when and why" as the spine of the paper whichever headline is chosen, because it is the only framing in which the tie with DINOSAR, the nulls and the failed predictions are content instead of damage. But do not promise a rule in the title until E2 and one of E4 or E5 are in.

---

## CLAIMS TABLE

One line per claim. "Re-run" = recomputed by me from the raw files with the scripts in `research_notes/Paper case 2026-12-07/scratch/story_C_when_why/`. "Note, not re-run" = taken from the named evidence note, whose own script is given there. Paths are relative to the repo root. FP = `CropPlacement/outputs/frozen_probe/frozen_probe.csv`; CL = `tracker/data/classification.json`; ME = `CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.json`; LK = `CropPlacement/outputs/analysis/looks_per_model.csv`.

| Id | Exact statement | Numbers (first vs second, x/3) | Setting | Source |
|---|---|---|---|---|
| D1 | Every SSL run is published DINO with 2 large crops (40 to 100 % of the picture area) and 8 small crops (5 to 40 %); only the crop position differs between the four variants; SSL length is matched in steps | 2 + 8 crops; 146,900 steps (SARDet-100K), 148,500 steps (FAIR-CSAR) | design | `CropPlacement/README.md`; `CropPlacement/outputs/tests_report.json` (named in the README, not opened by me) |
| D2 | One rule turns any map into at most 5 spots per picture; it reads no labels; the brightness finder uses only the picture's intensity | at most 5 spots | design | `CropPlacement/README.md` |
| D3 | 36 SSL models: 3 sets of SSL images x 4 crop placements x 3 repeats; SARDet-100K 94,034 scenes, FAIR-CSAR 19,036 tiles; tests: ATRNet-STAR (40 vehicle types), two chip tests, SARDet-100K detection; labels 1 / 3 / 10 % | 36; 94,034; 19,036; 40 | design | `CropPlacement/README.md`; `CropPlacement/outputs/verify/report.md`; ME (picture counts, re-run) |
| K1 | Share of small crops showing plain background, random crops vs brightness rule | SARDet-100K 40.7 % vs 7.3 %; FAIR-CSAR 34.7 % vs 16.4 %; ATRNet-STAR 12.3 % vs 3.8 % | every picture of each set, seed 0, first epoch (ATRNet-STAR: split-1 set of 65,387 chips) | ME (re-run, `verify.py`) |
| K2 | Share of large crops showing plain background with random crops | SARDet-100K 8.4 %; FAIR-CSAR 19.1 %; ATRNet-STAR 0.1 % | same | ME (re-run) |
| K3 | Share of small crops showing plain background with the DINOSAR map and with SARMAE | DINOSAR map: 8.3 % / 16.5 % / 6.5 %; SARMAE: 27.3 % / 29.7 % / 11.6 % (SARDet-100K / FAIR-CSAR / ATRNet-STAR) | same | ME (re-run) |
| K5 | SARMAE puts the maximum of 5 spots on most scene pictures and few of its spots lie on a labeled object | 5 spots on 85.9 % of SARDet-100K pictures and 96.7 % of FAIR-CSAR tiles; 19.1 % and 4.3 % of spots on a labeled object | spot files of the two scene sets | ME (re-run) |
| K6 | Many FAIR-CSAR tiles have no labeled object | 12,737 of 19,036 | FAIR-CSAR SSL tiles | ME, `fair_tiles.json` (re-run) |
| K7 | The brightness rule finds the vehicles on ATRNet-STAR chips | 92.5 % of chips get a spot; 79.4 % of vehicles have a spot | ATRNet-STAR SSL chips, split-1 set | ME, `atrnet.json` (re-run) |
| K8 | The plain-background share with other bright-cluster sizes, random crops vs brightness rule, SARDet-100K | 8 px: 34.1 % vs 3.8 %; 32 px: 45.6 % vs 11.6 % (16 px is the value used: 40.7 % vs 7.3 %) | small crops | ME, `sardet.json` field `sensitivity` (re-run, `verify3.py`) |
| B1 | Fine-tuned, ATRNet-STAR test, random crops (plain DINO) vs no SSL | SSL on SARDet-100K: 23.3 vs 20.7, 46.6 vs 43.2, 73.5 vs 72.0; SSL on FAIR-CSAR: 24.1 vs 20.7, 47.4 vs 43.2, 74.4 vs 72.0 (3/3 each) | 1 / 3 / 10 % labels | CL, ids `x_cp_S1`, `x_cp_F1`, `x_cp_base` (re-run) |
| B2 | Frozen probe, ATRNet-STAR test, random crops vs no SSL | SSL on SARDet-100K: 16.2 vs 10.1, 23.5 vs 13.9, 33.7 vs 19.2; SSL on FAIR-CSAR: 17.6 vs 10.1, 25.9 vs 13.9, 36.2 vs 19.2 (3/3 each) | 1 / 3 / 10 % labels | FP (re-run) |
| B3 | Random crops: SSL on a scene set is far below SSL on ATRNet-STAR itself | frozen, 10 % labels: 33.7 (SARDet-100K), 36.2 (FAIR-CSAR), 56.5 (ATRNet-STAR); fine-tuned, 1 % labels: 23.3, 24.1, 34.7 | ATRNet-STAR test | FP; CL (re-run) |
| H1 | Older runs (not clean evidence): plain DINO with a non-published crop recipe, SSL on SARDet-100K, scored below no SSL | 17.8 vs 20.8 | fine-tuned, ATRNet-STAR test, 1 % labels, older runs | `5_history.md` section 0 (note, not re-run) |
| R1 | Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops | 19.3 vs 16.2 (3/3); 28.6 vs 23.5 (3/3); 39.1 vs 33.7 (3/3) | 1 / 3 / 10 % labels | FP (re-run) |
| R2 | Frozen probe, ATRNet-STAR test, SSL on FAIR-CSAR, brightness rule vs random crops | 19.8 vs 17.6 (3/3); 28.9 vs 25.9 (3/3); 39.5 vs 36.2 (3/3) | 1 / 3 / 10 % labels | FP (re-run) |
| R3 | Frozen probe, ATRNet-STAR test, DINOSAR map vs random crops | SSL on SARDet-100K: 19.9 vs 16.2, 29.3 vs 23.5, 39.6 vs 33.7; SSL on FAIR-CSAR: 19.4 vs 17.6, 29.0 vs 25.9, 39.6 vs 36.2 (3/3 each) | 1 / 3 / 10 % labels | FP (re-run) |
| R4 | Frozen probe, ATRNet-STAR test, brightness rule vs DINOSAR map | SSL on SARDet-100K: 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (0/3 each; DINOSAR map ahead by 0.5 to 0.7 points); SSL on FAIR-CSAR: 19.8 vs 19.4 (2/3), 28.9 vs 29.0 (1/3), 39.5 vs 39.6 (2/3) | 1 / 3 / 10 % labels | FP (re-run) |
| R5 | Frozen probe, ATRNet-STAR test, SARMAE vs random crops | SSL on SARDet-100K: 16.5 vs 16.2 (2/3), 24.7 vs 23.5 (3/3), 34.5 vs 33.7 (3/3); SSL on FAIR-CSAR: 18.7 vs 17.6, 27.2 vs 25.9, 37.7 vs 36.2 (3/3 each) | 1 / 3 / 10 % labels. The 18.7 is the unrounded mean 18.75 on a rounding edge (18.8 if each repeat is rounded first) | FP (re-run) |
| R6 | Fine-tuned, ATRNet-STAR test, brightness rule vs random crops | SSL on SARDet-100K: 26.1 vs 23.3 (3/3), 48.7 vs 46.6 (3/3), 73.9 vs 73.5 (2/3); SSL on FAIR-CSAR: 25.9 vs 24.1 (3/3), 47.8 vs 47.4 (3/3), 73.9 vs 74.4 (0/3) | 1 / 3 / 10 % labels | CL, ids `x_cp_S2`, `x_cp_S1`, `x_cp_F2`, `x_cp_F1` (re-run) |
| R7 | Over the 6 independent SSL-model pairs of the two scene sets (each pair averaged over its 3 label amounts) the brightness rule is higher than random crops in every pair, frozen and fine-tuned | frozen 6 of 6; fine-tuned 6 of 6; exact two-sided sign test for 6 of 6: p = 0.031 | ATRNet-STAR test | FP; CL (re-run, `verify3.py`); p-value from `1_ledger.md` section 5 |
| R8 | Smallest single frozen paired difference of the brightness rule in the scene sets, and the repeat noise | smallest +2.01 points (SSL on FAIR-CSAR, 1 % labels, repeat 1); pooled SD of one paired difference 0.5 to 0.6 points, so the smallest difference is about four times the noise | frozen probe, ATRNet-STAR test | FP (difference re-run); pooled SD from `1_ledger.md` section 5 (note, not re-run) |
| R9 | Share of the frozen distance to SSL on ATRNet-STAR itself (random crops) that the brightness rule closes | SSL on SARDet-100K: 24 %; SSL on FAIR-CSAR: 17 % | frozen probe, ATRNet-STAR test, 10 % labels | FP (re-run, `verify3.py`) |
| N1 | Frozen probe, ATRNet-STAR test, SSL on ATRNet-STAR, finder vs random crops | brightness rule: 30.7 vs 30.3 (2/3), 43.0 vs 43.1 (1/3), 56.3 vs 56.5 (1/3); DINOSAR map at 10 %: 55.8 vs 56.5 (0/3) | 1 / 3 / 10 % labels | FP (re-run) |
| N2 | Fine-tuned, ATRNet-STAR test, SSL on ATRNet-STAR, brightness rule vs random crops | 35.7 vs 34.7 (3/3); 56.5 vs 56.7 (1/3); 77.4 vs 77.8 (0/3) | 1 / 3 / 10 % labels | CL, ids `x_cp_V2`, `x_cp_V1` (re-run) |
| N3 | SSL on ATRNet-STAR, SARMAE vs random crops, ATRNet-STAR test | frozen: 29.7 vs 30.3, 41.9 vs 43.1, 54.7 vs 56.5 (0/3 each); fine-tuned at 1 % labels: 33.2 vs 34.7 (0/3) | 1 / 3 / 10 % labels | FP; CL (re-run) |
| N4 | Frozen probe, SSL on SARDet-100K, brightness rule vs random crops on the two chip tests (mean per-class accuracy) | SARDet-100K chips: 78.1 vs 78.3 (1/3), 87.1 vs 87.7 (1/3), 92.3 vs 92.8 (0/3); FAIR-CSAR chips: 24.0 vs 24.4 (1/3), 26.6 vs 26.8 (2/3), 34.0 vs 33.7 (2/3) | 1 / 3 / 10 % labels | FP (re-run) |
| N5 | Frozen probe, SSL on FAIR-CSAR, SARDet-100K chip test, 10 % labels | DINOSAR map 90.0 vs random crops 91.4 (0/3); brightness rule 90.2 vs 91.4 (0/3) | mean per-class accuracy | FP (re-run); "solid" by the rule in `1_ledger.md` section 4 |
| N6 | Brightness rule vs random crops over all frozen chip-test comparisons | 18 comparisons (2 chip tests x 3 sets of SSL images x 3 label amounts): 0 are 3/3 higher, 4 are 0/3 | frozen probe | FP (re-run, counted from `verify_out.txt`) |
| N7 | SSL is visible on the chip tests: frozen, random crops (SSL on SARDet-100K) vs no SSL | SARDet-100K chips 92.8 vs 83.1; FAIR-CSAR chips 33.7 vs 26.6 | 10 % labels, mean per-class accuracy | FP (re-run) |
| N8 | SARDet-100K detection (mAP x 100), brightness rule vs random crops | SSL on SARDet-100K: 18.1 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 (3/3 each); SSL on FAIR-CSAR: 17.3 vs 17.2 (1/3), 22.4 vs 22.7 (0/3), 30.2 vs 30.0 (3/3); SSL on ATRNet-STAR: not run (12 combinations = 4 placements x 3 label amounts) | fine-tuned, 1 / 3 / 10 % labels | `tracker/data/detection.json`, ids `d_cp_S2`, `d_cp_S1`, `d_cp_F2`, `d_cp_F1` (re-run); "12" from `1_ledger.md` section 2 |
| N9 | Frozen scores are far below fine-tuned scores | best cross-dataset frozen score 39.6 (SSL on SARDet-100K or FAIR-CSAR, DINOSAR map); no SSL fine-tuned 72.0; brightness rule, SSL on SARDet-100K: 39.1 frozen vs 73.9 fine-tuned | ATRNet-STAR test, 10 % labels | FP; CL (re-run) |
| M1 | Share of the frozen model's response inside the vehicle box on ATRNet-STAR test chips, brightness rule vs random crops | SSL on SARDet-100K 27.5 % vs 24.4 % (3/3); SSL on FAIR-CSAR 27.7 % vs 24.9 % (3/3); SSL on ATRNet-STAR 34.4 % vs 32.9 % (3/3) | 1,000 test chips, frozen models | LK (re-run) |
| M2 | Response share inside labeled boxes, placed model vs its random-crop partner, counted over all model pairs | brightness rule higher in 27 of 27; DINOSAR map 27 of 27; SARMAE 13 of 27 | 3 test sets x 3 sets of SSL images x 3 repeats | LK (re-run, `verify2.py`) |
| M3 | Share of ATRNet-STAR test chips where the frozen model's strongest response lies inside the vehicle box, brightness rule vs random crops (a measure that is NOT consistent across the sets of SSL images) | SSL on SARDet-100K 69.6 % vs 53.1 % (3/3); SSL on FAIR-CSAR 72.2 % vs 70.8 % (2/3); SSL on ATRNet-STAR 79.7 % vs 90.8 % (0/3) | 1,000 test chips, frozen models | LK (re-run) |
| M4 | Rank correlation (Spearman) over the 9 variants (3 finders x 3 sets of SSL images) between the change in crop content and the frozen gain on the ATRNet-STAR test | drop in plain-background small crops: +0.87 at 1 %, 3 % and 10 % labels; over the 6 scene variants +0.89, +0.83, +0.83; rise in "object in center or at least half an object" crops: +0.47 | frozen probe; the 9 points are not independent | ME; FP (re-run, `verify.py`) |
| M5 | Frozen gain per point of plain-background crops removed, brightness rule and DINOSAR map, both scene sets; and the straight-line guess for ATRNet-STAR chips | 0.15 to 0.19 points per point at 3 % and 10 % labels; a line through the scene sets predicts about +1.3 to +1.6 for the 8.5 points removed on ATRNet-STAR chips | frozen probe, ATRNet-STAR test | `2_where_it_helps.md` section (a) (note, not re-run; inputs K1 and R1 to R3 re-run) |
| M6 | The two scene sets differ with random crops and are close with brightness-rule crops (SSL on FAIR-CSAR vs SSL on SARDet-100K) | random crops: 17.6 vs 16.2, 25.9 vs 23.5, 36.2 vs 33.7; brightness rule: 19.8 vs 19.3, 28.9 vs 28.6, 39.5 vs 39.1 (within 0.5 points) | frozen probe, ATRNet-STAR test, 1 / 3 / 10 % labels | FP (re-run) |
| M7 | Validation accuracy during fine-tuning (800 validation chips, mean of 3 repeats), brightness rule vs random crops | SSL on SARDet-100K, 10 % labels: epoch 1 28.7 vs 22.1; epoch 12 66.8 vs 66.5; epoch 30 71.5 vs 72.0; mean lead +3.4 (epochs 1 to 5), +0.6 (6 to 15), -0.3 (16 to 30). 1 % labels: mean lead +3.1, +4.3, +3.7. SSL on FAIR-CSAR, 10 % labels: epoch 1 29.4 vs 27.2; mean lead +0.7 in epochs 1 to 5 | ATRNet-STAR fine-tunes | CL, field `val_curve` of `x_cp_S1`, `x_cp_S2`, `x_cp_F1`, `x_cp_F2` (re-run, `verify.py`) |
| M8 | Rank agreement between frozen and fine-tuned scores among the 24 scene-pool models, after removing each set's and repeat's mean | +0.88 (1 % labels), +0.72 (3 %), +0.02 (10 %) | ATRNet-STAR test | FP; CL (re-run, `verify3.py`) |
| M9 | Number of weight updates in one fine-tune | roughly 300, 900 and 3,000 at 1 / 3 / 10 % labels (30 epochs, batch 64; labeled images 653, 1,963, 6,542) | ATRNet-STAR fine-tunes | FP field `n_train`; fine-tune settings in `1_ledger.md` section 2 (re-run, `verify3.py`) |
| M10 | ATRNet-STAR vehicles are not centered, and off-center vehicles gain as much | box covers the chip center in 64.7 % of 29,284 test chips; fine-tuned, 1 % labels, SSL on SARDet-100K, brightness rule vs random crops: box covers the center 29.3 vs 26.4 (3/3); box does not cover the center 20.4 vs 17.5 (3/3) | ATRNet-STAR test | ATRNet-STAR test `.xml` boxes cached in `scratch/why/atr_test_geom.npz`; `SARDet_to_ATR/outputs/finetune/*cp_*/eval_test/predictions.csv` (re-run with the why agent's `scratch/why/t8_offset.py`) |
| M11 | Final DINO loss, placed vs random crops (mean of 3 repeats) | lower in 27 of 27 placed runs; SSL on SARDet-100K: brightness rule 0.59 vs random crops 0.87; SSL on ATRNet-STAR: 0.65 vs 1.35 | last SSL epoch | `CropPlacement/outputs/ssl/*/history.csv` (re-run, `verify.py`; "27 of 27" checked on the 9 means and all listed runs) |
| M12 | Linear probe for the source dataset of a scene, brightness rule vs random crops | SSL on SARDet-100K 96.0 % vs 96.8 % (0/3); SSL on FAIR-CSAR 94.5 % vs 95.2 % (0/3) | 4,000 SARDet-100K validation scenes, frozen models | `CropPlacement/outputs/probes/*/probe_results.json` (re-run, `verify2.py`) |
| M13 | Object size in the test pictures | ATRNet-STAR: vehicle box covers a median 12.6 % of the chip; chip tests: square window of 1.5 times the longer box side (at least 64 px) | test sets | `scratch/why/atr_test_geom.npz` (re-run); field `chip_rule` in `tracker/data/chips.json` and `fair_chips.json` (read) |
| M14 | Fine-tuned gain by vehicle size, brightness rule vs random crops | small 20.1 vs 17.2; medium 21.1 vs 18.9; large 37.2 vs 33.7 (3/3 each) | ATRNet-STAR test, 1 % labels, SSL on SARDet-100K | `CropPlacement/outputs/analysis/situations.json` (re-run, `verify4.py`) |
| M15 | The fine-tuned gain is broad over condition groups | 3/3 in 25 of 26 groups (SSL on SARDet-100K) and 23 of 26 (SSL on FAIR-CSAR) | ATRNet-STAR test, 1 % labels, brightness rule vs random crops | `CropPlacement/outputs/analysis/situations.json`, 26 condition groups without the vehicle types (re-run, `verify4.py`) |
| P0 | Predictions were committed before the results they concern; the frozen probe score was not predicted | P1 to P4: 2026-12-04 11:07; note 2 (P1b): 11:29; note 3 (P5, P6): 16:10; frozen probe results committed 2026-12-07 15:50 | git log | `CropPlacement/PREDICTIONS_2026-12-04.md`, `_note2.md`, `_note3.md`; read-only `git log` (re-run) |
| P1 | P1 held, P1b failed | SSL on ATRNet-STAR, brightness rule 35.7 vs random crops 34.7 (3/3), difference +1.0; P1 threshold: below +1.8; P1b range: +1.8 to +2.8 | fine-tuned, ATRNet-STAR test, 1 % labels | CL (re-run); prediction files |
| P2 | P2 held | DINOSAR map 35.7 vs random crops 34.7 (3/3), +1.0; threshold: below +2.5 | same | CL (re-run) |
| P3 | P3 failed | SARMAE 33.2 vs random crops 34.7 (0/3), -1.5; predicted range -1.0 to +1.0 | same | CL (re-run) |
| P4 | P4 held | brightness rule 18.1 vs random crops 17.6 (3/3; per repeat +0.06, +0.56, +0.59) | SARDet-100K detection, SSL on SARDet-100K, 1 % labels | `tracker/data/detection.json` (re-run) |
| P5 | P5 failed | big-drop sources: brightness rule 95.6 vs random crops 94.8 (3/3); small-drop sources: 91.4 vs 90.4 (2/3) | SARDet-100K chip test, SSL on SARDet-100K, fine-tuned, 1 % labels, share of chips classified right | `CropPlacement/outputs/analysis/situations.json`, group "Crop waste of the source (note 3, P5)" (re-run, `verify4.py`); same verdict in `1_ledger.md` section 6 |
| P6 | P6a held, P6b held as "not worse" | P6a: response share inside boxes, brightness rule 5.4 % vs random crops 4.9 % (3/3); ImageNet start 6.1 %; boxes cover 3.3 % of a picture. P6b: object vs empty crop, 89.0 % vs 88.7 % (2/3) | SARDet-100K test scenes, SSL on SARDet-100K, frozen models | LK (re-run) |
| I1 | Raw runs and tracker agree | 432 fine-tune scores, 0 mismatches; 351 frozen-probe lines | all clean runs | `1_ledger.md` section 2 (note, not re-run); 351 re-run from FP |
| I2 | Cleanliness report | 36 of 36 SSL runs finished; every listed check has 0 failures; best epoch picked on validation only | clean runs | `CropPlacement/outputs/verify/report.md` (read) |
| I3 | The frozen gain repeats on the validation chips, brightness rule vs random crops | 19.2 vs 15.2, 26.2 vs 21.9, 35.6 vs 31.2 (3/3 each) | frozen probe, SSL on SARDet-100K, 800 validation chips, 1 / 3 / 10 % labels | FP field `val_accuracy` (re-run, `verify3.py`) |
| L1 | DINOSAR crop ablation and setup | linear probe 22.84 (content-aware) vs 19.87 (random); ViT-S, 5 epochs, frozen only; SSL on 7 million mixed tiles | ATRNet-STAR 40-class test | `4_literature.md` section 2 (repository pages opened by the literature agent, not by me) |
| L2 | Van Gansbeke et al.: scene-centric vs object-centered SSL data after fine-tuning | VOC detection 53.0 vs 53.0 AP | optical | `4_literature.md` C1 (not opened by me) |
| L3 | Inkawhich 2025: model gaps shrink after adaptation | one pair about 36 points apart with frozen k-NN, about 4 after full fine-tuning | ATRNet-STAR tasks | `4_literature.md` C4 (not opened by me) |
| L4 | Optical crop-position results | Object-Aware Cropping: 58.6 vs 49.8 (OpenImages subset), 68.0 vs 67.5 (ImageNet); ContrastiveCrop: 64.89 vs 64.40 (ImageNet, MoCo v2) | optical | `4_literature.md` C2 (not opened by me) |
| L5 | Shaya 2026: ATRNet-STAR accuracy with the vehicle region zeroed out | 63.3 % | 40-class test | `4_literature.md` C2 (not opened by me) |
| L6 | IGARSS 2027 submission deadline as listed by third-party sites | around 10 or 11 January 2027 | not checked on the official site | `4_literature.md` section 5 (not opened by me) |
| C1 | Unit costs and where the models are | SSL run 417.83 to 467.01 wall minutes (7.0 to 7.8 hours) on one A100; ATRNet-STAR fine-tune 1.6 / 2.7 / 7.5 minutes at 1 / 3 / 10 % labels; 0 backbone files under `CropPlacement/outputs/ssl` on the PC; ATRNet-STAR folders `EOC_*` and `SOC_50classes` exist on the PC | clean runs | `CropPlacement/outputs/ssl/*/run_info.json` field `wall_minutes` (re-run); fine-tune minutes from `5_history.md` section d (note, not re-run); folder listing (checked) |
| G1, G2 | Speculations about the target condition (context-solvable tests; object size in the input) | no numbers of their own; they lean on M12, M13, M14, N5, P6 | not tested | section 7, link 5 |
| W4, W8 | Design facts used as weak points: ATRNet-STAR is both the only low-waste set and the only same-dataset set; 3 repeats, fine-tune seed 0, a single 3/3 cannot go below p = 0.25 in a two-sided sign test | 3 repeats; p = 0.25 | design | `1_ledger.md` sections 1 and 5 |

Cost arithmetic used in section 13 (multiples of C1): 3 SSL runs = 21 to 23 GPU hours; 4 runs = 28 to 31; 12 runs = 84 to 94; 6 runs = 42 to 47; 8 runs = 56 to 62. The "about 37,000 chips" in E2 is from `3_why.md` H2 (note, not re-run). These are rough planning figures, not measurements.

## Checks I ran, and doubts about the other notes

- All headline numbers in the five notes that I use were reproduced from the raw files (scripts above). I found no wrong number.
- Three places where a note's wording is stronger than the data, corrected in this story:
  1. `2_where_it_helps.md` says the null with SSL on ATRNet-STAR was "predicted in advance (P1, P2)". P1 and P2 were written for the fine-tuned score at 1 % labels, where the gain is 35.7 vs 34.7 (3/3). They hold because +1.0 is below their thresholds. The frozen null is extra information, not the predicted quantity.
  2. `3_why.md` describes the wash-out as "a head start that converges" from the SSL on SARDet-100K curves. With SSL on FAIR-CSAR the early lead at 10 % labels is small (29.4 vs 27.2 after epoch 1) although the frozen gain is clear. The explanation still fits, but the clean picture is from one of the two scene sets.
  3. Several notes quote "strongest response inside the vehicle box" (69.6 % vs 53.1 % with SSL on SARDet-100K). That measure does not move with SSL on FAIR-CSAR (72.2 % vs 70.8 %, 2/3) and falls with SSL on ATRNet-STAR (79.7 % vs 90.8 %, 0/3) [M3]. The response share inside boxes [M1, M2] is the measure that is consistent, so I use only that one.
- Rounding edges: SARMAE, SSL on FAIR-CSAR, frozen, 1 % labels is 18.7 or 18.8 depending on when rounding is applied (unrounded mean 18.75). No verdict changes.
- Not checked by me: the pooled noise estimate (R8), the line-fit figures in M5, the count of 432 matching fine-tune scores (I1), the older-run number (H1), the fine-tune minutes (C1), and all literature numbers (L1 to L6).

## TL;DR in plain words

- **What we tested and why.** Whether the project's clean results can carry a paper whose message is a rule: "placing DINO's crops on bright spots helps when the SSL pictures are mostly empty scenes, here is why, and here is where it stops helping." I rebuilt every number from the raw files and sorted each part of the explanation into measured, inferred or guessed.
- **What we found.** The effect is real and clean in one place: SSL on SARDet-100K or FAIR-CSAR scenes, then recognizing ATRNet-STAR vehicles, with frozen features (for example 28.6 vs 23.5 at 3 % labels) or with 1 % labels after fine-tuning (26.1 vs 23.3). Why fine-tuning hides it at 10 % labels is well explained by the learning curves. That the gain goes with the share of empty crops removed fits the data but is not proven as the cause. Why the two other chip tests show nothing is not explained at all. Of the 8 predictions written in advance, 5 held and 3 failed, and the main frozen number was not one of them.
- **How good or bad for the story.** Good enough for an honest IGARSS paper today, and the "when and why" framing is the one that turns the tie with DINOSAR, the nulls and the failed predictions into content. Not yet good enough to call it a rule: one target dataset, one unexplained boundary, two untested confounds.
- **What is next.** Write new predictions first, then three checks that need no backbone training (frozen probe on masked and re-cut chips, on a second vehicle set, and with recomputed BatchNorm and k-NN). If those support it, one SSL experiment of about 21 to 31 GPU hours (redraw empty crops, or a dose curve) decides whether "empty crops" is really the cause.
