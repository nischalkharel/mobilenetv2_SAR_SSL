## ATRNet-STAR test, fine-tuned, by situation

Condition groups (size, background, band, polarization, look-down angle, viewing direction): 26 groups; vehicle types: 40.

### Breadth over the condition groups: in how many of the 26 groups is the finder higher in 3/3 repeats (and lower in 3/3)

| SSL pool | Finder | 1 %: 3/3 higher / 0/3 | 3 %: 3/3 higher / 0/3 | 10 %: 3/3 higher / 0/3 |
|---|---|---|---|---|
| SARDet-100K | brightness rule | 25 / 0 of 26 | 22 / 0 of 26 | 8 / 0 of 26 |
| SARDet-100K | SARMAE | 3 / 0 of 26 | 7 / 0 of 26 | 1 / 0 of 26 |
| SARDet-100K | DINOSAR map | 23 / 0 of 26 | 26 / 0 of 26 | 0 / 0 of 26 |
| FAIR-CSAR | brightness rule | 23 / 0 of 26 | 9 / 2 of 26 | 3 / 14 of 26 |
| FAIR-CSAR | SARMAE | 22 / 0 of 26 | 3 / 0 of 26 | 0 / 18 of 26 |
| FAIR-CSAR | DINOSAR map | 26 / 0 of 26 | 1 / 0 of 26 | 0 / 12 of 26 |
| ATRNet-STAR | brightness rule | 19 / 0 of 26 | 0 / 0 of 26 | 1 / 16 of 26 |
| ATRNet-STAR | SARMAE | 0 / 23 of 26 | 0 / 11 of 26 | 0 / 19 of 26 |
| ATRNet-STAR | DINOSAR map | 18 / 0 of 26 | 1 / 3 of 26 | 0 / 24 of 26 |

### Brightness rule vs random crops per condition group, all label amounts (score finder vs random, x/3)

