# Paper case review (2026-12-07)

What this is: a review of every clean result (the December 2026 runs where DINO's crop recipe is the published one
and only the crop positions differ), done by 12 agents: five gathered evidence (numbers from the raw run folders,
where the gain is, why, the literature, the project history), three wrote candidate paper stories, three attacked
those stories as hostile reviewers, and one audited every number. Two more agents then checked this report. Their
full notes are in `research_notes/Paper case 2026-12-07/`. This is not a paper draft. It says what we can defend,
what we cannot, and what to do next.

How to read the numbers: every score is the mean of 3 repeats in percent. "3/3" means the first score is higher
in all three repeats. Label amounts are 1 %, 3 %, 10 %. "Frozen" = the SSL model is not trained further, only a
straight-line classifier on top. "Fine-tuned" = the whole network is trained on the labels. Detection scores are
mean average precision (mAP, times 100). P1 to P6 are the predictions written on 2026-12-04. A few scores here differ by 0.1 from the tracker pages because they are rounded from the unrounded mean.

## 0. Bottom line

1. SSL itself helps the compact model almost everywhere (it beats the ImageNet start in 27 of 27 frozen comparisons
   and 27 of 33 fine-tuned ones). On the crop question we have one solid positive result, and it is real: with SSL on a scene dataset (SARDet-100K or FAIR-CSAR) and the
   frozen model tested on ATRNet-STAR, placing DINO's crops on bright spots beats random crops in all 3 repeats at
   every label amount, from both scene datasets (6 of 6 comparisons).
2. It is narrow. It shows on one test dataset (ATRNet-STAR), mostly in the frozen test. After fine-tuning it survives
   at 1 % labels from both scene datasets, at 3 % only with SSL on SARDet-100K, and is gone or slightly negative at
   10 %. The two chip tests show nothing or a small loss in their main score.
3. It is not a new method. DINOSAR (Tang et al., 2026) already published "content-placed DINO crops give better frozen features
   on ATRNet-STAR". Our brightness rule is within 0.7 points of the DINOSAR map and never ahead of it with SSL on
   SARDet-100K.
4. What is new is the controlled picture around it: crop content measured per dataset, position changed alone, three
   crop finders side by side, frozen and fine-tuned on the same models, the cases where it does not help, a compact
   CNN, and predictions written in advance including the ones that failed.
5. Venue. You plan to submit to IEEE SMC-IT/SCC 2027 (space computing; Pittsburgh in summer 2027 is what you told me, no 2027 call is posted yet). For that audience
   the compact model and its cost should lead, and crop placement should be one controlled experiment inside the
   paper (section 6, reworked 2026-12-08). The agents judged remote-sensing venues only: conference level (IGARSS or
   a workshop) today, a GRSL letter most likely major revision or reject today, journals not realistic yet. Nobody
   assessed SMC-IT/SCC; check its scope and page limit with your advisor.

## 1. Your direct questions

**"It helps more than plain DINO when SSL is on another dataset and the test is ATRNet-STAR?"** Yes. Every model is
DINO; only the crop positions differ. Brightness rule vs random crops (plain DINO), ATRNet-STAR test:

| SSL on | Mode | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| SARDet-100K | frozen | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) |
| FAIR-CSAR | frozen | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) |
| SARDet-100K | fine-tuned | 26.1 vs 23.3 (3/3) | 48.7 vs 46.5 (3/3) | 73.9 vs 73.5 (2/3) |
| FAIR-CSAR | fine-tuned | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3, a margin inside the noise) | 73.9 vs 74.4 (0/3) |
| ATRNet-STAR | frozen | 30.7 vs 30.3 (2/3) | 43.0 vs 43.1 (1/3) | 56.3 vs 56.5 (1/3) |
| ATRNet-STAR | fine-tuned | 35.7 vs 34.7 (3/3) | 56.5 vs 56.7 (1/3) | 77.4 vs 77.8 (0/3) |

