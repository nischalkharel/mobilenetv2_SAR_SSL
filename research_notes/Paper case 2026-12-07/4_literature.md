# 4. Literature position and novelty of the candidate claims (2026-12-07)

Author: agent "literature". Web search and page fetching worked. This note extends the 2026-11-25 check
(`reports/SAR SSL novelty check.md` and `research_notes/SAR SSL novelty check/*.md`); it does not repeat it.

Labels used: MEASURED (comes from a file or a page I opened, source given), INFERRED (logic from measured
facts), SPECULATION (my judgment, not backed by a source).

Verification marks for papers: [opened today] = I fetched the page on 2026-12-07 and the statement is on it;
[earlier check] = taken from the 2026-11-25 notes, not reopened today; [not verified] = I could not confirm it.
Pages were read through a page-summarizing fetch tool, so exact wording should be rechecked before quoting in a paper.

---

## 0. Short answer

1. The strongest published overlap is DINOSAR (Tang et al., International Journal of Digital Earth, 2026).
   It already shows, on ATRNet-STAR, that content-placed DINO crops give better FROZEN features than random
   crops. Its only crop ablation is frozen (k-NN and linear probe), so our frozen gain is the same direction
   as a published result, not a new direction.
2. What is still not published anywhere I could find: (a) a measured count of what random DINO crops show on
   SAR archives, per dataset; (b) a position-only design on SAR (same crop sizes and counts) with a
   scene-only SSL pool and a test on another dataset; (c) the same models scored both frozen and fine-tuned,
   showing the gain mostly disappears after fine-tuning; (d) three crop finders compared head to head, with
   a free brightness rule equal to the published content map; (e) the boundaries (no gain when the SSL
   images are already chips, none on coarse chip tests); (f) all of it on a compact CNN.
3. Two things in the 2026-11-25 report no longer match the clean runs and must not be carried into the
   paper: "scene SSL transfers below ImageNet" (in the clean runs plain DINO on SARDet-100K is above the
   ImageNet start) and "whole-scene views dropped" (the clean study keeps the 2 global crops).
4. Honest venue fit today: IGARSS / GRSL level is supported. TGRS / JSTARS needs public foundation-model
   references, a second backbone or SSL method, and standard protocols. A main-track vision or ML venue is
   not supported by the current evidence.

---

## 1. Project numbers I rechecked (so the literature comparison uses correct figures)

Script: `research_notes/Paper case 2026-12-07/scratch/literature/check_numbers.py` (read-only).
Convention: mean of the 3 repeats, x/3 = repeats in which the first score is higher.

MEASURED, frozen probe, ATRNet-STAR test, overall accuracy (%), source
`CropPlacement/outputs/frozen_probe/frozen_probe.csv`:

| SSL images | labels | random crops (plain DINO) | brightness rule | SARMAE | DINOSAR map |
|---|---|---|---|---|---|
| SARDet-100K | 1 % | 16.2 | 19.3 (3/3) | 16.5 (2/3) | 19.9 (3/3) |
| SARDet-100K | 3 % | 23.5 | 28.6 (3/3) | 24.7 (3/3) | 29.3 (3/3) |
| SARDet-100K | 10 % | 33.7 | 39.1 (3/3) | 34.5 (3/3) | 39.6 (3/3) |
| FAIR-CSAR | 1 % | 17.6 | 19.8 (3/3) | 18.7 (3/3) | 19.4 (3/3) |
| FAIR-CSAR | 3 % | 25.9 | 28.9 (3/3) | 27.2 (3/3) | 29.0 (3/3) |
| FAIR-CSAR | 10 % | 36.2 | 39.5 (3/3) | 37.7 (3/3) | 39.6 (3/3) |
| ATRNet-STAR | 1 % | 30.3 | 30.7 (2/3) | 29.7 (0/3) | 30.5 (2/3) |
| ATRNet-STAR | 3 % | 43.1 | 43.0 (1/3) | 41.9 (0/3) | 42.8 (0/3) |
| ATRNet-STAR | 10 % | 56.5 | 56.3 (1/3) | 54.7 (0/3) | 55.8 (0/3) |

ImageNet start with no SSL, frozen: 10.1 / 13.9 / 19.2 at 1 / 3 / 10 % labels
(`CropPlacement/outputs/frozen_probe/frozen_probe.md`).

MEASURED, fine-tuned, ATRNet-STAR test, overall accuracy (%), source `tracker/data/classification.json`
(method ids x_cp_*):