| Situation | Group | Pictures | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|---|
| All test pictures | all | 29284 | 26.1 vs 23.3 (3/3) | 48.7 vs 46.6 (3/3) | 73.9 vs 73.5 (2/3) | 25.9 vs 24.1 (3/3) | 47.8 vs 47.4 (3/3) | 73.9 vs 74.4 (0/3) |
| Vehicle size (share of the chip) | small (up to 10 %) | 9780 | 20.1 vs 17.2 (3/3) | 39.0 vs 37.3 (3/3) | 65.8 vs 65.6 (2/3) | 20.2 vs 17.9 (3/3) | 37.7 vs 37.9 (0/3) | 65.6 vs 66.4 (1/3) |
| Vehicle size (share of the chip) | medium (10 to 17 %) | 9785 | 21.1 vs 18.9 (3/3) | 43.6 vs 41.3 (3/3) | 71.4 vs 70.9 (2/3) | 21.2 vs 19.2 (3/3) | 42.6 vs 42.4 (1/3) | 71.7 vs 72.3 (0/3) |
| Vehicle size (share of the chip) | large (over 17 %) | 9719 | 37.2 vs 33.7 (3/3) | 63.6 vs 61.1 (3/3) | 84.6 vs 84.1 (3/3) | 36.5 vs 35.3 (2/3) | 63.1 vs 61.9 (3/3) | 84.6 vs 84.6 (1/3) |
| Background scene | sandstone | 4581 | 22.4 vs 19.3 (3/3) | 41.6 vs 39.6 (3/3) | 64.0 vs 63.2 (3/3) | 21.8 vs 20.3 (3/3) | 40.6 vs 39.0 (3/3) | 63.9 vs 64.2 (1/3) |
| Background scene | factory | 9564 | 26.9 vs 23.9 (3/3) | 48.6 vs 46.9 (3/3) | 73.7 vs 73.9 (1/3) | 26.8 vs 24.3 (3/3) | 47.9 vs 48.2 (0/3) | 74.2 vs 74.9 (1/3) |
| Background scene | urban | 12665 | 27.1 vs 24.4 (3/3) | 51.8 vs 49.1 (3/3) | 78.0 vs 77.4 (3/3) | 27.0 vs 25.4 (3/3) | 50.7 vs 50.1 (3/3) | 77.9 vs 78.3 (0/3) |
| Background scene | bare_soil | 1256 | 29.2 vs 25.9 (3/3) | 53.1 vs 52.9 (2/3) | 78.6 vs 77.9 (2/3) | 28.8 vs 28.3 (2/3) | 53.0 vs 52.6 (1/3) | 77.4 vs 79.9 (0/3) |
| Background scene | woodland | 1218 | 20.3 vs 19.0 (2/3) | 39.4 vs 37.7 (2/3) | 64.4 vs 63.1 (2/3) | 21.0 vs 18.6 (3/3) | 38.6 vs 38.9 (1/3) | 64.3 vs 63.4 (3/3) |
| Radar band | KU | 8234 | 25.6 vs 23.1 (3/3) | 47.7 vs 45.8 (3/3) | 72.4 vs 71.8 (3/3) | 25.6 vs 23.5 (3/3) | 47.1 vs 46.7 (2/3) | 72.6 vs 73.0 (0/3) |
| Radar band | X | 21050 | 26.3 vs 23.3 (3/3) | 49.1 vs 46.9 (3/3) | 74.5 vs 74.1 (1/3) | 26.1 vs 24.3 (3/3) | 48.0 vs 47.6 (3/3) | 74.5 vs 75.0 (0/3) |
| Polarization | HH | 7260 | 25.6 vs 22.7 (3/3) | 47.3 vs 45.1 (3/3) | 72.5 vs 72.7 (2/3) | 25.5 vs 23.6 (3/3) | 46.3 vs 46.0 (2/3) | 72.8 vs 73.8 (0/3) |
| Polarization | HV | 7370 | 26.8 vs 23.8 (3/3) | 49.8 vs 47.7 (3/3) | 75.3 vs 74.6 (3/3) | 26.7 vs 24.6 (3/3) | 49.3 vs 48.6 (3/3) | 75.5 vs 75.3 (3/3) |
| Polarization | VH | 7303 | 26.7 vs 24.1 (3/3) | 51.3 vs 48.7 (3/3) | 76.3 vs 75.7 (2/3) | 26.8 vs 25.3 (3/3) | 49.5 vs 49.1 (2/3) | 76.1 vs 76.9 (0/3) |
| Polarization | VV | 7351 | 25.3 vs 22.4 (3/3) | 46.5 vs 44.7 (3/3) | 71.5 vs 70.9 (2/3) | 24.7 vs 22.8 (3/3) | 46.0 vs 45.7 (2/3) | 71.4 vs 71.8 (1/3) |
| Look-down angle | 15 degrees | 6689 | 26.2 vs 23.4 (3/3) | 49.1 vs 47.2 (2/3) | 74.1 vs 73.5 (2/3) | 26.1 vs 24.2 (3/3) | 48.3 vs 48.0 (2/3) | 74.6 vs 74.4 (3/3) |
| Look-down angle | 30 degrees | 7493 | 31.0 vs 27.1 (3/3) | 56.3 vs 54.2 (3/3) | 79.9 vs 79.3 (3/3) | 30.7 vs 28.5 (3/3) | 55.6 vs 54.6 (2/3) | 79.9 vs 80.2 (0/3) |
| Look-down angle | 45 degrees | 7558 | 28.7 vs 25.5 (3/3) | 54.2 vs 51.1 (3/3) | 79.5 vs 79.2 (2/3) | 28.4 vs 26.3 (3/3) | 52.8 vs 52.6 (2/3) | 79.6 vs 80.6 (0/3) |
| Look-down angle | 60 degrees | 7544 | 18.7 vs 17.1 (3/3) | 35.4 vs 33.9 (3/3) | 62.2 vs 62.0 (2/3) | 18.6 vs 17.5 (3/3) | 34.5 vs 34.3 (1/3) | 61.8 vs 62.5 (0/3) |
| Viewing direction | 90-134 degrees | 3656 | 26.7 vs 23.9 (3/3) | 47.4 vs 45.7 (3/3) | 72.0 vs 71.3 (2/3) | 26.5 vs 25.7 (2/3) | 46.9 vs 46.1 (3/3) | 71.8 vs 72.5 (0/3) |
| Viewing direction | 135-179 degrees | 3869 | 25.7 vs 23.4 (3/3) | 48.5 vs 47.0 (3/3) | 76.0 vs 76.1 (1/3) | 25.7 vs 23.5 (3/3) | 47.8 vs 47.0 (3/3) | 76.5 vs 76.4 (2/3) |
| Viewing direction | 180-224 degrees | 3684 | 23.8 vs 21.6 (3/3) | 45.5 vs 43.3 (3/3) | 71.5 vs 71.1 (1/3) | 23.9 vs 21.5 (3/3) | 44.2 vs 43.7 (3/3) | 70.9 vs 71.7 (0/3) |
| Viewing direction | 270-314 degrees | 3463 | 25.3 vs 22.3 (3/3) | 46.7 vs 44.3 (3/3) | 70.1 vs 69.7 (2/3) | 25.2 vs 23.7 (3/3) | 46.7 vs 46.3 (2/3) | 70.3 vs 70.6 (1/3) |
| Viewing direction | 315-359 degrees | 3754 | 26.0 vs 23.3 (3/3) | 51.3 vs 49.4 (3/3) | 76.4 vs 75.6 (2/3) | 26.3 vs 23.8 (3/3) | 50.5 vs 49.7 (3/3) | 76.7 vs 77.1 (1/3) |
| Viewing direction | 45-89 degrees | 3678 | 29.2 vs 26.0 (3/3) | 52.4 vs 50.0 (2/3) | 77.2 vs 76.5 (3/3) | 28.9 vs 26.5 (3/3) | 50.3 vs 50.9 (1/3) | 77.0 vs 77.9 (0/3) |
| Viewing direction | 225-269 degrees | 3465 | 27.5 vs 24.0 (3/3) | 50.0 vs 47.7 (3/3) | 75.4 vs 75.3 (2/3) | 26.6 vs 25.3 (3/3) | 49.6 vs 49.2 (2/3) | 76.2 vs 76.3 (2/3) |
| Viewing direction | 0-44 degrees | 3715 | 24.8 vs 21.7 (3/3) | 47.7 vs 45.0 (3/3) | 72.4 vs 71.9 (3/3) | 24.6 vs 23.0 (3/3) | 46.1 vs 46.1 (2/3) | 72.0 vs 72.9 (0/3) |

