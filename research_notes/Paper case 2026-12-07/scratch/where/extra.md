### Per-repeat differences (finder minus random crops, same repeat), ATRNet-STAR test

| Mode | SSL on | Finder | 1 %: repeats 1, 2, 3 | 3 % | 10 % |
|---|---|---|---|---|---|
| frozen probe | SARDet-100K | brightness rule | +3.3, +3.1, +2.8 | +5.3, +4.7, +5.2 | +5.1, +5.8, +5.3 |
| frozen probe | SARDet-100K | SARMAE | +0.3, -0.4, +1.0 | +1.4, +0.5, +1.7 | +0.5, +0.3, +1.5 |
| frozen probe | SARDet-100K | DINOSAR map | +3.3, +3.8, +3.9 | +5.5, +5.7, +6.2 | +5.5, +6.5, +5.8 |
| frozen probe | FAIR-CSAR | brightness rule | +2.0, +2.5, +2.1 | +2.2, +2.9, +3.8 | +3.4, +3.0, +3.8 |
| frozen probe | FAIR-CSAR | SARMAE | +1.6, +1.6, +0.4 | +1.4, +0.9, +1.4 | +1.4, +1.4, +2.0 |
| frozen probe | FAIR-CSAR | DINOSAR map | +1.7, +2.6, +1.3 | +2.1, +3.4, +3.9 | +2.4, +4.1, +3.7 |
| frozen probe | ATRNet-STAR | brightness rule | -0.0, +0.2, +0.8 | +0.7, -0.3, -0.5 | -0.6, +0.4, -0.5 |
| frozen probe | ATRNet-STAR | SARMAE | -1.2, -0.2, -0.4 | -1.1, -0.6, -1.7 | -2.0, -0.9, -2.4 |
| frozen probe | ATRNet-STAR | DINOSAR map | -0.3, +0.7, +0.1 | -0.3, -0.2, -0.3 | -0.4, -0.4, -1.3 |
| fine-tuned | SARDet-100K | brightness rule | +4.0, +1.8, +2.8 | +3.6, +1.4, +1.5 | +1.1, +0.2, -0.0 |
| fine-tuned | SARDet-100K | SARMAE | +0.0, -0.6, +1.0 | +1.2, +0.0, +0.7 | +0.9, -0.2, -1.2 |
| fine-tuned | SARDet-100K | DINOSAR map | +1.5, +1.6, +4.5 | +3.2, +1.5, +2.0 | +1.7, -1.1, -0.2 |
| fine-tuned | FAIR-CSAR | brightness rule | +1.5, +1.8, +2.2 | +0.7, +0.4, +0.1 | -0.5, -0.6, -0.4 |
| fine-tuned | FAIR-CSAR | SARMAE | +1.4, +1.1, +1.5 | +2.0, -0.1, -0.2 | -0.9, -0.7, -0.5 |
| fine-tuned | FAIR-CSAR | DINOSAR map | +2.4, +3.2, +2.1 | +1.8, +0.6, -1.6 | -0.3, -0.3, -0.9 |
| fine-tuned | ATRNet-STAR | brightness rule | +0.6, +0.8, +1.6 | +0.6, -0.6, -0.6 | -0.5, -0.3, -0.4 |
| fine-tuned | ATRNet-STAR | SARMAE | -2.4, -0.7, -1.4 | -0.2, -0.5, -1.1 | -0.3, -1.0, -0.6 |
| fine-tuned | ATRNet-STAR | DINOSAR map | +0.8, +1.4, +0.7 | +0.4, -0.6, -0.7 | -0.9, -0.8, -0.9 |

### Spread of the 3 repeats of the SAME model kind (standard deviation over repeats, points), to judge what size of difference is noise