**"Does it hold for other dataset pairs?"** No. It holds from both scene datasets, but only into the ATRNet-STAR
test. On the SARDet-100K chip test and the FAIR-CSAR chip test (scored by mean per-class accuracy), from any SSL
dataset, there is no frozen gain: of 18 frozen comparisons none is higher in 3/3 and 4 are lower in 3/3 (for example
SSL on FAIR-CSAR, SARDet-100K chips, 10 % labels: 90.2 vs 91.4, 0/3). One exception that depends on the score used:
on the FAIR-CSAR chip test, fine-tuned, SSL on SARDet-100K, overall accuracy is higher with the brightness rule
(53.5 vs 51.1 at 3 % labels and 62.2 vs 60.9 at 10 %, 3/3) while mean per-class accuracy is flat (32.7 vs 32.6 at
3 %). So "cross-dataset" is the wrong label. The honest label is "SSL on scenes, tested on ATRNet-STAR vehicles".

**"Why?"** Section 4. Short version: for one case we have measured how fine-tuning hides the gain. We do not know
why only ATRNet-STAR shows it.

## 2. What is solid and what is noise

Of 180 "crop finder vs random crops" comparisons, 16 are solid (15 in favor of placement, 1 against), 16 are likely
(10 in favor, 6 against), and 148 are noise. The repeat-to-repeat spread is about 0.5 points on the frozen
ATRNet-STAR test and up to about 2.5 points on the noisier tests.

| Finding | Numbers | Strength |
|---|---|---|
| Plain DINO beats the ImageNet start | frozen 27 of 27 comparisons in 3/3; fine-tuned 27 of 33 in 3/3, none in 0/3 | solid |
| On the ATRNet-STAR test, the SSL images that matter most are ATRNet-STAR's own chips | fine-tuned, 1 %: SSL on ATRNet-STAR 34.7, on SARDet-100K 23.3, on FAIR-CSAR 24.1, no SSL 20.7. The lead also holds on the 663 test chips with no near-copy in the SSL images (34.0 vs 23.8, 3/3). No such own-dataset lead on the FAIR-CSAR chip test or in detection | solid on one test |
| Placement helps frozen features, SSL on scenes, ATRNet-STAR test | table in section 1 | solid, one test dataset |
| Placement helps fine-tuned at 1 % labels | 26.1 vs 23.3 (3/3, solid) and 25.9 vs 24.1 (3/3, likely) | small; fine-tune seed was the same in every run |
| Placement fine-tuned at 3 % labels | 48.7 vs 46.5 (3/3) with SSL on SARDet-100K; 47.8 vs 47.4 with SSL on FAIR-CSAR is noise | one dataset only |
| Placement at 10 % labels, fine-tuned | 73.9 vs 73.5 (2/3), 73.9 vs 74.4 (0/3), 77.4 vs 77.8 (0/3) | no gain, slightly negative |
| Brightness rule vs DINOSAR map | frozen, SSL on SARDet-100K: 19.3 vs 19.9, 28.6 vs 29.3, 39.1 vs 39.6 (brightness behind in 9 of 9 pairs); about equal with SSL on FAIR-CSAR | within 0.5 to 0.7 points, not a win |
| SARMAE as crop finder | frozen, SSL on SARDet-100K, 10 %: 34.5 vs random 33.7 (3/3); with SSL on ATRNet-STAR lower than random (54.7 vs 56.5, 0/3) | weakest finder |
| Detection, SSL on SARDet-100K, same dataset | brightness vs random: 18.0 vs 17.6, 23.3 vs 22.8, 30.3 vs 29.3 mAP (3/3 each, one of them by a margin of 0.06) | consistent, 0.4 to 1.0 points, largest at 10 % labels |
| The two chip tests, main score | no gain, lean slightly negative when frozen | null (see the overall-accuracy exception in section 1) |
| Placement closes part of the gap to SSL on the right dataset | frozen, 10 %: random 33.7, brightness 39.1, SSL on ATRNet-STAR 56.5: about a quarter of the gap (SARDet-100K), about a sixth (FAIR-CSAR) | puts the gain in proportion |

Cleanliness: all 432 fine-tune scores were rebuilt from the raw run folders and match the tracker (largest
difference 0.005). The audit of the three stories found 169 score comparisons: 158 exact, 11 rounding-only, 0 wrong.

## 3. Things we believed that the review changed

