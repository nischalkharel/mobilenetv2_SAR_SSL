# Spots and crops, pool sardet (94,034 pictures, seed 0 = split 1, epoch 0)

Written 2026-12-02T14:10:03 by CropPlacement/measure.py. Labeled boxes read only here. Pictures without a labeled object: 0.

## all (94,034 pictures)

Spots:

| finder | pictures with 0 / 1 / 2 / 3 / 4 / 5 spots | spots on a labeled object | labeled objects with a spot |
|---|---|---|---|
| brightness rule | 10,448 / 38,027 / 11,265 / 6,614 / 4,310 / 23,370 | 41.8 % | 43.3 % |
| SARMAE attention | 18 / 3,922 / 3,223 / 2,879 / 3,210 / 80,782 | 19.1 % | 38.0 % |
| DINOSAR map | 12,834 / 52,182 / 13,791 / 5,680 / 3,570 / 5,977 | 39.5 % | 27.6 % |

Crops (shares add to 100 %):

| row, crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | side px 5/50/95 % |
|---|---|---|---|---|---|---|
| S1_dino_sardet plain DINO (random placement), all | 4.5 % | 37.1 % | 12.8 % | 11.3 % | 34.2 % | 71 / 146 / 379 |
| S1_dino_sardet plain DINO (random placement), global | 4.8 % | 71.6 % | 9.8 % | 5.3 % | 8.4 % | 168 / 215 / 483 |
| S1_dino_sardet plain DINO (random placement), local | 4.5 % | 28.5 % | 13.5 % | 12.8 % | 40.7 % | 69 / 133 / 308 |
| S2_brightness_sardet brightness rule, all | 13.7 % | 61.4 % | 5.1 % | 13.7 % | 6.1 % | 71 / 146 / 379 |
| S2_brightness_sardet brightness rule, global | 6.5 % | 83.8 % | 3.3 % | 4.8 % | 1.6 % | 168 / 215 / 483 |
| S2_brightness_sardet brightness rule, local | 15.5 % | 55.8 % | 5.5 % | 15.9 % | 7.3 % | 69 / 133 / 308 |
| S3_sarmae_sardet SARMAE attention, all | 8.7 % | 47.7 % | 7.8 % | 12.6 % | 23.2 % | 72 / 146 / 379 |
| S3_sarmae_sardet SARMAE attention, global | 5.6 % | 75.4 % | 6.2 % | 5.7 % | 7.2 % | 168 / 215 / 483 |
| S3_sarmae_sardet SARMAE attention, local | 9.5 % | 40.7 % | 8.2 % | 14.3 % | 27.3 % | 69 / 133 / 308 |
| S4_dinosar_sardet DINOSAR map, all | 12.8 % | 62.6 % | 5.5 % | 12.1 % | 7.0 % | 71 / 146 / 379 |
| S4_dinosar_sardet DINOSAR map, global | 6.4 % | 84.4 % | 3.3 % | 4.3 % | 1.5 % | 168 / 215 / 483 |
| S4_dinosar_sardet DINOSAR map, local | 14.4 % | 57.2 % | 6.1 % | 14.0 % | 8.3 % | 69 / 133 / 308 |

## sea sources (36,998 pictures)

Spots:

| finder | pictures with 0 / 1 / 2 / 3 / 4 / 5 spots | spots on a labeled object | labeled objects with a spot |
|---|---|---|---|
| brightness rule | 1,771 / 24,208 / 5,004 / 2,290 / 1,196 / 2,529 | 71.5 % | 74.1 % |
| SARMAE attention | 10 / 2,956 / 2,239 / 1,838 / 1,924 / 28,031 | 22.4 % | 60.1 % |
| DINOSAR map | 3,478 / 27,432 / 3,916 / 1,010 / 452 / 710 | 67.3 % | 52.0 % |

Crops (shares add to 100 %):

| row, crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | side px 5/50/95 % |
|---|---|---|---|---|---|---|
| S1_dino_sardet plain DINO (random placement), all | 2.8 % | 35.8 % | 13.1 % | 4.0 % | 44.3 % | 70 / 141 / 431 |
| S1_dino_sardet plain DINO (random placement), global | 2.8 % | 71.5 % | 10.9 % | 3.0 % | 11.8 % | 167 / 211 / 651 |
| S1_dino_sardet plain DINO (random placement), local | 2.8 % | 26.9 % | 13.6 % | 4.3 % | 52.4 % | 68 / 128 / 391 |
| S2_brightness_sardet brightness rule, all | 16.8 % | 74.2 % | 2.0 % | 3.1 % | 3.9 % | 70 / 141 / 432 |
| S2_brightness_sardet brightness rule, global | 5.4 % | 91.2 % | 1.2 % | 1.2 % | 1.0 % | 167 / 210 / 648 |
| S2_brightness_sardet brightness rule, local | 19.7 % | 69.9 % | 2.2 % | 3.6 % | 4.6 % | 68 / 129 / 392 |
| S3_sarmae_sardet SARMAE attention, all | 8.7 % | 50.4 % | 6.6 % | 4.9 % | 29.4 % | 70 / 141 / 432 |
| S3_sarmae_sardet SARMAE attention, global | 3.9 % | 77.0 % | 6.2 % | 2.7 % | 10.2 % | 167 / 211 / 648 |
| S3_sarmae_sardet SARMAE attention, local | 9.9 % | 43.7 % | 6.7 % | 5.4 % | 34.2 % | 68 / 129 / 392 |
| S4_dinosar_sardet DINOSAR map, all | 15.6 % | 74.3 % | 2.7 % | 2.4 % | 5.0 % | 70 / 141 / 432 |
| S4_dinosar_sardet DINOSAR map, global | 5.2 % | 91.1 % | 1.5 % | 1.0 % | 1.1 % | 167 / 211 / 648 |
| S4_dinosar_sardet DINOSAR map, local | 18.2 % | 70.1 % | 2.9 % | 2.8 % | 5.9 % | 68 / 129 / 392 |