| Test | Mode | SD of random-crop scores over repeats (pools SARDet-100K / FAIR-CSAR / ATRNet-STAR), 1 % | 3 % | 10 % |
|---|---|---|---|---|
| ATRNet-STAR test (overall accuracy) | frozen probe | 0.51 / 0.36 / 0.95 | 0.30 / 0.98 / 0.12 | 0.62 / 0.57 / 0.74 |
| ATRNet-STAR test (overall accuracy) | fine-tuned | 0.16 / 0.58 / 0.55 | 0.94 / 0.49 / 0.59 | 1.04 / 0.32 / 0.07 |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | 3.05 / 1.92 / 2.89 | 1.99 / 1.40 / 1.45 | 0.79 / 1.27 / 1.23 |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | 3.46 / 3.41 / 3.62 | 1.56 / 1.65 / 1.66 | 0.87 / 1.26 / 0.79 |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | 2.00 / 2.87 / 1.18 | 1.08 / 2.06 / 1.13 | 1.05 / 1.48 / 1.76 |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | 2.55 / 1.61 / 1.22 | 0.70 / 1.69 / 1.05 | 3.09 / 0.75 / 1.71 |
| SARDet-100K detection (mAP) | fine-tuned | 0.77 / 0.58 / n/a | 0.76 / 0.68 / n/a | 0.42 / 0.09 / n/a |

### Spread of the paired differences (brightness rule minus random crops; SD over the 3 repeats)

| Test | Mode | SSL on | 1 %: mean diff (SD) | 3 % | 10 % |
|---|---|---|---|---|---|
| ATRNet-STAR test (overall accuracy) | frozen probe | SARDet-100K | +3.09 (0.25) | +5.09 (0.31) | +5.42 (0.33) |
| ATRNet-STAR test (overall accuracy) | frozen probe | FAIR-CSAR | +2.22 (0.26) | +2.99 (0.81) | +3.38 (0.38) |
| ATRNet-STAR test (overall accuracy) | frozen probe | ATRNet-STAR | +0.33 (0.42) | -0.08 (0.65) | -0.25 (0.55) |
| ATRNet-STAR test (overall accuracy) | fine-tuned | SARDet-100K | +2.86 (1.13) | +2.17 (1.22) | +0.42 (0.62) |
| ATRNet-STAR test (overall accuracy) | fine-tuned | FAIR-CSAR | +1.84 (0.34) | +0.40 (0.29) | -0.49 (0.11) |
| ATRNet-STAR test (overall accuracy) | fine-tuned | ATRNet-STAR | +1.00 (0.50) | -0.21 (0.69) | -0.41 (0.11) |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | SARDet-100K | -0.21 (2.23) | -0.58 (2.10) | -0.47 (0.29) |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | FAIR-CSAR | -0.39 (1.27) | -1.62 (0.80) | -1.26 (0.72) |
| SARDet-100K chip test (mean per-class accuracy) | frozen probe | ATRNet-STAR | -0.19 (1.04) | -0.08 (0.39) | -0.04 (0.13) |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | SARDet-100K | +0.55 (2.29) | -0.39 (0.42) | -0.01 (0.27) |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | FAIR-CSAR | +1.13 (3.11) | +0.06 (0.87) | -0.22 (0.53) |
| SARDet-100K chip test (mean per-class accuracy) | fine-tuned | ATRNet-STAR | +0.33 (1.58) | -0.32 (0.33) | -0.22 (0.27) |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | SARDet-100K | -0.38 (1.62) | -0.13 (3.19) | +0.29 (0.47) |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | FAIR-CSAR | -0.91 (1.16) | -0.68 (0.85) | -1.91 (1.42) |
| FAIR-CSAR chip test (mean per-class accuracy) | frozen probe | ATRNet-STAR | -1.08 (1.63) | +0.32 (1.01) | -1.40 (1.94) |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | SARDet-100K | +0.21 (0.95) | +0.03 (0.22) | +0.04 (2.27) |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | FAIR-CSAR | -0.43 (1.67) | -0.65 (1.07) | -1.34 (0.98) |
| FAIR-CSAR chip test (mean per-class accuracy) | fine-tuned | ATRNet-STAR | -0.89 (2.67) | +0.28 (1.55) | +1.98 (1.48) |
| SARDet-100K detection (mAP) | fine-tuned | SARDet-100K | +0.40 (0.30) | +0.49 (0.37) | +1.00 (0.33) |
| SARDet-100K detection (mAP) | fine-tuned | FAIR-CSAR | +0.06 (0.23) | -0.30 (0.48) | +0.24 (0.13) |
| SARDet-100K detection (mAP) | fine-tuned | ATRNet-STAR | not run | not run | not run |

### Do the two scene pools converge once crops are placed? ATRNet-STAR test, frozen probe and fine-tuned (mean of 3 repeats)

