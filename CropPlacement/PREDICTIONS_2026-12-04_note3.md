# Note 3 to the predictions (2026-12-04): situations and what the models look at

Written before `CropPlacement/analysis/situations.py` and `looks.py` were run for the first time. Nobody has split
any test score by situation yet, and no model check exists. Files 1 and 2 stay as written.

## Already seen (so NOT a prediction)

FAIR-CSAR test, 1 % labels, SSL on SARDet-100K, brightness rule vs random crops, by object type: bridges and tanks
gain (+4.2 and +3.2, 3 of 3 repeats), aircraft do not (-0.1). This was looked at by hand on 2026-12-04. It is
treated as a hint, not as evidence.

## P5. Inside SARDet-100K: the sources where plain DINO wastes the most crops should gain the most

The SARDet-100K SSL pool mixes ten source datasets. The brightness rule cuts "small crops with no object" by very
different amounts in each (`outputs/measure/sardet.json`, seed 0, epoch 0, random vs brightness):

| Source | Scenes | No object, random | No object, brightness | Drop |
|---|---|---|---|---|
| HRSID | 3,640 | 56.3 % | 4.3 % | 52.0 |
| Shipdataset | 31,734 | 57.5 % | 8.5 % | 49.0 |
| MSAR | 27,159 | 56.1 % | 19.4 % | 36.7 |
| SSDD | 916 | 40.8 % | 5.4 % | 35.4 |
| AIR_SARShip | 708 | 45.0 % | 18.8 % | 26.2 (left out: in between) |
| SADD | 795 | 30.3 % | 22.2 % | 8.1 |
| SAR-AIRcraft | 13,581 | 45.3 % | 41.3 % | 4.0 |
| SIVED | 837 | 10.7 % | 10.2 % | 0.5 |
| OGSOD | 14,664 | 51.6 % | 52.2 % | -0.6 |

Prediction: on the SARDet-100K chip test (SSL on SARDet-100K, 1 % labels, mean of 3 repeats), the gain of the
brightness rule over random crops is larger on chips from the big-drop sources (HRSID, Shipdataset, MSAR, SSDD, all
their chips together) than on chips from the small-drop sources (SADD, SAR-AIRcraft, SIVED, OGSOD, all together).
Score = share of chips classified right in that group.

Weak points, written down now: the big-drop sources are mostly ships at sea and the small-drop ones mostly aircraft,
bridges and harbors, so object type changes too. And the model trains on all sources at once, so a source's crops
are not the only thing that shapes how its test chips are classified.

## P6. What the frozen models look at (before any fine-tuning)

Measured by `looks.py` on held-out test pictures, same pictures for every model.

- P6a. SSL on SARDet-100K, SARDet-100K test scenes: the brightness-rule model puts a larger share of its response
  inside the labeled boxes than the random-crop model, in 3 of 3 repeats.
- P6b. Same models: telling a crop with an object from an empty crop, using the frozen features, works at least as
  well for the brightness-rule model as for the random-crop model (mean of 3 repeats).
- Open question, no prediction: telling an object from an empty but BRIGHT patch. The brightness rule might teach
  "bright = important" and do worse here. Either answer is useful.

## How the results are judged

As in file 1: verify.py-checked runs only, mean of the 3 repeats, difference of the rounded scores, nothing changed
after the results arrive.
