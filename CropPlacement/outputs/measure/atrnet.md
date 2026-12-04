# Spots and crops, pool atrnet (65,387 pictures, seed 0 = split 1, epoch 0)

Written 2026-12-03T19:05:51 by CropPlacement/measure.py. Labeled boxes read only here. Pictures without a labeled object: 0.

## all (65,387 pictures)

Spots:

| finder | pictures with 0 / 1 / 2 / 3 / 4 / 5 spots | spots on a labeled object | labeled objects with a spot |
|---|---|---|---|
| brightness rule | 4,895 / 23,099 / 16,094 / 10,500 / 5,975 / 4,824 | 53.9 % | 79.4 % |
| SARMAE attention | 14,219 / 32,921 / 15,108 / 2,867 / 259 / 13 | 41.6 % | 44.3 % |
| DINOSAR map | 39,276 / 25,679 / 427 / 5 / 0 / 0 | 78.6 % | 31.9 % |

Crops (shares add to 100 %):

| row, crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | side px 5/50/95 % |
|---|---|---|---|---|---|---|
| V1_dino_atrnet plain DINO (random placement), all | 43.9 % | 19.3 % | 25.7 % | 1.1 % | 9.8 % | 34 / 66 / 111 |
| V1_dino_atrnet plain DINO (random placement), global | 58.1 % | 39.4 % | 2.4 % | 0.0 % | 0.1 % | 83 / 102 / 121 |
| V1_dino_atrnet plain DINO (random placement), local | 40.4 % | 14.3 % | 31.6 % | 1.4 % | 12.3 % | 33 / 61 / 79 |
| V2_brightness_atrnet brightness rule, all | 64.4 % | 13.9 % | 13.8 % | 4.9 % | 3.0 % | 34 / 66 / 111 |
| V2_brightness_atrnet brightness rule, global | 66.7 % | 30.5 % | 2.7 % | 0.1 % | 0.0 % | 83 / 102 / 121 |
| V2_brightness_atrnet brightness rule, local | 63.8 % | 9.7 % | 16.6 % | 6.1 % | 3.8 % | 33 / 61 / 79 |
| V3_sarmae_atrnet SARMAE attention, all | 51.9 % | 15.2 % | 20.0 % | 3.5 % | 9.3 % | 34 / 66 / 111 |
| V3_sarmae_atrnet SARMAE attention, global | 59.7 % | 35.8 % | 4.3 % | 0.1 % | 0.1 % | 83 / 102 / 121 |
| V3_sarmae_atrnet SARMAE attention, local | 49.9 % | 10.1 % | 24.0 % | 4.4 % | 11.6 % | 33 / 61 / 79 |
| V4_dinosar_atrnet DINOSAR map, all | 55.9 % | 17.3 % | 19.0 % | 2.6 % | 5.2 % | 34 / 66 / 111 |
| V4_dinosar_atrnet DINOSAR map, global | 63.7 % | 34.2 % | 2.0 % | 0.0 % | 0.0 % | 83 / 102 / 121 |
| V4_dinosar_atrnet DINOSAR map, local | 54.0 % | 13.1 % | 23.2 % | 3.2 % | 6.5 % | 33 / 61 / 79 |

## Per source, all crops: middle / off-center / part / bright no object / background (%)

| source | pictures | V1_dino_atrnet | V2_brightness_atrnet | V3_sarmae_atrnet | V4_dinosar_atrnet |
|---|---|---|---|---|---|
| atrnet | 65,387 | 44 / 19 / 26 / 1 / 10 | 64 / 14 / 14 / 5 / 3 | 52 / 15 / 20 / 4 / 9 | 56 / 17 / 19 / 3 / 5 |