| SSL images | labels | random crops (plain DINO) | brightness rule | SARMAE | DINOSAR map |
|---|---|---|---|---|---|
| SARDet-100K | 1 % | 23.3 | 26.1 (3/3) | 23.4 (2/3) | 25.8 (3/3) |
| SARDet-100K | 3 % | 46.6 | 48.7 (3/3) | 47.2 (3/3) | 48.8 (3/3) |
| SARDet-100K | 10 % | 73.5 | 73.9 (2/3) | 73.3 (1/3) | 73.6 (1/3) |
| FAIR-CSAR | 1 % | 24.1 | 25.9 (3/3) | 25.4 (3/3) | 26.7 (3/3) |
| FAIR-CSAR | 3 % | 47.4 | 47.8 (3/3) | 47.9 (1/3) | 47.7 (2/3) |
| FAIR-CSAR | 10 % | 74.4 | 73.9 (0/3) | 73.7 (0/3) | 73.9 (0/3) |
| ATRNet-STAR | 1 % | 34.7 | 35.7 (3/3) | 33.2 (0/3) | 35.7 (3/3) |
| ATRNet-STAR | 3 % | 56.7 | 56.5 (1/3) | 56.1 (0/3) | 56.4 (1/3) |
| ATRNet-STAR | 10 % | 77.8 | 77.4 (0/3) | 77.2 (0/3) | 77.0 (0/3) |

ImageNet start with no SSL, fine-tuned: 20.7 / 43.2 / 72.0 at 1 / 3 / 10 % labels (same file).

MEASURED, share of the 8 small ("local") crops that show plain background, random crops vs brightness rule
(`CropPlacement/outputs/measure/{sardet,fair_tiles,atrnet}.md`): SARDet-100K 40.7 % vs 7.3 %; FAIR-CSAR
34.7 % vs 16.4 %; ATRNet-STAR 12.3 % vs 3.8 %. For the 2 large ("global") crops the plain-background share
under random crops is much smaller: SARDet-100K 8.4 %, FAIR-CSAR 19.1 %, ATRNet-STAR 0.1 %.

Points these numbers force on the literature position:

- MEASURED: in the clean runs plain DINO on SARDet-100K scenes is ABOVE the ImageNet start on the
  ATRNet-STAR test (fine-tuned 23.3 vs 20.7 at 1 % labels; frozen 16.2 vs 10.1). The older "scene SSL
  transfers below ImageNet" finding (finding 2 of the 2026-11-25 report) came from the older runs and is
  not supported by the clean study. The paper cannot use "negative transfer" as its problem statement.
- MEASURED: the DINOSAR map is equal to or slightly above the brightness rule in most frozen comparisons
  (for example SSL on SARDet-100K, 10 % labels: DINOSAR map 39.6 vs brightness rule 39.1). "Matches" is
  correct; "beats" would be wrong.
- MEASURED: frozen accuracy is far below fine-tuned accuracy for the same model and labels (SSL on
  SARDet-100K with the brightness rule, 10 % labels: 39.1 frozen vs 73.9 fine-tuned). A reviewer will ask
  who would deploy the frozen model. See C4.
- MEASURED: fine-tuned at 10 % labels the brightness rule is not better than random crops (SSL on
  SARDet-100K 73.9 vs 73.5, 2/3; SSL on FAIR-CSAR 73.9 vs 74.4, 0/3).
- MEASURED: SSL on ATRNet-STAR itself, fine-tuned, 1 % labels: brightness rule 35.7 vs random crops 34.7,
  3/3. Small, but it is not exactly zero, so "no gain on chips" needs the qualifier "except about 1 point
  fine-tuned at 1 % labels".

---

## 2. The closest paper, read in detail: DINOSAR

Tang, Jin, Miao, Ji, Duan, Zhang, Wang. "DINOSAR: Large-Scale SAR Self-Supervised Pretraining with
Content-Aware View Construction." International Journal of Digital Earth, 2026,
DOI 10.1080/17538947.2026.2757416. [opened today: official repository README, `docs/results.md`, and the
crop code `DINOSAR/dinosar/content_aware_crop.py` at github.com/kenanking/DINOSAR; the journal page
returned HTTP 403, so the paper text itself was NOT read.] Do not confuse it with XuanJian-DINOSAR
(Wu et al., arXiv 2611.06105, 2026) [opened today], which is a different model with no content-aware crops.

MEASURED from the repository:

- Method: DINO + iBOT + KoLeo, ViT-S/16 and ViT-B/16, 60 epochs on UniSAR-7M (7,047,666 tiles).
- Crop ablation (`docs/results.md`): ViT-S/16, 5 epochs, ATRNet-STAR 40-class test, frozen features,
  mean of 3 runs. Random-crop DINO: k-NN (k=1) 11.78, linear probe 19.87. Content-aware crops: k-NN 19.76,
  linear probe 22.84. Detection on SARDet-100K: random-crop DINO 54.22 AP vs DINOSAR ViT-B 55.28 AP.