### Range of the brightness-rule gain over the condition groups (raw mean difference, points)

| SSL pool | Label amount | smallest gain (group) | largest gain (group) | overall |
|---|---|---|---|---|
| SARDet-100K | 1 % | +1.3 (Background scene: woodland) | +3.9 (Look-down angle: 30 degrees) | 26.1 vs 23.3 (3/3) |
| SARDet-100K | 3 % | +0.2 (Background scene: bare_soil) | +3.2 (Look-down angle: 45 degrees) | 48.7 vs 46.6 (3/3) |
| SARDet-100K | 10 % | -0.2 (Background scene: factory) | +1.4 (Background scene: woodland) | 73.9 vs 73.5 (2/3) |
| FAIR-CSAR | 1 % | +0.5 (Background scene: bare_soil) | +2.5 (Background scene: factory) | 25.9 vs 24.1 (3/3) |
| FAIR-CSAR | 3 % | -0.6 (Viewing direction: 45-89 degrees) | +1.6 (Background scene: sandstone) | 47.8 vs 47.4 (3/3) |
| FAIR-CSAR | 10 % | -2.5 (Background scene: bare_soil) | +0.9 (Background scene: woodland) | 73.9 vs 74.4 (0/3) |
| ATRNet-STAR | 1 % | +0.1 (Viewing direction: 225-269 degrees) | +3.0 (Background scene: bare_soil) | 35.7 vs 34.7 (3/3) |
| ATRNet-STAR | 3 % | -0.9 (Background scene: factory) | +1.5 (Background scene: woodland) | 56.5 vs 56.7 (1/3) |
| ATRNet-STAR | 10 % | -1.8 (Background scene: woodland) | +0.3 (Viewing direction: 45-89 degrees) | 77.4 vs 77.8 (0/3) |

### Vehicle types: strict bar for the brightness rule (fine-tuned)


**brightness rule vs random crops**

- 1 % labels: 3/3 higher in 10 of 40 types (SSL on SARDet-100K) and 12 of 40 (SSL on FAIR-CSAR); 0/3 in 1 and 2; mean gain above zero in 34 and 33 of 40. 3/3 higher in BOTH scene pools: 3 (Chevrolet_Blazer_1998, Dongfeng_Tianjin_KR230, FAW_Jiabao_T51); 0/3 in BOTH: 0 (none).
- 3 % labels: 3/3 higher in 15 of 40 types (SSL on SARDet-100K) and 4 of 40 (SSL on FAIR-CSAR); 0/3 in 1 and 3; mean gain above zero in 33 and 22 of 40. 3/3 higher in BOTH scene pools: 1 (Changfeng_Cheetah_CFA6473C); 0/3 in BOTH: 0 (none).
- 10 % labels: 3/3 higher in 8 of 40 types (SSL on SARDet-100K) and 3 of 40 (SSL on FAIR-CSAR); 0/3 in 4 and 8; mean gain above zero in 25 and 22 of 40. 3/3 higher in BOTH scene pools: 0 (none); 0/3 in BOTH: 0 (none).

