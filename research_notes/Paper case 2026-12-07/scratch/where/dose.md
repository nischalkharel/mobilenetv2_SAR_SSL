kinds available: ['global', 'local', 'all']

### Crop content, small (local) crops, per pool and finder (percent of crops)

| SSL pool | Crops placed by | object in center | at least half an object, off-center | less than half | bright, no labeled object | plain background | center + at least half | no labeled object (bright + plain) |
|---|---|---|---|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 4.5 | 28.5 | 13.5 | 12.8 | 40.7 | 33.0 | 53.5 |
| SARDet-100K | brightness rule | 15.5 | 55.8 | 5.5 | 15.9 | 7.3 | 71.3 | 23.2 |
| SARDet-100K | SARMAE | 9.5 | 40.7 | 8.2 | 14.3 | 27.3 | 50.2 | 41.6 |
| SARDet-100K | DINOSAR map | 14.4 | 57.2 | 6.1 | 14.0 | 8.3 | 71.6 | 22.3 |
| FAIR-CSAR | random crops (plain DINO) | 2.5 | 8.0 | 5.0 | 49.8 | 34.7 | 10.5 | 84.5 |
| FAIR-CSAR | brightness rule | 4.9 | 14.3 | 2.9 | 61.6 | 16.4 | 19.2 | 77.9 |
| FAIR-CSAR | SARMAE | 2.9 | 10.4 | 3.8 | 53.1 | 29.7 | 13.3 | 82.9 |
| FAIR-CSAR | DINOSAR map | 4.9 | 14.5 | 2.9 | 61.3 | 16.5 | 19.4 | 77.8 |
| ATRNet-STAR | random crops (plain DINO) | 40.4 | 14.3 | 31.6 | 1.4 | 12.3 | 54.7 | 13.7 |
| ATRNet-STAR | brightness rule | 63.8 | 9.7 | 16.6 | 6.1 | 3.8 | 73.5 | 9.9 |
| ATRNet-STAR | SARMAE | 49.9 | 10.1 | 24.0 | 4.4 | 11.6 | 60.0 | 16.0 |
| ATRNet-STAR | DINOSAR map | 54.0 | 13.1 | 23.2 | 3.2 | 6.5 | 67.1 | 9.7 |

### Dose table: 9 points

| SSL pool | Finder | plain background, random -> finder (drop) | center + at least half, random -> finder (rise) | frozen 1 %: finder vs random (x/3) | frozen 3 %: finder vs random (x/3) | frozen 10 %: finder vs random (x/3) | fine-tuned 1 %: finder vs random (x/3) | fine-tuned 3 %: finder vs random (x/3) | fine-tuned 10 %: finder vs random (x/3) |
|---|---|---|---|---|---|---|---|---|---|
| SARDet-100K | brightness rule | 40.7 -> 7.3 (33.4) | 33.0 -> 71.3 (+38.3) | 19.3 vs 16.2 (3/3) | 28.6 vs 23.5 (3/3) | 39.1 vs 33.7 (3/3) | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) |
| SARDet-100K | SARMAE | 40.7 -> 27.3 (13.4) | 33.0 -> 50.2 (+17.2) | 16.5 vs 16.2 (2/3) | 24.7 vs 23.5 (3/3) | 34.5 vs 33.7 (3/3) | 23.4 vs 23.3 (2/3) | 47.2 vs 46.6 (3/3) | 73.3 vs 73.5 (1/3) |
| SARDet-100K | DINOSAR map | 40.7 -> 8.3 (32.3) | 33.0 -> 71.6 (+38.6) | 19.9 vs 16.2 (3/3) | 29.3 vs 23.5 (3/3) | 39.6 vs 33.7 (3/3) | 25.8 vs 23.3 (3/3) | 48.8 vs 46.6 (3/3) | 73.6 vs 73.5 (1/3) |
| FAIR-CSAR | brightness rule | 34.7 -> 16.4 (18.3) | 10.5 -> 19.2 (+8.7) | 19.8 vs 17.6 (3/3) | 28.9 vs 25.9 (3/3) | 39.5 vs 36.2 (3/3) | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) |
| FAIR-CSAR | SARMAE | 34.7 -> 29.7 (5.0) | 10.5 -> 13.3 (+2.8) | 18.7 vs 17.6 (3/3) | 27.2 vs 25.9 (3/3) | 37.7 vs 36.2 (3/3) | 25.4 vs 24.1 (3/3) | 47.9 vs 47.4 (1/3) | 73.7 vs 74.4 (0/3) |
| FAIR-CSAR | DINOSAR map | 34.7 -> 16.5 (18.2) | 10.5 -> 19.4 (+8.9) | 19.4 vs 17.6 (3/3) | 29.0 vs 25.9 (3/3) | 39.6 vs 36.2 (3/3) | 26.7 vs 24.1 (3/3) | 47.7 vs 47.4 (2/3) | 73.9 vs 74.4 (0/3) |
| ATRNet-STAR | brightness rule | 12.3 -> 3.8 (8.5) | 54.7 -> 73.5 (+18.8) | 30.7 vs 30.3 (2/3) | 43.0 vs 43.1 (1/3) | 56.3 vs 56.5 (1/3) | 35.7 vs 34.7 (3/3) | 56.5 vs 56.7 (1/3) | 77.4 vs 77.8 (0/3) |
| ATRNet-STAR | SARMAE | 12.3 -> 11.6 (0.7) | 54.7 -> 60.0 (+5.3) | 29.7 vs 30.3 (0/3) | 41.9 vs 43.1 (0/3) | 54.7 vs 56.5 (0/3) | 33.2 vs 34.7 (0/3) | 56.1 vs 56.7 (0/3) | 77.2 vs 77.8 (0/3) |
| ATRNet-STAR | DINOSAR map | 12.3 -> 6.5 (5.8) | 54.7 -> 67.1 (+12.4) | 30.5 vs 30.3 (2/3) | 42.8 vs 43.1 (0/3) | 55.8 vs 56.5 (0/3) | 35.7 vs 34.7 (3/3) | 56.4 vs 56.7 (1/3) | 77.0 vs 77.8 (0/3) |

