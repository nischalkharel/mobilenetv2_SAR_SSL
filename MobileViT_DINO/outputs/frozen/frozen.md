# Frozen test on ATRNet-STAR: MobileViT-XS (one linear layer on frozen features)

Made by `MobileViT_DINO/frozen.py` with the functions of `CropPlacement/analysis/frozen_probe.py`. Each cell: test accuracy / mean per-class accuracy in %, mean over the repeats (number of repeats in brackets).

SSL runs not finished (left out): S1 repeat 2, S1 repeat 3, S2 repeat 2, S2 repeat 3, F1 repeat 2, F1 repeat 3, F2 repeat 2, F2 repeat 3, V1 repeat 2, V1 repeat 3, V2 repeat 2, V2 repeat 3

| SSL pictures | Crops | 1 % labels | 3 % labels | 10 % labels |
|---|---|---|---|---|
| none (ImageNet start) | - | 9.1 / 9.1 (3) | 13.0 / 12.9 (3) | 17.3 / 17.2 (3) |
| SARDet-100K | random crops (plain DINO) | 14.4 / 14.2 (1) | 19.8 / 19.7 (1) | 28.0 / 27.9 (1) |
| SARDet-100K | bright-spot crops | 14.5 / 14.4 (1) | 21.2 / 21.0 (1) | 29.8 / 29.7 (1) |
| FAIR-CSAR | random crops (plain DINO) | 13.8 / 13.6 (1) | 20.5 / 20.2 (1) | 28.7 / 28.8 (1) |
| FAIR-CSAR | bright-spot crops | 15.9 / 15.7 (1) | 22.7 / 22.3 (1) | 30.2 / 30.2 (1) |
| ATRNet-STAR chips | random crops (plain DINO) | 27.7 / 27.5 (1) | 37.1 / 36.9 (1) | 50.1 / 50.0 (1) |
| ATRNet-STAR chips | bright-spot crops | 25.7 / 25.6 (1) | 34.8 / 34.5 (1) | 46.1 / 46.0 (1) |
