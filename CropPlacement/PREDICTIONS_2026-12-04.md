# Predictions written before the ATRNet-STAR SSL results exist (2026-12-04)

Written while the SSL runs on ATRNet-STAR (rows V1-V4) and the detection fine-tunes are still running on CRC. Nobody
has seen any score from them. This file is committed before they finish, so its git time shows the predictions came
first.

## The idea being tested

How much of plain DINO's training is wasted on empty background depends on the dataset. When many random crops land
on plain background, moving the crops onto bright spots changes a lot and should help. When random crops already land
on objects or bright structure, moving them changes little and should help little.

## The numbers we have now

"Wasted" = small training crops that show plain background (no labeled object and no bright cluster). Measured by
`CropPlacement/measure.py` on every picture of each pool (seed 0, epoch 0); files `outputs/measure/<pool>.json`.

| SSL images | Wasted crops, random (plain DINO) | Wasted crops, brightness rule | Drop |
|---|---|---|---|
| ATRNet-STAR chips | 12.3 % | 3.8 % | 8.5 points |
| SARDet-100K scenes | 40.7 % | 7.3 % | 33.4 points |
| FAIR-CSAR tiles | 34.7 % | 16.4 % | 18.3 points |

Results already known (ATRNet-STAR test, 1 % labels, mean of 3 repeats, brightness rule score minus random-crop score):

| SSL images | Drop in wasted crops | Brightness rule vs random |
|---|---|---|
| SARDet-100K | 33.4 points | +2.8 (26.1 vs 23.3, 3 of 3 repeats) |
| FAIR-CSAR | 18.3 points | +1.8 (25.9 vs 24.1, 3 of 3 repeats) |

So far the bigger drop goes with the bigger gain. With two datasets this is only a hint.

Where the idea does NOT fit yet (written down so it is not forgotten):

- DINOSAR map: drop 32.3 points on SARDet-100K and 18.2 on FAIR-CSAR, but the gains are +2.5 and +2.6, about equal.
- SARMAE: drop 13.4 and 5.0 points, gains +0.1 and +1.3, the opposite order.
- On the SARDet-100K and FAIR-CSAR tests the gains are small and the repeats disagree, whatever the drop.

## Predictions

P1 (main). SSL on ATRNet-STAR, ATRNet-STAR test, 1 % labels: the brightness rule minus random crops will be smaller
than +1.8 points (the smallest gain so far), because its drop in wasted crops (8.5 points) is the smallest of the three
datasets. If it is +1.8 or more, the idea fails for the brightness rule.

P2. Same setting with the DINOSAR map (drop 5.8 points): smaller than +2.5 points.

P3. Same setting with SARMAE (drop 0.7 points): between -1.0 and +1.0 points.

P4. SARDet-100K detection, SSL on SARDet-100K, 1 % labels: the brightness rule will score at least as high as random
crops (difference of 0 or more). The drop in wasted crops there is the largest (33.4 points) and ships and vehicles are
small bright objects. Weaker prediction: old runs with a different crop recipe showed no gain from placement in
detection.

## How the result is judged

Scores come from `CropPlacement/verify.py`-checked runs only, as the mean of the 3 repeats, the way the results page
computes them (difference of the two rounded scores). A prediction holds or fails as written; nothing here is changed
after the results arrive. Later notes go in a new file.

## Known weakness of the measure

"Plain background" uses the labeled boxes to say "no object". A label-free version (only "no bright cluster") is needed
before this can be used on a new dataset without labels. Two or three datasets are too few to call it a rule; a test
that changes the amount of empty background on purpose is proposed separately.