1. **"SSL on scenes transfers worse than ImageNet" is gone.** That was the centerpiece of the November story. With
   the published DINO crops it does not happen: SSL on SARDet-100K, ATRNet-STAR test, fine-tuned, 23.3 / 46.5 / 73.5
   vs no SSL 20.7 / 43.2 / 72.0 (3/3 each). The older runs gave 17.8 / 41.8 / 72.3. The older recipe enlarged small
   pictures to 512 px and used fixed-pixel windows; two things changed together, so we do not know which one caused
   the flip. Everything built on "scene SSL hurts" must leave the paper, or come back only after a controlled run
   (section 7, experiment 8).
2. **The old gain from object crops was mostly a weak baseline.** Older runs: 27.2 vs 17.8 at 1 % labels. The placed
   model ends at about the same level in both recipes (27.2 older, 26.1 clean). The clean comparison is 26.1 vs 23.3.
3. **The frozen gain is not a new direction.** DINOSAR's repository reports, for a ViT-S on ATRNet-STAR with frozen
   features, nearest-neighbor accuracy 11.78 with random crops vs 19.76 with content-aware crops, and linear
   classifier 19.87 vs 22.84. Its crop comparison table is frozen only; the same page also lists SARDet-100K
   detection, 54.22 AP for random-crop DINO vs 55.28 for the full DINOSAR model. All of this was read from its
   repository; the journal article itself could not be opened and must be read before we write.

   How close we are to DINOSAR, point by point (DINOSAR column from its repository):

   | | DINOSAR | Ours |
   |---|---|---|
   | Model | ViT-S (21.4 M parameters) and ViT-B (85.3 M); no CNN and nothing smaller than ViT-S in the repository | MobileNetV2, about 2.3 M parameters |
   | SSL images | one mixed pool of 7 million tiles (five public datasets plus commercial scenes) | three separate pools: scenes only, tiles only, chips only |
   | Tests | ATRNet-STAR, SARDet-100K detection, MSTAR with a few examples per class, FUSAR-Ship, SAR-ACD | ATRNet-STAR, SARDet-100K detection, two chip tests |
   | Labels | full labels, or a few examples per class | 1 %, 3 %, 10 % of the labels |
   | Crop comparison | frozen ATRNet-STAR scores for a ViT-S after 5 epochs, plus one detection number for the full model | frozen and fine-tuned, every test, 3 repeats |
   | What changes in the crops | position together with other rules; whether its random-crop baseline used the same size ranges is not stated in what we read | position only |
   | Where it fails | not reported | SSL on chips, the chip tests, 10 % labels fine-tuned |

   So a paper whose headline is "place the crops on objects" can fairly be called a smaller replication of DINOSAR.
   What DINOSAR does not have is a model this small (about nine times smaller than its smaller
   model, 2.3 M vs 21.4 M parameters), one SSL pool at a time, and the finding that fine-tuning removes most of the
   gain. Tests with few labels are not ours alone: DINOSAR and others report them as a few examples per class.
4. **Prediction timing.** By count, 5 predictions held (P1, P2, P4, P6a, P6b) and 3 failed (P1b, P3, P5). But P1 and
   P2 would also pass with zero effect, and for P4 (detection) the six fine-tunes it is judged on had finished on the
   cluster 41 to 56 minutes before the predictions were committed (the scores reached the PC three days later). For
   P5 the per-source scores were already in the repository; only the grouping was new. So the informative ones are
   P6a and P6b (held) against P1b, P3 and P5 (failed), and the frozen headline was not a written prediction at all.
   Say "predictions written in advance for the boundary experiments, including the ones that failed", never
   "pre-registered".
5. **"What the model looks at" was oversold by me.** "Strongest response inside the vehicle box, 69.6 % vs 53.1 %"
   is true for SSL on SARDet-100K but not consistent: 72.2 vs 70.8 (2/3) for SSL on FAIR-CSAR, and 79.7 vs 90.8 (0/3)
   for SSL on ATRNet-STAR. The share of response inside boxes rises with the brightness rule and the DINOSAR map in
   every pair (not with SARMAE), but it also rises where there is no accuracy gain, so it cannot be used as the
   explanation.
