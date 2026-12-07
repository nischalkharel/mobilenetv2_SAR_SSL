# What the frozen SSL models look at

Made by `CropPlacement/analysis/looks.py`. Frozen models, held-out test pictures, the same pictures for every model.
Mass in boxes: share of the model's response inside the labeled boxes (higher = looks at objects more). Box area: what a model with no preference would score.
Object vs empty / vs bright empty: how well a straight-line classifier on the frozen features tells an object crop from an empty crop of the same size (50 % = cannot tell).
Each SSL cell: mean of the repeats, then (in how many repeats it beat random crops of the same SSL images).

## SARDet-100K test scenes (1000 pictures, boxes cover 3.27 % on average)

| SSL images | Crops placed by | Mass in boxes (%) | Peak in a box (%) | Object vs empty (%) | Object vs bright empty (%) |
|---|---|---|---|---|---|
| none (ImageNet start) | - | 6.06 | 32.6 | 84.5 | 84.3 |
| SARDet-100K | random crops (plain DINO) | 4.9 | 29.3 | 88.7 | 88.8 |
| SARDet-100K | brightness rule | 5.4 (3/3) | 36.1 (3/3) | 89.0 (2/3) | 89.0 (1/3) |
| SARDet-100K | SARMAE | 4.9 (2/3) | 30.5 (2/3) | 88.0 (1/3) | 88.1 (1/3) |
| SARDet-100K | DINOSAR map | 5.4 (3/3) | 37.4 (3/3) | 88.9 (2/3) | 88.7 (1/3) |
| FAIR-CSAR | random crops (plain DINO) | 4.8 | 33.7 | 88.2 | 87.9 |
| FAIR-CSAR | brightness rule | 5.9 (3/3) | 37.5 (3/3) | 89.1 (3/3) | 88.0 (2/3) |
| FAIR-CSAR | SARMAE | 4.8 (2/3) | 37.0 (2/3) | 88.4 (1/3) | 87.6 (0/3) |
| FAIR-CSAR | DINOSAR map | 6.1 (3/3) | 32.8 (1/3) | 87.5 (0/3) | 88.2 (2/3) |
| ATRNet-STAR | random crops (plain DINO) | 5.4 | 49.3 | 89.0 | 88.3 |
| ATRNet-STAR | brightness rule | 6.4 (3/3) | 42.9 (0/3) | 88.5 (1/3) | 87.8 (1/3) |
| ATRNet-STAR | SARMAE | 5.4 (1/3) | 45.3 (0/3) | 88.2 (1/3) | 88.3 (1/3) |
| ATRNet-STAR | DINOSAR map | 5.7 (3/3) | 45.6 (0/3) | 88.1 (0/3) | 88.0 (1/3) |

## FAIR-CSAR test tiles (1000 pictures, boxes cover 4.69 % on average)

| SSL images | Crops placed by | Mass in boxes (%) | Peak in a box (%) | Object vs empty (%) | Object vs bright empty (%) |
|---|---|---|---|---|---|
| none (ImageNet start) | - | 7.28 | 25.0 | 79.0 | 77.2 |
| SARDet-100K | random crops (plain DINO) | 6.0 | 26.1 | 82.9 | 83.2 |
| SARDet-100K | brightness rule | 7.5 (3/3) | 36.0 (3/3) | 83.5 (2/3) | 82.2 (1/3) |
| SARDet-100K | SARMAE | 6.2 (2/3) | 28.7 (3/3) | 81.9 (0/3) | 82.2 (1/3) |
| SARDet-100K | DINOSAR map | 7.4 (3/3) | 35.9 (3/3) | 82.9 (2/3) | 83.8 (2/3) |
| FAIR-CSAR | random crops (plain DINO) | 6.5 | 21.1 | 81.8 | 82.9 |
| FAIR-CSAR | brightness rule | 7.3 (3/3) | 25.4 (3/3) | 83.2 (3/3) | 83.3 (2/3) |
| FAIR-CSAR | SARMAE | 6.4 (1/3) | 23.4 (2/3) | 82.8 (3/3) | 83.1 (1/3) |
| FAIR-CSAR | DINOSAR map | 7.4 (3/3) | 22.7 (2/3) | 82.6 (2/3) | 82.2 (0/3) |
| ATRNet-STAR | random crops (plain DINO) | 5.7 | 34.0 | 83.3 | 82.2 |
| ATRNet-STAR | brightness rule | 7.6 (3/3) | 37.6 (2/3) | 82.7 (0/3) | 83.0 (3/3) |
| ATRNet-STAR | SARMAE | 6.3 (2/3) | 31.9 (1/3) | 83.3 (1/3) | 83.0 (3/3) |
| ATRNet-STAR | DINOSAR map | 6.7 (3/3) | 38.4 (3/3) | 82.9 (1/3) | 82.8 (2/3) |

## ATRNet-STAR test chips (1000 pictures, boxes cover 16.99 % on average)

| SSL images | Crops placed by | Mass in boxes (%) | Peak in a box (%) | Object vs empty (%) | Object vs bright empty (%) |
|---|---|---|---|---|---|
| none (ImageNet start) | - | 25.66 | 48.0 |  |  |
| SARDet-100K | random crops (plain DINO) | 24.4 | 53.1 |  |  |
| SARDet-100K | brightness rule | 27.5 (3/3) | 69.6 (3/3) |  |  |
| SARDet-100K | SARMAE | 24.8 (3/3) | 55.1 (2/3) |  |  |
| SARDet-100K | DINOSAR map | 27.9 (3/3) | 75.0 (3/3) |  |  |
| FAIR-CSAR | random crops (plain DINO) | 24.9 | 70.8 |  |  |
| FAIR-CSAR | brightness rule | 27.7 (3/3) | 72.2 (2/3) |  |  |
| FAIR-CSAR | SARMAE | 24.0 (0/3) | 75.4 (2/3) |  |  |
| FAIR-CSAR | DINOSAR map | 28.1 (3/3) | 70.6 (2/3) |  |  |
| ATRNet-STAR | random crops (plain DINO) | 32.9 | 90.8 |  |  |
| ATRNet-STAR | brightness rule | 34.4 (3/3) | 79.7 (0/3) |  |  |
| ATRNet-STAR | SARMAE | 32.2 (0/3) | 86.7 (0/3) |  |  |
| ATRNet-STAR | DINOSAR map | 34.3 (3/3) | 88.8 (0/3) |  |  |