- The crop ablation is frozen only. No fine-tuned comparison of random vs content-aware crops is shown.
- Crop code: content map = multi-scale log-ratio gradient times local mean. Global crops are placed around
  one or two anchor clusters. Local crops are chosen from 256 candidates scored by content, anchor prior and
  coverage; local crops must lie inside a global crop; picked crops suppress candidates with IoU above 0.5.
  Area ranges in the wrapper: global 0.6 to 1.0, local 0.1 to 0.5; 2 global + 6 local by default.

INFERRED differences from our study:

| Point | DINOSAR | Our clean study |
|---|---|---|
| What changes vs the random baseline | position plus several other rules (locals inside globals, overlap suppression, coverage term); whether the random baseline used the same area ranges is not stated in what I could read | position only; sizes, counts and compute identical by construction and tested (`CropPlacement/tests.py`) |
| SSL images | 7 million mixed tiles; composition not listed in the pages I could open, so I cannot say whether ATRNet-STAR chips are inside | one pool at a time: scenes only (SARDet-100K), tiles only (FAIR-CSAR), chips only (ATRNet-STAR) |
| Backbone | ViT-S (21.4 M parameters) and ViT-B | MobileNetV2 |
| Evaluation of the crop change | frozen only | frozen AND fine-tuned, 1 / 3 / 10 % labels |
| Other finders | none compared | brightness rule, SARMAE attention, DINOSAR map under one spot rule |
| Where it does not help | not reported | chip pool, coarse chip tests |
| Crop content measured | not reported in what I could read | yes, per dataset, against labeled boxes |

Consequence: "content-placed crops improve frozen SAR features on ATRNet-STAR" is ALREADY PUBLISHED. Our
frozen gain is best presented as an independent, better controlled confirmation on a compact CNN, plus the
parts DINOSAR does not have.

---

## 3. Claim by claim

### C1. On scene-style SAR archives a large share of DINO's random crops show plain background, and the share is dataset-dependent

Verdict: NEW as a measurement; the qualitative statement is widely made.

Closest work:

1. DINOSAR (2026, Int. J. Digital Earth). The 2026-11-25 notes quote its README as saying random crops
   "may miss target content" [earlier check; I did not find that sentence in the README today]. No measured
   share in the pages I could open.
2. Mishra et al., "Object-Aware Cropping for Self-Supervised Learning" (TMLR 2022, arXiv 2112.00319)
   [opened today]. States that random crops on OpenImages and COCO tend to miss the object; gives no
   measured share.
3. Purushwalkam and Gupta, "Demystifying Contrastive Self-Supervised Learning" (arXiv 2007.13916, 2020;
   venue not confirmed on the page) [opened today]. Argues ImageNet's object-centered bias is what makes
   random crops work, and that scene crops match unrelated content.
4. Van Gansbeke et al., "Revisiting Contrastive Methods for Unsupervised Learning of Visual
   Representations" (NeurIPS 2021, arXiv 2106.05967) [opened today]. Counter-evidence: they measured crop
   overlap and found random crops rarely fail to overlap, and MoCo trained on scene-centric COCO was not
   worse than on an ImageNet subset after fine-tuning (for example VOC detection 53.0 vs 53.0 AP).
5. Wang et al., SelectiveMAE (ICCV 2025, arXiv 2406.11933) [opened today]. States remote sensing images
   contain redundant background pixels and trains on a selected part of the patches; masking, not crops,
   optical, no crop-content count.

I searched for a quantified "share of SSL crops with no object" in satellite or SAR SSL and found none
(searches on 2026-12-07). How we differ: we count, on the exact crops training cuts, five categories against
labeled boxes, per dataset and per crop type.

Cautions (INFERRED from our measure files):

- The 40.7 % (SARDet-100K) is for the small crops only. For the large crops it is 8.4 %. Say which.
- "Plain background" is judged against labeled boxes plus brightness. On FAIR-CSAR, 12,737 of 19,036 tiles
  have no labeled object at all and about half of all crops are "bright, no labeled object"
  (`CropPlacement/outputs/measure/fair_tiles.md`), so the categories mean something different there.
- Van Gansbeke et al. is the paper a reviewer will cite against "random crops on scenes are a problem".
  Our own fine-tuned result at 10 % labels agrees with them (no difference), so the claim has to be scoped
  to frozen features and very few labels.

### C2. Placing the crops (same size, same count) on bright spots with a label-free CFAR-like rule improves FROZEN features for object recognition on another dataset; position isolated from size by design

Verdict: PARTLY PUBLISHED. Direction published (DINOSAR, and a long optical line). The position-only
control on SAR, the scene-only pool, the cross-dataset test and the compact CNN are new.

Closest work:

1. DINOSAR (2026): frozen gain from content-placed crops on ATRNet-STAR (numbers in section 2). Differs:
   not position-only, mixed 7M pool, ViT.