6. **"DINO exactly as published"** is true for the crop recipe only. Ours has no solarization, a 4,096-output head,
   and an ImageNet start. Say "the published DINO crop recipe".
7. **"Scene archive" overstates SARDet-100K.** It is a detection benchmark: every one of its 94,034 pictures has a
   labeled object. Say "SAR detection datasets" or "scene datasets", not "archives".

## 4. Why it happens: measured, inferred, guessed

| Question | Answer | Status |
|---|---|---|
| Why does fine-tuning hide the gain? | The placed-crop model starts ahead and the random-crop model catches up. SSL on SARDet-100K, ATRNet-STAR test, 10 % labels, validation accuracy: after epoch 1 28.7 vs 22.1, after epoch 12 66.8 vs 66.5, after epoch 30 71.5 vs 72.0. With 1 % labels the lead stays. Frozen and fine-tuned rankings of the scene-SSL models agree at 1 % labels (+0.88) and not at all at 10 % (+0.03). The same pattern was seen in October for SSL vs no SSL. | curves measured for one test and one fine-tune recipe, clear for SSL on SARDet-100K and weak for SSL on FAIR-CSAR; the cause (labels teach the same thing) is inferred. Detection shows the opposite trend: its gain is largest at 10 % labels (30.3 vs 29.3, 3/3) |
| Why no gain with SSL on ATRNet-STAR? | Random crops already hit the vehicle there (12.3 % plain-background small crops vs 40.7 % on SARDet-100K and 34.7 % on FAIR-CSAR). The brightness rule finds a spot on 92.5 % of chips, but only 53.9 % of those spots are on the vehicle. | measured pattern; "few empty crops" and "same dataset as the test" cannot be separated here |
| Is "fewer empty crops" the cause of the gain? | Across the 9 combinations (3 datasets x 3 finders) the drop in empty crops ranks the frozen gain (rank agreement +0.87). But: only about 5 distinct levels, looked at after the fact; the one test inside a dataset (P5) failed; "empty" is partly defined by brightness, the same signal the rule uses; the same statistic is also high where there is no effect; and placed crops share an anchor spot, which makes the DINO task easier (loss 0.59 vs 0.87). Empty crops vs shared anchor is not separated. | best predictor so far, weak evidence, not proven |
| Why is SARMAE the weakest finder? | It marks 5 spots on 85.9 % of SARDet-100K pictures and only 19.1 % of its spots sit on a labeled object there (brightness rule 41.8 %), so its crops stay close to random. This does not explain why SARMAE helps more with SSL on FAIR-CSAR, where even fewer of its spots are on labeled objects (4.3 %; FAIR-CSAR labels are incomplete). | partly explained |
| Why does only ATRNet-STAR gain, and not the chip tests? | Not known. Ruled out for the frozen test: ceiling. Ruled out: "fine-grained vs coarse" (FAIR-CSAR chips are fine-grained too). Open guesses: the chip tests can be solved from surroundings; ATRNet-STAR chips are wide (vehicle about an eighth of the chip) while the other chips are cut tight; or the placed crops simply match ATRNet-STAR's layout (object somewhere in the middle part of the picture). | open; this is the biggest hole |
| Is the gain on the vehicle or on the background? | Unknown. A 2026 preprint reports ATRNet-STAR can be classified well from background alone (read by one agent, to be rechecked). Needs vehicle-only and background-only tests. | open, cheap to test |

## 5. The three candidate stories

### Story 1 (the controlled experiment inside the paper): "Where DINO's crops land on SAR scenes: a position-only test on a compact model"

- **Problem.** SSL methods like DINO learn by comparing random crops of a picture. They were designed on photos
  with one centered object. SAR datasets used for SSL are often wide scenes where objects are small and rare. People
  with small models and unlabeled SAR need to know whether that mismatch costs them anything.
- **What current practice does.** Use DINO with its random crops (we measure what those crops show), or use a
  published content-aware recipe (DINOSAR) that changes position together with other rules, on ViT models and a
  7-million-picture mixed pool, with the crop comparison reported for frozen features.
- **What we saw.** On scene datasets a large share of the small crops shows plain background: 40.7 % (SARDet-100K),
  34.7 % (FAIR-CSAR), against 12.3 % on ATRNet-STAR chips.