| Mode | Label amount | random crops: SSL on FAIR-CSAR vs SSL on SARDet-100K | brightness rule: FAIR-CSAR vs SARDet-100K | DINOSAR map: FAIR-CSAR vs SARDet-100K |
|---|---|---|---|---|
| frozen probe | 1 % | 17.6 vs 16.2 | 19.8 vs 19.3 | 19.4 vs 19.9 |
| frozen probe | 3 % | 25.9 vs 23.5 | 28.9 vs 28.6 | 29.0 vs 29.3 |
| frozen probe | 10 % | 36.2 vs 33.7 | 39.5 vs 39.1 | 39.6 vs 39.6 |
| fine-tuned | 1 % | 24.1 vs 23.3 | 25.9 vs 26.1 | 26.7 vs 25.8 |
| fine-tuned | 3 % | 47.4 vs 46.6 | 47.8 vs 48.7 | 47.7 vs 48.8 |
| fine-tuned | 10 % | 74.4 vs 73.5 | 73.9 vs 73.9 | 73.9 vs 73.6 |

### Link to what the frozen models look at (ATRNet-STAR test chips, 1000 pictures): change in 'mass in boxes' vs frozen gain, 9 points

| SSL pool | Finder | drop in plain-background small crops | mass in boxes, finder vs random (x/3) | frozen gain at 3 % labels (points) |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 33.4 | 27.5 vs 24.4 (3/3) | +5.1 |
| SARDet-100K | SARMAE | 13.4 | 24.8 vs 24.4 (3/3) | +1.2 |
| SARDet-100K | DINOSAR map | 32.3 | 27.9 vs 24.4 (3/3) | +5.8 |
| FAIR-CSAR | brightness rule | 18.3 | 27.7 vs 24.9 (3/3) | +3.0 |
| FAIR-CSAR | SARMAE | 5.0 | 24.0 vs 24.9 (0/3) | +1.3 |
| FAIR-CSAR | DINOSAR map | 18.2 | 28.1 vs 24.9 (3/3) | +3.1 |
| ATRNet-STAR | brightness rule | 8.5 | 34.4 vs 32.9 (3/3) | -0.1 |
| ATRNet-STAR | SARMAE | 0.7 | 32.2 vs 32.9 (0/3) | -1.1 |
| ATRNet-STAR | DINOSAR map | 5.8 | 34.3 vs 32.9 (3/3) | -0.3 |

Spearman, 9 points: drop in plain background vs change in mass in boxes +0.85 (p 0.004); change in mass in boxes vs frozen gain at 3 % +0.77 (p 0.016).

### Gain per point of plain-background crops removed (frozen probe, ATRNet-STAR test; raw mean gain / drop)

| SSL pool | Finder | drop | 1 % | 3 % | 10 % |
|---|---|---|---|---|---|
| SARDet-100K | brightness rule | 33.4 | +3.09 / 33.4 = +0.092 | +5.09 / 33.4 = +0.152 | +5.42 / 33.4 = +0.162 |
| SARDet-100K | SARMAE | 13.4 | +0.30 / 13.4 = +0.022 | +1.19 / 13.4 = +0.089 | +0.77 / 13.4 = +0.057 |
| SARDet-100K | DINOSAR map | 32.3 | +3.68 / 32.3 = +0.114 | +5.82 / 32.3 = +0.180 | +5.94 / 32.3 = +0.184 |
| FAIR-CSAR | brightness rule | 18.3 | +2.22 / 18.3 = +0.121 | +2.99 / 18.3 = +0.163 | +3.38 / 18.3 = +0.184 |
| FAIR-CSAR | SARMAE | 5.0 | +1.19 / 5.0 = +0.240 | +1.27 / 5.0 = +0.256 | +1.57 / 5.0 = +0.316 |
| FAIR-CSAR | DINOSAR map | 18.2 | +1.88 / 18.2 = +0.103 | +3.12 / 18.2 = +0.171 | +3.41 / 18.2 = +0.187 |
| ATRNet-STAR | brightness rule | 8.5 | +0.33 / 8.5 = +0.039 | -0.08 / 8.5 = -0.009 | -0.25 / 8.5 = -0.029 |
| ATRNet-STAR | SARMAE | 0.7 | -0.61 / 0.7 = -0.884 | -1.13 / 0.7 = -1.633 | -1.77 / 0.7 = -2.556 |
| ATRNet-STAR | DINOSAR map | 5.8 | +0.19 / 5.8 = +0.033 | -0.28 / 5.8 = -0.048 | -0.72 / 5.8 = -0.123 |