**DINOSAR map vs random crops**

- 1 % labels: 3/3 higher in 15 of 40 types (SSL on SARDet-100K) and 16 of 40 (SSL on FAIR-CSAR); 0/3 in 3 and 0; mean gain above zero in 28 and 37 of 40. 3/3 higher in BOTH scene pools: 8 (Chery_Arrizo 5, Dongfeng_Tianjin_KR230, FAW_Jiabao_T51, Huanghai_N1, Hyundai_HLF25_II, SDLG_ZL40F, SHACMAN_DeLong_M3000, WAW_Aochi_Hongrui); 0/3 in BOTH: 0 (none).
- 3 % labels: 3/3 higher in 19 of 40 types (SSL on SARDet-100K) and 7 of 40 (SSL on FAIR-CSAR); 0/3 in 0 and 3; mean gain above zero in 33 and 20 of 40. 3/3 higher in BOTH scene pools: 3 (JINBEI_SY5033XJH, SDLG_ZL40F, SHACMAN_DeLong_M3000); 0/3 in BOTH: 0 (none).
- 10 % labels: 3/3 higher in 4 of 40 types (SSL on SARDet-100K) and 3 of 40 (SSL on FAIR-CSAR); 0/3 in 3 and 7; mean gain above zero in 19 and 17 of 40. 3/3 higher in BOTH scene pools: 1 (Great_Wall_poer); 0/3 in BOTH: 0 (none).

**SARMAE vs random crops**

- 1 % labels: 3/3 higher in 4 of 40 types (SSL on SARDet-100K) and 7 of 40 (SSL on FAIR-CSAR); 0/3 in 6 and 4; mean gain above zero in 18 and 34 of 40. 3/3 higher in BOTH scene pools: 2 (Chevrolet_Blazer_1998, Hyundai_HLF25_II); 0/3 in BOTH: 2 (Dongfeng_Duolika, Yutong_ZK6120HY1).
- 3 % labels: 3/3 higher in 10 of 40 types (SSL on SARDet-100K) and 5 of 40 (SSL on FAIR-CSAR); 0/3 in 4 and 5; mean gain above zero in 25 and 28 of 40. 3/3 higher in BOTH scene pools: 0 (none); 0/3 in BOTH: 0 (none).
- 10 % labels: 3/3 higher in 3 of 40 types (SSL on SARDet-100K) and 3 of 40 (SSL on FAIR-CSAR); 0/3 in 3 and 10; mean gain above zero in 16 and 17 of 40. 3/3 higher in BOTH scene pools: 0 (none); 0/3 in BOTH: 1 (Hawtai_EV160B).

### Vehicle types that pass the bar for the brightness rule at more than one label amount in both scene pools

(end of list)

### Per-type table, brightness rule vs random crops, 1 % and 3 % labels, with the mean vehicle box area

