# What each method's crops show, pool atrnet (65,387 pictures, seed 0 = split 1, epoch 37)

Written 2026-12-10T15:30:56 by SSLMethods/measure.py. Pictures processed: 65,387 (every picture of the pool); pictures without any labeled object: 0. Labeled boxes are read only here.

## Two-way count: is at least half of one labeled object in the crop?

Per crop: the largest share of ONE labeled box that lies inside the crop (shares of different objects are never added). The first two number columns add to 100 %; the next two split the second one.

| Method, crop placement | Pictures | Crops | at least 50 % of a box | less than 50 % of every box, or no object | of which: less than 50 % of every box | of which: no labeled object | crop center on an object, yet under 50 % of its box | two or more objects at 50 % or more |
|---|---|---|---|---|---|---|---|---|
| DINO, random crops | 65,387 | small crops (96 px), 523,096 | 40.8 % | 59.2 % | 45.5 % | 13.7 % | 13.8 % | 0.0 % |
| DINO, random crops | 65,387 | large crops (224 px), 130,774 | 97.3 % | 2.7 % | 2.7 % | 0.1 % | 0.3 % | 0.0 % |
| DINO, random crops | 65,387 | all crops, 653,870 | 52.1 % | 47.9 % | 36.9 % | 11.0 % | 11.1 % | 0.0 % |
| DINO, brightness rule | 65,387 | small crops (96 px), 523,096 | 57.2 % | 42.8 % | 33.0 % | 9.9 % | 16.4 % | 0.0 % |
| DINO, brightness rule | 65,387 | large crops (224 px), 130,774 | 96.8 % | 3.2 % | 3.1 % | 0.1 % | 0.4 % | 0.0 % |
| DINO, brightness rule | 65,387 | all crops, 653,870 | 65.1 % | 34.9 % | 27.0 % | 7.9 % | 13.2 % | 0.0 % |
| LeJEPA, random crops | 65,387 | large crops (224 px), 523,096 | 92.8 % | 7.2 % | 6.8 % | 0.4 % | 1.2 % | 0.0 % |
| LeJEPA, brightness rule | 65,387 | large crops (224 px), 523,096 | 93.5 % | 6.5 % | 6.0 % | 0.5 % | 1.2 % | 0.0 % |
| SparK, random crops | 65,387 | large crops (224 px), 65,387 | 100.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % | 0.0 % |
| SparK, brightness rule (measured only, not a run) | 65,387 | large crops (224 px), 65,387 | 99.9 % | 0.1 % | 0.1 % | 0.0 % | 0.0 % | 0.0 % |

## Five-way label (the earlier measurement; shares add to 100 % in every line)

Checked in this order: crop center inside a labeled box = object in the middle; else at least 50 % of one box inside = whole object, off-center; else any overlap with a box = part of an object only; else (no box touched) a bright cluster of 16 or more pixels = bright, no labeled object; else plain background. So plain background means no labeled box touched at all and nothing bright.

| Method, crop placement | Crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | crop side px 5 / 50 / 95 % |
|---|---|---|---|---|---|---|---|
| DINO, random crops | small crops (96 px), 523,096 | 40.3 % | 14.3 % | 31.7 % | 1.4 % | 12.3 % |  |
| DINO, random crops | large crops (224 px), 130,774 | 57.8 % | 39.8 % | 2.4 % | 0.0 % | 0.1 % | 34 / 66 / 111 |
| DINO, random crops | all crops, 653,870 | 43.8 % | 19.4 % | 25.8 % | 1.1 % | 9.9 % | 34 / 66 / 111 |
| DINO, brightness rule | small crops (96 px), 523,096 | 63.9 % | 9.7 % | 16.5 % | 6.1 % | 3.7 % |  |
| DINO, brightness rule | large crops (224 px), 130,774 | 66.6 % | 30.6 % | 2.7 % | 0.1 % | 0.0 % | 34 / 66 / 111 |
| DINO, brightness rule | all crops, 653,870 | 64.4 % | 13.9 % | 13.8 % | 4.9 % | 3.0 % | 34 / 66 / 111 |
| LeJEPA, random crops | large crops (224 px), 523,096 | 56.2 % | 37.8 % | 5.7 % | 0.1 % | 0.3 % | 73 / 98 / 120 |
| LeJEPA, brightness rule | large crops (224 px), 523,096 | 66.2 % | 28.6 % | 4.8 % | 0.3 % | 0.2 % | 73 / 98 / 120 |
| SparK, random crops | large crops (224 px), 65,387 | 61.1 % | 38.8 % | 0.0 % | 0.0 % | 0.0 % | 106 / 113 / 123 |
| SparK, brightness rule (measured only, not a run) | large crops (224 px), 65,387 | 66.4 % | 33.5 % | 0.1 % | 0.0 % | 0.0 % | 106 / 113 / 123 |

## SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them)

| Method, crop placement | Patches | touches a labeled object | bright, no labeled object | plain background |
|---|---|---|---|---|
| SparK, random crops | 3,203,963 | 33.9 % | 1.4 % | 64.7 % |
| SparK, brightness rule (measured only, not a run) | 3,203,963 | 34.0 % | 1.6 % | 64.4 % |
