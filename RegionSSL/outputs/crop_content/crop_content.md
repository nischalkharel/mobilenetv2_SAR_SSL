# Crop content on the SARDet-100K SSL pool (94,034 scenes, seed 0, epoch 0)

Images with no annotated object: 0; objects per image mean 2.10 (median 1). Object longest side in the 512-px frame, 5 / 25 / 50 / 75 / 95 %: 14 / 33 / 58 / 87 / 154 px.

## All scenes

| crops | object in the middle | whole object, off-center | part of an object only | bright structure, no labeled object | plain background | window side px, median (5-95 %) | crops |
|---|---|---|---|---|---|---|---|
| plain DINO crops, global | 4.5 % | 27.3 % | 14.1 % | 26.6 % | 27.5 % | 233 (175-291) | 188,068 |
| plain DINO crops, local | 4.2 % | 4.0 % | 9.0 % | 20.1 % | 62.7 % | 100 (75-125) | 752,272 |
| plain DINO crops, all | 4.2 % | 8.7 % | 10.0 % | 21.4 % | 55.7 % | 107 (75-265) | 940,340 |
| brightness-rule object windows, closeup | 27.5 % | 8.9 % | 8.2 % | 20.7 % | 34.7 % | 43 (32-278) | 1,128,408 |
| brightness-rule object windows, wide | 26.4 % | 23.0 % | 4.1 % | 19.3 % | 27.2 % | 104 (48-512) | 564,204 |
| brightness-rule object windows, all | 27.1 % | 13.6 % | 6.8 % | 20.2 % | 32.2 % | 56 (32-380) | 1,692,612 |
| random windows, same sizes, closeup | 4.0 % | 8.0 % | 5.8 % | 11.9 % | 70.3 % | 40 (32-340) | 1,128,408 |
| random windows, same sizes, wide | 4.1 % | 22.6 % | 6.6 % | 14.5 % | 52.2 % | 96 (48-512) | 564,204 |
| random windows, same sizes, all | 4.0 % | 12.8 % | 6.1 % | 12.7 % | 64.3 % | 54 (32-477) | 1,692,612 |

## Sea sources (Shipdataset, HRSID, SSDD, AIR_SARShip)

| crops | object in the middle | whole object, off-center | part of an object only | bright structure, no labeled object | plain background | window side px, median (5-95 %) | crops |
|---|---|---|---|---|---|---|---|
| plain DINO crops, global | 2.8 % | 25.9 % | 14.0 % | 14.3 % | 43.0 % | 233 (175-291) | 73,996 |
| plain DINO crops, local | 2.6 % | 3.3 % | 8.3 % | 8.0 % | 77.8 % | 100 (75-125) | 295,984 |
| plain DINO crops, all | 2.6 % | 7.9 % | 9.4 % | 9.2 % | 70.8 % | 107 (75-266) | 369,980 |
| brightness-rule object windows, closeup | 46.8 % | 10.2 % | 10.9 % | 10.7 % | 21.5 % | 51 (32-191) | 443,976 |
| brightness-rule object windows, wide | 44.4 % | 25.6 % | 2.1 % | 9.6 % | 18.2 % | 125 (48-440) | 221,988 |
| brightness-rule object windows, all | 46.0 % | 15.3 % | 8.0 % | 10.3 % | 20.4 % | 64 (32-297) | 665,964 |
| random windows, same sizes, closeup | 2.5 % | 7.6 % | 5.5 % | 5.2 % | 79.3 % | 40 (32-339) | 443,976 |
| random windows, same sizes, wide | 2.5 % | 22.5 % | 6.2 % | 6.4 % | 62.4 % | 96 (48-512) | 221,988 |
| random windows, same sizes, all | 2.5 % | 12.6 % | 5.7 % | 5.6 % | 73.7 % | 55 (32-475) | 665,964 |

## Land sources (MSAR, OGSOD, SAR-AIRcraft, SIVED, SADD)

| crops | object in the middle | whole object, off-center | part of an object only | bright structure, no labeled object | plain background | window side px, median (5-95 %) | crops |
|---|---|---|---|---|---|---|---|
| plain DINO crops, global | 5.6 % | 28.2 % | 14.1 % | 34.6 % | 17.4 % | 233 (175-291) | 114,072 |
| plain DINO crops, local | 5.2 % | 4.5 % | 9.5 % | 27.9 % | 52.9 % | 100 (75-125) | 456,288 |
| plain DINO crops, all | 5.3 % | 9.2 % | 10.4 % | 29.3 % | 45.8 % | 107 (75-265) | 570,360 |
| brightness-rule object windows, closeup | 15.0 % | 8.1 % | 6.5 % | 27.2 % | 43.3 % | 37 (32-310) | 684,432 |
| brightness-rule object windows, wide | 14.7 % | 21.4 % | 5.4 % | 25.5 % | 33.0 % | 88 (48-512) | 342,216 |
| brightness-rule object windows, all | 14.9 % | 12.5 % | 6.1 % | 26.6 % | 39.9 % | 50 (32-431) | 1,026,648 |
| random windows, same sizes, closeup | 5.0 % | 8.2 % | 6.1 % | 16.2 % | 64.5 % | 39 (32-341) | 684,432 |
| random windows, same sizes, wide | 5.2 % | 22.7 % | 6.9 % | 19.7 % | 45.6 % | 96 (48-512) | 342,216 |
| random windows, same sizes, all | 5.0 % | 13.0 % | 6.3 % | 17.4 % | 58.2 % | 54 (32-477) | 1,026,648 |
