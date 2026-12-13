# Frozen test: LeJEPA and SparK next to DINO (straight-line classifier on frozen features)

Made by `SSLMethods/frozen.py` with the functions of `CropPlacement/analysis/frozen_probe.py`. Each cell: test accuracy / mean per-class accuracy in %, mean over the repeats (number of repeats in brackets).

Not finished yet (left out): cp_V6 repeat 1, cp_V6 repeat 2, cp_V6 repeat 3

## Test: ATRNet-STAR

| SSL pictures | Method, crop placement | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 10.1 / 9.8 (3) | 13.9 / 13.5 (3) | 19.2 / 19.0 (3) |
| SARDet-100K | DINO, random crops | 16.2 / 16.0 (3) | 23.5 / 23.2 (3) | 33.7 / 33.5 (3) |
| SARDet-100K | DINO, brightness rule | 19.3 / 19.1 (3) | 28.6 / 28.4 (3) | 39.1 / 39.0 (3) |
| SARDet-100K | LeJEPA, random crops | 11.4 / 11.1 (3) | 17.0 / 16.7 (3) | 25.3 / 25.1 (3) |
| SARDet-100K | LeJEPA, brightness rule | 12.2 / 11.9 (3) | 18.5 / 18.0 (3) | 27.0 / 26.6 (3) |
| SARDet-100K | SparK, random crops | 12.1 / 12.0 (3) | 18.2 / 18.1 (3) | 26.1 / 26.2 (3) |
| FAIR-CSAR | DINO, random crops | 17.6 / 17.3 (3) | 25.9 / 25.7 (3) | 36.2 / 36.0 (3) |
| FAIR-CSAR | DINO, brightness rule | 19.8 / 19.5 (3) | 28.9 / 28.6 (3) | 39.5 / 39.3 (3) |
| FAIR-CSAR | LeJEPA, random crops | 11.9 / 11.6 (3) | 18.3 / 17.9 (3) | 26.8 / 26.6 (3) |
| FAIR-CSAR | LeJEPA, brightness rule | 13.8 / 13.5 (3) | 20.3 / 20.1 (3) | 30.0 / 29.7 (3) |
| FAIR-CSAR | SparK, random crops | 11.2 / 11.0 (3) | 16.7 / 16.5 (3) | 23.8 / 23.8 (3) |
| ATRNet-STAR | DINO, random crops | 30.3 / 30.1 (3) | 43.1 / 42.7 (3) | 56.5 / 56.3 (3) |
| ATRNet-STAR | DINO, brightness rule | 30.7 / 30.3 (3) | 43.0 / 42.6 (3) | 56.3 / 55.9 (3) |
| ATRNet-STAR | LeJEPA, random crops | 29.7 / 29.6 (3) | 42.9 / 42.8 (3) | 58.0 / 57.7 (3) |
| ATRNet-STAR | SparK, random crops | 13.5 / 13.3 (3) | 21.0 / 20.8 (3) | 31.4 / 31.3 (3) |

## Test: SARDet-100K chips