2. Peng et al., ContrastiveCrop, "Crafting Better Contrastive Views for Siamese Representation Learning"
   (CVPR 2022 oral, arXiv 2202.03278) [opened today]. This is the optical precedent for "change only where
   the crop is, keep the size sampling": the crop center is constrained to a box found from the network's
   own heat map. Frozen linear evaluation; gains are small on ImageNet (MoCo v2 64.40 to 64.89, SimCLR 61.60
   to 61.85) and about 0.5 to 2 points on small datasets. Object-centered data only, ResNet-18/50, no scene
   archive, no cross-dataset test. So "position isolated from size" is NOT a first in general; it is a first
   on SAR and on scene archives as far as I found.
3. Mishra et al., Object-Aware Cropping (TMLR 2022): unsupervised proposals (LOD), MoCo-v2, ResNet-50;
   58.6 vs 49.8 mAP on an OpenImages subset, only 68.0 vs 67.5 on ImageNet [opened today; evaluation mode
   for the OpenImages number most likely linear, not stated outright]. No size-matched random control.
4. Selvaraju et al., CAST (arXiv 2012.04630, 2020) [opened today, abstract only] and Chen et al., "Saliency
   Guided Contrastive Learning on Scene Images" (arXiv 2302.11461, 2023) [opened today, abstract only]:
   saliency-placed crops on scene images, with extra loss terms.
5. Xie et al., ORL (NeurIPS 2021, arXiv 2106.11952) [opened today, abstract only]; Zhu et al., "Coarse Is
   Better?" (arXiv 2306.04244, 2023) [opened today, abstract only]: object-level pairs or coarse object
   crops from scene images; change the pipeline, not only the position.
6. Remote sensing: Zhang et al., GraSS (IEEE TGRS 2023, arXiv 2306.15868) [opened today] picks regions with
   single ground objects from loss gradients, for segmentation; MA3E's crop-position control gave +0.15 mAP
   [earlier check]; SAMBA (Wang et al., arXiv 2606.31668, 2026) [opened today, abstract] uses bright
   scatterers to steer MASKING, not crop position.

The pattern in the optical work matches ours (INFERRED): large gains on scene-centric data, small on
object-centered data (Mishra: +8.8 mAP OpenImages vs +0.5 ImageNet; ContrastiveCrop under 1.1 points on
ImageNet). Our "gain from scene pools, none from the chip pool" is the SAR version of a known pattern.

Cautions:

- MEASURED: the frozen gain appears on ONE test (ATRNet-STAR). On the SARDet-100K chip test and the
  FAIR-CSAR chip test there is none (for example SSL on SARDet-100K, SARDet-100K chips, 10 % labels, mean
  per-class accuracy: random crops 92.8 vs brightness rule 92.3; `frozen_probe.md`). "Improves frozen
  features for object recognition on another dataset" is therefore supported by exactly one target dataset.
- "Cross-dataset" also mixes two things: SSL on FAIR-CSAR tested on ATRNet-STAR shows the gain, SSL on
  SARDet-100K tested on FAIR-CSAR chips does not. The honest wording is "for fine-grained vehicle
  recognition on ATRNet-STAR".
- ATRNet-STAR's 40-class test is known to reward background: Shaya, "How Much of SAR Vehicle Recognition Is
  the Vehicle?" (arXiv 2611.21827, 2026) [opened today] reports 63.3 % accuracy with the vehicle region
  zeroed out (chance 2.5 %) and recommends vehicle-only and background-only controls. A reviewer can ask
  whether our frozen gain is on the vehicle or on the background.

### C3. A free brightness rule matches the published DINOSAR content map and beats a large SAR foundation model's attention as crop finder

Verdict: NEW (no paper compares crop finders this way), with a narrow reading for the SARMAE part.

Closest work:

1. DINOSAR (2026): proposes one finder, compares it only with random crops.
2. Zhu et al., "Coarse Is Better?" (2023): coarse or near-random boxes do about as well as precise ones
   [earlier check for the numbers].
3. Addepalli et al. (arXiv 2210.09866): saliency crops from a reference model help, but the gain goes away
   once the reference model's cost is counted [earlier check].
4. Inkawhich, "On the Status of Foundation Models for SAR Imagery" (arXiv 2509.21722, 2025) [opened today]:
   masked-image models, SARATR-X included, do poorly as fixed feature extractors (SARATR-X about 43 average
   k-NN vs 61.6 for a DINOv2 adapted to SAR). This gives a published reason why a masked autoencoder's
   attention may be a poor spot source.
5. SARMAE: Liu et al., "SARMAE: Masked Autoencoder for SAR Representation Learning" (CVPR 2026,
   arXiv 2512.16635) [opened today, abstract].

Cautions (INFERRED):