| Vehicle type | test pictures | mean box area (% of chip) | SSL on SARDet-100K, 1 % | SSL on FAIR-CSAR, 1 % | SSL on SARDet-100K, 3 % | SSL on FAIR-CSAR, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|---|
| SHACMAN_DeLong_X3000 | 634 | 73.6 | 88.6 vs 86.0 (2/3) | 83.4 vs 86.2 (0/3) | 93.7 vs 94.4 (0/3) | 93.9 vs 93.9 (2/3) | 97.5 vs 97.3 (2/3) | 97.1 vs 97.4 (2/3) |
| SHACMAN_DeLong_M3000 | 550 | 70.0 | 26.3 vs 23.2 (2/3) | 29.0 vs 26.5 (3/3) | 70.4 vs 65.2 (2/3) | 70.3 vs 65.8 (2/3) | 91.7 vs 92.8 (0/3) | 92.0 vs 91.9 (2/3) |
| Yutong_ZK6120HY1 | 708 | 45.9 | 44.0 vs 41.3 (2/3) | 47.0 vs 52.0 (1/3) | 75.2 vs 70.1 (3/3) | 77.3 vs 75.1 (2/3) | 91.7 vs 90.5 (2/3) | 91.2 vs 92.6 (0/3) |
| CNHTC_HOWO | 711 | 34.0 | 34.0 vs 28.9 (2/3) | 31.3 vs 29.7 (1/3) | 67.2 vs 65.7 (2/3) | 69.5 vs 63.5 (3/3) | 84.0 vs 86.5 (0/3) | 86.0 vs 85.1 (2/3) |
| FAW_J6P | 655 | 33.3 | 30.1 vs 23.5 (3/3) | 24.7 vs 23.4 (2/3) | 60.8 vs 59.7 (2/3) | 59.9 vs 54.7 (3/3) | 87.2 vs 85.1 (2/3) | 86.3 vs 85.0 (3/3) |
| Dongfeng_Tianjin_KR230 | 682 | 32.3 | 65.0 vs 54.8 (3/3) | 65.2 vs 58.0 (3/3) | 86.7 vs 82.3 (3/3) | 84.6 vs 85.7 (0/3) | 93.4 vs 92.4 (2/3) | 93.5 vs 93.4 (1/3) |
| Dongfeng_Tianjin_DFH2200B | 664 | 24.8 | 43.0 vs 38.4 (2/3) | 37.8 vs 39.7 (1/3) | 72.3 vs 68.7 (3/3) | 71.1 vs 68.9 (2/3) | 87.6 vs 86.1 (3/3) | 88.3 vs 87.9 (2/3) |
| Dongfeng_Duolika | 620 | 21.5 | 25.0 vs 27.3 (1/3) | 26.3 vs 24.9 (2/3) | 52.9 vs 51.1 (2/3) | 54.5 vs 53.4 (1/3) | 85.9 vs 83.5 (3/3) | 85.3 vs 85.5 (1/3) |
| Lveco_Proud_2009 | 848 | 19.8 | 23.3 vs 22.4 (2/3) | 22.3 vs 22.8 (1/3) | 49.1 vs 50.0 (2/3) | 48.4 vs 47.5 (1/3) | 75.4 vs 74.6 (2/3) | 73.2 vs 74.7 (0/3) |
| Dongfeng_EQ6608LTV | 1039 | 19.0 | 34.4 vs 32.9 (1/3) | 34.7 vs 32.5 (2/3) | 57.8 vs 54.3 (3/3) | 56.7 vs 57.7 (1/3) | 80.7 vs 80.8 (1/3) | 81.1 vs 78.9 (2/3) |
| SDLG_ZL40F | 981 | 18.3 | 44.6 vs 36.4 (3/3) | 42.8 vs 42.3 (2/3) | 66.7 vs 63.5 (3/3) | 65.8 vs 65.5 (1/3) | 84.7 vs 85.2 (2/3) | 86.0 vs 84.6 (2/3) |
| Changlin_8228-5 | 658 | 18.1 | 28.7 vs 26.4 (2/3) | 25.0 vs 23.3 (2/3) | 54.6 vs 51.4 (3/3) | 51.1 vs 50.1 (2/3) | 80.1 vs 76.5 (3/3) | 79.5 vs 79.0 (2/3) |
| WAW_Aochi_Hongrui | 945 | 17.9 | 26.6 vs 21.0 (3/3) | 24.3 vs 22.5 (2/3) | 52.5 vs 49.5 (2/3) | 51.6 vs 49.6 (2/3) | 80.8 vs 79.4 (2/3) | 80.2 vs 82.1 (1/3) |
| WAW_Aochi_1800 | 624 | 17.5 | 29.2 vs 23.3 (3/3) | 28.8 vs 25.3 (2/3) | 61.1 vs 54.6 (3/3) | 57.5 vs 55.9 (2/3) | 82.3 vs 82.2 (1/3) | 80.2 vs 79.7 (2/3) |
| Yangzi_YZK6590XCA | 680 | 16.4 | 26.5 vs 21.1 (3/3) | 22.5 vs 21.3 (2/3) | 48.3 vs 45.6 (2/3) | 48.2 vs 50.3 (1/3) | 73.5 vs 75.1 (0/3) | 76.3 vs 76.4 (1/3) |
| Foton_BJ1045V9JB5-54 | 717 | 14.8 | 35.4 vs 37.6 (1/3) | 40.0 vs 36.0 (3/3) | 54.9 vs 54.8 (2/3) | 53.7 vs 53.9 (1/3) | 81.0 vs 79.6 (2/3) | 83.3 vs 81.7 (2/3) |
| JAC_Junling | 822 | 14.5 | 18.3 vs 18.2 (1/3) | 20.6 vs 19.0 (3/3) | 45.5 vs 44.2 (3/3) | 45.5 vs 46.1 (2/3) | 74.9 vs 73.1 (1/3) | 73.8 vs 77.3 (0/3) |
| MAXUS_V80 | 695 | 14.2 | 23.2 vs 22.1 (2/3) | 28.3 vs 21.9 (3/3) | 44.7 vs 43.6 (2/3) | 44.3 vs 43.1 (1/3) | 76.0 vs 74.2 (3/3) | 75.6 vs 75.5 (2/3) |
| Great_Wall_poer | 818 | 13.9 | 20.5 vs 16.5 (2/3) | 24.2 vs 19.4 (3/3) | 50.3 vs 50.7 (1/3) | 50.7 vs 51.4 (1/3) | 77.8 vs 76.4 (3/3) | 79.2 vs 77.8 (2/3) |
| JINBEI_SY5033XJH | 873 | 12.7 | 21.4 vs 19.1 (2/3) | 23.9 vs 18.9 (3/3) | 45.9 vs 44.0 (2/3) | 47.2 vs 45.2 (2/3) | 74.7 vs 71.4 (2/3) | 76.5 vs 74.2 (2/3) |
| Huanghai_N1 | 622 | 11.6 | 16.1 vs 14.6 (2/3) | 16.7 vs 13.8 (3/3) | 46.5 vs 39.4 (3/3) | 42.3 vs 44.5 (1/3) | 78.1 vs 76.9 (3/3) | 77.8 vs 77.4 (1/3) |
| Buick_GL8 | 787 | 11.5 | 20.4 vs 18.8 (2/3) | 19.7 vs 18.8 (2/3) | 41.7 vs 42.4 (2/3) | 42.8 vs 42.8 (2/3) | 69.6 vs 70.7 (2/3) | 70.1 vs 69.7 (1/3) |
| Dongfeng_Forthing_Lingzhi | 916 | 11.3 | 14.0 vs 14.3 (2/3) | 15.7 vs 15.8 (1/3) | 36.4 vs 34.9 (2/3) | 35.4 vs 37.1 (0/3) | 65.2 vs 63.6 (1/3) | 65.6 vs 65.2 (1/3) |
| FAW_Jiabao_T51 | 666 | 11.1 | 25.5 vs 21.5 (3/3) | 26.3 vs 19.3 (3/3) | 47.6 vs 42.4 (3/3) | 43.5 vs 43.2 (1/3) | 76.1 vs 74.5 (2/3) | 75.0 vs 74.4 (3/3) |
| Changfeng_Cheetah_CFA6473C | 464 | 11.1 | 8.3 vs 8.0 (1/3) | 8.8 vs 6.8 (2/3) | 28.1 vs 24.1 (3/3) | 27.7 vs 25.9 (3/3) | 61.7 vs 62.7 (1/3) | 63.0 vs 64.9 (1/3) |
| Chang'an_Starlight_4500 | 777 | 10.6 | 13.6 vs 11.2 (2/3) | 14.5 vs 12.8 (3/3) | 33.9 vs 32.0 (3/3) | 30.5 vs 31.1 (1/3) | 67.0 vs 67.0 (2/3) | 71.0 vs 69.3 (2/3) |
| Chang'an_CS75_Plus | 977 | 10.2 | 15.7 vs 17.3 (1/3) | 14.6 vs 17.6 (0/3) | 34.6 vs 35.5 (1/3) | 37.4 vs 39.5 (1/3) | 63.8 vs 62.5 (2/3) | 62.5 vs 64.7 (0/3) |
| Chevrolet_Blazer_1998 | 554 | 9.9 | 15.8 vs 11.1 (3/3) | 18.8 vs 15.0 (3/3) | 34.1 vs 30.4 (2/3) | 30.2 vs 31.9 (1/3) | 62.0 vs 62.3 (2/3) | 63.3 vs 62.5 (2/3) |
| Wuling_Rongguang_V | 662 | 9.9 | 11.6 vs 11.3 (2/3) | 11.4 vs 10.6 (1/3) | 26.6 vs 22.6 (3/3) | 23.6 vs 24.2 (2/3) | 53.3 vs 50.9 (3/3) | 53.3 vs 54.5 (2/3) |
| Hongqi_h5 | 623 | 9.8 | 7.7 vs 5.9 (2/3) | 8.7 vs 8.3 (1/3) | 21.6 vs 20.7 (2/3) | 21.3 vs 19.7 (3/3) | 51.6 vs 52.9 (1/3) | 48.6 vs 53.2 (0/3) |
| Hongqi_CA7180A3E | 750 | 9.7 | 26.0 vs 19.6 (3/3) | 23.6 vs 22.8 (2/3) | 43.2 vs 39.4 (2/3) | 41.1 vs 42.4 (0/3) | 72.6 vs 70.3 (2/3) | 71.1 vs 70.9 (2/3) |
| Mitsubishi_Outlander_2003 | 785 | 9.5 | 18.4 vs 14.3 (2/3) | 14.7 vs 14.2 (1/3) | 31.3 vs 27.9 (3/3) | 30.7 vs 33.8 (1/3) | 62.5 vs 65.1 (1/3) | 61.9 vs 67.2 (0/3) |
| Lincoln_MKC | 638 | 9.5 | 19.6 vs 18.2 (2/3) | 19.6 vs 16.8 (2/3) | 48.9 vs 47.4 (2/3) | 44.9 vs 45.9 (1/3) | 70.8 vs 70.7 (2/3) | 71.6 vs 70.8 (2/3) |
| Jeep_Patriot | 667 | 9.4 | 7.5 vs 9.0 (1/3) | 10.2 vs 8.8 (1/3) | 19.8 vs 18.1 (2/3) | 18.9 vs 19.8 (1/3) | 44.8 vs 49.0 (0/3) | 46.7 vs 48.5 (1/3) |
| Great_Wall_Voleex_C50 | 974 | 9.1 | 17.9 vs 15.9 (2/3) | 17.7 vs 17.7 (2/3) | 38.8 vs 36.7 (2/3) | 36.5 vs 34.2 (2/3) | 62.5 vs 66.3 (1/3) | 63.6 vs 69.1 (0/3) |
| Buick_Excelle_GT | 609 | 9.0 | 13.2 vs 12.7 (2/3) | 14.5 vs 11.0 (3/3) | 28.5 vs 26.5 (2/3) | 27.8 vs 24.8 (2/3) | 61.3 vs 61.0 (2/3) | 56.5 vs 59.6 (1/3) |
| Chery_Arrizo 5 | 660 | 9.0 | 11.3 vs 11.0 (2/3) | 12.7 vs 11.3 (2/3) | 21.4 vs 23.3 (1/3) | 21.4 vs 21.7 (1/3) | 48.8 vs 48.8 (2/3) | 49.8 vs 47.1 (3/3) |
| Hawtai_EV160B | 790 | 7.6 | 19.9 vs 14.0 (2/3) | 13.7 vs 13.2 (2/3) | 34.3 vs 34.7 (1/3) | 36.5 vs 35.5 (2/3) | 65.2 vs 64.0 (2/3) | 63.2 vs 64.1 (1/3) |
| Chery_qq3 | 744 | 7.4 | 15.1 vs 16.0 (0/3) | 17.6 vs 16.3 (1/3) | 40.2 vs 38.3 (2/3) | 35.6 vs 36.2 (1/3) | 67.6 vs 66.6 (3/3) | 66.8 vs 70.1 (2/3) |
| Hyundai_HLF25_II | 695 | 6.0 | 59.3 vs 45.1 (3/3) | 57.4 vs 44.6 (2/3) | 82.3 vs 79.8 (3/3) | 79.6 vs 79.4 (2/3) | 91.3 vs 91.4 (1/3) | 90.9 vs 91.8 (0/3) |