| SSL pictures | Method, crop placement | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 83.9 / 65.9 (3) | 88.4 / 75.7 (3) | 91.4 / 83.1 (3) |
| SARDet-100K | DINO, random crops | 90.4 / 78.3 (3) | 94.8 / 87.7 (3) | 97.2 / 92.8 (3) |
| SARDet-100K | DINO, brightness rule | 90.3 / 78.1 (3) | 94.8 / 87.1 (3) | 96.9 / 92.3 (3) |
| SARDet-100K | LeJEPA, random crops | 87.9 / 75.6 (3) | 93.1 / 85.1 (3) | 95.7 / 90.2 (3) |
| SARDet-100K | LeJEPA, brightness rule | 88.3 / 75.3 (3) | 92.5 / 83.7 (3) | 95.0 / 89.1 (3) |
| SARDet-100K | SparK, random crops | 84.9 / 67.9 (3) | 91.0 / 80.2 (3) | 94.1 / 86.9 (3) |
| FAIR-CSAR | DINO, random crops | 88.6 / 74.6 (3) | 93.6 / 85.7 (3) | 96.2 / 91.4 (3) |
| FAIR-CSAR | DINO, brightness rule | 88.3 / 74.2 (3) | 93.2 / 84.0 (3) | 95.8 / 90.2 (3) |
| FAIR-CSAR | LeJEPA, random crops | 83.2 / 67.0 (3) | 88.6 / 76.8 (3) | 92.5 / 84.8 (3) |
| FAIR-CSAR | LeJEPA, brightness rule | 82.0 / 65.4 (3) | 88.2 / 76.4 (3) | 91.9 / 84.3 (3) |
| FAIR-CSAR | SparK, random crops | 82.7 / 65.8 (3) | 88.8 / 77.2 (3) | 92.3 / 84.2 (3) |
| ATRNet-STAR | DINO, random crops | 88.5 / 74.1 (3) | 93.5 / 84.5 (3) | 96.1 / 90.4 (3) |
| ATRNet-STAR | DINO, brightness rule | 88.3 / 73.9 (3) | 92.9 / 84.4 (3) | 95.8 / 90.4 (3) |
| ATRNet-STAR | LeJEPA, random crops | 84.2 / 66.8 (3) | 88.7 / 77.4 (3) | 92.2 / 84.8 (3) |
| ATRNet-STAR | SparK, random crops | 82.5 / 65.0 (3) | 89.6 / 77.2 (3) | 93.0 / 85.1 (3) |

## Test: FAIR-CSAR chips

| SSL pictures | Method, crop placement | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 38.8 / 18.0 (3) | 44.1 / 20.6 (3) | 49.9 / 26.6 (3) |
| SARDet-100K | DINO, random crops | 44.9 / 24.4 (3) | 51.9 / 26.8 (3) | 55.9 / 33.7 (3) |
| SARDet-100K | DINO, brightness rule | 45.6 / 24.0 (3) | 51.9 / 26.6 (3) | 56.0 / 34.0 (3) |
| SARDet-100K | LeJEPA, random crops | 42.3 / 18.6 (3) | 48.0 / 22.3 (3) | 53.3 / 28.8 (3) |
| SARDet-100K | LeJEPA, brightness rule | 38.4 / 17.5 (3) | 45.0 / 21.3 (3) | 50.7 / 28.2 (3) |
| SARDet-100K | SparK, random crops | 40.5 / 19.7 (3) | 46.7 / 22.1 (3) | 51.7 / 29.6 (3) |
| FAIR-CSAR | DINO, random crops | 46.0 / 24.5 (3) | 50.6 / 27.2 (3) | 56.3 / 34.4 (3) |
| FAIR-CSAR | DINO, brightness rule | 45.3 / 23.6 (3) | 51.8 / 26.5 (3) | 56.0 / 32.5 (3) |
| FAIR-CSAR | LeJEPA, random crops | 42.3 / 18.6 (3) | 48.5 / 22.5 (3) | 53.8 / 29.3 (3) |
| FAIR-CSAR | LeJEPA, brightness rule | 41.3 / 19.5 (3) | 48.5 / 23.2 (3) | 53.8 / 29.1 (3) |
| FAIR-CSAR | SparK, random crops | 39.5 / 18.2 (3) | 45.5 / 22.4 (3) | 51.0 / 27.6 (3) |
| ATRNet-STAR | DINO, random crops | 45.5 / 23.8 (3) | 51.7 / 26.3 (3) | 57.9 / 35.0 (3) |
| ATRNet-STAR | DINO, brightness rule | 44.8 / 22.7 (3) | 50.4 / 26.6 (3) | 55.4 / 33.6 (3) |
| ATRNet-STAR | LeJEPA, random crops | 41.3 / 19.7 (3) | 46.9 / 22.0 (3) | 53.9 / 30.1 (3) |
| ATRNet-STAR | SparK, random crops | 41.4 / 19.1 (3) | 47.9 / 23.0 (3) | 54.4 / 30.7 (3) |
