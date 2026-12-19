# Frozen test on ATRNet-STAR: ResNet-50 (one linear layer on frozen features)

Made by `ResNet50_DINO/frozen.py` with the functions of `CropPlacement/analysis/frozen_probe.py`. Each cell: test accuracy / mean per-class accuracy in %, mean over the repeats (number of repeats in brackets).

SSL runs not finished (left out): S1 repeat 2, S1 repeat 3, S2 repeat 2, S2 repeat 3, F1 repeat 2, F1 repeat 3, F2 repeat 2, F2 repeat 3, V1 repeat 2, V1 repeat 3, V2 repeat 2, V2 repeat 3

| SSL pictures | Crops | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 11.7 / 11.5 (3) | 16.4 / 16.0 (3) | 21.6 / 21.5 (3) |
| SARDet-100K | random crops (plain DINO) | 16.0 / 16.0 (1) | 24.7 / 24.6 (1) | 35.0 / 34.8 (1) |
| SARDet-100K | bright-spot crops | 19.7 / 19.3 (1) | 28.9 / 28.6 (1) | 39.7 / 39.5 (1) |
| FAIR-CSAR | random crops (plain DINO) | 18.1 / 17.9 (1) | 26.3 / 26.0 (1) | 37.0 / 36.7 (1) |
| FAIR-CSAR | bright-spot crops | 19.4 / 19.2 (1) | 28.4 / 28.3 (1) | 38.8 / 38.5 (1) |
| ATRNet-STAR chips | random crops (plain DINO) | 35.4 / 35.5 (1) | 48.7 / 48.3 (1) | 63.8 / 63.7 (1) |
| ATRNet-STAR chips | bright-spot crops | 33.7 / 33.4 (1) | 46.9 / 46.8 (1) | 60.7 / 60.4 (1) |