- **What we did.** Kept the crop sizes, counts and compute identical and moved only the positions, with three
  finders under one rule: a label-free brightness rule (51 seconds for all of SARDet-100K), our port of the DINOSAR
  content map (54 seconds), and a large SAR model's attention (SARMAE, 16,271 seconds).
- **What it achieved.** Frozen, ATRNet-STAR test: 39.1 vs 33.7 (SSL on SARDet-100K) and 39.5 vs 36.2 (SSL on
  FAIR-CSAR) at 10 % labels, 3/3, same at 1 % and 3 %. Fine-tuned: 26.1 vs 23.3 and 25.9 vs 24.1 at 1 % labels
  (3/3); nothing at 10 % (73.9 vs 73.5, 2/3; 73.9 vs 74.4, 0/3).
- **Why.** Fine-tuning with enough labels catches up (learning curves, one case). Why the frozen features are better
  is linked to fewer empty crops but not proven.
- **Where it applies.** A model pretrained on scene datasets, when unlabeled pictures of the target itself are not
  available, used with frozen features or very few labels for vehicle recognition. Where it does not: SSL on object
  chips, the two chip tests, 10 % labels fine-tuned.
- **New / old / addition.** Old: content-placed crops help frozen features (DINOSAR; optical work since 2021).
  New: the measured crop content per SAR dataset; position changed alone; a simple brightness rule within 0.7 points
  of the DINOSAR map and better than a large model's attention used this way; frozen and fine-tuned on the same
  models; the boundaries; a compact CNN.
- **Other aspects tested.** 3 repeats with different label draws and SSL seeds, three label amounts, four tests,
  file-hash checks that every score comes from the right SSL model, predictions written in advance.
- **Why it matters.** It tells a practitioner when crop placement is worth doing (SSL on scenes, frozen or few-label
  use), that a simple label-free finder is enough, and it adds the fine-tuned side that the published crop
  comparison does not show.
- **Weak points.** One target dataset (one reviewer rated this fatal for anything above conference level). The
  target-side mechanism is unknown. The effect after fine-tuning is small (roughly what 60 to 110 extra labeled
  chips out of 652 would give, an estimate). SSL on the target's own chips gives far more (34.7 vs 26.1 at 1 %
  labels, fine-tuned). Frozen use is low in absolute terms (39.1 frozen vs 73.9 fine-tuned at 10 % labels) and no
  real frozen use case was tested. 3 repeats, one fine-tune seed. "Compact" is a setting, not something we compared.
- **Venue.** As a paper on its own: IGARSS or workshop today, and exposed to "DINOSAR did this".

### Story 2 (recommended lead for SMC-IT/SCC): "What a compact model gets from SAR SSL: which pictures, which test, which evaluation"

- **Claim.** A controlled study for one compact model: SSL beats the ImageNet start almost everywhere (frozen 27 of
  27, fine-tuned 27 of 33); on the ATRNet-STAR test the choice of SSL pictures matters most (own chips 34.7 vs scenes
  23.3 / 24.1 vs no SSL 20.7, fine-tuned 1 %); crop placement is a second, smaller lever; frozen and fine-tuned
  evaluation rank models the same at 1 % labels and differently at 10 %.
- **Strength.** Uses all the clean data. Answers thesis question 2 (does SAR SSL beat the ImageNet start) and what
  the sponsors asked on 2026-11-13 (SSL on SARDet-100K then test on ATRNet-STAR: it helps, 23.3 vs 20.7, far less
  than own chips). Thesis questions 1 (which SSL method) and 4 (compact vs large models, CPU cost) stay open.
- **What is missing for a study paper.** One SSL method, one backbone, no large SAR model as reference, no CPU cost
  table. Reviewers also flagged: the validation sets used to pick settings are larger than the 1 % training sets
  (800 vs 652 chips on ATRNet-STAR), and the no-SSL baseline was not tuned separately.
- **Venue.** The best fit for SMC-IT/SCC once the cost table and a large-model reference are added (experiments 0
  and 9). At a remote-sensing venue: IGARSS today as a case study; a journal version also needs a second backbone
  or method. This is also the natural frame for the thesis.

### Story 3: "A simple brightness rule is all you need for crop placement"

