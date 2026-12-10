# What each method's crops show, pool sardet (94,034 pictures, seed 0 = split 1, epoch 37)

Written 2026-12-10T15:27:04 by SSLMethods/measure.py. Pictures processed: 94,034 (every picture of the pool); pictures without any labeled object: 0. Labeled boxes are read only here.

## Two-way count: is at least half of one labeled object in the crop?

Per crop: the largest share of ONE labeled box that lies inside the crop (shares of different objects are never added). The first two number columns add to 100 %; the next two split the second one.

| Method, crop placement | Pictures | Crops | at least 50 % of a box | less than 50 % of every box, or no object | of which: less than 50 % of every box | of which: no labeled object | crop center on an object, yet under 50 % of its box | two or more objects at 50 % or more |
|---|---|---|---|---|---|---|---|---|
| DINO, random crops | 94,034 | small crops (96 px), 752,272 | 32.2 % | 67.8 % | 14.3 % | 53.4 % | 0.7 % | 7.3 % |
| DINO, random crops | 94,034 | large crops (224 px), 188,068 | 76.4 % | 23.6 % | 9.9 % | 13.8 % | 0.0 % | 23.2 % |
| DINO, random crops | 94,034 | all crops, 940,340 | 41.1 % | 58.9 % | 13.4 % | 45.5 % | 0.6 % | 10.5 % |
| DINO, brightness rule | 94,034 | small crops (96 px), 752,272 | 70.4 % | 29.6 % | 6.4 % | 23.2 % | 0.9 % | 10.1 % |
| DINO, brightness rule | 94,034 | large crops (224 px), 188,068 | 90.2 % | 9.8 % | 3.4 % | 6.5 % | 0.1 % | 24.8 % |
| DINO, brightness rule | 94,034 | all crops, 940,340 | 74.3 % | 25.7 % | 5.8 % | 19.8 % | 0.7 % | 13.0 % |
| LeJEPA, random crops | 94,034 | large crops (224 px), 752,272 | 71.3 % | 28.7 % | 10.8 % | 17.9 % | 0.1 % | 21.3 % |
| LeJEPA, brightness rule | 94,034 | large crops (224 px), 752,272 | 88.2 % | 11.8 % | 3.7 % | 8.1 % | 0.1 % | 23.2 % |
| SparK, random crops | 94,034 | large crops (224 px), 94,034 | 88.8 % | 11.2 % | 6.2 % | 5.0 % | 0.0 % | 28.3 % |
| SparK, brightness rule (measured only, not a run) | 94,034 | large crops (224 px), 94,034 | 95.2 % | 4.8 % | 2.2 % | 2.6 % | 0.0 % | 29.1 % |

## Five-way label (the earlier measurement; shares add to 100 % in every line)

Checked in this order: crop center inside a labeled box = object in the middle; else at least 50 % of one box inside = whole object, off-center; else any overlap with a box = part of an object only; else (no box touched) a bright cluster of 16 or more pixels = bright, no labeled object; else plain background. So plain background means no labeled box touched at all and nothing bright.

| Method, crop placement | Crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | crop side px 5 / 50 / 95 % |
|---|---|---|---|---|---|---|---|
| DINO, random crops | small crops (96 px), 752,272 | 4.4 % | 28.5 % | 13.6 % | 12.8 % | 40.6 % |  |
| DINO, random crops | large crops (224 px), 188,068 | 4.7 % | 71.7 % | 9.8 % | 5.4 % | 8.4 % | 71 / 146 / 379 |
| DINO, random crops | all crops, 940,340 | 4.5 % | 37.2 % | 12.8 % | 11.3 % | 34.2 % | 71 / 146 / 379 |
| DINO, brightness rule | small crops (96 px), 752,272 | 15.5 % | 55.7 % | 5.6 % | 15.9 % | 7.3 % |  |
| DINO, brightness rule | large crops (224 px), 188,068 | 6.5 % | 83.7 % | 3.3 % | 4.9 % | 1.6 % | 71 / 146 / 379 |
| DINO, brightness rule | all crops, 940,340 | 13.7 % | 61.3 % | 5.1 % | 13.7 % | 6.1 % | 71 / 146 / 379 |
| LeJEPA, random crops | large crops (224 px), 752,272 | 4.7 % | 66.7 % | 10.7 % | 6.5 % | 11.4 % | 148 / 209 / 474 |
| LeJEPA, brightness rule | large crops (224 px), 752,272 | 7.1 % | 81.1 % | 3.6 % | 6.1 % | 2.1 % | 148 / 209 / 474 |
| SparK, random crops | large crops (224 px), 94,034 | 4.9 % | 83.9 % | 6.2 % | 2.3 % | 2.7 % | 211 / 230 / 494 |
| SparK, brightness rule (measured only, not a run) | large crops (224 px), 94,034 | 5.6 % | 89.6 % | 2.2 % | 2.0 % | 0.6 % | 211 / 230 / 494 |

## SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them)

| Method, crop placement | Patches | touches a labeled object | bright, no labeled object | plain background |
|---|---|---|---|---|
| SparK, random crops | 4,607,666 | 11.1 % | 6.3 % | 82.6 % |
| SparK, brightness rule (measured only, not a run) | 4,607,666 | 11.8 % | 6.8 % | 81.5 % |