### Rank agreement (Spearman) between the crop measure and the gain (raw mean difference), 9 points; and 6 points (two scene pools only)

| Crop measure | Gain | Spearman, 9 points (p) | Spearman, 6 scene-pool points (p) | Pearson, 9 points |
|---|---|---|---|---|
| drop in plain-background small crops | frozen, 1 % labels | +0.87 (0.002) | +0.89 (0.019) | +0.92 |
| drop in plain-background small crops | frozen, 3 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.96 |
| drop in plain-background small crops | frozen, 10 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.94 |
| drop in plain-background small crops | fine-tuned, 1 % labels | +0.80 (0.010) | +0.77 (0.072) | +0.80 |
| drop in plain-background small crops | fine-tuned, 3 % labels | +0.73 (0.025) | +0.49 (0.329) | +0.92 |
| drop in plain-background small crops | fine-tuned, 10 % labels | +0.80 (0.010) | +0.83 (0.042) | +0.88 |
| rise in 'center + at least half' small crops | frozen, 1 % labels | +0.47 (0.205) | +0.60 (0.208) | +0.67 |
| rise in 'center + at least half' small crops | frozen, 3 % labels | +0.47 (0.205) | +0.66 (0.156) | +0.72 |
| rise in 'center + at least half' small crops | frozen, 10 % labels | +0.47 (0.205) | +0.66 (0.156) | +0.67 |
| rise in 'center + at least half' small crops | fine-tuned, 1 % labels | +0.37 (0.332) | +0.43 (0.397) | +0.54 |
| rise in 'center + at least half' small crops | fine-tuned, 3 % labels | +0.53 (0.139) | +0.77 (0.072) | +0.84 |
| rise in 'center + at least half' small crops | fine-tuned, 10 % labels | +0.78 (0.013) | +0.89 (0.019) | +0.91 |
| rise in 'object in center' small crops | frozen, 1 % labels | -0.13 (0.732) | +0.60 (0.208) | -0.23 |
| rise in 'object in center' small crops | frozen, 3 % labels | -0.23 (0.546) | +0.54 (0.266) | -0.26 |
| rise in 'object in center' small crops | frozen, 10 % labels | -0.23 (0.546) | +0.54 (0.266) | -0.30 |
| rise in 'object in center' small crops | fine-tuned, 1 % labels | -0.13 (0.732) | +0.43 (0.397) | -0.13 |
| rise in 'object in center' small crops | fine-tuned, 3 % labels | -0.17 (0.668) | +0.77 (0.072) | -0.14 |
| rise in 'object in center' small crops | fine-tuned, 10 % labels | +0.27 (0.488) | +1.00 (0.000) | +0.12 |
| drop in 'no labeled object' small crops | frozen, 1 % labels | +0.72 (0.030) | +0.60 (0.208) | +0.83 |
| drop in 'no labeled object' small crops | frozen, 3 % labels | +0.80 (0.010) | +0.66 (0.156) | +0.88 |
| drop in 'no labeled object' small crops | frozen, 10 % labels | +0.80 (0.010) | +0.66 (0.156) | +0.84 |
| drop in 'no labeled object' small crops | fine-tuned, 1 % labels | +0.62 (0.077) | +0.43 (0.397) | +0.66 |
| drop in 'no labeled object' small crops | fine-tuned, 3 % labels | +0.80 (0.010) | +0.77 (0.072) | +0.95 |
| drop in 'no labeled object' small crops | fine-tuned, 10 % labels | +0.77 (0.016) | +0.89 (0.019) | +0.93 |
| drop in plain background, all 10 crops | frozen, 1 % labels | +0.87 (0.002) | +0.89 (0.019) | +0.93 |
| drop in plain background, all 10 crops | frozen, 3 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.97 |
| drop in plain background, all 10 crops | frozen, 10 % labels | +0.87 (0.002) | +0.83 (0.042) | +0.95 |
| drop in plain background, all 10 crops | fine-tuned, 1 % labels | +0.80 (0.010) | +0.77 (0.072) | +0.80 |
| drop in plain background, all 10 crops | fine-tuned, 3 % labels | +0.73 (0.025) | +0.49 (0.329) | +0.91 |
| drop in plain background, all 10 crops | fine-tuned, 10 % labels | +0.80 (0.010) | +0.83 (0.042) | +0.87 |
| relative drop in plain background (percent of random's share) | frozen, 1 % labels | +0.78 (0.013) | +0.89 (0.019) | +0.71 |
| relative drop in plain background (percent of random's share) | frozen, 3 % labels | +0.70 (0.036) | +0.83 (0.042) | +0.69 |
| relative drop in plain background (percent of random's share) | frozen, 10 % labels | +0.70 (0.036) | +0.83 (0.042) | +0.68 |
| relative drop in plain background (percent of random's share) | fine-tuned, 1 % labels | +0.75 (0.020) | +0.77 (0.072) | +0.77 |
| relative drop in plain background (percent of random's share) | fine-tuned, 3 % labels | +0.53 (0.139) | +0.49 (0.329) | +0.64 |
| relative drop in plain background (percent of random's share) | fine-tuned, 10 % labels | +0.73 (0.025) | +0.83 (0.042) | +0.68 |

### Within each pool: order of the 3 finders by crop measure vs by gain

| SSL pool | by drop in plain background | by rise in center + half | by gain, frozen 1 % | by gain, frozen 3 % | by gain, frozen 10 % | by gain, fine-tuned 1 % | by gain, fine-tuned 3 % | by gain, fine-tuned 10 % |
|---|---|---|---|---|---|---|---|---|
| SARDet-100K | brightness (+33.4) > DINOSAR (+32.3) > SARMAE (+13.4) | DINOSAR (+38.6) > brightness (+38.3) > SARMAE (+17.2) | DINOSAR (+3.7) > brightness (+3.1) > SARMAE (+0.3) | DINOSAR (+5.8) > brightness (+5.1) > SARMAE (+1.2) | DINOSAR (+5.9) > brightness (+5.4) > SARMAE (+0.8) | brightness (+2.9) > DINOSAR (+2.6) > SARMAE (+0.2) | DINOSAR (+2.2) > brightness (+2.2) > SARMAE (+0.6) | brightness (+0.4) > DINOSAR (+0.1) > SARMAE (-0.2) |
| FAIR-CSAR | brightness (+18.3) > DINOSAR (+18.2) > SARMAE (+5.0) | DINOSAR (+8.9) > brightness (+8.7) > SARMAE (+2.8) | brightness (+2.2) > DINOSAR (+1.9) > SARMAE (+1.2) | DINOSAR (+3.1) > brightness (+3.0) > SARMAE (+1.3) | DINOSAR (+3.4) > brightness (+3.4) > SARMAE (+1.6) | DINOSAR (+2.6) > brightness (+1.8) > SARMAE (+1.3) | SARMAE (+0.6) > brightness (+0.4) > DINOSAR (+0.3) | brightness (-0.5) > DINOSAR (-0.5) > SARMAE (-0.7) |
| ATRNet-STAR | brightness (+8.5) > DINOSAR (+5.8) > SARMAE (+0.7) | brightness (+18.8) > DINOSAR (+12.4) > SARMAE (+5.3) | brightness (+0.3) > DINOSAR (+0.2) > SARMAE (-0.6) | brightness (-0.1) > DINOSAR (-0.3) > SARMAE (-1.1) | brightness (-0.3) > DINOSAR (-0.7) > SARMAE (-1.8) | brightness (+1.0) > DINOSAR (+1.0) > SARMAE (-1.5) | brightness (-0.2) > DINOSAR (-0.3) > SARMAE (-0.6) | brightness (-0.4) > SARMAE (-0.6) > DINOSAR (-0.9) |

### Sensitivity: plain-background share of small crops when 'bright cluster' needs 8 / 16 / 32 connected pixels

| SSL pool | Finder | 8 px | 16 px (used) | 32 px |
|---|---|---|---|---|
| SARDet-100K | random crops (plain DINO) | 34.1 | 40.7 | 45.6 |
| SARDet-100K | brightness rule | 3.8 | 7.3 | 11.6 |
| SARDet-100K | SARMAE | 21.5 | 27.3 | 32.2 |
| SARDet-100K | DINOSAR map | 5.2 | 8.3 | 12.0 |
| FAIR-CSAR | random crops (plain DINO) | 28.5 | 34.7 | 41.2 |
| FAIR-CSAR | brightness rule | 12.1 | 16.4 | 21.7 |
| FAIR-CSAR | SARMAE | 23.1 | 29.7 | 36.7 |
| FAIR-CSAR | DINOSAR map | 12.1 | 16.5 | 21.7 |
| ATRNet-STAR | random crops (plain DINO) | 11.3 | 12.3 | 13.0 |
| ATRNet-STAR | brightness rule | 1.6 | 3.8 | 6.2 |
| ATRNet-STAR | SARMAE | 9.8 | 11.6 | 13.3 |
| ATRNet-STAR | DINOSAR map | 5.6 | 6.5 | 7.5 |
