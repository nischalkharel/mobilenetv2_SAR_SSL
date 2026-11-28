# Program-committee review: compact-model SAR self-supervised learning study (draft framing of 2026-11-28)

Reviewer stance: skeptical PC member for IGARSS, a CVPR Earth-vision workshop, or a remote-sensing journal (TGRS / JSTARS / GRSL). I read `BRIEF.md`, `tracker/web/story_data.js` (all 17 findings, with their per-repetition numbers, caveats and prior work), `RESEARCH_STATUS.md`, and `preprocessing_dataset/SUBSETS.md` for the ATRNet-STAR split. I recomputed the key statistics from the per-repetition differences quoted in those files (paired t over the three repetitions, two-sided, df = 2, critical t = 4.30). No training was run.

## 1. Summary of the submission (as planned)

The study asks whether a compact CNN (MobileNetV2, 2.2 M backbone parameters, ImageNet start) gains from self-supervised learning (SSL) on unlabeled SAR imagery, and what kind of SSL works when the unlabeled data are large scenes but the target task is small object chips. Three pools (ATRNet-STAR vehicle chips, SARDet-100K scenes, FAIR-CSAR 1 m tiles), three standard methods (DINO, LeJEPA, SparK), and four tests (ATRNet-STAR 40-class chip accuracy, SARDet-100K detection mAP, a SARDet-100K chip test, a FAIR-CSAR 22-class chip test) at 1 / 3 / 10 % labels, three repetitions each.

Main results the authors would claim:

