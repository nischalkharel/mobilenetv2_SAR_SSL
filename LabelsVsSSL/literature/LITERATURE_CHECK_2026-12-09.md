# Literature check for LabelsVsSSL (2026-12-09)

Question from Nischal: has anyone already published this experiment or its findings, and are we close to something
unknown? This file is the answer. The full record of every agent's findings is `check_2026-12-09.json` next to it.

## How the check was done

- 16 agents in three stages. Six searched from different angles (SAR; optical remote sensing; general vision work that
  measures SSL in units of labels; why more labels can hurt transfer; detector-trained against classifier-trained
  backbones; compact models). They found 138 distinct papers and rated 63 as close.
- 32 of the closest were each opened and read by a separate skeptical agent. All 32 exist.
  **None of them shows any of our findings in a comparable design** (no "yes", only "partly").
- Two judges then worked from the verified list: a demanding reviewer and an opportunity search.

Limits of the check, stated plainly:
- The shared web-search budget ran out before the two judges could search further. They opened known pages only.
- 31 papers rated "medium" were not opened by a verifier (listed in the json).
- One flagged paper (Pegeot et al., ICCV 2023 Workshops, compact 1 M parameter networks on ImageNet subsets) was read
  by me from its abstract only: it reports that transfer saturates faster for compact networks, not that it falls. Its
  full text still needs a hand read.
- "Not found" means not found in what was searched. It is not proof.

## Our findings, named

- **F1.** SSL on every picture of a source dataset against supervised training on a swept labeled share of the same
  pictures, compared by frozen transfer to another dataset: chip labels never reach SSL.
- **F2.** Chip classification on SARDet-100K: frozen transfer peaks at 3 % of the pictures labeled and is lower at 100 %.
- **F3.** The same labels used as detector boxes give better frozen classification features than as chips.
- **F4.** A detector trained on very few labels leaves the backbone below its ImageNet start.
- **F5.** The setting: a compact network in SAR.

## Verdict for each finding

| finding | status | nearest prior work | what is still ours |
|---|---|---|---|
| F1 | Known in remote sensing and general vision at its end point (all labels). Not found in SAR, and not found anywhere as a full curve | SSL4EO-S12 (supervised BigEarthNet 80.3 against SSL 90.7, frozen, EuroSAT); Yang et al. 2020 (1 / 10 / 100 % of a source, fine-tuned); VTAB 2019 (supervised 10 % and 100 % against old SSL, opposite outcome) | The first controlled curve in SAR: two sources, 12 labeled shares, repeats, a compact CNN |
| F2 | Mechanism known; this curve with numbers not found | Luo et al. 2023 and Task2Sim (side remarks, natural and synthetic images); Kornblith et al. 2021 (tighter classes, worse transfer); Karthik et al. 2021 (the same shape over training time) | A measured curve with source accuracy next to it. **At risk, see the next section** |
| F3 | Design not found in any field. One general-vision study has the opposite sign | Li et al. 2019 (detector backbone 76.7 against classifier 84.7 on Caltech-256, frozen); Awais et al. 2026 (a SARDet-100K detector backbone above SAR SSL models on ship classification, uncontrolled) | The same-labels-two-ways design. **Holds on SARDet-100K only** |
| F4 | Expected from known reasoning; no measurement found | Kumar et al. 2022 (new heads distort pretrained features); few-shot detection practice of freezing the backbone | A number for it. **Probably an artifact, see the next section** |
| F5 | Already published | SAR-HUB (MobileNetV3 in SAR); Inkawhich 2023 (SSL on SAR detection chips, ResNet-18); Lite-SRL (on-board, ResNet-18); SSLight (DINO on MobileNetV2) | Only the combination. It is scope, not a novelty claim |

Overall, in the reviewer's words: no finding is a new principle. What is unreported is the controlled experiment as a
whole in SAR. Realistic level: a solid, narrow empirical paper (workshop, IGARSS or SMC-IT class), if the controls
below are run.

## What the check changed in the reading of our own data

