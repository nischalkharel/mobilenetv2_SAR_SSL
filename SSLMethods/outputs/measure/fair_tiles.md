# What each method's crops show, pool fair_tiles (19,036 pictures, seed 0 = split 1, epoch 0)

Written 2026-12-10T23:58:38 by SSLMethods/measure.py. Pictures processed: 19,036 (every picture of the pool); pictures without any labeled object: 12,737. Labeled boxes are read only here.

## Three-way count: how much of a labeled object is in the crop?

Per crop: the largest share of ONE labeled box that lies inside the crop (shares of different objects are never added). The three shares add to 100 %. The last two columns are side notes (parts of the first two groups).

| Method, crop placement | Pictures | Crops | at least 50 % of a box | less than 50 % of every box (part of an object) | no labeled object in the crop | side note: crop center on an object, yet under 50 % of its box | side note: two or more objects at 50 % or more |
|---|---|---|---|---|---|---|---|
| DINO, random crops | 19,036 | small crops (96 px), 152,288 | 9.7 % | 5.8 % | 84.5 % | 0.8 % | 4.1 % |
| DINO, random crops | 19,036 | large crops (224 px), 38,072 | 22.7 % | 4.1 % | 73.1 % | 0.1 % | 11.3 % |
| DINO, random crops | 19,036 | all crops, 190,360 | 12.3 % | 5.5 % | 82.2 % | 0.7 % | 5.6 % |
| DINO, brightness rule | 19,036 | small crops (96 px), 152,288 | 18.2 % | 3.8 % | 77.9 % | 0.9 % | 6.1 % |
| DINO, brightness rule | 19,036 | large crops (224 px), 38,072 | 27.2 % | 2.0 % | 70.9 % | 0.0 % | 12.6 % |
| DINO, brightness rule | 19,036 | all crops, 190,360 | 20.0 % | 3.4 % | 76.5 % | 0.8 % | 7.4 % |
| LeJEPA, random crops | 19,036 | large crops (224 px), 152,288 | 21.3 % | 4.3 % | 74.4 % | 0.2 % | 10.3 % |
| LeJEPA, brightness rule | 19,036 | large crops (224 px), 152,288 | 26.1 % | 2.2 % | 71.7 % | 0.1 % | 12.0 % |
| SparK, random crops | 19,036 | large crops (224 px), 19,036 | 27.0 % | 2.9 % | 70.2 % | 0.0 % | 13.6 % |
| SparK, brightness rule (measured only, not a run) | 19,036 | large crops (224 px), 19,036 | 29.4 % | 1.5 % | 69.1 % | 0.0 % | 14.5 % |

## Five-way label (the earlier measurement; shares add to 100 % in every line)

Checked in this order: crop center inside a labeled box = object in the middle; else at least 50 % of one box inside = whole object, off-center; else any overlap with a box = part of an object only; else (no box touched) a bright cluster of 16 or more pixels = bright, no labeled object; else plain background. So plain background means no labeled box touched at all and nothing bright.

| Method, crop placement | Crops | object in the middle | whole object, off-center | part of an object only | bright, no labeled object | plain background | crop side px 5 / 50 / 95 % |
|---|---|---|---|---|---|---|---|
| DINO, random crops | small crops (96 px), 152,288 | 2.5 % | 8.0 % | 5.0 % | 49.8 % | 34.7 % |  |
| DINO, random crops | large crops (224 px), 38,072 | 2.5 % | 20.3 % | 4.1 % | 54.0 % | 19.1 % | 137 / 265 / 445 |
| DINO, random crops | all crops, 190,360 | 2.5 % | 10.5 % | 4.8 % | 50.6 % | 31.6 % | 137 / 265 / 445 |
| DINO, brightness rule | small crops (96 px), 152,288 | 4.9 % | 14.3 % | 2.9 % | 61.6 % | 16.4 % |  |
| DINO, brightness rule | large crops (224 px), 38,072 | 3.0 % | 24.2 % | 1.9 % | 57.0 % | 13.9 % | 137 / 265 / 445 |
| DINO, brightness rule | all crops, 190,360 | 4.5 % | 16.3 % | 2.7 % | 60.7 % | 15.9 % | 137 / 265 / 445 |
| LeJEPA, random crops | large crops (224 px), 152,288 | 2.5 % | 19.0 % | 4.2 % | 53.7 % | 20.6 % | 293 / 392 / 479 |
| LeJEPA, brightness rule | large crops (224 px), 152,288 | 3.2 % | 23.1 % | 2.1 % | 57.5 % | 14.1 % | 293 / 392 / 479 |
| SparK, random crops | large crops (224 px), 19,036 | 2.6 % | 24.4 % | 2.9 % | 54.0 % | 16.2 % | 422 / 450 / 493 |
| SparK, brightness rule (measured only, not a run) | large crops (224 px), 19,036 | 2.8 % | 26.6 % | 1.5 % | 55.6 % | 13.5 % | 422 / 450 / 493 |

## SparK only: what its 49 patches per crop show (it must redraw a random 60 % of them)

| Method, crop placement | Patches | touches a labeled object | bright, no labeled object | plain background |
|---|---|---|---|---|
| SparK, random crops | 932,764 | 5.2 % | 30.9 % | 63.9 % |
| SparK, brightness rule (measured only, not a run) | 932,764 | 5.5 % | 31.7 % | 62.8 % |