- **Claim.** A label-free rule that costs seconds matches the published DINOSAR map and beats a large model's
  attention.
- **Why it fails as a paper on its own.** The reviewer rated this lens fatal: the fix is not new, not better
  (behind the DINOSAR map in 9 of 9 pairs with SSL on SARDet-100K, by 0.5 to 0.7 points) and not cheaper than the
  DINOSAR map (51 vs 54 seconds), which is itself a hand-written label-free filter that includes local brightness.
  The only clear cost win is against SARMAE.
- **Use.** One section inside Story 1 ("a simple finder is enough; attention from a masked-autoencoder model, used
  this way, is worse"), not a headline.

## 6. Recommendation (reworked 2026-12-08 for SMC-IT/SCC)

**Lead with Story 2 and put Story 1 inside it.** The earlier version of this section put crop placement first and
aimed at IGARSS. Two things changed that: you plan to submit to SMC-IT/SCC, and you pointed out that the crop result
alone reads as "DINOSAR with a bit more control", which is a fair objection (table in section 3). The agents reviewed
the stories for remote-sensing venues; this section is my synthesis for the new venue and was not attacked by them.

The paper, in the order you asked claims to be made:

1. **The problem.** SAR models that run on board or on small computers must be small. The published SAR SSL
   models are large: the smallest we found are an 11 M SAR-SimCLR baseline (Inkawhich 2025) and DINOSAR's ViT-S
   (21.4 M). We found no paper that reports what DINO-style SSL gives a model of MobileNetV2 size (about 2.3 M) on
   ATRNet-STAR, SARDet-100K or FAIR-CSAR; the nearest is a MobileNet with hand-made pretext tasks on 1,345 chips of
   another dataset.
2. **What is done today, and what we get from it.** Start from ImageNet weights and train on the few labels:
   20.7 / 43.2 / 72.0 on ATRNet-STAR with 1 / 3 / 10 % of the labels.
3. **What we saw.** SSL on unlabeled SAR helps the small model almost everywhere (frozen 27 of 27 comparisons,
   fine-tuned 27 of 33). How much depends mostly on which pictures: ATRNet-STAR's own chips give 34.7 / 56.7 / 77.8,
   another dataset's scenes give 23.3 / 46.5 / 73.5 (SARDet-100K). The help is
   large with few labels and smaller at 10 % (77.8 vs 72.0 from own chips, 73.5 vs 72.0 from SARDet-100K scenes).
4. **What we realized.** When only another dataset's scenes are available, many of DINO's small crops show plain
   background (40.7 % on SARDet-100K, 34.7 % on FAIR-CSAR, 12.3 % on ATRNet-STAR chips).
5. **The fix we tested.** Move the crops onto bright spots, nothing else changed, with a label-free rule that takes
   51 seconds for all of SARDet-100K.
6. **What it achieved.** Brightness rule vs random crops, ATRNet-STAR test, SSL on SARDet-100K and on FAIR-CSAR.
   Frozen: 39.1 vs 33.7 and 39.5 vs 36.2 at 10 % labels (3/3). Fine-tuned: 26.1 vs 23.3 and
   25.9 vs 24.1 at 1 % labels (3/3); nothing at 10 % (73.9 vs 73.5, 2/3; 73.9 vs 74.4, 0/3).
7. **Why.** The placed-crop model starts ahead and enough labels let the other catch up (measured for one case).
   The link to fewer empty crops is the best predictor, not a proven cause.
8. **Where it applies and where not.** Few labels, no unlabeled pictures of the target itself, vehicle recognition
   on ATRNet-STAR. Not on the chip tests, not with SSL on chips, not after fine-tuning with 10 % labels.
9. **New, old, addition.** Old: SAR SSL beats ImageNet weights; content-placed crops help frozen features (DINOSAR).
   New: all of it at this model size; one SSL pool at a time (that a pool with the target's own chips helps
   is already published for a large model); position changed alone; a simple rule about as good as the published map; frozen and fine-tuned on the same
   models; the cases where it fails.
10. **What is still missing for this audience.** What the small model costs and saves (CPU time, memory, size)
    against the large models, and how far its accuracy is from one of them on the same label sets. Without these,
    "compact" is a setting of the study and not a result. These are experiments 0 and 9 below.
11. **Why it matters.** It tells someone with an on-board size limit and few labels what SAR SSL buys, which
    unlabeled pictures to collect, and that a change to the crops that costs under a minute helps when only other datasets are available.

Wording rules stay: no "negative transfer", "pre-registered", "beats DINOSAR", "archive", or "cross-dataset" without
the qualifier. Present the frozen test as a measurement of what SSL put into the features. A frozen backbone with a
small head that can be swapped or uplinked is a plausible argument for a space audience, but we have not tested
such a use and the agents could not confirm a source for it; ask your advisor before leaning on it.

Timing: no 2027 call was found on 2026-12-08. The 2025 and 2026 editions both had a full-paper deadline of April 4
(the 2026 edition was in Pasadena in August). Early April 2027 is a guess from that pattern. The checker found that the 2025 call allowed 10 pages and that the 2026 call had an optional abstract due
January 3; neither is confirmed for 2027.

What decides how strong the paper is:

- Experiments 0 and 9 (cost table, large-model reference) make the compact-model claim a result. Do these first.
- Experiment 1 (second vehicle set): if positive, the crop result becomes "SSL on scenes helps vehicle recognition";
  if null, it stays "on ATRNet-STAR" and gets less space in the paper.
- Experiments 2 and 3 protect the frozen result from the two easiest attacks.

## 7. Optional experiments

None of the 36 SSL models is on the PC, so everything except experiment 0 runs on the cluster. Numbers are labels, not ranks; the order for SMC-IT/SCC is given under the table.

| # | Experiment | Tests what | Cost | Helps if / hurts if |
|---|---|---|---|---|
| 0 | CPU time per picture, peak memory, file size and parameter count of MobileNetV2 against ViT-S and ViT-B at the same input size | what the small model saves | no training; about a day on the PC (torch is installed; ViT-S has to be built from torchvision's ViT class; report thread count and operation counts; a desktop CPU is not flight hardware) | needed to call "compact" a result at a space-computing venue |
| 1 | Frozen test of the 24 scene-SSL models on a second vehicle set. The 10 MSTAR vehicle types are on the PC inside ATRNet-STAR's 50-class folder (3,671 training and 3,203 test chips; whether the cluster copy has them is not confirmed); also ATRNet-STAR's held-out condition splits | whether the gain exists beyond one test | no training; feature extraction and a linear classifier | 3/3 from both scene datasets: claim generalizes. Null: claim shrinks to ATRNet-STAR |
| 2 | Frozen test on edited chips: vehicle only, background only, ATRNet-STAR re-cut tight, chip tests re-cut wide | whether the gain is on the vehicle; why chip tests show nothing | no training | gain survives vehicle-only: object story holds. Gain lives in background: story changes |
| 3 | Frozen test again with nearest-neighbor scoring (DINOSAR's protocol), the full settings grid, and normalization statistics recomputed | that the frozen gain is not an artifact of the test | no training | gap unchanged: robust |
| 4 | More fine-tune seeds on the headline comparisons, paired statistics, and a small tuning sweep for the no-SSL baseline | 3 repeats and one fine-tune seed are thin; baseline fairness | about 15 to 25 GPU-hours | tightens the 1 % and 3 % fine-tuned claims |
| 5 | Gentler fine-tune (lower learning rate for the backbone, or linear classifier first then fine-tune) at 10 % labels; and a longer run at 1 % labels | whether the frozen gain can be kept; whether the 1 % gain is only "fewer training steps" | about 3 GPU-hours | keeps a gain at 10 %: answers "so what" directly |
| 6 | Fine-tuned and frozen scores on ATRNet-STAR's shift splits (new scene, angle, band) for the scene-SSL models | published work suggests frozen advantages may survive under shift | roughly 3 GPU-hours per condition (not designed yet) | placed model more robust: a fine-tuned benefit |
| 7 | One SSL variant that removes empty crops without a shared anchor (redraw empty crops at random), 3 repeats | empty crops vs shared anchor as the cause | about 22 GPU-hours | separates the two explanations |
| 8 | One controlled SSL variant, 3 repeats: published crops on the enlarged 512 px pictures (or old windows on original pictures) | which change flipped SSL on SARDet-100K from harmful (17.8) to helpful (23.3; no SSL 20.7) | about 22 GPU-hours per variant | a clean result would be a second, larger finding: how crops are sized decides the sign of transfer, and it shows after fine-tuning |
| 9 | One public large SAR model, frozen and fine-tuned, on our label sets (DINOSAR's ViT-S and ViT-B weights are released) | how far the small model is from a large one | a few GPU-hours plus about a day of code | shows the accuracy given up for the size saved; risk: the large model may be far ahead, and its SSL images may overlap our tests (unknown). A SARMAE ViT-B checkpoint is already in the repo's models folder |
| 10 | Detection for SSL on ATRNet-STAR; a mixed SSL pool (the sponsors' ask) | completes the table | about 24 GPU-hours (needs disk cleanup); about 22 per placement | low priority |

Suggested order for SMC-IT/SCC: 0 and 9 first (they make the compact-model claim a result). Then write predictions and run 1, 2, 3 (one small cluster job each). Then 4 and 5. Then decide on 7 and 8, which are only needed if the paper wants to explain causes. 6 and 10 last.

## 8. What a reviewer will say, and our answer

| Attack | Answer today |
|---|---|
| "DINOSAR did this." | Yes for the direction of the crop result, which is why it is one experiment and not the headline. The paper is about a model about nine times smaller than DINOSAR's smaller one; DINOSAR is cited as the large-model result, and ours adds position alone, fine-tuned scores and where it fails. |
| "What does the small model cost and save?" | No answer until experiments 0 and 9. |
| "The gain disappears after fine-tuning. Who cares?" | It stays with few labels (26.1 vs 23.3 at 1 %). Frozen features are how one backbone serves several small heads, retrieval and nearest-neighbor use (none of these tested by us). And the disappearance is itself a result that the published crop comparison does not report. A stronger answer needs experiment 5 or 6. |
| "One test dataset." | Two scene datasets both give it. Beyond ATRNet-STAR: no defense until experiment 1. |
| "Is it the vehicle or the background?" | No defense until experiment 2. |
| "Empty crops are not shown to be the cause." | Agreed; we say "linked to", not "caused by". Experiment 7 would separate the two explanations. |
| "Three repeats, one fine-tune seed." | Effects quoted as solid are 4 to 10 times the repeat spread when frozen and 2 to 3 times when fine-tuned at 1 % labels; smaller ones are not claimed. Experiment 4 adds seeds. |
| "If you have unlabeled chips of the target, none of this matters." | True (34.7 vs 26.1 at 1 % labels). The result is for the case where only other datasets are available; we must say so. |
| "Why MobileNetV2 only? Why not distill from a big SAR model?" | Scope of the study; stated as a limit. Experiment 9 gives the large-model reference; distillation is not tested. |
| "Your 1 % labels use a larger labeled validation set." | True (800 validation vs 652 training chips on ATRNet-STAR); the same for every model, so comparisons are fair, but it must be stated. |

## 9. TL;DR

- **What we tested and why.** Whether all the clean results add up to a defensible paper, which story is best, and
  whether the numbers and claims survive hostile review.
- **What we found.** The numbers are right. SSL helps the compact model almost everywhere. On crop placement one finding is
  solid and narrow: placing DINO's crops helps a compact
  model's frozen features, and fine-tuning with 1 % labels, when SSL is on scenes and the test is ATRNet-STAR. It is
  not a new method, the old "scene SSL hurts" story is gone, and why only ATRNet-STAR benefits is unknown.
- **How good or bad.** Enough for a conference paper as a careful controlled study (judged for remote-sensing
  conferences; SMC-IT/SCC was not assessed). The crop result alone is too
  close to DINOSAR to carry a paper; a model this small, one SSL pool at a time, is what we did not find published.
- **What is next.** For SMC-IT/SCC: lead with the compact-model study. Read the DINOSAR article. Measure the cost
  table on the PC and score one large SAR model on our label sets. Then three cheap checks with no SSL training
  (second vehicle set, vehicle-only vs background-only, robustness of the frozen test), predictions written first.
