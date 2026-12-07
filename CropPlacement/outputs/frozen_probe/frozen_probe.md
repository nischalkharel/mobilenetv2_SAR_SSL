# Frozen-feature scores (linear probe) of the CropPlacement SSL models

Made by `CropPlacement/analysis/frozen_probe.py`. The backbone is never trained: each image's 1280 frozen features (fine-tune evaluation transform, no augmentation) feed a straight-line classifier (logistic regression) trained on the same labeled images as the fine-tunes. Its L2 strength is chosen on the fine-tune's validation set with the fine-tune's rule, then the test set is scored once.
Each cell: test accuracy / mean per-class accuracy in %, mean over the repeats (number of repeats in brackets). The ImageNet start (no SSL) is the reference; the fine-tuned scores of the same models are in the fine-tune results.

Settings: L2 grid 0.1, 0.01, 0.001, 0.0001, 1e-05, 1e-06; features = global average pool of model.features (1280); standardized with the training images; L-BFGS up to 1000 iterations, float64; device cuda; written 2026-12-07 15:24

## ATRNet-STAR (test: 29284 images; L2 chosen by validation accuracy)

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 10.1 / 9.8 (3) | 13.9 / 13.5 (3) | 19.2 / 19.0 (3) |
| SARDet-100K | random crops (plain DINO) | 16.2 / 16.0 (3) | 23.5 / 23.2 (3) | 33.7 / 33.5 (3) |
| SARDet-100K | brightness rule | 19.3 / 19.1 (3) | 28.6 / 28.4 (3) | 39.1 / 39.0 (3) |
| SARDet-100K | SARMAE | 16.5 / 16.2 (3) | 24.7 / 24.4 (3) | 34.5 / 34.3 (3) |
| SARDet-100K | DINOSAR map | 19.9 / 19.6 (3) | 29.3 / 29.1 (3) | 39.6 / 39.4 (3) |
| FAIR-CSAR | random crops (plain DINO) | 17.6 / 17.3 (3) | 25.9 / 25.7 (3) | 36.2 / 36.0 (3) |
| FAIR-CSAR | brightness rule | 19.8 / 19.5 (3) | 28.9 / 28.6 (3) | 39.5 / 39.3 (3) |
| FAIR-CSAR | SARMAE | 18.7 / 18.6 (3) | 27.2 / 27.1 (3) | 37.7 / 37.6 (3) |
| FAIR-CSAR | DINOSAR map | 19.4 / 19.2 (3) | 29.0 / 28.8 (3) | 39.6 / 39.3 (3) |
| ATRNet-STAR | random crops (plain DINO) | 30.3 / 30.1 (3) | 43.1 / 42.7 (3) | 56.5 / 56.3 (3) |
| ATRNet-STAR | brightness rule | 30.7 / 30.3 (3) | 43.0 / 42.6 (3) | 56.3 / 55.9 (3) |
| ATRNet-STAR | SARMAE | 29.7 / 29.5 (3) | 41.9 / 41.6 (3) | 54.7 / 54.5 (3) |
| ATRNet-STAR | DINOSAR map | 30.5 / 30.2 (3) | 42.8 / 42.4 (3) | 55.8 / 55.5 (3) |

Images: train = labeled_set_1pct.csv / labeled_set.csv / labeled_set_10pct.csv of the split, validation = validation.csv, test = official SOC-40 test folder.

