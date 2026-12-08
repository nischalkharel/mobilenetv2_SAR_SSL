| Source | drop in plain-background small crops, brightness rule (points) | chip test 1 % | chip test 3 % | chip test 10 % | detection AP 1 % | detection AP 3 % | detection AP 10 % |
|---|---|---|---|---|---|---|---|
| Shipdataset | 48.8 | 99.6 vs 99.2 (3/3) | 99.8 vs 99.7 (2/3) | 99.9 vs 99.9 (1/3) | 39.0 vs 39.5 (0/3) | 43.4 vs 44.1 (0/3) | 49.9 vs 49.9 (1/3) |
| HRSID | 46.7 | 95.7 vs 93.0 (3/3) | 97.3 vs 96.8 (3/3) | 98.7 vs 98.4 (2/3) | 33.1 vs 32.5 (1/3) | 39.5 vs 38.3 (3/3) | 45.5 vs 44.7 (2/3) |
| MSAR | 39.6 | 89.4 vs 89.5 (2/3) | 93.1 vs 94.5 (1/3) | 99.0 vs 99.0 (1/3) | 19.6 vs 18.6 (3/3) | 25.9 vs 25.3 (3/3) | 34.9 vs 34.7 (2/3) |
| SSDD | 33.6 | 92.6 vs 92.9 (2/3) | 94.7 vs 91.9 (3/3) | 97.1 vs 98.5 (0/3) | 35.6 vs 36.3 (1/3) | 39.4 vs 41.1 (0/3) | 50.0 vs 50.5 (1/3) |
| AIR_SARShip | 27.2 | 88.2 vs 85.7 (2/3) | 90.6 vs 96.7 (1/3) | 98.7 vs 98.7 (2/3) | 8.6 vs 8.2 (3/3) | 11.7 vs 10.8 (2/3) | 15.1 vs 13.1 (2/3) |
| SADD | 16.8 | 96.8 vs 97.3 (2/3) | 99.1 vs 98.6 (2/3) | 99.5 vs 99.5 (1/3) | 20.7 vs 22.1 (0/3) | 29.1 vs 29.4 (2/3) | 38.9 vs 37.6 (3/3) |
| SAR-AIRcraft | 13.5 | 97.7 vs 95.9 (3/3) | 99.9 vs 99.6 (2/3) | 99.9 vs 99.9 (1/3) | 23.0 vs 22.9 (2/3) | 25.3 vs 25.6 (1/3) | 31.3 vs 30.5 (3/3) |
| OGSOD | 6.6 | 83.6 vs 85.3 (1/3) | 92.4 vs 92.7 (2/3) | 96.8 vs 97.1 (1/3) | 3.6 vs 3.7 (1/3) | 7.4 vs 6.9 (3/3) | 12.7 vs 11.5 (3/3) |
| SIVED | 4.2 | 88.1 vs 80.8 (3/3) | 96.9 vs 96.6 (2/3) | 99.8 vs 99.3 (2/3) | 30.5 vs 28.9 (3/3) | 39.1 vs 37.4 (3/3) | 47.4 vs 46.3 (3/3) |

Spearman over the 9 sources, per-source drop vs per-source gain (SSL on SARDet-100K):

| Finder | Test | 1 % | 3 % | 10 % |
|---|---|---|---|---|
| brightness rule | chip test (share right) | +0.03 (p 0.93) | +0.08 (p 0.83) | -0.24 (p 0.53) |
| brightness rule | detection AP | -0.13 (p 0.73) | -0.27 (p 0.49) | -0.52 (p 0.15) |
| SARMAE | chip test (share right) | -0.20 (p 0.61) | +0.05 (p 0.90) | -0.03 (p 0.93) |
| SARMAE | detection AP | -0.02 (p 0.97) | +0.08 (p 0.83) | -0.48 (p 0.19) |
| DINOSAR map | chip test (share right) | -0.25 (p 0.52) | +0.40 (p 0.29) | +0.03 (p 0.93) |
| DINOSAR map | detection AP | -0.03 (p 0.93) | -0.25 (p 0.52) | -0.62 (p 0.08) |
