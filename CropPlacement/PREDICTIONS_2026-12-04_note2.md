# Note 2 to the predictions (2026-12-04, still before any ATRNet-STAR SSL or detection result)

The first file (`PREDICTIONS_2026-12-04.md`) stays as written. Nischal asked for simpler crop groups. Each small crop
gets the first group that fits:

1. object in the center: the crop's center point lies inside a labeled object's box
2. at least half an object: at least 50 % of some object's box is inside the crop
3. less than half an object: only a smaller piece of a box is inside
4. no object: no labeled box touches the crop

Small crops, random (plain DINO) vs brightness rule, from `outputs/measure/<pool>.json`:

| SSL images | Center + at least half, random | Same, brightness | Change | No object, random | No object, brightness | Change |
|---|---|---|---|---|---|---|
| ATRNet-STAR | 54.7 % | 73.5 % | +18.8 | 13.7 % | 9.9 % | -3.8 |
| SARDet-100K | 33.0 % | 71.3 % | +38.3 | 53.5 % | 23.2 % | -30.3 |
| FAIR-CSAR | 10.5 % | 19.2 % | +8.7 | 84.5 % | 77.9 % | -6.6 |

FAIR-CSAR caution: 12,737 of its 19,036 pictures have no labeled object (only some object types are labeled), so its
"no object" share is too high and its "object" shares too low.

## What each measure predicts for SSL on ATRNet-STAR (ATRNet-STAR test, 1 % labels, brightness minus random)

- By the change in "no object" (ATRNet-STAR smallest, -3.8): the gain is the smallest of the three, below +1.8. Same as P1.
- By the change in "center + at least half" (SARDet-100K +38.3 > ATRNet-STAR +18.8 > FAIR-CSAR +8.7): the gain falls
  between the other two, from +1.8 to +2.8. Call this P1b.

P1 and P1b cannot both hold. Whichever holds tells us which measure of wasted crops tracks the gain better. If the gain
is above +2.8, neither holds. Nothing here changes P1 to P4 of the first file.