- The SARMAE result is about ONE way of using SARMAE (last-block CLS attention pushed through our 5-spot
  rule). MEASURED: on SARDet-100K it returns 5 spots for 80,782 of 94,034 pictures and only 19.1 % of its
  spots sit on a labeled object, against 41.8 % for the brightness rule
  (`CropPlacement/outputs/measure/sardet.md`). The supported sentence is "attention from a masked-autoencoder
  SAR model, used this way, is a worse spot source than raw brightness", not "foundation models are worse".
- MEASURED: SARMAE still beats random crops frozen in most comparisons (SSL on FAIR-CSAR, 10 % labels:
  37.7 vs 36.2, 3/3).
- "Matches DINOSAR" means our re-implementation of its content map under our spot rule, not the DINOSAR
  crop sampler itself (which has the extra rules listed in section 2). Say so.
- "Coarse objectness is enough" is the published optical view, so this result is a confirmation on SAR
  with a physical reason (bright scatterers are the targets), not a surprise.

### C4. The gain is large frozen and mostly disappears after full fine-tuning except with very few labels

Verdict: the general phenomenon is WELL KNOWN; showing it for crop placement, and in SAR for a compact
model, is NEW. DINOSAR reports the frozen side only.

What the literature says:

1. Newell and Deng, "How Useful is Self-Supervised Pretraining for Visual Tasks?" (CVPR 2020,
   arXiv 2003.14323) [opened today]: the benefit of SSL shrinks toward zero as labels grow, and linear
   evaluation on frozen features "does not correlate with finetuning performance".
2. He et al., MAE (arXiv 2111.06377; published CVPR 2022, venue not shown on the page) [opened today,
   section 4.3]: linear probing and fine-tuning results are largely uncorrelated.
3. Inkawhich (2025) [opened today], SAR-specific: gaps between SAR foundation models shrink sharply after
   adaptation. Example on ATRNet-STAR tasks: one model pair differs by about 36 points with frozen k-NN,
   13 with LoRA, 4 with full fine-tuning, and the ranking of two models flips.
4. Van Gansbeke et al. (NeurIPS 2021) [opened today]: scene-centric vs object-centered SSL data differ on
   frozen linear tests but not after fine-tuning.
5. Kumar et al., "Fine-Tuning can Distort Pretrained Features and Underperform Out-of-Distribution"
   (ICLR 2022 oral, arXiv 2202.10054) [opened today]: fine-tuning is about 2 points better in distribution
   but about 7 points worse out of distribution than linear probing; linear probe then fine-tune is best.
6. Marks et al., "A Closer Look at Benchmarking Self-Supervised Pre-training with Image Classification"
   (arXiv 2407.12210, 2024) [opened today]: linear and k-NN probing are, on average, the best predictors of
   out-of-domain performance.
7. Agrawal et al., "Satellite Pretraining Is Not One Thing" (arXiv 2611.13849, 2026, GeoCV workshop at WACV
   2027) [opened today]: frozen-only study; effects of the SSL data are largest with 1 to 5 % labels and on
   small man-made objects.

When frozen features matter in practice:

- Inkawhich (2025) [opened today]: a fixed extractor lets task heads train fast with fewer labels, is a
  purer test of the features, and is needed where hardware cannot update the extractor.
- Du et al., "First On-Orbit Demonstration of a Geospatial Foundation Model" (arXiv 2512.01181, 2025)
  [opened today, abstract]: compact model variants run on board a space station payload. A search summary
  says only small task heads need to be uplinked; that sentence was NOT on the abstract page
  [not verified].
- PANGAEA benchmark (arXiv 2412.04204) scores geospatial models with frozen encoders [search result only,
  not opened].
- Retrieval, clustering and nearest-neighbor search use frozen features by definition (INFERRED).

Cautions:

- SPECULATION: the "frozen matters on edge devices" argument is weaker for a MobileNetV2 than for a large
  ViT, because fine-tuning a MobileNetV2 is cheap (our own fine-tunes take minutes). The stronger practical
  cases are: one shared frozen backbone with several small heads, adding a new class without retraining,
  nearest-neighbor or retrieval use, and very few labels.
- MEASURED: frozen accuracy is low in absolute terms (39.1 % at 10 % labels for a 40-class test, against
  73.9 % fine-tuned). A reviewer can say nobody would choose the frozen model. The paper needs either a use
  case where frozen is the only option, or to present the frozen probe as a measurement of what SSL put
  into the features (the way Inkawhich and DINOSAR use it), not as the deployment mode.
- Kumar et al. gives a testable prediction: if fine-tuning washes out the frozen advantage in distribution,
  the advantage may survive out of distribution (ATRNet-STAR has official scene, angle and band shift
  splits). This has not been run. SPECULATION until tested.
- The fine-tuned gain at 1 % labels is real but modest (SSL on SARDet-100K: 26.1 vs 23.3, 3/3).

### C5. No gain when the SSL images are already object chips, and none for coarse chip classification or detection

