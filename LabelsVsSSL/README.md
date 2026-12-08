# LabelsVsSSL: how many labeled pictures match SSL on the same pictures?

Status (2026-12-08): **built, checked by three reviewers, smoke-tested on the PC; no real run yet; no result.**
Predictions are in `PREDICTIONS_2026-12-08.md` and must not change after the first real run is submitted.

## The question

A team has a pile of SAR pictures from some dataset A and wants a good small model for a different dataset B.
Two ways to use the pile:

1. **SSL**: train on every picture of A without any label (already done: the clean DINO runs).
2. **Labels**: pay for labels on a share of A's pictures and train on those.

How large must the labeled share be before way 2 gives a backbone as useful as way 1? And does it matter whether the
labels are used to classify cut-out objects or to train a detector on whole pictures?

## What is compared

Everything is MobileNetV2 from the same ImageNet start. Only the training on the source dataset differs.

| line | training on the source dataset | labels used there |
|---|---|---|
| no SSL | none | none |
| SSL | published DINO crop recipe, random crops, every SSL picture (the finished runs `cp_S1`, `cp_F1`) | none |
| labels, chips | classify the object chips cut around every labeled box (classification) | box and class of every object in N % of the pictures |
| labels, boxes | detector (Faster R-CNN + FPN) on the labeled whole pictures (detection) | box and class of every object in N % of the pictures |

Both label forms need the same labels (boxes with classes); the chip is cut around the box. What differs is how the
labels are used: the chip form sees one object at a time, the box form sees the whole picture with its background.

- Sources: **SARDet-100K** (94,034 SSL pictures, 6 classes, 197,686 labeled objects) and **FAIR-CSAR** (10,769 SSL
  slices = 19,036 SSL tiles, 22 classes, 18,990 labeled objects). Each source is its own experiment; numbers of one
  source are never compared with numbers of the other, only the pattern is.
- Labeled share N: 1, 3, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100 %. At 100 % the labeled pictures are exactly the
  SSL pictures. The lists are nested and continue the old 1 %, 3 %, 10 % lists (`make_lists.py` stops unless it
  reproduces them). The detector runs 1, 3, 10, 30, 100 % first (it is the expensive form: the other seven shares
  cost about 80 GPU-hours for three repeats). Until then chips and boxes are compared only at those five shares.
  Rule (Nischal, 2026-12-08): if the detector curve of a source shows anything we want to use, its other seven
  shares are run before any claim, so both forms have the same 12 shares (`BOX_FILL=1 bash LabelsVsSSL/crc/launch.sh`).
  The share follows the old drawing rules, so it is close to, not exactly, N % of the SSL pictures: on SARDet-100K
  it is N % of each source collection's official training count (1 % = 962 pictures = 1.02 % of the SSL pictures);
  on FAIR-CSAR it is N % of the objects with at least 5 per class (1 % = 270 to 313 objects in 121 to 136 slices).
  Every table prints the real numbers of pictures and objects.
- Three repeats: repeat k uses labeled list k, training seed k - 1 and ATRNet-STAR label set k. The SSL runs follow
  the same rule. At 100 % the three repeats share the pictures and differ in the training seed only.
- **Test (the same for every line): frozen backbone on ATRNet-STAR.** A logistic-regression classifier is trained on
  the 1280 features with 1 %, 3 % or 10 % of the ATRNet-STAR labels and scored on the ATRNet-STAR test set. No
  backbone is fine-tuned on ATRNet-STAR in this study.

## Why the lines are comparable

| item | how it is kept the same |
|---|---|
| start weights | one ImageNet file for every line; `frozen_atrnet.py` stops if a labeled run recorded another file hash |
| source pictures | labeled lists are drawn inside the SSL pool; 100 % = the SSL pool |
| SSL recipe | not rerun: the finished clean runs are scored as they are (published DINO crop recipe, random crops) |
| labeled-training recipes | imported from the old studies, not copied: chip recipe of `SARDet_chips` / `FAIR_chips`, detector and loop of `SARDet/shared` |
| which epoch is scored | the **last** epoch for every line. The SSL runs export their final epoch; the labeled runs do the same, so no line uses a label beyond its labeled share to pick a checkpoint |
| training length | the three repeats of a share always train the same number of epochs (checked before every run) |
| test | `frozen_atrnet.py` imports the functions of `CropPlacement/analysis/frozen_probe.py` that made the SSL frozen scores; the job fails unless its SSL and no-SSL rows reproduce that earlier file within 0.2 points |
| replication built in | with seed 0, repeat 1 at 1, 3, 10 % is the same run as the old "no SSL" chip fine-tune and the old "no SSL" detector; their source-test scores (best checkpoint) should match the old ones |
| target data | ATRNet-STAR is never read by any training on the source |

