# CropPlacement: published DINO, unchanged, where only the placement of its crops differs

Approved by Nischal on 2026-12-01 (verification phase). Rows S1-S4 (SSL on SARDet-100K) and F1-F4 (SSL on FAIR-CSAR).
Every row is published DINO with 2 global + 8 local crops; the ONLY difference between the rows of a pool is where the
crops are placed. Fine-tuning is decided after these runs.

## What is identical in every run

| setting | value |
|---|---|
| student | MobileNetV2 from ImageNet (IMAGENET1K_V2), as every earlier run |
| SSL method | DINO: EMA teacher, DINO head (out 4096) and loss, teacher on the 2 global crops only, student on all 10 (main_dino.py `teacher(images[:2])`) |
| crops | main_dino.py's RandomResizedCrop recipe: 2 global crops of 40-100 % of the picture's area resized to 224 x 224, 8 local crops of 5-40 % resized to 96 x 96, aspect 3/4-4/3, bicubic; cut from the ORIGINAL picture (no 512-px step) |
| after the crop | flip 0.5; brightness / contrast 0.4 with p 0.8; blur p 1.0 / 0.1 / 0.5 (radius 0.1-2.0); no solarization (it inverts SAR scatterers); grayscale replicated to 3 channels, ImageNet normalization |
| optimizer | AdamW, lr 0.0005 x batch / 256, cosine to 1e-6, 10 warm-up epochs, wd 0.04, clip 3.0, teacher momentum 0.9995 -> 1, fp16 (same as every earlier DINO run) |
| length | SARDet-100K 100 epochs x 1,469 steps = 146,900; FAIR-CSAR 500 epochs x 297 steps = 148,500 (batch 64) |
| repetitions | 3 splits, seed = split - 1 |

## The rows

| ID | SSL pictures | pictures | crop placement | config |
|---|---|---|---|---|
| S1 | SARDet-100K official train scenes | 94,034 | random (plain DINO; baseline and placement control) | configs/S1_dino_sardet.json |
| S2 | same | 94,034 | near up to 5 brightness spots | configs/S2_brightness_sardet.json |
| S3 | same | 94,034 | near up to 5 SARMAE attention peaks | configs/S3_sarmae_sardet.json |
| S4 | same | 94,034 | near up to 5 DINOSAR content-map peaks | configs/S4_dinosar_sardet.json |
| F1 | FAIR-CSAR trainval 512-px tiles at 1 m | 19,036 | random (plain DINO) | configs/F1_dino_fair_tiles.json |
| F2 | same | 19,036 | brightness spots | configs/F2_brightness_fair_tiles.json |
| F3 | same | 19,036 | SARMAE attention peaks | configs/F3_sarmae_fair_tiles.json |
| F4 | same | 19,036 | DINOSAR content-map peaks | configs/F4_dinosar_fair_tiles.json |

Placement (crop_data.py): the crop SIZE is drawn exactly as published; one of the picture's spots is chosen in proportion
to its strength and the crop is placed so the spot lies in its middle part (25-75 % of its width and height), shifted
inward at the border. A picture with no spot, and RandomResizedCrop's rare centre fallback, keep the published placement.
Because sizes, counts and compute are identical, S1 is both the baseline and the random-placement control.

## Spots (spots.py, make_spots.py)

Every finder gives a map of the picture at its original size; ONE rule turns any map into at most 5 spots:
smooth (sigma 1 px) -> top 2 % components -> size >= 6 px extent and 16 px area (original pixels) -> stands out from a ring
around it by >= 3 standard deviations (CFAR idea) -> strength = sqrt(area) x stand-out -> drop spots inside a stronger
one and spots under 20 % of the picture's strongest -> keep the 5 strongest. Constants fixed in advance; the 20 % rule was
added after looking at example pictures (sea scenes: ship 378 vs speckle 17-22), see spots.py. No labels are read.

| finder | map |
|---|---|
| brightness | the picture's intensity |
| dinosar | DINOSAR's ratio-gradient content map (GradientRegions/content_map.py) on the original picture |
| sarmae | SARMAE ViT-B/16 last-block CLS attention (TeacherRegions/teacher_saliency.py, zoom 2) on the 512-px frame, reflect-padded by 112 px before the windows are cut (edge fix, see make_spots.py), resized to the original |

Spot files: outputs/spots/<finder>_<pool>.npz (+ _summary.json with sha256, rule, counts). Committed, so CRC trains on the
exact files that were measured; launch.sh refuses a file whose sha256 differs from its summary.

## Checks and records

- `python CropPlacement/tests.py`: the RandomResizedCrop port equals torchvision's (KS tests, 200,000 draws per shape),
  every placed crop holds its spot, placement leaves the size distribution unchanged, crops are reproducible per
  (seed, epoch, picture), spot files cover every picture with at most 5 spots. Report: outputs/tests_report.json.
- `python CropPlacement/measure.py --pool sardet` (FAIR: on CRC, in spots_fair.sbatch): for every row, the exact crops
  training cuts (seed 0, epoch 0) on every picture, each labeled object in the middle / whole object off-center / part of
  an object / bright with no labeled object / plain background (100 % in all); spot counts per picture, spots on labeled
  objects, labeled objects with a spot; per source; example figures. Annotations are read only there.
  Outputs: outputs/measure/<pool>.json, .md, example_<pool>_<picture>.png.
- Smoke runs (48 pictures, 2 epochs) of S1 and S2, a stop after epoch 1 and a resume: the resumed history equals the
  uninterrupted one exactly.

## CRC (complete commands)

```
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && git pull
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && crc-quota
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash CropPlacement/crc/launch.sh
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash CropPlacement/crc/launch.sh
squeue -M gpu -u $USER
```
One command submits everything: the FAIR-CSAR spot job (the FAIR pictures live on CRC only), S1-S4 and F1 at once, and F2-F4
with --dependency=afterok on the spot job, so they start by themselves when the FAIR spot files exist. Each SSL job checks
its spot file against the sha256 in the file's summary and /ihome for 5 GB free before each part (the launch wants 15 GB).
Run folders: CropPlacement/outputs/ssl/<stamp>_<run_name>_split<s>_seed<s-1>/.