Verdict: NEW as explicit boundaries in SAR; expected from optical work.

Closest work:

1. Mishra et al. (TMLR 2022): +0.5 on object-centered ImageNet vs +8.8 mAP on scene-centric OpenImages.
2. ContrastiveCrop (CVPR 2022): small gains on object-centered data; detection transfer gains of about
   0.2 to 0.4 AP [opened today].
3. Purushwalkam and Gupta (2020): MoCo on COCO ground-truth boxes vs full images: better on cropped-box
   classification (75.29 vs 71.94 mAP), worse on full-image Pascal (59.6 vs 64.39) [opened today]. The
   closest published "helps object-level tests, not scene-level ones".
4. DINOSAR (2026): +1.06 AP on SARDet-100K detection with no size-matched control; never tests a chip-only
   pool.
5. Tan et al., SSLight (ICLR 2023) [opened today, abstract]: for low-compute networks, the handling of
   local views is a main bottleneck. Supports "crop policy matters for small models" in general.

Cautions: detection numbers were not rechecked by me (see the coordinator's other notes); detection for SSL
on ATRNet-STAR is not run. MEASURED exception already noted: SSL on ATRNet-STAR, fine-tuned, 1 % labels,
brightness rule 35.7 vs random crops 34.7 (3/3).

### C6. Compact CNN (MobileNetV2) rather than ViT

Verdict: NEW in SAR SSL (no compact-CNN SSL study on these datasets found); not new as a topic in vision.

Closest work:

1. Fang et al., SEED (ICLR 2021, arXiv 2101.04731) [opened today]: SSL works poorly on small models;
   distillation from a big teacher lifts MobileNetV3-Large from 36.3 to 68.2 ImageNet linear accuracy.
2. Gao et al., DisCo (ECCV 2022, arXiv 2104.09124) [opened today]: same problem, distillation of the final
   embedding.
3. Tan et al., SSLight, "Effective Self-supervised Pre-training on Low-compute Networks without
   Distillation" (ICLR 2023, arXiv 2210.02808) [opened today]: MobileNetV2, ResNet-18/34, ViT-Ti; view
   sampling is the bottleneck; improves MoCo-v2, SwAV and DINO. All from random start on ImageNet.
4. Wang et al., "A Closer Look at Self-Supervised Lightweight Vision Transformers" (ICML 2023,
   arXiv 2205.14443) [opened today]: light models gain from SSL but do worse on tasks with little
   downstream data.
5. SAR side [earlier check]: smallest SSL model with ATRNet-STAR numbers is DINOSAR ViT-S (21.4 M
   parameters); Inkawhich lists an 11 M SAR-SimCLR; one MobileNet SSL paper uses hand-made pretext tasks on
   1,345 chips (Sensors 26(1):122).

Cautions (INFERRED): we have one backbone. "Compact" is a setting of the study, not a tested variable. To
claim "this matters more for small models" we would need at least one larger backbone (ResNet-50 or ViT-S)
through the same pipeline. Reviewers will also ask why not distill from DINOSAR or SARATR-X (the SEED and
DisCo answer to small-model SSL), which is the obvious competing approach and is not run.

### C7. Predictions written and committed before results

Verdict: NOT NEW as a practice in ML, rare in SAR and remote sensing; ours is informal and partial.

Published practice:

1. NeurIPS 2020 Workshop on Pre-registration in Machine Learning, PMLR volume 148 (editors Bertinetto,
   Henriques, Albanie, Paganini, Varol) [opened today]; NeurIPS 2021 follow-up, PMLR volume 181 [search
   result].
2. van Miltenburg, van der Lee, Krahmer, "Preregistering NLP Research" (NAACL 2021) [search result with
   ACL Anthology record].
3. Hofman et al., "Pre-registration for Predictive Modeling" (arXiv 2311.18807, 2023) [search result].

MEASURED on our side (read-only `git log`):

- `CropPlacement/PREDICTIONS_2026-12-04.md` committed 2026-12-04 11:07 (commit 7f526ecc), note 2 at 11:29,
  note 3 at 16:10. The frozen-probe results were committed 2026-12-07 15:50 (commit 42338fd9).
- The prediction file's own title says it was written before the SSL-on-ATRNet-STAR and detection results.
  The fine-tuned results for SSL on SARDet-100K and FAIR-CSAR already existed and are listed in the file.
- The frozen linear-probe gain, which is now the headline, is NOT one of the written predictions. P6a and
  P6b concern what the frozen models respond to, not probe accuracy.

INFERRED: the correct wording is "pre-specified predictions for the boundary experiments, 5 held and 3
failed" (per the brief; I did not re-judge them). It is a credibility point worth one paragraph and a
table, including the failures. It is not a registered report, it was not lodged with a third party, and it
does not cover the main frozen result. Do not call the study pre-registered.

---

## 4. Two items from the 2026-11-25 report that the clean study changes

1. Finding 2 there ("scene SSL transfers below ImageNet") was called the sentence nobody else can write.
   MEASURED: the clean runs do not show it (section 1). Background only.
2. Findings 3 and 4 there relied on dropping the whole-scene views and on window sizes that differed from
   plain DINO. The clean study keeps DINO's 2 global + 8 local crops and changes position only. That is a
   cleaner claim but a smaller effect fine-tuned (clean: 26.1 vs 23.3 at 1 % labels; older runs quoted
   +9.4 at 1 %).

The three experiments that report asked for: the DINOSAR-style finder is done; a public SAR foundation
model fine-tuned on our splits with cost numbers is still missing; step counts are matched by design.

---

## 5. What reviewers will ask

### (a) IGARSS (4 pages) or IEEE GRSL (5 pages)

- A clear problem statement with the measured crop counts, the position-only design, frozen and fine-tuned
  tables, and the boundaries. All of this exists.
- DINOSAR cited and distinguished (section 2). Our DINOSAR-map variant answers "did you compare with it".
- At least a statement of what a public large model scores on the same test, even from its paper
  (DINOSAR ViT-B frozen linear probe on the 40-class test with full labels: 60.79; SARATR-X 44.12;
  SARMAE 45.25; `docs/results.md`) [opened today]. These use full labels and are not comparable with our
  1 / 3 / 10 % numbers; say so.
- Variation across the 3 repeats shown, not only means.
- IGARSS 2027 is listed for Reykjavik, 11 to 16 July 2027, with submission around 10 or 11 January 2027
  according to third-party listing sites [search result; not checked on the official site].

### (b) IEEE TGRS or JSTARS

Everything in (a), plus, in rough order of how often I expect it (SPECULATION based on the papers above):

1. Public SAR foundation models under OUR protocol, frozen and fine-tuned, 1 / 3 / 10 % labels, with
   parameters, FLOPs and CPU latency: SARATR-X, SARMAE, DINOSAR ViT-S/B (weights are released). Without
   this "compact" is a constraint, not a result.
2. The field's own protocols on ATRNet-STAR: full-label 40-class, k-shot, k-NN, and the official shift
   splits, so numbers can be placed next to published tables.
3. A second backbone (ResNet-18/50 or ViT-S) and a second SSL method (MoCo-v2, or iBOT / a masked method)
   to show the effect is not specific to DINO on MobileNetV2.
4. A second fine-grained object test where the gain shows (MSTAR, FUSAR-Ship, SAR-ACD are what DINOSAR
   uses). Today the gain is on one test.
5. Vehicle-only and background-only controls on ATRNet-STAR (Shaya 2026).
6. More than 3 repeats or separate SSL seeds, with intervals, for effects under 2 points.
7. Detection for SSL on ATRNet-STAR (missing), or a stated reason to leave it out.
8. An explanation, with evidence, of why fine-tuning removes the gain.
9. Distillation from a large SAR model into MobileNetV2 as the competing way to get good compact features.

### (c) Main-track vision or ML venue

- Generality: the same position-only test on optical scene data (COCO or OpenImages) or optical remote
  sensing, since ContrastiveCrop, Object-Aware Cropping, ORL and CAST are the baselines there.
- A reason to care about a gain that fine-tuning removes; Van Gansbeke et al. and Newell and Deng will be
  cited against us.
- Mechanism beyond counts (for example a dose-response between the background share of crops and the
  frozen gain across pools; with 3 pools this is thin).
- Larger models, more seeds, standard benchmarks.
- SPECULATION: as a method paper this would be judged incremental over DINOSAR and ContrastiveCrop. As an
  analysis paper it is too narrow (one SSL method, one backbone, one test with the gain). A workshop
  (EarthVision at CVPR, ML4RS at ICLR, GeoCV at WACV) is the realistic vision-venue option.

### Which venue fits which claim strength

| Claim as it can be stated today | Evidence | Fits |
|---|---|---|
| Measured crop content on three SAR datasets; position-only placement raises frozen accuracy on ATRNet-STAR from scene and tile pools (3/3 at every label amount); brightness rule equals DINOSAR map; no gain from a chip pool or on coarse chip tests; fine-tuning keeps a gain only at 1 to 3 % labels | sections 1 to 3 | IGARSS, GRSL |
| The above plus foundation-model references under our protocol, a second backbone or SSL method, a second fine-grained test, vehicle-only control | not yet run | TGRS, JSTARS |
| "Crop position is a general lever for SSL on scene archives" | not supported | main track not justified |

---

## 6. Small optional checks that would strengthen the literature position (none run by me)

1. Frozen k-NN on the existing 36 SSL models (no training, CPU-feasible feature extraction): matches
   DINOSAR's ablation protocol, so our numbers can sit beside its 11.78 vs 19.76.
2. Frozen probe on vehicle-only and background-only ATRNet-STAR test chips (answers Shaya 2026).
3. Frozen and fine-tuned scores on the official ATRNet-STAR shift splits (tests the Kumar et al. prediction
   that a frozen advantage can survive out of distribution).
4. Linear probe then fine-tune (Kumar et al.) at 10 % labels, to see whether the frozen advantage can be
   kept. Needs training, small.
5. One public SAR foundation model scored frozen on our 1 / 3 / 10 % label sets (feature extraction plus the
   same linear probe; a ViT-B on CPU is slow but needs no training).

---

## 7. Doubts and limits of this note

- The DINOSAR journal article itself could not be opened (HTTP 403). Everything about DINOSAR comes from its
  official repository. Whether its random-crop baseline used the same area ranges, and what is inside
  UniSAR-7M, remain unknown to me.
- Several optical papers were checked at abstract level only (marked above). Numbers attributed to
  "earlier check" were not reopened.
- Venues for Purushwalkam and Gupta (2020), MAE, "Coarse Is Better?", CAST and SARATR-X were not shown on
  the pages I opened; confirm before citing.
- I searched for new SAR SSL papers on crop placement after 2026-11-25 and found none, but search coverage
  of the last two weeks is weak. CA-HLD (SPIE, same group as DINOSAR) is still unread.
- Predictions P1 to P6 held or failed "as per the brief"; I did not re-judge them.

## Sources opened or searched on 2026-12-07

- DINOSAR repository: https://github.com/kenanking/DINOSAR ; results:
  https://raw.githubusercontent.com/kenanking/DINOSAR/main/docs/results.md ; crop code:
  https://raw.githubusercontent.com/kenanking/DINOSAR/main/DINOSAR/dinosar/content_aware_crop.py
- XuanJian-DINOSAR: https://arxiv.org/abs/2611.06105
- Inkawhich, status of SAR foundation models: https://arxiv.org/html/2509.21722v1
- SARATR-X: https://arxiv.org/abs/2405.09365 ; SAR-JEPA: https://arxiv.org/abs/2311.15153 ;
  SARMAE: https://arxiv.org/abs/2512.16635 ; SARDet-100K / MSFA: https://arxiv.org/abs/2403.06534 ;
  SAMBA: https://arxiv.org/abs/2606.31668
- Shaya, background shortcuts: https://arxiv.org/abs/2611.21827
- Agrawal et al.: https://arxiv.org/abs/2611.13849 ; Lahrichi et al.: https://arxiv.org/abs/2502.10669
- Van Gansbeke et al.: https://ar5iv.labs.arxiv.org/html/2106.05967
- Object-Aware Cropping: https://ar5iv.labs.arxiv.org/html/2112.00319
- Purushwalkam and Gupta: https://ar5iv.labs.arxiv.org/html/2007.13916
- ContrastiveCrop: https://ar5iv.labs.arxiv.org/html/2202.03278
- CAST: https://arxiv.org/abs/2012.04630 ; Saliency Guided Contrastive Learning on Scene Images:
  https://arxiv.org/abs/2302.11461 ; ORL: https://arxiv.org/abs/2106.11952 ;
  Coarse Is Better: https://arxiv.org/abs/2306.04244 ; LeOCLR: https://arxiv.org/abs/2403.06813 (search
  result only) ; MosRep: https://iclr.cc/virtual/2023/poster/11303 (search result only) ;
  Two Global Crops Suffice: https://arxiv.org/abs/2609.28187
- GraSS: https://arxiv.org/abs/2306.15868 ; SelectiveMAE: https://arxiv.org/abs/2406.11933 ;
  SatDINO: https://arxiv.org/abs/2508.21402
- Newell and Deng: https://ar5iv.labs.arxiv.org/html/2003.14323 ; MAE:
  https://ar5iv.labs.arxiv.org/html/2111.06377 ; Kumar et al.: https://arxiv.org/abs/2202.10054 ;
  Marks et al.: https://arxiv.org/abs/2407.12210 ; Ericsson et al.: https://arxiv.org/abs/2011.13377 ;
  He et al., Rethinking ImageNet Pre-training: https://arxiv.org/abs/1811.08883
- SEED: https://arxiv.org/abs/2101.04731 ; DisCo: https://arxiv.org/abs/2104.09124 ;
  SSLight: https://arxiv.org/abs/2210.02808 ; lightweight ViTs: https://arxiv.org/abs/2205.14443
- On-orbit geospatial model: https://arxiv.org/abs/2512.01181
- Pre-registration: https://proceedings.mlr.press/v148/ ; https://aclanthology.org/2021.naacl-main.51 ;
  https://arxiv.org/abs/2311.18807
