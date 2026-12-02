# Spots and crops, pool fair_tiles (19,036 pictures, seed 0 = split 1, epoch 0)

Written 2026-12-02T16:57:29 by CropPlacement/measure.py. Labeled boxes read only here. Pictures without a labeled object: 12,737.

## all (19,036 pictures)

Spots:

| finder | pictures with 0 / 1 / 2 / 3 / 4 / 5 spots | spots on a labeled object | labeled objects with a spot |
|---|---|---|---|
| brightness rule | 3,175 / 3,263 / 1,749 / 1,184 / 869 / 8,796 | 7.5 % | 19.5 % |
| SARMAE attention | 0 / 45 / 103 / 179 / 302 / 18,407 | 4.3 % | 16.5 % |
| DINOSAR map | 1,192 / 5,405 / 4,242 / 2,830 / 1,766 / 3,601 | 7.3 % | 15.9 % |

Crops (shares add to 100 %):

| row, crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | side px 5/50/95 % |
|---|---|---|---|---|---|---|
| F1_dino_fair_tiles plain DINO (random placement), all | 2.5 % | 10.5 % | 4.8 % | 50.6 % | 31.6 % | 137 / 265 / 445 |
| F1_dino_fair_tiles plain DINO (random placement), global | 2.5 % | 20.3 % | 4.1 % | 54.0 % | 19.1 % | 333 / 409 / 483 |
| F1_dino_fair_tiles plain DINO (random placement), local | 2.5 % | 8.0 % | 5.0 % | 49.8 % | 34.7 % | 133 / 243 / 317 |
| F2_brightness_fair_tiles brightness rule, all | 4.5 % | 16.3 % | 2.7 % | 60.7 % | 15.9 % | 137 / 265 / 445 |
| F2_brightness_fair_tiles brightness rule, global | 3.0 % | 24.2 % | 1.9 % | 57.0 % | 13.9 % | 334 / 409 / 483 |
| F2_brightness_fair_tiles brightness rule, local | 4.9 % | 14.3 % | 2.9 % | 61.6 % | 16.4 % | 133 / 243 / 317 |
| F3_sarmae_fair_tiles SARMAE attention, all | 2.9 % | 12.7 % | 3.6 % | 53.5 % | 27.4 % | 137 / 265 / 445 |
| F3_sarmae_fair_tiles SARMAE attention, global | 2.6 % | 21.8 % | 2.9 % | 55.0 % | 17.8 % | 334 / 409 / 483 |
| F3_sarmae_fair_tiles SARMAE attention, local | 2.9 % | 10.4 % | 3.8 % | 53.1 % | 29.7 % | 133 / 243 / 317 |
| F4_dinosar_fair_tiles DINOSAR map, all | 4.5 % | 16.5 % | 2.6 % | 60.4 % | 16.0 % | 137 / 266 / 445 |
| F4_dinosar_fair_tiles DINOSAR map, global | 3.1 % | 24.3 % | 1.8 % | 57.0 % | 13.9 % | 334 / 409 / 483 |
| F4_dinosar_fair_tiles DINOSAR map, local | 4.9 % | 14.5 % | 2.9 % | 61.3 % | 16.5 % | 133 / 243 / 317 |

## Per source, all crops: middle / off-center / part / bright no object / background (%)

| source | pictures | F1_dino_fair_tiles | F2_brightness_fair_tiles | F3_sarmae_fair_tiles | F4_dinosar_fair_tiles |
|---|---|---|---|---|---|
| fair_tiles | 19,036 | 2 / 10 / 5 / 51 / 32 | 4 / 16 / 3 / 61 / 16 | 3 / 13 / 4 / 54 / 27 | 4 / 16 / 3 / 60 / 16 |