1. In-domain SSL on ATRNet-STAR chips helps a lot at 1 % labels (20.7 to 35-36 %).
2. Plain DINO and LeJEPA trained on SARDet-100K scenes transfer to ATRNet-STAR and FAIR-CSAR chips worse than the ImageNet start (DINO -3.0 at 1 %; LeJEPA -8.5), while SparK transfers positively, and plain DINO from FAIR-CSAR tiles also transfers positively (+1.8 / +4.1 / +2.4). Re-selecting SARDet-100K content (dense, sparse, land, sea, random half) does not change the sign.
3. "Object-window" DINO (RegionDINO object-only: views cut only around label-free bright regions, whole-scene views dropped) is the best cross-dataset result from both scene pools (+9.4 / +7.1 / +1.4 over DINO from SARDet-100K to ATRNet-STAR), and it beats a size-matched random-window control on every repetition when the test is ATRNet-STAR. On SARDet-100K detection the gain (+1.6 mAP) is matched by the random control; on a chip pool the recipe hurts.
4. Two "better" region finders (SARMAE attention, DINOSAR's gradient content map) center on annotated objects 2 to 4 times as often as the brightness rule but do not transfer better.
5. Novelty is positioned against DINOSAR (Nov 2026), which already published content-aware multi-crop for SAR SSL at ViT scale.

The planned paper spine is a 3 x 3 grid (SSL pool x test dataset) repeated for the standard methods, for object windows, and for the alternative finders.

## 2. Strengths

- **Controls that most of the related literature lacks.** The size-matched random-window control is the most valuable design element in the study. It separates "smaller views" from "views placed on structure", which DINOSAR, SoCo-style work and the remote-sensing crop papers do not do. The window-size sweep (32 to 512 px) adds a third reading of the same question.
- **Large, consistent headline effect.** Object windows minus plain DINO, SARDet-100K to ATRNet-STAR at 1 %: +10.5 / +9.3 / +8.5 (paired t = 16, 95 % CI +6.9 to +11.9). Object windows minus their own control at 1 %: +7.3 / +6.0 / +5.4 (t = 11, CI +3.8 to +8.6). These survive any reasonable noise model, including the ~2-point spread the authors quote between differently trained networks.
- **Replication across a second pool and a second chip test.** The FAIR-CSAR pool reproduces the placement effect on ATRNet-STAR (+2.8 / +1.2 / +0.7 over control, all repetitions), and the SARDet-100K to FAIR-CSAR test reproduces the repair (+3.9 / +4.2 / +4.1 over DINO).
- **Negative results are kept and explained honestly.** The chip-pool failure, the detection null for placement, the saturated SARDet chip test, and the failed empty-view hypothesis are all reported. This is unusual and to the authors' credit.
- **Negative transfer from a scene archive below ImageNet**, on two chip tests, with a clean counterexample archive. I am not aware of a SAR paper stating this as a finding.
- **Engineering hygiene:** leakage-checked manifests, near-duplicate removal for validation, shared SSL engine, step-matched pools, per-run provenance.

## 3. Weaknesses, ranked by how likely each is to cause rejection

### W1. The ATRNet-STAR test set has near-copies in training, and this does not "inflate every method equally" (high risk)

`SUBSETS.md` records that 12,779 of 15,321 pose groups (same vehicle, band, depression, azimuth; different polarizations or passes) have images in both official train and test. Every headline number is on this test.

- For fine-tuning this affects every method similarly, as the authors say.
- For SSL it does not. The in-domain pool (ATRNet-STAR train chips) contains near-copies of about 83 % of test pose groups. Every in-domain SSL result (35-36 % at 1 %) and the whole "same-dataset vs cross-dataset" contrast of the grid's diagonal are therefore partly transductive. The cross-dataset pools never see those near-copies.
- A feature that is good at instance matching (recognizing one specific vehicle at one specific pose) is rewarded by this test. Object-focused features may be favored for that reason rather than for category-level understanding. I cannot tell without a clean test.

Published foundation-model results on ATRNet-STAR use SOC-50 and also report EOC (cross-scene 35-49 %, depression-angle) settings, which do not have this problem. A reviewer who knows the benchmark will raise this first.

### W2. Statistical evidence is thin outside the headline comparison, and some "ties" are not ties (high risk)

- **Effective sample size is three.** The three budgets of one repetition share one SSL run, so "9 of 9" is three independent units, and the best possible two-sided sign test on three units is p = 0.25. "27 of 27" for the gradient-map finder is six SSL networks and six controls, not 27 trials. The story page says this in a footnote. The paper must say it in the main text and use a test that respects the nesting.
- **The fine-tune seed is fixed.** All the quoted spreads exclude fine-tune noise. On detection the authors measured that noise once at "about one point". The detection gain of object windows (+1.7 / +1.5 / +1.7 mAP, sd 0.12) looks very significant only because the noise source of the same size was held constant. With fine-tune noise of ~1 mAP and n = 3, the detection gain is plausible but not established.
- **The SARMAE finder is not a tie with the brightness rule at 1 %.** -1.7 / -2.6 / -1.4 gives t = -5.3, 95 % CI -3.5 to -0.3, which excludes zero under the authors' own paired test. The gradient-map finder at 3 % (+0.7 / +0.9 / +1.3, CI +0.2 to +1.7) also excludes zero. The text discounts both under a "two-point floor between differently trained networks". That floor is reasonable but ad hoc and was not set in advance. A reviewer will see it as applied when convenient.
- **The equivalence claims cannot be supported at n = 3.** Gradient map minus rule at 1 %: -0.1 / -2.2 / +0.6, CI -4.2 to +3.1. "Ties the rule" means "no difference detected within about 4 points". The paper must not say "equal" or "precision does not matter".
- **Several FAIR-CSAR chip-test claims are not significant by the paired test.** Plain DINO on FAIR tiles minus no SSL: at 1 %, +5.7 / +1.5 / -0.1 (CI -5.1 to +9.8); at 3 %, CI -0.8 to +8.4. Object windows minus DINO, SARDet-100K to FAIR chips, at 3 % and 10 %: CIs -1.2 to +9.6 and -1.5 to +9.7. Only the 10 % gain for in-domain DINO and the 1 % repair are tight. The "+2.4 / +3.8 / +4.0, every budget" phrasing overstates the evidence.
- **On FAIR-CSAR chips the control choice decides the placement effect.** The three size-matched controls spread 3.8 points at 1 % (28.8 / 25.0 / 26.3) while the finders sit at 28.5 to 28.9. The brightness rule does not beat its own control there (-0.2 at 1 %). Placement on this test is not established.

### W3. The SARDet-100K test column carries almost no information (high risk for the grid framing, low risk for an object-window paper)

- The chip test is saturated. With no SSL it already scores 81 % mean per-class (92 % overall) at 1 %, with per-repetition spread up to 7.6 points (no SSL 82.9 / 80.5 / 79.6; DINO 86.4 / 81.5 / 78.8). Plain DINO minus no SSL is +1.3 (CI -4.1 to +6.6). Every method is null on it. The source collection nearly names the class (94.7 %), so it is a source-style test, not an object test.
- Detection is a different task with a different head. Every plain method sits within a point of the ImageNet start. The only effect, +1.6 mAP from small windows, is matched by the random control, so detection cannot distinguish the paper's main variable (placement).
- The off-diagonal detection entries (ATRNet-STAR pool to detection, FAIR-CSAR pool to detection) were never run. The column is in practice one same-dataset entry plus a null chip test.

In a 3 x 3 grid this column will be read as a third of the evidence. It is closer to a sanity check that the method does not hurt the archive's own task.

### W4. The archive comparison is confounded on at least six axes, and the paper's "the archive decides the sign" is stronger than what was measured (high risk)

SARDet-100K and FAIR-CSAR differ in:

1. sensor mix and resolution (nine collections, 0.1 to 25 m, versus Gaofen-3 at 1 m);
2. upscaling (78 % of SARDet-100K images are 256 px or smaller and stretched to 512 before views are cut; FAIR tiles are native 512);
3. class content (mostly ships at sea versus airports, ports and cities);
4. pile size (94,034 versus 19,036 images);
5. passes and warm-up (100 versus 500 passes; warm-up 14,690 versus 2,970 steps; steps matched);
6. collection mixing (nine sources versus one).

The pool-composition test addressed only content within SARDet-100K, and every subset kept 72-88 % upscaled images. So the one manipulation that was run could not have tested the two leading candidates (upscaling, sensor mix). With two archives, "the archive decides the sign" is an anecdote with n = 2. SparK's positive transfer from the same archive is unexplained, which further limits the claim to view-matching methods.

The upscaling hypothesis is cheap to test in both directions (see experiment E5). Until then the paper should say that negative transfer occurred from one of two archives and that the cause is unknown.

### W5. The "brightness rule ties smart finders" result may reflect the window recipe, not placement quality (medium-high risk)

The finders differ in how often a region center sits on an annotated object (rule 6-7 %, SARMAE 12 %, gradient map 23-24 %). But the brief's own finder statistics show that the share of annotated boxes reached by the windows is about the same for all three (56-62 %). The window recipe (1.4-2.2x context margin, magnification capped at 2, sqrt(area) weighting, minimum-size filter) evens out the finders' precision. The tie is what you would expect if the windows contain the same things whichever finder places them. That means the experiment never varied the quantity that should matter.

Two simpler explanations have not been ruled out:

- **"Not empty" rather than "on an object".** Random windows on SARDet-100K contain no bright structure 27 % (wide) and 42 % (small) of the time. All three finders key on brightness or contrast. The placement gain could be entirely "never feed DINO an empty view", which a random window resampled until it contains bright structure would reproduce. The pool-composition test does not settle this, because it used plain DINO's whole-scene views, not small windows.
- **Size distribution leaking into the comparison.** Raw finder-versus-rule differences mix placement with window-size distribution. The SARMAE finder is 1.9 below the rule at 1 %, but its own control is 2.5 below the rule's control (18.4 vs 20.9). Measured against its own control, SARMAE places views as well as or better than the rule (+6.9 vs +6.3). The paper reports both readings but draws the conclusion from the raw one.

Missing controls: an oracle finder (windows on the annotated boxes, labels used only for placement), a "bright but not object" finder (rule regions with every box-overlapping region removed), and a structure-rejection random control. Without them, "placement on bright structure" and "finder precision does not matter" are both untested explanations, not findings.

### W6. No comparison with a published SAR foundation model, and no larger reference (medium-high risk; high at a journal)

The paper's selling point is teaching compact models. A reviewer will immediately ask:

- How close does 27 % (cross-dataset) or 35 % (in-domain) at 1 % labels come to SARATR-X, SARMAE, or DINOSAR fine-tuned under the same 1 / 3 / 10 % protocol?
- How does the cost compare (parameters, MACs, CPU latency)?
- Would distilling from one of those models into MobileNetV2 beat SSL on the compact model directly?

SARMAE is already on disk and was used only as a region finder. Note the leakage caveat: several of these models pretrained on ATRNet-STAR SOC-40 train, and SARMAE pretrained on SARDet-100K. That has to be stated, and it makes the near-duplicate problem in W1 worse for them.

Also missing: a frozen evaluation (k-NN or linear probe). DINOSAR and the AFRL report use frozen evaluations on ATRNet-STAR, so without one there is no way to place the numbers next to theirs. There is also no second compact architecture, so the "compact-model" framing rests on one network.

### W7. The grid has more gaps than entries for the methods it names (medium risk for the grid framing)

| SSL pool \ test | ATRNet-STAR chips | SARDet-100K (detection) | FAIR-CSAR chips |
|---|---|---|---|
| ATRNet-STAR chips | DINO, LeJEPA, SparK; object windows (hurts) | not run | not run |
| SARDet-100K scenes | DINO, LeJEPA, SparK; object windows; both finders | DINO, LeJEPA, SparK; object windows; SARMAE finder (1 repetition) | DINO only; object windows |
| FAIR-CSAR tiles | DINO only; object windows; both finders | not run (only the saturated chip test) | DINO only; object windows; both finders |

On informative tests, 12 of the 27 standard-method entries exist. LeJEPA and SparK were never trained on FAIR-CSAR. Object windows were given only to DINO, so milestone 3 cannot be "the same grid for DINO / LeJEPA / SparK". The ATRNet-STAR row is a chip pool, not a scene pool, so the object-window method is expected to fail there (and does). The diagonal also mixes "same dataset" with "chips instead of scenes", "near-duplicates of the test" (W1), "fewer steps" (65k chips x 100 passes is about 102k steps versus about 147k for the scene pools), and, for FAIR-CSAR, "500 passes". As a grid, the diagonal-versus-off-diagonal reading is not interpretable.

### W8. Under-trained and unevenly trained FAIR-CSAR runs (medium risk)

The 100-pass FAIR runs reached DINO loss 4.6, the 500-pass runs 2.6, and the SARDet-100K runs 0.74. The authors themselves showed that the FAIR chip-test conclusion changed between 100 and 500 passes. There is no evidence that 500 passes has converged. Two archive comparisons (FAIR better than SARDet-100K for plain DINO; FAIR to ATRNet-STAR placement smaller than SARDet-100K to ATRNet-STAR placement) depend on these runs. The loss values are not comparable across pools, but a reviewer will ask for a training curve showing that downstream accuracy has plateaued, or for a 1,000-pass point on one repetition.

### W9. Claims phrased beyond what was measured (medium risk, easy to fix)

- "Object windows fix transfer": the result is still 7 points below in-domain SSL at 1 %, is null on same-archive detection placement, and hurts on a chip pool. Say "repairs the negative transfer from scene archives to chip tests".
- "Negative transfer is SARDet-specific" or "the archive decides the sign": two archives, one method family. Say "occurred from one of two archives".
- "Placement matters only when the test is object chips from another dataset": FAIR-to-FAIR is same-dataset and shows placement at 10 %. SARDet-100K to FAIR (cross-dataset) shows mostly a size effect. The rule as stated does not fit the FAIR test.
- "Finder precision does not matter": tested only from 6 to 24 % center precision, with equal reach (W5). Say "within the range tested, a more precise finder did not transfer better".
- "Neither foundation model nor content map beats the rule": true. "Ties" is not true for SARMAE at 1 % (W2).
- "27 of 27 comparisons positive": rephrase as six networks and their controls.
- "SSL helps SAR" (milestone 1): measured from an ImageNet start only, with no random-start control and on a test with near-copies in the pool.
- The response maps ("where the network looks"): no background-only or vehicle-removed control and no significance test. Published work shows ATRNet-STAR accuracy of 63 % with the vehicle removed, so background shortcuts are a live alternative.

### W10. Smaller issues

- Mean per-class accuracy on FAIR-CSAR at 1 % rests on about 5 chips for the rarest classes. Report a per-class breakdown or a bootstrap over classes.
- The FAIR-CSAR test is separated by date, not place (14 scenes of the same harbor on different dates). The validation slices overlap pool slices in pixels.
- Different code paths for the whole-archive reference and the archive subsets (agree within about a point) make sub-point pool-composition differences uninterpretable. The authors say so; good.
- The metadata-grouped DINO result (+5.6 at 1 %) has its key controls on one repetition and depends on a viewing angle unavailable at deployment. Drop it or move it to an appendix.
- Equal passes are not equal compute (LeJEPA about 1.9x DINO). Report GPU-hours beside every SSL result.
- The SARMAE finder's pretraining includes SARDet-100K, so the SARDet-100K tests are not clean for it (stated; keep it in the main text).

## 4. Questions to the authors

1. What fraction of ATRNet-STAR test chips have a same-pose-group image in your SSL pool, and how do the headline numbers change on the test chips whose pose group has no training image?
2. Do the three repetitions use three different labeled draws? The no-SSL ATRNet-STAR results at 1 % are 20.7 / 20.8 / 20.7, which is surprisingly tight for different 654-image draws.
3. What happens to the placement gain if random windows are resampled until they contain bright structure at the same rate as the finders' windows?
4. What do windows placed on the annotated boxes (oracle) give? Is there any headroom above the brightness rule?
5. Why does SparK transfer positively from SARDet-100K when DINO and LeJEPA do not? Does SparK also degrade if FAIR-CSAR is upscaled the way SARDet-100K is?
6. Is the 500-pass FAIR-CSAR run converged in downstream accuracy?
7. Where does a published SAR foundation model (SARMAE, SARATR-X, DINOSAR) land under your exact 1 / 3 / 10 % protocol, and at what CPU cost?
8. Does the object-window recipe help LeJEPA, the method hurt most by scene SSL (-8.5 at 1 %)?
9. Does the effect hold for a second compact architecture (MobileNetV3, EfficientNet-B0) and shrink for a larger one (ResNet-50), as small-model SSL literature predicts?
10. Why is the decision floor two points? Will you state equivalence margins before the final re-run?

## 5. Minimum additional experiments that would move my score to accept

Ordered by cost. Items E1 to E5 are what I would require. E6 and E7 are what I would require at a journal.

- **E1. Clean ATRNet-STAR test (no training).** Re-score every existing ATRNet-STAR fine-tune on the subset of official test chips whose pose group has no image in training. Report it next to the official number. Better still, add one ATRNet-STAR EOC test (cross-scene or depression) for the headline methods: no SSL, DINO from each pool, object windows from each pool, in-domain DINO. Cost: evaluation only for the first part, about 30 fine-tunes for the second.
- **E2. Proper variance on the headline comparisons.** For no SSL, plain DINO, object windows and the size-matched control, on SARDet-100K to ATRNet-STAR, FAIR-CSAR to ATRNet-STAR, and SARDet-100K detection:
  - add two more SSL seeds (five in total) for the SARDet-100K to ATRNet-STAR set;
  - vary the fine-tune seed (three per backbone) everywhere;
  - analyze with a nested model (SSL run as the unit, fine-tune seed within it);
  - declare an equivalence margin (for example ±2 points) before the run, and use two one-sided tests for every "tie".

  Cost: about 8 SSL runs plus fine-tunes.
- **E3. Placement controls on SARDet-100K to ATRNet-STAR, three seeds each:**
  - (a) size-matched random windows resampled to contain bright structure at the finders' rate;
  - (b) oracle windows on the annotated boxes (labels used for placement only);
  - (c) bright-but-not-object windows (rule regions with box-overlapping regions removed).

  Report every finder as gain over its own size-matched control, not raw. This directly answers W5 and tells the reader what "placement" means. Cost: 9 SSL runs.
- **E4. One published SAR foundation model under the same protocol.** Fine-tune SARMAE ViT-B (already on disk) or SARATR-X on ATRNet-STAR and FAIR-CSAR chips at 1 / 3 / 10 %, three draws. Add a k-NN or linear-probe column for the headline MobileNetV2 backbones so the numbers sit next to DINOSAR and the AFRL report. Add parameters, MACs and single-thread CPU latency for both. State pretraining overlap. Cost: fine-tunes only, plus a few hours of CPU profiling.
- **E5. One causal test of the archive difference, run in both directions.** Plain DINO, three seeds, step- and warm-up-matched:
  - (a) FAIR-CSAR tiles degraded through SARDet-100K's pipeline (downsample to 256, upsample to 512);
  - (b) the native-512 part of SARDet-100K (about 20k images, which also matches FAIR's pile size), or the single-collection SAR-AIRcraft pool.

  If (a) turns negative and (b) turns positive, the paper has a mechanism. If not, it has a sharper null. Cost: 6 SSL runs. This also addresses equal pile sizes.
- **E6 (journal; strongly advised for a workshop). Generality of the method.** Object windows plus control for LeJEPA from SARDet-100K, and the headline set (no SSL, DINO, object windows, control) for one second compact architecture. Cost: about 12 SSL runs.
- **E7 (journal). Fill or drop the SARDet-100K column.** Either run ATRNet-STAR-pool and FAIR-pool backbones on SARDet-100K detection with fine-tune seeds varied, or replace the column with a test that can separate methods. A ship-chip test (OpenSARShip or FUSAR-Ship) is the natural choice: it would also test whether SARDet-100K's sea content helps where the target matches it.

Also required, at no cost: rewrite every claim listed in W9, report effective n, and put the near-duplicate and leakage statements in the main text.

## 6. Which of the five milestones is strongest and which is weakest

- **Strongest: milestone 3 (object-window training with its size-matched control).** It is the only result with a large effect, a tight interval, a proper control, and replication from two pools and on two chip tests. It is also the only part not already published. DINOSAR has content-aware crops but no same-size control, no dropped scene views, no negative cases, and no compact CNN. Its limits (detection null, chip-pool failure, weak placement on FAIR chips) are informative boundaries rather than holes.
- **Second: the negative-transfer half of milestone 2.** Scene SSL from SARDet-100K below ImageNet on two chip tests, with FAIR-CSAR as a counterexample. It is new and striking but unexplained (W4), and the archive statement rests on two archives.
- **Solid but not novel: milestone 1.** It is a baseline paragraph, and it carries the W1 caveat more than any other result, because it is the in-domain, near-duplicate-exposed setting.
- **Weakest: milestone 4 (better finders).** It is a null whose intervals are ±3 to 4 points. One of its "ties" is nominally a significant loss. It compares finders that all key on brightness and whose windows reach the same share of objects. It has no oracle. As a stand-alone milestone it invites the W5 critique. As a robustness paragraph inside milestone 3 ("a cheap, teacher-free rule is as good as a 1.3 GB foundation model's attention, within ±3 points"), it is useful.
- **Milestone 5 (novelty)** is a related-work section, not a result. After DINOSAR, the paper's novelty is the decomposition (size versus placement with matched controls), the negative-transfer finding, and the compact-model setting. The 3 x 3 grid itself is not novel.

## 7. Is the 3 x 3 grid the right spine?

No. The grid is a good appendix table and a poor spine, for four reasons:

1. A third of it (the SARDet-100K column) cannot separate methods.
2. Fewer than half of its standard-method entries exist.
3. The diagonal is confounded (chip pool, near-duplicates, steps, passes), so the "same versus cross dataset" reading that a grid invites cannot be supported.
4. It turns the paper into a benchmark, which reviewers judge on completeness, and completeness is where this work is weakest.

A stronger spine is a question-driven one, built on the part that is solid:

> **"Scene archives can hurt compact SAR models; small views placed on bright structure repair it."**
> (1) The problem: plain view-matching SSL on a scene archive can transfer below ImageNet to object chips (two chip tests, two methods), but not from every archive (FAIR-CSAR), with the archive-cause test (E5).
> (2) The decomposition: size-matched controls and the size sweep separate view size from view placement. Placement is worth about 6 points at 1 % labels on ATRNet-STAR from both pools; size alone is what helps same-archive detection.
> (3) What "placement" means: oracle, non-empty random and bright-but-not-object controls (E3), plus the SARMAE and gradient-map finders as a robustness paragraph.
> (4) Boundaries: chip pools, same-archive detection, FAIR chips.
> (5) Cost and context: a published foundation model under the same protocol, and CPU latency (E4).

The grid entries all still appear, as one results table organized by this question. For IGARSS (four pages), (1) plus (2) plus the boundaries alone is a complete paper today, provided the claims are rephrased (W9) and E1 is added.

## 8. Score

- **CVPR Earth-vision workshop or journal, as currently framed (grid spine, current evidence):** weak reject, 2 / 5 (journal: major revision). Confidence 4 / 5. The headline effect is real, but W1, W3 and W5 would be raised by any SAR-literate reviewer, and the grid framing puts the weakest evidence in front.
- **IGARSS, re-framed around the object-window result with the W9 wording fixes and E1:** weak accept.
- **With E1 to E5 done and the question-driven spine:** accept at a workshop, and a credible journal submission once E6 and E7 are added.

## TL;DR

- **What was tested and why:** whether a small MobileNetV2 learns useful radar features from unlabeled SAR, and how to make SSL on big scene archives help small object chips. The test grid covers three SSL pools, three SSL methods and three test datasets, plus object-window training with size-matched random controls and three region finders.
- **What a skeptical reviewer finds:** one result is strong and new. Cutting DINO's views around bright structure beats plain DINO by about 9 points and its own size-matched random control by about 6 points at 1 % labels on ATRNet-STAR, from both scene archives, on every repetition, with a tight interval. Much of the rest is weaker than written:
  - the ATRNet-STAR test has near-copies of most test vehicles in the in-domain SSL pool;
  - the SARDet-100K column cannot separate methods;
  - the archive comparison is confounded by resolution, upscaling, content, size and passes;
  - the "finders tie" result is a ±3-4 point null in which one finder is actually worse at 1 %, and all finders' windows reach the same share of objects;
  - only three SSL runs per comparison, with the fine-tune seed fixed;
  - no published foundation model run under the same protocol.
- **How good or bad for the story:** good for a focused paper on view size versus view placement, bad for a 3 x 3 grid paper. The grid's weakest parts would be the first thing a reviewer reads.
- **What is next (minimum for accept):**
  - re-score the existing fine-tunes on near-duplicate-free ATRNet-STAR test chips;
  - vary fine-tune seeds and add SSL seeds on the headline comparisons, with pre-declared equivalence margins;
  - add oracle, non-empty-random and bright-but-not-object window controls;
  - fine-tune one published SAR foundation model under the same protocol, with CPU cost;
  - run one two-way archive test (upscaled FAIR tiles; native-resolution SARDet-100K subset).
