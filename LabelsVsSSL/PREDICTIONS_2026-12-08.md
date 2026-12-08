# Predictions for LabelsVsSSL, written 2026-12-08 before any real run

No labeled-training run of this study exists yet. The SSL and no-SSL reference scores below are already known from the
clean runs (frozen ATRNet-STAR accuracy at 1 / 3 / 10 % ATRNet-STAR labels): no SSL 10.1 / 13.9 / 19.2; SSL on
SARDet-100K (plain DINO) 16.2 / 23.5 / 33.7; SSL on FAIR-CSAR (plain DINO) 17.6 / 25.9 / 36.2.

This file is not edited after the first real run is submitted. Each prediction is judged exactly as written. A
prediction made by Claude is marked (C); Nischal can add his own under "Nischal's predictions" before the launch.

How a comparison is judged: mean over the three repeats; "in every repeat" means repeat k of one line against repeat k
of the other, 3 of 3. "Reaches SSL" = mean at least the SSL mean, at a share with all three repeats.
Which backbone of a labeled run is scored: the one after its last epoch (`backbone_last.pth`, folder
`outputs/frozen_atrnet`), the same rule as the SSL runs. Every prediction below is about that one unless it says otherwise.

## Checks that must pass before any result is read (not predictions about the science)

- K1. The SSL and no-SSL rows of `frozen_atrnet.csv` agree with `CropPlacement/outputs/frozen_probe/frozen_probe.csv`
  within 0.2 points on every row, and no model file has a different hash.
- K2. Repeat 1 at 1, 3 and 10 % on SARDet-100K reproduces the old "no SSL" runs on the source's own test (best
  checkpoint, as the old runs): chip test (clean) accuracy within 1.0 point of the old chip fine-tune, detector test
  (clean) mAP within 1.0 of the old detector.
  If K1 or K2 fails, the cause is found before anything else is concluded.

## Predictions (C)

- P1. Labeled chips on SARDet-100K, 1 % of the pictures, are above no SSL in every repeat at every ATRNet-STAR label
  amount. Reason: even a little training on SAR moves the ImageNet features toward SAR.
- P2. More labels help: labeled chips on SARDet-100K at 100 % are above the same form at 1 % in every repeat at every
  ATRNet-STAR label amount.
- P3. Labeled chips on SARDet-100K do NOT reach SSL at any share, at any ATRNet-STAR label amount. Reason: six coarse
  classes are an easy task (92 % with 1 % labels), so the backbone has little pressure to keep the fine detail that 40
  vehicle types need. Confidence: moderate.
- P4. Labeled boxes (detector) on SARDet-100K at 100 % are above labeled chips at 100 % at two or more of the three
  ATRNet-STAR label amounts. Reason: whole pictures with background are a harder and broader task. Confidence: low.
- P5. Labeled boxes on SARDet-100K do not reach SSL at 1, 3, 10 or 30 %. Whether they reach it at 100 % I do not
  predict.
- P6. FAIR-CSAR, labeled chips: do NOT reach SSL at any share, at any ATRNet-STAR label amount, although the gap at
  100 % (as a share of the gap between SSL and no SSL) is smaller than on SARDet-100K. Reason: 22 fine classes ask
  for more detail than 6 coarse ones, but there are only 18,990 objects. Confidence: low.
- P7. The best-checkpoint side check agrees with the main result: for every source, form and ATRNet-STAR label
  amount, the answer to "reaches SSL at some share, yes or no" is the same with `backbone.pth` (epoch picked on the
  source's selection set) as with `backbone_last.pth`.
- P8. The labeled runs were not stopped while still climbing: for labeled chips on SARDet-100K at 100 %, the mean
  ATRNet-STAR accuracy after the last epoch is less than 2.0 points above the mean after half of the epochs
  (`backbone_half.pth`), at every ATRNet-STAR label amount. If this fails, "labels do not reach SSL" cannot be claimed
  without a longer labeled run. Confidence: moderate.

If P3, P5 and P6 hold, the reading is "for a compact model, SSL on unlabeled pictures gives frozen features that these
labels do not match, at any amount". If they fail, the reading is "labels on about N pictures match SSL on all of
them", with N read from the table. Either outcome is reported.

## Nischal's predictions

(to be filled in before the first real run)