These three points come from the reviewer's objections, checked against our run records on 2026-12-09.

1. **"More chip labels hurt" is tangled with "more training steps".** On SARDet-100K the chip runs took about 1,000
   update steps at 1 %, 2,820 at 3 %, 9,420 at 10 % and 37,056 at 100 %, so label amount and training length grow
   together. Two pieces of evidence we already have, pointing in different directions:
   - Three shares happen to have equal steps (about 18,650): 30 %, 40 % and 50 %. Their ATRNet-STAR scores
     (1 / 3 / 10 % labels) are 12.0 / 17.1 / 24.6, 12.4 / 17.9 / 25.2 and 12.4 / 17.8 / 25.7. At equal steps, more
     labels did not hurt there.
   - The all-labels run probed halfway (about 18,500 steps) scores 11.9 / 16.2 / 22.7, which is below those three.
     But that is a mid-training checkpoint with the learning rate still high (cosine schedule), so it is not a clean
     comparison.
   The cause is therefore open. A step-matched run is needed before any sentence that says label amount causes the
   fall. Until then write "with our fixed training schedule".
2. **"Boxes beat chips" holds on SARDet-100K only.** On FAIR-CSAR with every picture labeled the chips are ahead
   (15.1 / 20.6 / 28.9 against the detector's 14.1 / 19.9 / 27.4). On SARDet-100K the gap at high shares comes mostly
   from the chip line falling. The detector trains for far more steps (141,060 at 100 %) and does not fall, which is
   the interesting part.
3. **"The detector damages ImageNet features" is a failed training, not a finding.** The FAIR-CSAR detectors at 1 %
   and 3 % reached a selection score of only 0.010 to 0.013 and 0.020 to 0.029 mAP: they learned almost nothing, and
   the backbone drifted anyway. Report it as a caution about tiny labeled sets.

The repeats do vary the source-training seed (0, 1, 2), so the spread shown includes training noise.

## Are we close to something unknown?

Honest answer from the opportunity search: nothing in the current results is a headline finding yet, and each surprise
has a known explanation waiting. The places where we are closest, best first:

| rank | idea | why it may be unknown | cost | size if it works |
|---|---|---|---|---|
| 1 | Take the detector apart to find WHICH part of it makes the same labels transfer better as boxes than as chips. Build a ladder of trainings between the chip classifier and the full detector on the same SARDet-100K pictures: chip classifier as now; plus a small throw-away head between backbone and class layer (and multi-crop); ... | The searchers found no paper in any field that uses one labeled picture set in both forms (chips and boxes) and compares the two backbones as frozen classification features. The one general-vision study of detector features for ... | tens of GPU-hours | could be a headline finding |
| 2 | Find out whether 'more labels, worse transfer' is really about the NUMBER OF LABELS, or about training length, or about having only 6 classes. Three controls: equal update steps at every labeled share; probing saved checkpoints of the all-labels run over time; and changing the class count while keeping pictures fixed (merge ... | The published near-misses each vary a different thing: training epochs with all labels (Karthik et al. 2021), classes versus samples in natural images from scratch (Luo et al. 2023; Sbai et al. 2020), label fineness at fixed ... | a few GPU-hours | solid paper contribution |
| 3 | Run the exchange rate in the other direction: how FEW unlabeled pictures does SSL need to beat every label? Sweep SSL on 1, 3, 10, 30 % of the source pictures (no labels) and place those points next to the label curves. The existing data already hint at a striking answer: SSL on FAIR-CSAR's roughly 19,000 tiles (17.6 / 25.9 / ... | Studies that shrink the unlabeled pool (Cole et al. 2022; SARATR-X scaling; SAR-JEPA) do not put a swept supervised line on the same pictures next to it, and the one study that sweeps both (Yang et al. 2020) shrinks them ... | tens of GPU-hours | solid paper contribution |
| 4 | Test whether the three surprises (chips getting worse with labels, boxes beating chips, few-label detectors falling below ImageNet) are ONE effect seen three times. For every backbone already trained (ImageNet, the two SSL models, every chip-classifier share, every detector share: about 30 models), compute label-free ... | The label-free rank measure was proposed and validated for self-supervised models of one family; the class-tightness measure was shown for classifiers trained with different losses. I found no study that puts classifiers, ... | no new training | solid paper contribution |
| 5 | Find out why a detector trained on few labels leaves the backbone worse than its ImageNet start, and whether the damage is a passing phase of training or a tiny-data effect. If probing checkpoints shows every detector first dips below ImageNet and then recovers, the finding becomes: 'detector training first breaks, then ... | The searchers found the reasoning (new random heads distort pretrained features; freezing the backbone helps detectors) but no paper that MEASURES a detector backbone's frozen classification features dropping below the starting ... | a few GPU-hours | solid paper contribution |
| 6 | Probe the layers BEFORE the last one. The 'tunnel' idea from general vision says supervised training squeezes the last layers while earlier layers stay useful. If an earlier block of the all-labels chip classifier is as good as (or better than) its final layer, then the labels did not destroy useful features, they buried them, ... | The layer-by-layer studies I could open use VGG, ResNet, ViT and ConvNeXt trained from scratch on natural images; no MobileNet, no ImageNet-initialized second-stage training, no detector backbones, no radar. A 'cut the network ... | no new training | incremental |
| 7 | Check whether labels still erode features when they come AFTER SSL, and whether boxes add anything on top of SSL. Start the chip classifier and the detector from the SSL backbone instead of ImageNet. Outcomes worth having: SSL then boxes beats both (a best-recipe result for a compact SAR backbone); or labels of either kind pull ... | Combining supervised and self-supervised training is well studied in natural images, but always judged with many fine classes. With 6 coarse SAR classes, a compact CNN and a frozen cross-dataset test, the direction is not obvious ... | a few GPU-hours | incremental |

Best bet (the strategist's words, shortened): Best bet: the chips-versus-boxes result, taken apart (idea 1), run only after the cheap training-length control (idea 2). Why this one: it is the only surprise in the data where the published general-vision result has the OPPOSITE sign (Li et al. 2019: detector features are worse for classification) and where six separate search passes found no study that uses the same labels both ways. An opposite-sign result with a measured cause is the kind of thing that gets noticed; a same-sign repeat in a new domain is not. The ladder also answers the two objections a reviewer is certain to raise ('your 6-class chip classifier is a weak baseline' and 'try the supervised recipe with a throw-away head ...

Suggested order: the two checks that need no training (rank 4 and rank 6), then the equal-steps control (rank 2), then
the ladder between chip classifier and detector (rank 1) and the reverse sweep of unlabeled pictures (rank 3).

## Wording

Do not write:
- 'First to compare self-supervised and supervised pretraining in SAR / remote sensing' (SSL4EO-S12 Table XVIII, Huang et al. 2019, Liu et al. 2022 already do versions of it)
- 'No amount of labels matches SSL' or 'labels cannot replace SSL' without the qualifier 'used as chips for classification'; the detector line with every picture labeled ties SSL at 1 % target labels
- 'SSL beats supervised learning' as a general statement (SatlasPretrain, t-ReX, VTAB, MAE-lite and Awais et al. 2026 show the opposite in other settings)
- 'More labels hurt transfer' as a general law or 'we discover that more labels hurt'; it is one source (6 classes), one target, a 2 to 4 point fall, and the phenomenon and its mechanism are known
- 'Label amount causes the decline' before a step-matched control exists; say 'with our fixed-epoch schedule'
- 'Neural collapse' or 'class collapse explains' unless within-class spread is actually measured
- 'Detection labels transfer much better than classification labels' without naming SARDet-100K and the high labeled shares; false on FAIR-CSAR
- 'A detector matches SSL' or 'ties SSL'; true only at 1 % target labels on SARDet-100K with every picture labeled (31.0 against 33.7 at 10 %)
- 'The same labels' or 'the same pictures' without saying that the classifier sees object crops and the detector and SSL see whole scenes
- 'Label-equivalent' or 'SSL is worth N % of labels': the chip curve never crosses the SSL line, so no equivalence point exists, and the term is already used for target labels (Newell and Deng 2020, Allen et al. 2023)
- 'Detector training destroys / damages ImageNet features' as a general statement; it is FAIR-CSAR at 1 and 3 % of the pictures (about 190 and 570 tiles) with one recipe
- 'Novel setting', 'first compact-model SAR study', 'first SSL for on-board SAR' (SAR-HUB MobileNetV3, Inkawhich 2023, Lite-SRL)
- 'On-board' or 'edge-ready' as a claim without any latency, memory or energy measurement
- 'Specific to compact models' with only one architecture tested
- 'Unprecedented', 'surprising', 'contrary to all prior work'; the far-domain SSL advantage and the source-accuracy against transfer trade-off are established
- 'Statistically significant' for differences of 1 to 2 points with three repeats unless a test is reported
- 'SAR foundation model' or comparisons implying parity with foundation models; frozen accuracies here are 16 to 36 % on 40 classes

Safe to write:
- 'To our knowledge, no SAR study compares SSL on all pictures of a source dataset with supervised training on a swept labeled share of that same dataset by frozen transfer to a different SAR dataset; we report such a comparison for two sources and a MobileNetV2.'
- 'With labels used as object chips for classification, frozen transfer to ATRNet-STAR stayed below SSL on the same source at every labeled share we tested (1 to 100 %), on both SARDet-100K and FAIR-CSAR.'
- 'On SARDet-100K (6 classes), with our fixed training schedule, frozen transfer of the chip classifier peaked at 3 % of the pictures labeled (14.3 / 20.7 / 27.7) and was lower with all pictures labeled (12.1 / 17.3 / 23.7), while accuracy on the source test set rose from 92 % to 99.9 %. On FAIR-CSAR (22 classes) transfer plateaued instead.'
- 'This is consistent with the known trade-off between source-class separation and frozen transferability (Kornblith et al. 2021) and with earlier side observations in natural and synthetic images (Luo et al. 2023; Task2Sim); we show it as a labeled-share curve on a SAR source.'
- 'Using the same annotations as boxes for a Faster R-CNN, the backbone's frozen transfer rose steadily with labels on SARDet-100K and ended 4.6 to 7.3 points above the chip classifier; on FAIR-CSAR the detector backbone showed no such advantage.'
- 'With every SARDet-100K picture labeled, the detector backbone came within 0.5 points of SSL at 1 % target labels and stayed 2.7 points below it at 10 %.'
- 'This differs in direction from natural-image results where detector backbones gave weaker frozen classification features than classifier backbones (Li et al. 2019); a likely reason is the small number of source classes, which we did not isolate.'
- 'On FAIR-CSAR, detector training on 1 % or 3 % of the pictures left frozen backbone features below the ImageNet starting weights (8.4 / 11.5 / 14.1 against 10.1 / 13.9 / 19.2) under our training recipe; we did not see this on SARDet-100K.'
- 'We study a MobileNetV2 (about 3.5 M parameters) because that is the size class relevant to on-board use; we do not measure on-board cost and do not claim the findings are specific to small networks.'
- 'All results are for one target dataset (ATRNet-STAR), a frozen backbone with a logistic-regression head, 1 to 10 % of target labels, and three repeats; differences shrink under fine-tuning.'
- 'The supervised and SSL lines differ in more than the use of labels (whole scenes against object crops, loss, number of update steps); we list these differences and the controls we ran.'
- 'We did not find a prior report of this in the literature we searched' in place of 'has never been shown'

## Papers to cite (each opened by a verifier)

C1 to C4 in this table are F1 to F4 above.

| paper | overlap | how it differs from ours |
|---|---|---|
| [A Closer Look at Few-shot Classification Again](https://arxiv.org/abs/2301.12246) | C1 partly, C2 partly | This is the nearest published statement of the C2 SHAPE: frozen-feature transfer to a distant target getting worse as the supervised source set grows while (by design) performance on the source's own classes keeps improving, with an SSL model on the same data ... |
| [A Global Model Approach to Robust Few-Shot SAR Automatic Target Recognition](https://arxiv.org/abs/2303.10800) | none | It is prior art only for our SSL line taken alone: SSL on unlabeled pictures from SAR detection datasets, a frozen small CNN, and a few-label vehicle-chip target, shown in 2023. It has nothing to compare that line against except training from scratch, so it ... |
| [ATRNet-STAR: A Large Dataset and Benchmark Towards Remote Sensing Object Recognition in ...](https://arxiv.org/abs/2501.13354) | C1 partly | Supervised cross-dataset transfer in SAR is shown here, but in the opposite direction (ATRNet-STAR as source, others as target), by fine-tuning rather than a frozen probe, at one label amount, with all source labels (no sweep), and without an SSL line on the ... |
| [Do we still need ImageNet pre-training in remote sensing scene classification?](https://arxiv.org/abs/2111.03690) | C1 partly, C2 partly | C1: frozen cross-dataset comparison of supervised in-domain versus SSL exists, but the SSL model is trained on ImageNet, not on the same remote-sensing pictures, and there is no sweep of the labeled share, so it is not a label-equivalent comparison. C2: it ... |
| [Exploring the Limits of Large Scale Pre-training](https://arxiv.org/abs/2110.02095) | C2 partly | It shows the general fact that upstream accuracy and frozen downstream accuracy can disagree, in the same style of test we use (linear head on frozen features, few target labels), but the lever is head hyper-parameters, not label amount. On the label-amount ... |
| [Geography-Aware Self-Supervised Learning](https://arxiv.org/abs/2011.09980) | C1 partly | C1 'partly': the same idea in its simplest form, SSL without labels against supervised training with all labels of the same source dataset, judged on other datasets, with SSL ahead. Differences: one label amount (100 %), so no label-equivalent curve; transfer ... |
| [How Useful is Self-Supervised Pretraining for Visual Tasks?](https://arxiv.org/abs/2003.14323) | C1 partly | The given summary is accurate. Only the idea of expressing SSL value in units of labels overlaps. Differences: (1) labels counted are target-task labels on the same dataset, not a labeled share of a separate source set; (2) the comparison line is training ... |
| [How Well Do Self-Supervised Models Transfer?](https://arxiv.org/abs/2011.13377) | C1 partly | The given summary is accurate. It covers only the 100-percent-labels end of our curve, in natural images with a large net: SSL on the same pictures beats full supervision in frozen logistic-regression transfer. It has no labeled-share sweep, so no 'no amount ... |
| [In-domain representation learning for remote sensing](https://arxiv.org/abs/1911.06721) | none | No SSL line, so no label-equivalent comparison (C1 absent). 'More labeled source data is not better' is shown only BETWEEN different datasets (size confounded with resolution, label noise, class count), not as a sweep of the labeled share within one dataset, ... |
| [Multi-Label Guided Soft Contrastive Learning for Efficient Earth Observation Pretraining ...](https://arxiv.org/abs/2405.20462) | C1 partly | Same direction as C1 on one point only: on the same pretraining images, a label-driven objective alone gives worse frozen-probe transfer than label-free contrast (76.0 / 80.4 against 78.9 / 82.1). But the label objective is a soft contrastive loss, not ... |
| [Multi-Source Remote Sensing Pretraining Based on Contrastive Self-Supervised Learning ...](https://www.mdpi.com/2072-4292/14/18/4632) | C1 partly | Shares with C1 only the observation that in SAR, with a small CNN and a frozen probe, SSL features beat an ImageNet start and a 'supervised' baseline, and that the gap vanishes under fine-tuning (the same frozen-versus-fine-tuned pattern). It is not a ... |
| [No Reason for No Supervision: Improved Generalization in Supervised Models (t-ReX)](https://arxiv.org/abs/2206.15369) | C1 partly, C2 partly | Closest of the four and the one that cuts against a strong reading of C1. Same logic of test (supervised versus DINO on the SAME source images, frozen backbone, logistic regression on other datasets) but with the opposite outcome: with multi-crop and a ... |
| [On the Status of Foundation Models for SAR Imagery](https://arxiv.org/abs/2509.21722) | C1 partly | Shares the target dataset (ATRNet-STAR), the frozen protocol and the low-target-label regime, and shows that SSL on SAR pictures beats ImageNet features. It has none of the label-side lines: no supervised training on SAR source pictures, no sweep of source ... |
| [SAR-HUB: Pre-Training, Fine-Tuning, and Explaining](https://www.mdpi.com/2072-4292/15/23/5534) | C1 partly | The main SAR precedent for 'train with SAR labels on one dataset, move to another', and it includes a MobileNet-class network, so it weakens any claim that supervised SAR-to-SAR transfer with a compact CNN is new. What it lacks relative to our study: no SSL ... |
| [SARATR-X: Toward Building a Foundation Model for SAR Target Recognition](https://arxiv.org/abs/2405.09365) | C1 partly | It asks whether supervised or self-supervised initialization is better for SAR with a frozen few-shot probe, which is the general question behind C1, but the supervised side is ImageNet labels only. Our study puts supervised training on the SAR source ... |
| [SSL4EO-S12: A Large-Scale Multi-Modal, Multi-Temporal Dataset for Self-Supervised ...](https://arxiv.org/abs/2211.07044) | C1 partly | It gives only the end point of C1 (every source picture labeled, classification labels) in optical multispectral data with a ResNet-50: SSL wins the frozen probe by about 10 points at 10 % target labels. Missing compared with our study: the sweep of the ... |
| [SatlasPretrain: A Large-Scale Dataset for Remote Sensing Image Understanding](https://arxiv.org/abs/2211.15660) | C1 partly, C3 partly | C1 'partly' with the opposite outcome: supervised on labels versus SSL on the same pictures, judged on other datasets, and labels win by a wide margin. Two cautions before treating it as strong counter-evidence. First, the MoCo line is far below random ... |
| [Task2Sim: Towards Effective Pre-training and Transfer from Synthetic Data](https://arxiv.org/abs/2112.00054) | C2 partly | This is a real published instance of 'more supervised source images, slightly worse frozen linear transfer', with the same overfitting-to-the-source-task explanation, so C2 cannot be presented as never seen. But it is an appendix aside: the drop is slight and ... |
| [Tradeoffs Between Contrastive and Supervised Learning: An Empirical Study](https://arxiv.org/abs/2112.05340) | C1 partly, C2 partly | Closest of the four in logic: same pictures, supervised versus SSL, frozen transfer to other datasets, with a swept axis and a remark that more supervised pretraining does not always help transfer. But the swept axis is epochs, not the labeled share, so there ... |
| [Transfer Learning or Self-supervised Learning? A Tale of Two Pretraining Paradigms](https://arxiv.org/abs/2007.04234) | C1 partly | Closest general-vision DESIGN for C1 (a swept share of the source for supervised pre-training next to SSL on the same source, judged on a different dataset), and its far-domain rows already show SSL-on-everything beating supervised at every share. ... |
| [What, Where and How to Transfer in SAR Target Recognition Based on Deep CNNs (Huang, Pan, ...](https://arxiv.org/abs/1906.01379) | C1 partly | The only overlap with C1 is the bare idea of comparing an unsupervised SAR source task with supervised SAR source tasks under frozen transferred layers and a small CNN. Everything else differs: the unsupervised method is an autoencoder, not DINO-style SSL; ... |
| [When Does Contrastive Visual Representation Learning Work?](https://arxiv.org/abs/2105.05837) | C1 partly | Same broad question (how unlabeled pictures trade against labels) and it uses frozen linear probes and cross-dataset tables, but its label axis is TARGET labels against from-scratch training. The one place it matches our design (Table 3: supervised on source ... |
| [Why Do Better Loss Functions Lead to Less Transferable Features?](https://arxiv.org/abs/2010.16402) | C2 partly | It establishes the mechanism we would invoke for C2 (features that separate source classes more tightly are better on the source and worse when frozen and moved elsewhere; the effect washes out under fine-tuning, which also matches our ... |

Found later by the reviewer and opened: VTAB (https://arxiv.org/abs/1910.04867), Li et al. 2019 (https://arxiv.org/abs/1904.05871), Awais et al. 2026 (https://arxiv.org/abs/2609.31658). All three must be cited.

## Other verified papers (background)

| paper | overlap | how it differs from ours |
|---|---|---|
| [FUSAR-KLIP: Towards Multimodal Foundation Models for Remote Sensing (Yang et al.)](https://arxiv.org/abs/2509.23927) | none | It is a same-images comparison of a text-guided objective against pure SSL in SAR, and the text-guided model wins, but it does not test C1's logic: captions are machine-generated (so it is not labels against no labels), the encoder is fully fine-tuned rather ... |
| [Few and Fewer: Learning Better from Few Examples Using Fewer Base Classes](https://arxiv.org/abs/2401.15834) | C2 partly | This is specialization toward a known target, not a label-amount effect. The subset is chosen BY RELEVANCE to the target (needs target examples or a library chosen per task), the amount of fine-tuning data is fixed at 10k, and the model was first trained on ... |
| [Impact of base dataset design on few-shot image classification](https://arxiv.org/abs/2007.08872) | C2 partly | Same style of test (frozen backbone, few target labels) and the same broad lesson that piling more labeled images onto the same classes is not what improves transfer. But it never shows transfer FALLING as a random labeled share of one dataset grows: its ... |
| [Large Scale Masked Autoencoding for Reducing Label Requirements on SAR Data (Allen et al.)](https://arxiv.org/abs/2310.00826) | none | This is label efficiency on the target task (how many target labels SSL saves against training from scratch), not a comparison of SSL against supervised pretraining on a swept labeled share of the same source pictures. The swept labels are target labels, the ... |
| [MTP: Advancing Remote Sensing Foundation Model via Multi-Task Pretraining](https://arxiv.org/abs/2403.13430) | C3 partly | C3 is only 'partly' in the weakest sense: it shows that box/mask-level supervised pretraining gives a backbone that is still usable for scene classification, with gains of 0.1 to 0.4 points under full fine-tuning. It never compares detection labels against ... |
| [Task Specific Pretraining with Noisy Labels for Remote Sensing Image Segmentation](https://arxiv.org/abs/2402.16164) | C1 partly | Opposite sign to C1 (supervised beats SSL when frozen) but for dense segmentation targets, not classification; no sweep of the labeled share (one label amount only); SSL and supervised models not trained on the same pictures or by the same people; labels are ... |
| [Towards Understanding the Effect of Pretraining Label Granularity](https://arxiv.org/abs/2303.16887) | C2 partly | Different lever. It changes label granularity with the image count held constant; our finding is that adding MORE labeled pictures at fixed granularity lowers frozen transfer while source accuracy rises. It does not show any curve over label amount, so it is ... |
| [Understanding Cross-Domain Few-Shot Learning Based on Domain Similarity and Few-Shot ...](https://arxiv.org/abs/2202.01339) | C1 partly | SSL is run on unlabeled TARGET images, whereas ours runs SSL on the SOURCE pictures and never touches target images before the frozen test; so its result is 'in-domain unlabeled data beats out-of-domain labels', not 'on the same pictures, labels cannot match ... |
| [Where Do Scarce Labels Belong? Evaluating Contrastive Pretraining under Equal Compute and ...](https://arxiv.org/abs/2612.02929) | C1 partly | Same budget question in spirit (labels on a share of the pictures versus label-free pretraining on all of them), but: judged on the SAME dataset, never by frozen transfer to a different dataset; the supervised line is mostly supervised contrastive, with plain ... |