## SARDet-100K chips (test: 24000 images; L2 chosen by validation mean per-class accuracy)

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 83.9 / 65.9 (3) | 88.4 / 75.7 (3) | 91.4 / 83.1 (3) |
| SARDet-100K | random crops (plain DINO) | 90.4 / 78.3 (3) | 94.8 / 87.7 (3) | 97.2 / 92.8 (3) |
| SARDet-100K | brightness rule | 90.3 / 78.1 (3) | 94.8 / 87.1 (3) | 96.9 / 92.3 (3) |
| SARDet-100K | SARMAE | 90.2 / 77.8 (3) | 95.0 / 87.4 (3) | 97.0 / 92.4 (3) |
| SARDet-100K | DINOSAR map | 90.2 / 78.1 (3) | 94.9 / 87.4 (3) | 97.0 / 92.5 (3) |
| FAIR-CSAR | random crops (plain DINO) | 88.6 / 74.6 (3) | 93.6 / 85.7 (3) | 96.2 / 91.4 (3) |
| FAIR-CSAR | brightness rule | 88.3 / 74.2 (3) | 93.2 / 84.0 (3) | 95.8 / 90.2 (3) |
| FAIR-CSAR | SARMAE | 88.4 / 74.7 (3) | 93.1 / 84.5 (3) | 96.1 / 90.9 (3) |
| FAIR-CSAR | DINOSAR map | 87.9 / 74.6 (3) | 93.1 / 84.4 (3) | 95.5 / 90.0 (3) |
| ATRNet-STAR | random crops (plain DINO) | 88.5 / 74.1 (3) | 93.5 / 84.5 (3) | 96.1 / 90.4 (3) |
| ATRNet-STAR | brightness rule | 88.3 / 73.9 (3) | 92.9 / 84.4 (3) | 95.8 / 90.4 (3) |
| ATRNet-STAR | SARMAE | 88.5 / 74.8 (3) | 93.1 / 84.7 (3) | 96.0 / 91.0 (3) |
| ATRNet-STAR | DINOSAR map | 88.3 / 73.8 (3) | 93.5 / 85.0 (3) | 96.3 / 90.6 (3) |

Images: train = chips of SARDet/data/split<k>/labeled_<budget>.csv images, validation = val_select.csv chips, test = test_clean.

## FAIR-CSAR chips (test: 4486 images; L2 chosen by validation mean per-class accuracy)

| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 38.8 / 18.0 (3) | 44.1 / 20.6 (3) | 49.9 / 26.6 (3) |
| SARDet-100K | random crops (plain DINO) | 44.9 / 24.4 (3) | 51.9 / 26.8 (3) | 55.9 / 33.7 (3) |
| SARDet-100K | brightness rule | 45.6 / 24.0 (3) | 51.9 / 26.6 (3) | 56.0 / 34.0 (3) |
| SARDet-100K | SARMAE | 44.6 / 23.4 (3) | 51.1 / 26.8 (3) | 55.4 / 33.4 (3) |
| SARDet-100K | DINOSAR map | 45.0 / 22.9 (3) | 50.9 / 26.5 (3) | 56.1 / 34.1 (3) |
| FAIR-CSAR | random crops (plain DINO) | 46.0 / 24.5 (3) | 50.6 / 27.2 (3) | 56.3 / 34.4 (3) |
| FAIR-CSAR | brightness rule | 45.3 / 23.6 (3) | 51.8 / 26.5 (3) | 56.0 / 32.5 (3) |
| FAIR-CSAR | SARMAE | 46.3 / 23.1 (3) | 51.3 / 26.6 (3) | 56.3 / 33.3 (3) |
| FAIR-CSAR | DINOSAR map | 46.6 / 23.3 (3) | 51.5 / 27.0 (3) | 56.0 / 33.2 (3) |
| ATRNet-STAR | random crops (plain DINO) | 45.5 / 23.8 (3) | 51.7 / 26.3 (3) | 57.9 / 35.0 (3) |
| ATRNet-STAR | brightness rule | 44.8 / 22.7 (3) | 50.4 / 26.6 (3) | 55.4 / 33.6 (3) |
| ATRNet-STAR | SARMAE | 46.2 / 23.2 (3) | 52.0 / 27.1 (3) | 57.1 / 35.1 (3) |
| ATRNet-STAR | DINOSAR map | 45.3 / 23.4 (3) | 51.8 / 27.6 (3) | 57.3 / 33.8 (3) |

Images: train = chips of FAIR_chips/data/split<k>/labeled_<budget>.csv slices, validation = select.csv chips, test = test_clean.
