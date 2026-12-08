
#### brightness rule vs random crops (plain DINO), frozen probe

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 30.7 vs 30.3 (2/3) | 43.0 vs 43.1 (1/3) | 56.3 vs 56.5 (1/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 78.1 vs 78.3 (1/3) | 87.1 vs 87.7 (1/3) | 92.3 vs 92.8 (0/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 74.2 vs 74.6 (1/3) | 84.0 vs 85.7 (0/3) | 90.2 vs 91.4 (0/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 73.9 vs 74.1 (1/3) | 84.4 vs 84.5 (1/3) | 90.4 vs 90.4 (1/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 24.0 vs 24.4 (1/3) | 26.6 vs 26.8 (2/3) | 34.0 vs 33.7 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.6 vs 24.5 (1/3) | 26.5 vs 27.2 (1/3) | 32.5 vs 34.4 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 22.7 vs 23.8 (1/3) | 26.6 vs 26.3 (2/3) | 33.6 vs 35.0 (1/3) | no |

#### SARMAE vs random crops (plain DINO), frozen probe

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 16.5 vs 16.2 (2/3) | 24.7 vs 23.5 (3/3) | 34.5 vs 33.7 (3/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 18.7 vs 17.6 (3/3) | 27.2 vs 25.9 (3/3) | 37.7 vs 36.2 (3/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 29.7 vs 30.3 (0/3) | 41.9 vs 43.1 (0/3) | 54.7 vs 56.5 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 77.8 vs 78.3 (2/3) | 87.4 vs 87.7 (1/3) | 92.4 vs 92.8 (1/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 74.7 vs 74.6 (1/3) | 84.5 vs 85.7 (0/3) | 90.9 vs 91.4 (1/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 74.8 vs 74.1 (3/3) | 84.7 vs 84.5 (2/3) | 91.0 vs 90.4 (3/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 23.4 vs 24.4 (1/3) | 26.8 vs 26.8 (2/3) | 33.4 vs 33.7 (0/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.1 vs 24.5 (0/3) | 26.6 vs 27.2 (2/3) | 33.3 vs 34.4 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.2 vs 23.8 (1/3) | 27.1 vs 26.3 (2/3) | 35.1 vs 35.0 (2/3) | no |

#### DINOSAR map vs random crops (plain DINO), frozen probe

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 19.9 vs 16.2 (3/3) | 29.3 vs 23.5 (3/3) | 39.6 vs 33.7 (3/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 19.4 vs 17.6 (3/3) | 29.0 vs 25.9 (3/3) | 39.6 vs 36.2 (3/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 30.5 vs 30.3 (2/3) | 42.8 vs 43.1 (0/3) | 55.8 vs 56.5 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 78.1 vs 78.3 (2/3) | 87.4 vs 87.7 (1/3) | 92.5 vs 92.8 (1/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 74.6 vs 74.6 (2/3) | 84.4 vs 85.7 (0/3) | 90.0 vs 91.4 (0/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 73.8 vs 74.1 (1/3) | 85.0 vs 84.5 (2/3) | 90.6 vs 90.4 (2/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 22.9 vs 24.4 (0/3) | 26.5 vs 26.8 (2/3) | 34.1 vs 33.7 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.3 vs 24.5 (1/3) | 27.0 vs 27.2 (1/3) | 33.2 vs 34.4 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 23.4 vs 23.8 (1/3) | 27.6 vs 26.3 (3/3) | 33.8 vs 35.0 (0/3) | no |

#### brightness rule vs random crops (plain DINO), fine-tuned

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 35.7 vs 34.7 (3/3) | 56.5 vs 56.7 (1/3) | 77.4 vs 77.8 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 83.3 vs 82.8 (2/3) | 92.2 vs 92.6 (0/3) | 97.1 vs 97.1 (2/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 81.9 vs 80.7 (1/3) | 91.9 vs 91.8 (2/3) | 96.7 vs 96.9 (1/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 81.2 vs 80.9 (2/3) | 90.5 vs 90.9 (1/3) | 97.1 vs 97.3 (0/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 27.1 vs 26.9 (2/3) | 32.7 vs 32.6 (2/3) | 42.4 vs 42.3 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 27.8 vs 28.2 (2/3) | 32.8 vs 33.5 (1/3) | 41.9 vs 43.3 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 28.4 vs 29.3 (1/3) | 33.6 vs 33.4 (2/3) | 44.1 vs 42.1 (3/3) | no |
| SARDet-100K | SARDet-100K detection (mAP) | 18.1 vs 17.6 (3/3) | 23.3 vs 22.8 (3/3) | 30.3 vs 29.3 (3/3) | yes |
| FAIR-CSAR | SARDet-100K detection (mAP) | 17.3 vs 17.2 (1/3) | 22.4 vs 22.7 (0/3) | 30.2 vs 30.0 (3/3) | no |
| ATRNet-STAR | SARDet-100K detection (mAP) | not run | not run | not run | no |

#### SARMAE vs random crops (plain DINO), fine-tuned

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 23.4 vs 23.3 (2/3) | 47.2 vs 46.6 (3/3) | 73.3 vs 73.5 (1/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 25.4 vs 24.1 (3/3) | 47.9 vs 47.4 (1/3) | 73.7 vs 74.4 (0/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 33.2 vs 34.7 (0/3) | 56.1 vs 56.7 (0/3) | 77.2 vs 77.8 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 82.0 vs 82.8 (2/3) | 92.6 vs 92.6 (1/3) | 97.0 vs 97.1 (2/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 81.0 vs 80.7 (2/3) | 91.4 vs 91.8 (1/3) | 96.9 vs 96.9 (1/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 80.6 vs 80.9 (0/3) | 91.2 vs 90.9 (2/3) | 96.9 vs 97.3 (0/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 27.5 vs 26.9 (2/3) | 32.5 vs 32.6 (1/3) | 41.6 vs 42.3 (1/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 28.2 vs 28.2 (1/3) | 32.5 vs 33.5 (1/3) | 41.3 vs 43.3 (0/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 27.7 vs 29.3 (0/3) | 35.0 vs 33.4 (2/3) | 44.1 vs 42.1 (2/3) | no |
| SARDet-100K | SARDet-100K detection (mAP) | 18.2 vs 17.6 (3/3) | 23.0 vs 22.8 (2/3) | 29.8 vs 29.3 (3/3) | yes |
| FAIR-CSAR | SARDet-100K detection (mAP) | 17.6 vs 17.2 (3/3) | 22.6 vs 22.7 (1/3) | 29.9 vs 30.0 (2/3) | no |
| ATRNet-STAR | SARDet-100K detection (mAP) | not run | not run | not run | no |

#### DINOSAR map vs random crops (plain DINO), fine-tuned

| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |
|---|---|---|---|---|---|
| SARDet-100K | ATRNet-STAR test (overall accuracy) | 25.8 vs 23.3 (3/3) | 48.8 vs 46.6 (3/3) | 73.6 vs 73.5 (1/3) | no |
| FAIR-CSAR | ATRNet-STAR test (overall accuracy) | 26.7 vs 24.1 (3/3) | 47.7 vs 47.4 (2/3) | 73.9 vs 74.4 (0/3) | no |
| ATRNet-STAR | ATRNet-STAR test (overall accuracy) | 35.7 vs 34.7 (3/3) | 56.4 vs 56.7 (1/3) | 77.0 vs 77.8 (0/3) | yes |
| SARDet-100K | SARDet-100K chip test (mean per-class accuracy) | 82.2 vs 82.8 (2/3) | 91.3 vs 92.6 (0/3) | 97.0 vs 97.1 (0/3) | yes |
| FAIR-CSAR | SARDet-100K chip test (mean per-class accuracy) | 80.8 vs 80.7 (2/3) | 91.5 vs 91.8 (1/3) | 96.4 vs 96.9 (0/3) | no |
| ATRNet-STAR | SARDet-100K chip test (mean per-class accuracy) | 82.1 vs 80.9 (2/3) | 90.5 vs 90.9 (2/3) | 97.0 vs 97.3 (1/3) | no |
| SARDet-100K | FAIR-CSAR chip test (mean per-class accuracy) | 28.1 vs 26.9 (3/3) | 32.8 vs 32.6 (2/3) | 42.5 vs 42.3 (2/3) | no |
| FAIR-CSAR | FAIR-CSAR chip test (mean per-class accuracy) | 27.8 vs 28.2 (1/3) | 32.2 vs 33.5 (1/3) | 41.5 vs 43.3 (1/3) | yes |
| ATRNet-STAR | FAIR-CSAR chip test (mean per-class accuracy) | 29.0 vs 29.3 (2/3) | 33.0 vs 33.4 (2/3) | 42.9 vs 42.1 (3/3) | no |
| SARDet-100K | SARDet-100K detection (mAP) | 17.8 vs 17.6 (3/3) | 23.2 vs 22.8 (3/3) | 30.4 vs 29.3 (3/3) | yes |
| FAIR-CSAR | SARDet-100K detection (mAP) | 17.4 vs 17.2 (2/3) | 22.8 vs 22.7 (3/3) | 29.8 vs 30.0 (1/3) | no |
| ATRNet-STAR | SARDet-100K detection (mAP) | not run | not run | not run | no |

#### Reference: ImageNet start (no SSL) and random crops (plain DINO), mean of 3 repeats

| Test | Mode | Model | 1 % | 3 % | 10 % |
|---|---|---|---|---|---|
| ATRNet-STAR test (overall accuracy) | frozen probe | ImageNet start, no SSL | 10.1 | 13.9 | 19.2 |
| ATRNet-STAR test (overall accuracy) | frozen probe | SSL on SARDet-100K, random crops | 16.2 | 23.5 | 33.7 |
| ATRNet-STAR test (overall accuracy) | frozen probe | SSL on FAIR-CSAR, random crops | 17.6 | 25.9 | 36.2 |
| ATRNet-STAR test (overall accuracy) | frozen probe | SSL on ATRNet-STAR, random crops | 30.3 | 43.1 | 56.5 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | ImageNet start, no SSL | 20.7 | 43.2 | 72.0 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SSL on SARDet-100K, random crops | 23.3 | 46.6 | 73.5 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SSL on FAIR-CSAR, random crops | 24.1 | 47.4 | 74.4 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SSL on ATRNet-STAR, random crops | 34.7 | 56.7 | 77.8 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | ImageNet start, no SSL | 65.9 | 75.7 | 83.1 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SSL on SARDet-100K, random crops | 78.3 | 87.7 | 92.8 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SSL on FAIR-CSAR, random crops | 74.6 | 85.7 | 91.4 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SSL on ATRNet-STAR, random crops | 74.1 | 84.5 | 90.4 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | ImageNet start, no SSL | 81.0 | 91.4 | 96.5 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SSL on SARDet-100K, random crops | 82.8 | 92.6 | 97.1 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SSL on FAIR-CSAR, random crops | 80.7 | 91.8 | 96.9 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SSL on ATRNet-STAR, random crops | 80.9 | 90.9 | 97.3 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | ImageNet start, no SSL | 18.0 | 20.6 | 26.6 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SSL on SARDet-100K, random crops | 24.4 | 26.8 | 33.7 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SSL on FAIR-CSAR, random crops | 24.5 | 27.2 | 34.4 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SSL on ATRNet-STAR, random crops | 23.8 | 26.3 | 35.0 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | ImageNet start, no SSL | 24.9 | 29.2 | 39.6 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SSL on SARDet-100K, random crops | 26.9 | 32.6 | 42.3 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SSL on FAIR-CSAR, random crops | 28.2 | 33.5 | 43.3 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SSL on ATRNet-STAR, random crops | 29.3 | 33.4 | 42.1 |
| SARDet-100K detection (mAP) | fine-tuned | ImageNet start, no SSL | 15.7 | 21.3 | 28.5 |
| SARDet-100K detection (mAP) | fine-tuned | SSL on SARDet-100K, random crops | 17.6 | 22.8 | 29.3 |
| SARDet-100K detection (mAP) | fine-tuned | SSL on FAIR-CSAR, random crops | 17.2 | 22.7 | 30.0 |
| SARDet-100K detection (mAP) | fine-tuned | SSL on ATRNet-STAR, random crops | not run | not run | not run |

#### Tally of 3/3 and 0/3 results, brightness rule vs random crops

| Mode | Pair kind | comparisons | higher in 3/3 | lower in 3/3 (0/3) | mixed |
|---|---|---|---|---|---|
| frozen probe | scene pool -> ATRNet-STAR test | 6 | 6 | 0 | 0 |
| frozen probe | SSL on ATRNet-STAR -> ATRNet-STAR test | 3 | 0 | 0 | 3 |
| frozen probe | any pool -> chip tests | 18 | 0 | 4 | 14 |
| fine-tuned | scene pool -> ATRNet-STAR test | 6 | 4 | 1 | 1 |
| fine-tuned | SSL on ATRNet-STAR -> ATRNet-STAR test | 3 | 1 | 1 | 1 |
| fine-tuned | any pool -> chip tests | 18 | 1 | 3 | 14 |
| fine-tuned | scene pool -> detection | 6 | 4 | 1 | 1 |