## Choices fixed before any result

- Training length: `study.chip_epochs` (30 epochs up to 30,000 chips as in the chip studies, then 20, 15, 12) and
  `study.box_epochs` (60 / 40 / 24 as in the detection suite at 1 / 3 / 10 % of SARDet-100K, then 16 and 12). One table
  per form, used for both sources. Every run records epochs, steps and GPU minutes.
- Checkpoint: the main result scores `backbone_last.pth` (last epoch). Side checks, each in its own output folder:
  `backbone.pth` (the epoch picked on the source's selection set, as the old recipes did), and for the 100 % runs
  `backbone_quarter.pth` / `backbone_half.pth` (after 1/4 and 1/2 of the epochs), which show whether more labeled
  training was still raising the ATRNet-STAR score when the run ended.
- Comparison rule: a labeled point is compared with plain-DINO SSL on the same source, repeat by repeat. "Labels catch
  up at share s" = the smallest share whose mean is at least the SSL mean; "in every repeat" = the smallest share where
  all three repeats are above their SSL partner. Only shares with all three repeats count. The table also gives the
  share from which the mean stays at or above SSL at every larger share. Both scores are always shown.

## Limits to state with any result

- **Coarse labels.** SARDet-100K has 6 classes; ATRNet-STAR has 40 vehicle types. A curve that stays flat may say
  "6-class labels teach little that transfers", not "labels cannot help".
- **One target, frozen only.** ATRNet-STAR is the only test here and nothing is fine-tuned. Earlier results showed
  frozen gaps can vanish after fine-tuning.
- **Epochs are fixed, not training steps.** One SSL run took 146,900 steps (SARDet-100K) or 148,500 steps (FAIR-CSAR)
  of 64 pictures with 10 crops each. Labeled chips on SARDet-100K take about 1,000 steps at 1 % and about 37,000 at
  100 %; the detector at 100 % about 141,000 steps of 8 pictures. So a low score at a small share can mean "few
  updates" as well as "few labels", and at 100 % the chip classifier trained for fewer steps than SSL. The quarter and
  half exports are the check for this; a steps-matched run is not built.
- **Different kinds of backbone file.** The SSL file is the slowly averaged teacher network; the labeled files are the
  trained network itself. BatchNorm statistics come from each training as it ended and are used unchanged in the test:
  224-px crops of whole pictures (SSL), 224-px object chips (chips; the same kind of input as the ATRNet-STAR test, an
  advantage) or 512-px whole pictures in batches of 8 (detector; a disadvantage). The test reads only the last
  1280-feature layer, which the detector uses only for its coarsest levels. Two cheap controls are not built yet:
  recomputing the BatchNorm statistics on unlabeled ATRNet-STAR training chips, and testing an earlier layer.
- **Selection labels (side check "best" only).** The best checkpoint is picked with labels the share does not count:
  2,000 SARDet-100K validation pictures (4,258 objects), or 1,190 FAIR-CSAR slices (1,950 chips; 4,760 tiles with
  6,687 boxes for the detector). At 1 % that is more than the training labels. The main result (last epoch) uses none.
- **FAIR-CSAR selection set is not independent of training.** FAIR-CSAR slices overlap, and the selection slices come
  from the same scenes. For the detector, 85 % of the selection tiles sit at the position of a training tile at 100 %
  (26 % at 30 %, 1 % at 1 %). For chips, some objects cut at a slice border appear in both sets. So "best" on
  FAIR-CSAR is close to a training-set score at large shares. This is why the main result uses the last epoch.
- **FAIR-CSAR object counts.** An object cut at a slice border can be counted twice: roughly 8 % of the 18,990
  objects (a distance-based estimate, inherited from the FAIR-CSAR chip study, not changed here).
- **FAIR-CSAR chips and boxes at one share are not the same objects.** The share is drawn in slices. The chip form
  takes the objects owned by those slices; the detector takes the SSL tiles credited to those slices and every box in
  them (boxes are the upright extents of the oriented boxes, counted when at least half is inside the tile). At 10 %:
  1,915 chip objects and 1,921 detector boxes, 678 in common. At 100 %: 18,990 chips and 18,515 boxes on 19,036 tiles,
  of which 13,724 tiles hold no box. About 13 % of the objects visible in a tile are less than half inside and train
  as background. On SARDet-100K the two forms use exactly the same pictures and objects.
- **ATRNet-STAR labels for the test.** The classifier's L2 strength is picked on 800 ATRNet-STAR validation labels at
  every label amount (the "1 %" set itself has 652 labels). The same for every line.
- **The SSL line is plain DINO**, the lowest of the finished SSL lines (16.2 / 23.5 / 33.7 on SARDet-100K against
  19.3 / 28.6 / 39.1 with the brightness rule; 17.6 / 25.9 / 36.2 against 19.8 / 28.9 / 39.5 on FAIR-CSAR). This
  choice favors the labels. `frozen.sbatch cp_S1,cp_F1,cp_S2,cp_F2` adds the brightness-rule lines.
- **Recipes are not tuned for transfer** on either side (published DINO defaults; the old chip and detector recipes).
- **Cost.** GPU minutes are measured; the cost of drawing boxes is not known to us.
- Not smoke-tested on the PC: any GPU run and the cluster job files (syntax-checked only). Run `SMOKE=1` on CRC first.

## Files

| file | job |
|---|---|
| `study.py` | names, shares, epoch tables, which checkpoint is scored, run folders, the paths of the reused code |
| `make_lists.py` | nested labeled picture lists (`lists/<source>/split<k>/labeled_order.csv`, `counts.json`) |
| `train_chips.py` | labeled training, chips form, either source |
| `train_boxes.py`, `fair_boxes.py` | labeled training, boxes form; the FAIR-CSAR tiles with boxes |
| `frozen_atrnet.py` | frozen ATRNet-STAR test of every backbone, plus the check against the earlier frozen file |
| `summarize.py` | `outputs/summary/curve.md`, `curve.csv`, one chart per source |
| `crc/` | `env.sh`, `train.sbatch`, `frozen.sbatch`, `launch.sh` |

Outputs: `outputs/train/` (one folder per run), `outputs/frozen_atrnet/` + `outputs/summary/` (main result, last
epoch), `outputs/frozen_atrnet_best/` + `outputs/summary_best/` and `_quarter`, `_half` (side checks).

## Run

PC (pipeline checks only; no training on the PC). The detector needs the environment in `SARDet\.venv`:

```
.venv\Scripts\python.exe LabelsVsSSL\make_lists.py --overwrite
.venv\Scripts\python.exe LabelsVsSSL\train_chips.py --source sardet --share 1 --repeat 1 --smoke --device cpu
.venv\Scripts\python.exe LabelsVsSSL\train_chips.py --source fair --share 100 --repeat 1 --smoke --device cpu --chips-root <folder with the FAIR-CSAR chip sample>
SARDet\.venv\Scripts\python.exe LabelsVsSSL\train_boxes.py --source sardet --share 1 --repeat 1 --smoke 8 --device cpu
SARDet\.venv\Scripts\python.exe LabelsVsSSL\train_boxes.py --source fair --share 100 --repeat 1 --smoke 8 --device cpu
.venv\Scripts\python.exe LabelsVsSSL\frozen_atrnet.py --device cpu --limit 64 --smoke-backbones
```

CRC, in this order:

```
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && git pull
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash LabelsVsSSL/crc/launch.sh
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && SMOKE=1 bash LabelsVsSSL/crc/launch.sh
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash LabelsVsSSL/crc/launch.sh
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_frozen LabelsVsSSL/crc/frozen.sbatch
```

The last command can be submitted again as more runs finish; it keeps what it already scored.

Later, to give the detector the same 12 shares as the chips (then submit the frozen job again):

```
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && BOX_FILL=1 bash LabelsVsSSL/crc/launch.sh
```

Estimated cost on an A100, from the old runs' measured speed (not measured for this study): SARDet-100K chips about
7 to 9 GPU-hours per repeat for all 12 shares; SARDet-100K detector about 9 GPU-hours per repeat for 1, 3, 10, 30,
100 %; FAIR-CSAR is much smaller. About 60 GPU-hours in total for three repeats. One SSL run on SARDet-100K took
about 7 GPU-hours.
