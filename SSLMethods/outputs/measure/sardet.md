# What each method's crops show, pool sardet (94,034 pictures, seed 0 = split 1, epoch 0)

Written 2026-12-10T11:22:51 by SSLMethods/measure.py. Labeled boxes are read only here. Pictures without a labeled object: 0. Shares add to 100 % in every line.

| Method, crop placement | Crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | crop side px 5 / 50 / 95 % |
|---|---|---|---|---|---|---|---|
| DINO, random crops | small crops (96 px), 752,272 | 4.5 % | 28.5 % | 13.5 % | 12.8 % | 40.7 % |  |
| DINO, random crops | large crops (224 px), 188,068 | 4.8 % | 71.6 % | 9.8 % | 5.3 % | 8.4 % | 71 / 146 / 379 |
| DINO, random crops | all crops, 940,340 | 4.5 % | 37.1 % | 12.8 % | 11.3 % | 34.2 % | 71 / 146 / 379 |
| DINO, brightness rule | small crops (96 px), 752,272 | 15.5 % | 55.8 % | 5.5 % | 15.9 % | 7.3 % |  |
| DINO, brightness rule | large crops (224 px), 188,068 | 6.5 % | 83.8 % | 3.3 % | 4.8 % | 1.6 % | 71 / 146 / 379 |
| DINO, brightness rule | all crops, 940,340 | 13.7 % | 61.4 % | 5.1 % | 13.7 % | 6.1 % | 71 / 146 / 379 |
| LeJEPA, random crops | large crops (224 px), 752,272 | 4.7 % | 66.7 % | 10.7 % | 6.4 % | 11.5 % | 148 / 209 / 474 |
| LeJEPA, brightness rule | large crops (224 px), 752,272 | 7.1 % | 81.1 % | 3.6 % | 6.1 % | 2.1 % | 148 / 209 / 474 |
| SparK, random crops | large crops (224 px), 94,034 | 4.9 % | 84.0 % | 6.2 % | 2.2 % | 2.7 % | 211 / 230 / 493 |
| SparK, brightness rule (measured only, not a run) | large crops (224 px), 94,034 | 5.6 % | 89.7 % | 2.2 % | 2.0 % | 0.6 % | 211 / 230 / 493 |

SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them):

| Method, crop placement | Patches | touches a labeled object | bright, no labeled object | plain background |
|---|---|---|---|---|
| SparK, random crops | 4,607,666 | 11.1 % | 6.3 % | 82.6 % |
| SparK, brightness rule (measured only, not a run) | 4,607,666 | 11.8 % | 6.8 % | 81.5 % |