### Is the per-type gain a property of the type? Spearman over the 40 types (raw mean gain of the brightness rule)

| Compared | 1 % | 3 % | 10 % |
|---|---|---|---|
| gain with SSL on SARDet-100K vs gain with SSL on FAIR-CSAR | +0.12 (p 0.458) | +0.00 (p 0.992) | +0.17 (p 0.291) |
| gain, brightness rule vs gain, DINOSAR map (SSL on SARDet-100K) | +0.59 (p 0.000) | +0.52 (p 0.001) | +0.51 (p 0.001) |
| gain, brightness rule vs gain, DINOSAR map (SSL on FAIR-CSAR) | +0.33 (p 0.037) | +0.61 (p 0.000) | +0.73 (p 0.000) |
| gain (SSL on SARDet-100K) vs mean box area of the type | +0.22 (p 0.168) | +0.14 (p 0.376) | +0.18 (p 0.266) |
| gain (SSL on FAIR-CSAR) vs mean box area of the type | -0.06 (p 0.715) | +0.31 (p 0.051) | +0.27 (p 0.092) |
| gain (SSL on SARDet-100K) vs the type's random-crop score | +0.39 (p 0.014) | +0.13 (p 0.438) | +0.11 (p 0.511) |
| gain (SSL on FAIR-CSAR) vs the type's random-crop score | +0.06 (p 0.721) | +0.22 (p 0.177) | +0.22 (p 0.179) |
| gain (SSL on ATRNet-STAR) vs gain (SSL on SARDet-100K) | +0.22 (p 0.178) | +0.06 (p 0.694) | -0.13 (p 0.439) |

