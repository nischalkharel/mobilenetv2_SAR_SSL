# What each method's crops show, pool atrnet (65,387 pictures, seed 0 = split 1, epoch 0)

Written 2026-12-10T11:26:43 by SSLMethods/measure.py. Labeled boxes are read only here. Pictures without a labeled object: 0. Shares add to 100 % in every line.

| Method, crop placement | Crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | crop side px 5 / 50 / 95 % |
|---|---|---|---|---|---|---|---|
| DINO, random crops | small crops (96 px), 523,096 | 40.4 % | 14.3 % | 31.6 % | 1.4 % | 12.3 % |  |
| DINO, random crops | large crops (224 px), 130,774 | 58.1 % | 39.4 % | 2.4 % | 0.0 % | 0.1 % | 34 / 66 / 111 |
| DINO, random crops | all crops, 653,870 | 43.9 % | 19.3 % | 25.7 % | 1.1 % | 9.8 % | 34 / 66 / 111 |
| DINO, brightness rule | small crops (96 px), 523,096 | 63.8 % | 9.7 % | 16.6 % | 6.1 % | 3.8 % |  |
| DINO, brightness rule | large crops (224 px), 130,774 | 66.7 % | 30.5 % | 2.7 % | 0.1 % | 0.0 % | 34 / 66 / 111 |
| DINO, brightness rule | all crops, 653,870 | 64.4 % | 13.9 % | 13.8 % | 4.9 % | 3.0 % | 34 / 66 / 111 |
| LeJEPA, random crops | large crops (224 px), 523,096 | 56.1 % | 37.8 % | 5.7 % | 0.1 % | 0.3 % | 73 / 98 / 120 |
| LeJEPA, brightness rule | large crops (224 px), 523,096 | 66.2 % | 28.5 % | 4.7 % | 0.3 % | 0.2 % | 73 / 98 / 120 |
| SparK, random crops | large crops (224 px), 65,387 | 61.0 % | 39.0 % | 0.0 % | 0.0 % | 0.0 % | 106 / 113 / 123 |
| SparK, brightness rule (measured only, not a run) | large crops (224 px), 65,387 | 66.5 % | 33.4 % | 0.1 % | 0.0 % | 0.0 % | 106 / 113 / 123 |

SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them):

| Method, crop placement | Patches | touches a labeled object | bright, no labeled object | plain background |
|---|---|---|---|---|
| SparK, random crops | 3,203,963 | 33.9 % | 1.4 % | 64.7 % |
| SparK, brightness rule (measured only, not a run) | 3,203,963 | 34.0 % | 1.6 % | 64.4 % |