## land sources (57,036 pictures)

Spots:

| finder | pictures with 0 / 1 / 2 / 3 / 4 / 5 spots | spots on a labeled object | labeled objects with a spot |
|---|---|---|---|
| brightness rule | 8,677 / 13,819 / 6,261 / 4,324 / 3,114 / 20,841 | 30.6 % | 31.1 % |
| SARMAE attention | 8 / 966 / 984 / 1,041 / 1,286 / 52,751 | 17.2 % | 29.2 % |
| DINOSAR map | 9,356 / 24,750 / 9,875 / 4,670 / 3,118 / 5,267 | 27.1 % | 17.9 % |

Crops (shares add to 100 %):

| row, crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | side px 5/50/95 % |
|---|---|---|---|---|---|---|
| S1_dino_sardet plain DINO (random placement), all | 5.7 % | 38.0 % | 12.6 % | 16.0 % | 27.7 % | 72 / 149 / 347 |
| S1_dino_sardet plain DINO (random placement), global | 6.1 % | 71.7 % | 9.1 % | 6.9 % | 6.2 % | 168 / 218 / 455 |
| S1_dino_sardet plain DINO (random placement), local | 5.6 % | 29.5 % | 13.5 % | 18.3 % | 33.0 % | 70 / 137 / 298 |
| S2_brightness_sardet brightness rule, all | 11.6 % | 53.1 % | 7.1 % | 20.6 % | 7.6 % | 72 / 149 / 346 |
| S2_brightness_sardet brightness rule, global | 7.3 % | 78.9 % | 4.6 % | 7.1 % | 2.0 % | 168 / 218 / 456 |
| S2_brightness_sardet brightness rule, local | 12.7 % | 46.6 % | 7.7 % | 24.0 % | 9.0 % | 70 / 136 / 298 |
| S3_sarmae_sardet SARMAE attention, all | 8.7 % | 45.9 % | 8.6 % | 17.6 % | 19.3 % | 72 / 149 / 346 |
| S3_sarmae_sardet SARMAE attention, global | 6.7 % | 74.4 % | 6.1 % | 7.6 % | 5.3 % | 168 / 218 / 456 |
| S3_sarmae_sardet SARMAE attention, local | 9.2 % | 38.8 % | 9.2 % | 20.1 % | 22.8 % | 70 / 137 / 298 |
| S4_dinosar_sardet DINOSAR map, all | 11.0 % | 55.0 % | 7.4 % | 18.3 % | 8.2 % | 72 / 149 / 346 |
| S4_dinosar_sardet DINOSAR map, global | 7.2 % | 80.1 % | 4.5 % | 6.5 % | 1.7 % | 168 / 218 / 456 |
| S4_dinosar_sardet DINOSAR map, local | 11.9 % | 48.8 % | 8.1 % | 21.3 % | 9.9 % | 70 / 137 / 298 |

## Per source, all crops: middle / off-center / part / bright no object / background (%)

| source | pictures | S1_dino_sardet | S2_brightness_sardet | S3_sarmae_sardet | S4_dinosar_sardet |
|---|---|---|---|---|---|
| AIR_SARShip | 708 | 6 / 44 / 12 / 8 / 30 | 16 / 64 / 3 / 9 / 7 | 10 / 49 / 8 / 11 / 22 | 16 / 65 / 3 / 8 / 7 |
| HRSID | 3,640 | 1 / 45 / 6 / 8 / 40 | 4 / 92 / 0 / 3 / 1 | 2 / 64 / 3 / 8 / 23 | 4 / 92 / 0 / 3 / 1 |
| MSAR | 27,159 | 5 / 35 / 12 / 6 / 42 | 15 / 64 / 4 / 8 / 9 | 9 / 48 / 8 / 7 / 28 | 14 / 65 / 5 / 8 / 9 |
| OGSOD | 14,664 | 5 / 43 / 9 / 28 / 15 | 6 / 42 / 7 / 34 / 10 | 5 / 45 / 7 / 29 / 14 | 5 / 48 / 7 / 27 / 11 |
| SADD | 795 | 16 / 45 / 14 / 7 / 18 | 27 / 48 / 6 / 15 / 4 | 21 / 46 / 9 / 11 / 14 | 21 / 50 / 9 / 14 / 6 |
| SAR-AIRcraft | 13,581 | 7 / 37 / 18 / 24 / 14 | 10 / 42 / 13 / 32 / 3 | 11 / 41 / 13 / 27 / 8 | 11 / 42 / 13 / 31 / 3 |
| SIVED | 837 | 13 / 73 / 5 / 4 / 4 | 14 / 74 / 4 / 7 / 1 | 9 / 73 / 6 / 6 / 7 | 13 / 75 / 3 / 7 / 1 |
| SSDD | 916 | 4 / 50 / 10 / 5 / 30 | 19 / 75 / 2 / 4 / 1 | 10 / 62 / 6 / 6 / 16 | 19 / 75 / 2 / 2 / 2 |
| Shipdataset | 31,734 | 3 / 34 / 14 / 3 / 46 | 18 / 72 / 2 / 3 / 4 | 9 / 48 / 7 / 4 / 31 | 17 / 72 / 3 / 2 / 6 |