### How concentrated is the 1 % gain? (brightness rule, correct test pictures gained per type, mean of 3 repeats)

- SSL on SARDet-100K, 1 % labels: net +839 pictures of 29,284 (+2.86 points); types with a gain add +904, types with a loss -65; top 5 gainers (Hyundai_HLF25_II +99, SDLG_ZL40F +81, Dongfeng_Tianjin_KR230 +70, WAW_Aochi_Hongrui +53, Hongqi_CA7180A3E +48) give +350; top 5 losers: Chery_qq3 -7, Jeep_Patriot -11, Dongfeng_Duolika -14, Foton_BJ1045V9JB5-54 -16, Chang'an_CS75_Plus -16.
- SSL on SARDet-100K, 3 % labels: net +634 pictures of 29,284 (+2.17 points); types with a gain add +680, types with a loss -45; top 5 gainers (Huanghai_N1 +44, WAW_Aochi_1800 +40, Yutong_ZK6120HY1 +37, Dongfeng_EQ6608LTV +37, FAW_Jiabao_T51 +34) give +191; top 5 losers: SHACMAN_DeLong_X3000 -5, Buick_GL8 -5, Lveco_Proud_2009 -8, Chang'an_CS75_Plus -9, Chery_Arrizo 5 -13.
- SSL on FAIR-CSAR, 1 % labels: net +538 pictures of 29,284 (+1.84 points); types with a gain add +638, types with a loss -100; top 5 gainers (Hyundai_HLF25_II +89, Dongfeng_Tianjin_KR230 +50, FAW_Jiabao_T51 +47, MAXUS_V80 +45, JINBEI_SY5033XJH +43) give +273; top 5 losers: Lveco_Proud_2009 -4, Dongfeng_Tianjin_DFH2200B -12, SHACMAN_DeLong_X3000 -18, Chang'an_CS75_Plus -29, Yutong_ZK6120HY1 -36.
- SSL on FAIR-CSAR, 3 % labels: net +117 pictures of 29,284 (+0.40 points); types with a gain add +280, types with a loss -163; top 5 gainers (CNHTC_HOWO +42, FAW_J6P +34, SHACMAN_DeLong_M3000 +25, Great_Wall_Voleex_C50 +23, WAW_Aochi_Hongrui +18) give +142; top 5 losers: Huanghai_N1 -13, Yangzi_YZK6590XCA -14, Dongfeng_Forthing_Lingzhi -15, Chang'an_CS75_Plus -20, Mitsubishi_Outlander_2003 -24.

### Types grouped by mean box area (thirds of the 40 types), brightness rule gain, unweighted mean over types (points)

| Group | mean box area range | SSL on SARDet-100K, 1 % | SSL on SARDet-100K, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 1 % | SSL on FAIR-CSAR, 3 % | SSL on FAIR-CSAR, 10 % |
|---|---|---|---|---|---|---|---|
| 13 smallest types | 6.0 to 9.9 | +3.0 (11/13 types up) | +1.9 (11/13 types up) | -0.4 (6/13 types up) | +2.3 (12/13 types up) | -0.1 (5/13 types up) | -1.7 (4/13 types up) |
| 14 middle types | 10.2 to 17.5 | +1.7 (11/14 types up) | +2.2 (11/14 types up) | +0.8 (10/14 types up) | +2.7 (12/14 types up) | -0.2 (6/14 types up) | +0.1 (10/14 types up) |
| 13 largest types | 17.9 to 73.6 | +3.9 (12/13 types up) | +2.6 (11/13 types up) | +0.7 (9/13 types up) | +0.8 (9/13 types up) | +1.8 (11/13 types up) | +0.1 (8/13 types up) |
