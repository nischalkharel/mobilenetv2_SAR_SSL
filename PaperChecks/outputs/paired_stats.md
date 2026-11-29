# Paired statistics (PaperChecks/paired_stats.py)

Gain = method minus reference, mean of 3 repetitions, in points. CI = 95 % paired bootstrap over test chips (test-set luck only). Wins = repetitions x budgets the method beats the reference, with the exact two-sided sign-test p. Verdict at 1 % labels: clear / mixed / noise (see the script).

## ATRNet-STAR, all test chips (overall accuracy, 29,284 chips, 40 classes, smallest class 464)

| method | vs | 1 % gain [95 % CI] | reps | verdict | 3 % gain | 10 % gain | wins | p |
|---|---|---|---|---|---|---|---|---|
| DINO (atr) | ImageNet start, no SSL | +14.4 [+14.1, +14.7] | +14.4, +13.9, +14.9 | clear | +12.5 (clear) | +5.9 (clear) | 9/9 | 0.0039 |
| LeJEPA (atr) | ImageNet start, no SSL | +15.5 [+15.2, +15.8] | +15.3, +15.2, +15.9 | clear | +13.2 (clear) | +3.7 (clear) | 9/9 | 0.0039 |
| SparK (atr) | ImageNet start, no SSL | +3.9 [+3.6, +4.2] | +3.9, +3.6, +4.2 | clear | +6.9 (clear) | +2.8 (clear) | 9/9 | 0.0039 |
| CondDINO (atr) | DINO | +5.6 [+5.3, +5.9] | +4.2, +6.3, +6.3 | clear | +4.2 (clear) | +1.0 (clear) | 9/9 | 0.0039 |
| CondDINO (atr) | ImageNet start, no SSL | +20.0 [+19.6, +20.4] | +18.6, +20.2, +21.2 | clear | +16.7 (clear) | +6.9 (clear) | 9/9 | 0.0039 |
| CondDINO, scrambled (atr) | DINO | -0.3 [-0.6, +0.1] | -0.3 | noise | -0.0 (noise) | -0.5 (clear) | 0/3 | 0.25 |
| CondDINO, scrambled (atr) | ImageNet start, no SSL | +14.1 [+13.6, +14.6] | +14.1 | clear | +13.5 (clear) | +6.2 (clear) | 3/3 | 0.25 |
| CondDINO, 3 fields (atr) | DINO | -0.4 [-0.9, +0.1] | -0.4 | noise | -0.4 (noise) | -1.1 (clear) | 0/3 | 0.25 |
| CondDINO, 3 fields (atr) | ImageNet start, no SSL | +14.0 [+13.4, +14.5] | +14.0 | clear | +13.2 (clear) | +5.6 (clear) | 3/3 | 0.25 |
| DINO (sardet) | ImageNet start, no SSL | -3.0 [-3.3, -2.7] | -3.6, -2.8, -2.6 | clear | -1.6 (clear) | +0.6 (clear) | 3/9 | 0.5078 |
| LeJEPA (sardet) | ImageNet start, no SSL | -8.5 [-8.8, -8.2] | -8.5, -7.4, -9.6 | clear | -10.6 (clear) | -7.2 (clear) | 0/9 | 0.0039 |
| SparK (sardet) | ImageNet start, no SSL | +1.9 [+1.6, +2.2] | +0.7, +2.5, +2.5 | clear | +4.6 (clear) | +2.2 (clear) | 9/9 | 0.0039 |
| RegionDINO scene+object (sardet) | DINO | +2.5 [+2.2, +2.7] | +2.5, +2.9, +2.0 | clear | +3.9 (clear) | +1.1 (clear) | 9/9 | 0.0039 |
| RegionDINO scene+object (sardet) | ImageNet start, no SSL | -0.5 [-0.8, -0.2] | -1.1, +0.2, -0.6 | mixed | +2.3 (clear) | +1.7 (clear) | 7/9 | 0.1797 |
| scene+object, random windows (sardet) | DINO | -0.6 [-0.9, -0.4] | -0.2, -0.6, -1.1 | clear | -0.3 (mixed) | -0.3 (mixed) | 3/9 | 0.5078 |
| scene+object, random windows (sardet) | ImageNet start, no SSL | -3.6 [-3.9, -3.4] | -3.8, -3.4, -3.7 | clear | -1.9 (clear) | +0.2 (noise) | 2/9 | 0.1797 |
| RegionDINO object-only (sardet) | DINO | +9.4 [+9.1, +9.7] | +10.5, +9.3, +8.5 | clear | +7.1 (clear) | +1.4 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (sardet) | ImageNet start, no SSL | +6.4 [+6.1, +6.7] | +6.9, +6.5, +5.9 | clear | +5.5 (clear) | +2.0 (clear) | 9/9 | 0.0039 |
| object-only, random windows (sardet) | DINO | +3.2 [+2.9, +3.4] | +3.2, +3.2, +3.1 | clear | +3.6 (clear) | +0.5 (mixed) | 8/9 | 0.0391 |
| object-only, random windows (sardet) | ImageNet start, no SSL | +0.2 [-0.1, +0.5] | -0.4, +0.5, +0.5 | noise | +2.0 (clear) | +1.0 (clear) | 8/9 | 0.0391 |
| ViewScale e32 (32-px windows) (sardet) | DINO | +0.6 [+0.3, +0.8] | +1.4, -0.4, +0.7 | mixed | +0.7 (clear) | +0.0 (noise) | 6/9 | 0.5078 |
| ViewScale e32 (32-px windows) (sardet) | ImageNet start, no SSL | -2.4 [-2.7, -2.1] | -2.2, -3.2, -1.9 | clear | -0.8 (clear) | +0.6 (clear) | 3/9 | 0.5078 |
| ViewScale e64 (64-px windows) (sardet) | DINO | +2.2 [+2.0, +2.5] | +2.5, +1.9, +2.3 | clear | +2.5 (clear) | +0.2 (noise) | 8/9 | 0.0391 |
| ViewScale e64 (64-px windows) (sardet) | ImageNet start, no SSL | -0.8 [-1.1, -0.5] | -1.1, -0.9, -0.3 | clear | +0.9 (clear) | +0.8 (clear) | 6/9 | 0.5078 |
| ViewScale e128 (128-px windows) (sardet) | DINO | +3.7 [+3.4, +3.9] | +5.6, +2.5, +3.0 | clear | +4.9 (clear) | +0.9 (mixed) | 8/9 | 0.0391 |
| ViewScale e128 (128-px windows) (sardet) | ImageNet start, no SSL | +0.7 [+0.4, +1.0] | +2.0, -0.3, +0.4 | mixed | +3.4 (clear) | +1.5 (clear) | 8/9 | 0.0391 |
| ViewScale e256 (256-px windows) (sardet) | DINO | +4.9 [+4.6, +5.1] | +4.8, +4.9, +4.9 | clear | +4.7 (clear) | +1.3 (clear) | 9/9 | 0.0039 |
| ViewScale e256 (256-px windows) (sardet) | ImageNet start, no SSL | +1.9 [+1.6, +2.2] | +1.2, +2.1, +2.3 | clear | +3.1 (clear) | +1.9 (clear) | 9/9 | 0.0039 |
| ViewScale e512 (512-px windows) (sardet) | DINO | +4.3 [+4.0, +4.5] | +4.0, +4.6, +4.2 | clear | +3.7 (clear) | +0.9 (clear) | 9/9 | 0.0039 |
| ViewScale e512 (512-px windows) (sardet) | ImageNet start, no SSL | +1.3 [+1.0, +1.6] | +0.5, +1.8, +1.6 | clear | +2.1 (clear) | +1.4 (clear) | 9/9 | 0.0039 |
| object-only, teacher regions (sardet) | RegionDINO object-only | -1.9 [-2.1, -1.6] | -1.7, -2.5, -1.4 | clear | +0.0 (noise) | -0.2 (noise) | 3/9 | 0.5078 |
| object-only, teacher regions (sardet) | ImageNet start, no SSL | +4.6 [+4.3, +4.8] | +5.2, +3.9, +4.5 | clear | +5.6 (clear) | +1.8 (clear) | 9/9 | 0.0039 |
| teacher-size random windows (sardet) | object-only, teacher regions | -6.9 [-7.2, -6.6] | -7.4, -6.9, -6.5 | clear | -6.5 (clear) | -1.0 (clear) | 0/9 | 0.0039 |
| teacher-size random windows (sardet) | ImageNet start, no SSL | -2.4 [-2.6, -2.1] | -2.2, -2.9, -1.9 | clear | -0.9 (clear) | +0.8 (mixed) | 2/9 | 0.1797 |
| DINO (fair_tiles) | ImageNet start, no SSL | +1.8 [+1.5, +2.1] | +1.7, +1.8, +1.9 | clear | +4.1 (clear) | +2.4 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (fair_tiles) | DINO | +4.2 [+3.9, +4.5] | +4.2, +3.4, +5.0 | clear | +2.5 (clear) | +0.5 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (fair_tiles) | ImageNet start, no SSL | +6.0 [+5.8, +6.3] | +5.9, +5.2, +6.9 | clear | +6.5 (clear) | +2.9 (clear) | 9/9 | 0.0039 |
| object-only, random windows (fair_tiles) | DINO | +1.4 [+1.1, +1.6] | +1.3, +1.3, +1.4 | clear | +1.3 (clear) | -0.2 (noise) | 7/9 | 0.1797 |
| object-only, random windows (fair_tiles) | ImageNet start, no SSL | +3.2 [+2.9, +3.5] | +3.0, +3.2, +3.4 | clear | +5.4 (clear) | +2.3 (clear) | 9/9 | 0.0039 |
| object-only, teacher regions (fair_tiles) | RegionDINO object-only | -0.4 [-0.7, -0.1] | -0.4, +0.7, -1.5 | mixed | -0.3 (mixed) | -0.3 (mixed) | 3/9 | 0.5078 |
| object-only, teacher regions (fair_tiles) | ImageNet start, no SSL | +5.6 [+5.3, +5.9] | +5.5, +5.9, +5.4 | clear | +6.2 (clear) | +2.6 (clear) | 9/9 | 0.0039 |
| teacher-size random windows (fair_tiles) | object-only, teacher regions | -3.4 [-3.6, -3.1] | -3.4, -3.9, -2.7 | clear | -1.9 (clear) | -0.7 (clear) | 0/9 | 0.0039 |
| teacher-size random windows (fair_tiles) | ImageNet start, no SSL | +2.3 [+2.0, +2.5] | +2.1, +2.0, +2.7 | clear | +4.3 (clear) | +2.0 (clear) | 9/9 | 0.0039 |
| object-only, gradient regions (sardet) | RegionDINO object-only | -0.6 [-0.8, -0.3] | -0.1, -2.2, +0.6 | mixed | +1.0 (clear) | +0.5 (clear) | 7/9 | 0.1797 |
| object-only, gradient regions (sardet) | ImageNet start, no SSL | +5.9 [+5.5, +6.2] | +6.8, +4.3, +6.5 | clear | +6.5 (clear) | +2.5 (clear) | 9/9 | 0.0039 |
| gradient-size random windows (sardet) | object-only, gradient regions | -6.5 [-6.8, -6.2] | -7.9, -5.0, -6.6 | clear | -5.5 (clear) | -1.9 (clear) | 0/9 | 0.0039 |
| gradient-size random windows (sardet) | ImageNet start, no SSL | -0.6 [-0.9, -0.4] | -1.1, -0.7, -0.1 | clear | +1.0 (mixed) | +0.5 (mixed) | 4/9 | 1.0 |
| DINO, land sources only (sardet) | DINO | -2.0 [-2.2, -1.8] | -1.4, -1.8, -2.8 | clear | -1.3 (mixed) | -0.2 (noise) | 2/9 | 0.1797 |
| DINO, land sources only (sardet) | ImageNet start, no SSL | -5.0 [-5.2, -4.7] | -5.0, -4.5, -5.4 | clear | -2.8 (clear) | +0.3 (mixed) | 2/9 | 0.1797 |
| DINO, sea sources only (sardet) | DINO | -1.4 [-1.6, -1.1] | -0.6, -2.5, -1.0 | clear | +0.6 (mixed) | -0.3 (mixed) | 3/9 | 0.5078 |
| DINO, sea sources only (sardet) | ImageNet start, no SSL | -4.3 [-4.6, -4.0] | -4.2, -5.3, -3.6 | clear | -0.9 (mixed) | +0.3 (noise) | 4/9 | 1.0 |
| DINO, dense scenes only (sardet) | DINO | -0.9 [-1.1, -0.7] | +0.0, -0.3, -2.4 | mixed | +0.4 (mixed) | -0.3 (mixed) | 4/9 | 1.0 |
| DINO, dense scenes only (sardet) | ImageNet start, no SSL | -3.9 [-4.1, -3.6] | -3.6, -3.0, -5.0 | clear | -1.2 (clear) | +0.2 (noise) | 2/9 | 0.1797 |
| DINO, sparse scenes only (sardet) | DINO | -2.2 [-2.4, -1.9] | -2.4, -3.2, -1.0 | clear | -1.6 (clear) | -0.1 (noise) | 1/9 | 0.0391 |
| DINO, sparse scenes only (sardet) | ImageNet start, no SSL | -5.2 [-5.5, -4.9] | -6.0, -6.0, -3.6 | clear | -3.2 (clear) | +0.5 (mixed) | 2/9 | 0.1797 |
| DINO, random half of the pool (sardet) | DINO | -0.3 [-0.6, -0.1] | -0.1, -0.9, +0.1 | mixed | +1.1 (clear) | -0.1 (noise) | 5/9 | 1.0 |
| DINO, random half of the pool (sardet) | ImageNet start, no SSL | -3.3 [-3.6, -3.0] | -3.7, -3.7, -2.5 | clear | -0.5 (mixed) | +0.4 (mixed) | 3/9 | 0.5078 |
| object-only, gradient regions (fair_tiles) | RegionDINO object-only | +0.8 [+0.6, +1.1] | +1.0, +1.9, -0.4 | mixed | -0.1 (noise) | -0.1 (noise) | 5/9 | 1.0 |
| object-only, gradient regions (fair_tiles) | ImageNet start, no SSL | +6.9 [+6.6, +7.2] | +6.9, +7.1, +6.5 | clear | +6.5 (clear) | +2.8 (clear) | 9/9 | 0.0039 |
| gradient-size random windows (fair_tiles) | object-only, gradient regions | -4.1 [-4.4, -3.8] | -4.2, -4.7, -3.4 | clear | -2.5 (clear) | -0.7 (clear) | 0/9 | 0.0039 |
| gradient-size random windows (fair_tiles) | ImageNet start, no SSL | +2.8 [+2.5, +3.0] | +2.7, +2.4, +3.2 | clear | +3.9 (clear) | +2.1 (clear) | 9/9 | 0.0039 |
| DINO, RegionSSL engine (atr) | DINO | -1.1 [-1.4, -0.8] | -1.0, -1.1, -1.2 | clear | +0.3 (mixed) | -0.3 (mixed) | 2/9 | 0.1797 |
| DINO, RegionSSL engine (atr) | ImageNet start, no SSL | +13.3 [+13.0, +13.6] | +13.4, +12.8, +13.7 | clear | +12.8 (clear) | +5.6 (clear) | 9/9 | 0.0039 |
| RegionDINO scene+object (atr) | DINO, RegionSSL engine | -0.2 [-0.5, +0.1] | -0.5, -0.4, +0.2 | noise | -0.5 (clear) | -0.2 (noise) | 2/9 | 0.1797 |
| RegionDINO scene+object (atr) | ImageNet start, no SSL | +13.1 [+12.7, +13.4] | +12.9, +12.4, +13.9 | clear | +12.4 (clear) | +5.4 (clear) | 9/9 | 0.0039 |
| scene+object, random windows (atr) | DINO, RegionSSL engine | -0.1 [-0.3, +0.2] | -0.7, +0.5, -0.1 | noise | -1.4 (clear) | -0.3 (clear) | 1/9 | 0.0391 |
| scene+object, random windows (atr) | ImageNet start, no SSL | +13.2 [+12.9, +13.5] | +12.7, +13.3, +13.6 | clear | +11.4 (clear) | +5.3 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (atr) | DINO, RegionSSL engine | -2.0 [-2.3, -1.8] | -3.6, -0.7, -1.8 | clear | -1.8 (clear) | -1.6 (clear) | 0/9 | 0.0039 |
| RegionDINO object-only (atr) | ImageNet start, no SSL | +11.2 [+10.9, +11.6] | +9.8, +12.1, +11.9 | clear | +11.1 (clear) | +4.0 (clear) | 9/9 | 0.0039 |
| object-only, random windows (atr) | DINO, RegionSSL engine | -3.9 [-4.2, -3.6] | -3.8, -4.4, -3.4 | clear | -3.3 (clear) | -1.2 (clear) | 0/9 | 0.0039 |
| object-only, random windows (atr) | ImageNet start, no SSL | +9.4 [+9.1, +9.7] | +9.6, +8.4, +10.2 | clear | +9.5 (clear) | +4.4 (clear) | 9/9 | 0.0039 |

## ATRNet-STAR, test chips with no near-copy in training (overall accuracy, 663 chips, 40 classes, smallest class 4)

| method | vs | 1 % gain [95 % CI] | reps | verdict | 3 % gain | 10 % gain | wins | p |
|---|---|---|---|---|---|---|---|---|
| DINO (atr) | ImageNet start, no SSL | +13.7 [+11.6, +15.7] | +12.1, +13.1, +15.8 | clear | +15.1 (clear) | +6.8 (clear) | 9/9 | 0.0039 |
| LeJEPA (atr) | ImageNet start, no SSL | +14.7 [+12.6, +16.9] | +16.1, +12.8, +15.2 | clear | +13.8 (clear) | +4.3 (clear) | 9/9 | 0.0039 |
| SparK (atr) | ImageNet start, no SSL | +4.1 [+2.2, +6.0] | +5.1, +3.0, +4.1 | clear | +7.9 (clear) | +3.4 (clear) | 9/9 | 0.0039 |
| CondDINO (atr) | DINO | +5.2 [+3.5, +6.8] | +5.6, +6.0, +4.1 | clear | +3.8 (clear) | +0.7 (noise) | 8/9 | 0.0391 |
| CondDINO (atr) | ImageNet start, no SSL | +18.9 [+16.6, +21.0] | +17.6, +19.2, +19.9 | clear | +18.9 (clear) | +7.5 (clear) | 9/9 | 0.0039 |
| CondDINO, scrambled (atr) | DINO | +3.8 [+1.1, +6.6] | +3.8 | clear | -1.1 (noise) | -3.6 (clear) | 1/3 | 1.0 |
| CondDINO, scrambled (atr) | ImageNet start, no SSL | +15.8 [+12.4, +19.2] | +15.8 | clear | +15.2 (clear) | +4.2 (clear) | 3/3 | 0.25 |
| CondDINO, 3 fields (atr) | DINO | +4.4 [+1.4, +7.2] | +4.4 | clear | -0.5 (noise) | -2.4 (noise) | 1/3 | 1.0 |
| CondDINO, 3 fields (atr) | ImageNet start, no SSL | +16.4 [+13.1, +19.8] | +16.4 | clear | +15.8 (clear) | +5.4 (clear) | 3/3 | 0.25 |
| DINO (sardet) | ImageNet start, no SSL | -4.0 [-5.9, -2.3] | -3.8, -5.0, -3.3 | clear | +0.7 (noise) | +1.5 (noise) | 4/9 | 1.0 |
| LeJEPA (sardet) | ImageNet start, no SSL | -10.4 [-12.1, -8.7] | -8.6, -9.7, -12.8 | clear | -8.8 (clear) | -6.1 (clear) | 0/9 | 0.0039 |
| SparK (sardet) | ImageNet start, no SSL | +2.8 [+1.0, +4.5] | +1.8, +4.7, +1.8 | clear | +7.0 (clear) | +2.5 (clear) | 9/9 | 0.0039 |
| RegionDINO scene+object (sardet) | DINO | +3.6 [+2.1, +5.1] | +1.8, +6.6, +2.3 | clear | +4.2 (clear) | +1.0 (noise) | 9/9 | 0.0039 |
| RegionDINO scene+object (sardet) | ImageNet start, no SSL | -0.5 [-2.2, +1.1] | -2.0, +1.7, -1.1 | noise | +4.8 (clear) | +2.5 (clear) | 7/9 | 0.1797 |
| scene+object, random windows (sardet) | DINO | +0.6 [-0.8, +2.1] | +0.3, +2.6, -1.1 | noise | -1.6 (noise) | +0.5 (noise) | 5/9 | 1.0 |
| scene+object, random windows (sardet) | ImageNet start, no SSL | -3.4 [-5.2, -1.6] | -3.5, -2.4, -4.4 | clear | -0.9 (noise) | +1.9 (noise) | 4/9 | 1.0 |
| RegionDINO object-only (sardet) | DINO | +10.5 [+8.6, +12.4] | +9.5, +11.3, +10.6 | clear | +5.1 (clear) | +2.1 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (sardet) | ImageNet start, no SSL | +6.4 [+4.7, +8.3] | +5.7, +6.3, +7.2 | clear | +5.8 (clear) | +3.6 (clear) | 9/9 | 0.0039 |
| object-only, random windows (sardet) | DINO | +3.8 [+2.3, +5.4] | +1.5, +6.8, +3.2 | clear | +3.1 (clear) | +1.0 (noise) | 9/9 | 0.0039 |
| object-only, random windows (sardet) | ImageNet start, no SSL | -0.2 [-2.0, +1.5] | -2.3, +1.8, -0.1 | noise | +3.7 (mixed) | +2.4 (clear) | 6/9 | 0.5078 |
| ViewScale e32 (32-px windows) (sardet) | DINO | +0.0 [-1.6, +1.5] | +1.1, -0.3, -0.8 | noise | -1.6 (noise) | -0.8 (noise) | 3/9 | 0.5078 |
| ViewScale e32 (32-px windows) (sardet) | ImageNet start, no SSL | -4.0 [-5.9, -2.3] | -2.7, -5.3, -4.1 | clear | -0.9 (noise) | +0.7 (noise) | 4/9 | 1.0 |
| ViewScale e64 (64-px windows) (sardet) | DINO | +3.3 [+1.8, +5.0] | +4.2, +5.1, +0.6 | clear | +0.1 (noise) | +0.3 (noise) | 6/9 | 0.5078 |
| ViewScale e64 (64-px windows) (sardet) | ImageNet start, no SSL | -0.7 [-2.4, +1.0] | +0.5, +0.1, -2.7 | noise | +0.8 (noise) | +1.8 (noise) | 5/9 | 1.0 |
| ViewScale e128 (128-px windows) (sardet) | DINO | +6.0 [+4.4, +7.8] | +5.6, +9.5, +3.0 | clear | +2.7 (clear) | +1.3 (noise) | 8/9 | 0.0391 |
| ViewScale e128 (128-px windows) (sardet) | ImageNet start, no SSL | +2.0 [+0.2, +3.8] | +1.8, +4.5, -0.3 | mixed | +3.3 (mixed) | +2.7 (clear) | 7/9 | 0.1797 |
| ViewScale e256 (256-px windows) (sardet) | DINO | +6.5 [+4.9, +8.2] | +6.3, +9.7, +3.5 | clear | +3.0 (clear) | +1.1 (noise) | 9/9 | 0.0039 |
| ViewScale e256 (256-px windows) (sardet) | ImageNet start, no SSL | +2.5 [+0.7, +4.1] | +2.6, +4.7, +0.1 | clear | +3.7 (clear) | +2.5 (clear) | 9/9 | 0.0039 |
| ViewScale e512 (512-px windows) (sardet) | DINO | +6.5 [+4.8, +8.5] | +6.5, +8.0, +5.1 | clear | +2.9 (clear) | +1.6 (noise) | 9/9 | 0.0039 |
| ViewScale e512 (512-px windows) (sardet) | ImageNet start, no SSL | +2.5 [+0.7, +4.3] | +2.7, +3.0, +1.8 | clear | +3.5 (clear) | +3.0 (clear) | 9/9 | 0.0039 |
| object-only, teacher regions (sardet) | RegionDINO object-only | -2.6 [-4.2, -1.0] | +0.0, -3.2, -4.5 | mixed | +1.6 (noise) | +0.0 (noise) | 3/9 | 0.5078 |
| object-only, teacher regions (sardet) | ImageNet start, no SSL | +3.9 [+2.3, +5.6] | +5.7, +3.2, +2.7 | clear | +7.4 (clear) | +3.6 (clear) | 9/9 | 0.0039 |
| teacher-size random windows (sardet) | object-only, teacher regions | -6.8 [-8.5, -5.2] | -7.5, -7.8, -5.1 | clear | -7.3 (clear) | -2.2 (clear) | 0/9 | 0.0039 |
| teacher-size random windows (sardet) | ImageNet start, no SSL | -3.0 [-4.9, -1.3] | -1.8, -4.7, -2.4 | clear | +0.1 (noise) | +1.4 (noise) | 3/9 | 0.5078 |
| DINO (fair_tiles) | ImageNet start, no SSL | +2.4 [+0.6, +4.1] | +2.7, +3.0, +1.4 | clear | +6.3 (clear) | +3.6 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (fair_tiles) | DINO | +3.3 [+1.6, +4.9] | +3.5, +3.3, +3.2 | clear | +1.2 (noise) | +0.1 (noise) | 6/9 | 0.5078 |
| RegionDINO object-only (fair_tiles) | ImageNet start, no SSL | +5.7 [+3.9, +7.4] | +6.2, +6.3, +4.5 | clear | +7.4 (clear) | +3.7 (clear) | 9/9 | 0.0039 |
| object-only, random windows (fair_tiles) | DINO | +1.8 [+0.2, +3.4] | +2.0, +0.6, +2.7 | clear | -0.7 (noise) | -1.0 (noise) | 6/9 | 0.5078 |
| object-only, random windows (fair_tiles) | ImageNet start, no SSL | +4.1 [+2.4, +5.8] | +4.7, +3.6, +4.1 | clear | +5.6 (clear) | +2.7 (mixed) | 8/9 | 0.0391 |
| object-only, teacher regions (fair_tiles) | RegionDINO object-only | +0.3 [-1.2, +2.1] | +0.1, -0.1, +1.1 | noise | -0.3 (noise) | +0.5 (noise) | 6/9 | 0.5078 |
| object-only, teacher regions (fair_tiles) | ImageNet start, no SSL | +6.0 [+4.1, +7.9] | +6.3, +6.2, +5.6 | clear | +7.1 (clear) | +4.1 (clear) | 9/9 | 0.0039 |
| teacher-size random windows (fair_tiles) | object-only, teacher regions | -3.3 [-5.0, -1.7] | -3.8, -2.0, -4.2 | clear | -0.7 (noise) | -2.0 (clear) | 1/9 | 0.0391 |
| teacher-size random windows (fair_tiles) | ImageNet start, no SSL | +2.7 [+0.8, +4.5] | +2.6, +4.2, +1.4 | clear | +6.5 (clear) | +2.2 (mixed) | 8/9 | 0.0391 |
| object-only, gradient regions (sardet) | RegionDINO object-only | -1.1 [-2.8, +0.5] | +1.4, -0.1, -4.4 | noise | +1.7 (noise) | +0.1 (noise) | 5/9 | 1.0 |
| object-only, gradient regions (sardet) | ImageNet start, no SSL | +5.4 [+3.7, +7.3] | +7.1, +6.2, +2.9 | clear | +7.4 (clear) | +3.7 (clear) | 9/9 | 0.0039 |
| gradient-size random windows (sardet) | object-only, gradient regions | -6.9 [-8.7, -5.1] | -7.8, -6.9, -5.9 | clear | -5.9 (clear) | -1.3 (noise) | 0/9 | 0.0039 |
| gradient-size random windows (sardet) | ImageNet start, no SSL | -1.5 [-3.2, +0.1] | -0.8, -0.8, -3.0 | noise | +1.6 (noise) | +2.4 (clear) | 5/9 | 1.0 |
| DINO, land sources only (sardet) | DINO | -1.3 [-2.8, +0.1] | -2.6, +1.5, -2.9 | noise | -0.8 (noise) | +0.2 (noise) | 5/9 | 1.0 |
| DINO, land sources only (sardet) | ImageNet start, no SSL | -5.3 [-7.0, -3.7] | -6.3, -3.5, -6.2 | clear | -0.2 (noise) | +1.7 (noise) | 5/9 | 1.0 |
| DINO, sea sources only (sardet) | DINO | -1.6 [-3.1, -0.1] | +0.0, -2.3, -2.6 | mixed | -2.1 (clear) | +0.5 (noise) | 1/9 | 0.0391 |
| DINO, sea sources only (sardet) | ImageNet start, no SSL | -5.6 [-7.3, -4.1] | -3.8, -7.2, -5.9 | clear | -1.5 (noise) | +1.9 (clear) | 4/9 | 1.0 |
| DINO, dense scenes only (sardet) | DINO | +1.5 [-0.1, +3.0] | +1.5, +5.6, -2.7 | noise | +1.2 (noise) | -1.8 (clear) | 5/9 | 1.0 |
| DINO, dense scenes only (sardet) | ImageNet start, no SSL | -2.6 [-4.2, -0.9] | -2.3, +0.6, -6.0 | mixed | +1.8 (noise) | -0.3 (noise) | 4/9 | 1.0 |
| DINO, sparse scenes only (sardet) | DINO | -3.5 [-5.0, -2.0] | -4.4, -4.7, -1.5 | clear | -2.3 (clear) | -0.8 (noise) | 0/9 | 0.0039 |
| DINO, sparse scenes only (sardet) | ImageNet start, no SSL | -7.5 [-9.3, -5.6] | -8.1, -9.7, -4.8 | clear | -1.7 (noise) | +0.7 (noise) | 3/9 | 0.5078 |
| DINO, random half of the pool (sardet) | DINO | +1.1 [-0.1, +2.4] | -0.1, +2.3, +1.2 | noise | +1.0 (noise) | +0.6 (noise) | 7/9 | 0.1797 |
| DINO, random half of the pool (sardet) | ImageNet start, no SSL | -2.9 [-4.6, -1.3] | -3.9, -2.7, -2.1 | clear | +1.6 (noise) | +2.1 (mixed) | 3/9 | 0.5078 |
| object-only, gradient regions (fair_tiles) | RegionDINO object-only | +1.6 [+0.1, +3.1] | +3.2, +1.1, +0.5 | clear | -1.2 (noise) | -1.2 (noise) | 4/9 | 1.0 |
| object-only, gradient regions (fair_tiles) | ImageNet start, no SSL | +7.2 [+5.3, +9.1] | +9.3, +7.4, +5.0 | clear | +6.3 (clear) | +2.5 (clear) | 9/9 | 0.0039 |
| gradient-size random windows (fair_tiles) | object-only, gradient regions | -4.4 [-6.1, -2.7] | -6.2, -4.8, -2.1 | clear | -1.2 (noise) | +0.2 (noise) | 3/9 | 0.5078 |
| gradient-size random windows (fair_tiles) | ImageNet start, no SSL | +2.9 [+1.0, +4.7] | +3.2, +2.6, +2.9 | clear | +5.1 (clear) | +2.8 (clear) | 9/9 | 0.0039 |
| DINO, RegionSSL engine (atr) | DINO | -0.1 [-1.8, +1.5] | +1.4, +0.6, -2.4 | noise | +0.4 (noise) | -0.3 (noise) | 4/9 | 1.0 |
| DINO, RegionSSL engine (atr) | ImageNet start, no SSL | +13.5 [+11.6, +15.6] | +13.4, +13.7, +13.4 | clear | +15.5 (clear) | +6.5 (clear) | 9/9 | 0.0039 |
| RegionDINO scene+object (atr) | DINO, RegionSSL engine | +0.5 [-1.1, +2.1] | +2.0, +1.5, -2.0 | noise | -0.8 (noise) | -0.2 (noise) | 4/9 | 1.0 |
| RegionDINO scene+object (atr) | ImageNet start, no SSL | +14.0 [+12.0, +16.1] | +15.4, +15.2, +11.5 | clear | +14.7 (clear) | +6.3 (clear) | 9/9 | 0.0039 |
| scene+object, random windows (atr) | DINO, RegionSSL engine | +0.4 [-1.2, +2.1] | +1.5, +1.1, -1.4 | noise | -2.4 (clear) | -0.7 (noise) | 3/9 | 0.5078 |
| scene+object, random windows (atr) | ImageNet start, no SSL | +13.9 [+11.9, +15.9] | +14.9, +14.8, +12.1 | clear | +13.1 (clear) | +5.8 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (atr) | DINO, RegionSSL engine | -2.8 [-4.6, -1.0] | -6.6, -0.5, -1.2 | clear | -2.5 (clear) | -2.0 (mixed) | 1/9 | 0.0391 |
| RegionDINO object-only (atr) | ImageNet start, no SSL | +10.8 [+8.8, +12.8] | +6.8, +13.3, +12.2 | clear | +13.0 (clear) | +4.6 (clear) | 9/9 | 0.0039 |
| object-only, random windows (atr) | DINO, RegionSSL engine | -4.2 [-5.9, -2.5] | -4.2, -3.6, -4.7 | clear | -3.3 (clear) | +0.1 (noise) | 1/9 | 0.0391 |
| object-only, random windows (atr) | ImageNet start, no SSL | +9.3 [+7.4, +11.2] | +9.2, +10.1, +8.8 | clear | +12.2 (clear) | +6.6 (clear) | 9/9 | 0.0039 |

## SARDet-100K chips (mean per-class accuracy, 24,000 chips, 6 classes, smallest class 373)

| method | vs | 1 % gain [95 % CI] | reps | verdict | 3 % gain | 10 % gain | wins | p |
|---|---|---|---|---|---|---|---|---|
| DINO (sardet) | ImageNet start, no SSL | +1.3 [+0.8, +1.8] | +3.5, +1.1, -0.8 | mixed | +0.7 (mixed) | +0.5 (clear) | 7/9 | 0.1797 |
| LeJEPA (sardet) | ImageNet start, no SSL | +0.3 [-0.2, +0.8] | -0.4, +1.8, -0.5 | noise | -0.5 (mixed) | -0.0 (noise) | 4/9 | 1.0 |
| SparK (sardet) | ImageNet start, no SSL | +1.4 [+0.9, +1.9] | +1.1, +3.5, -0.4 | mixed | -0.9 (clear) | +0.2 (noise) | 4/9 | 1.0 |
| RegionDINO scene+object (sardet) | DINO | +0.1 [-0.3, +0.6] | -1.1, +3.1, -1.6 | noise | -0.7 (clear) | +0.1 (noise) | 3/9 | 0.5078 |
| RegionDINO scene+object (sardet) | ImageNet start, no SSL | +1.4 [+0.9, +1.9] | +2.4, +4.1, -2.4 | mixed | +0.0 (noise) | +0.6 (clear) | 7/9 | 0.1797 |
| scene+object, random windows (sardet) | DINO | +1.4 [+0.9, +1.8] | -0.4, +3.7, +0.8 | mixed | -0.8 (mixed) | +0.3 (noise) | 6/9 | 0.5078 |
| scene+object, random windows (sardet) | ImageNet start, no SSL | +2.6 [+2.2, +3.1] | +3.1, +4.8, +0.1 | clear | -0.1 (noise) | +0.7 (clear) | 8/9 | 0.0391 |
| RegionDINO object-only (sardet) | DINO | +0.2 [-0.3, +0.7] | -1.0, +1.0, +0.6 | noise | -0.2 (noise) | -0.2 (noise) | 4/9 | 1.0 |
| RegionDINO object-only (sardet) | ImageNet start, no SSL | +1.5 [+1.0, +1.9] | +2.5, +2.1, -0.2 | mixed | +0.5 (clear) | +0.3 (noise) | 7/9 | 0.1797 |
| object-only, random windows (sardet) | DINO | -1.7 [-2.2, -1.3] | -3.5, -1.4, -0.3 | clear | +0.0 (noise) | +0.3 (clear) | 5/9 | 1.0 |
| object-only, random windows (sardet) | ImageNet start, no SSL | -0.5 [-0.9, -0.0] | -0.0, -0.3, -1.1 | clear | +0.7 (mixed) | +0.8 (clear) | 5/9 | 1.0 |
| object-only, teacher regions (sardet) | RegionDINO object-only | -0.4 [-0.8, -0.0] | -0.7, -1.3, +0.8 | mixed | -0.5 (mixed) | +0.4 (mixed) | 5/9 | 1.0 |
| object-only, teacher regions (sardet) | ImageNet start, no SSL | +1.1 [+0.6, +1.6] | +1.8, +0.8, +0.6 | clear | -0.0 (noise) | +0.7 (clear) | 8/9 | 0.0391 |
| teacher-size random windows (sardet) | object-only, teacher regions | -1.6 [-2.1, -1.1] | +0.0, -2.1, -2.9 | mixed | -1.1 (mixed) | -0.4 (mixed) | 3/9 | 0.5078 |
| teacher-size random windows (sardet) | ImageNet start, no SSL | -0.6 [-1.1, -0.0] | +1.8, -1.3, -2.2 | mixed | -1.2 (clear) | +0.3 (noise) | 3/9 | 0.5078 |
| object-only, gradient regions (sardet) | RegionDINO object-only | -0.7 [-1.0, -0.2] | -0.3, -0.6, -1.0 | clear | -0.0 (noise) | +0.3 (noise) | 3/9 | 0.5078 |
| object-only, gradient regions (sardet) | ImageNet start, no SSL | +0.8 [+0.3, +1.3] | +2.2, +1.5, -1.3 | mixed | +0.5 (mixed) | +0.6 (mixed) | 6/9 | 0.5078 |
| gradient-size random windows (sardet) | object-only, gradient regions | +0.1 [-0.3, +0.5] | +0.9, -0.7, -0.0 | noise | -0.0 (noise) | -0.2 (noise) | 4/9 | 1.0 |
| gradient-size random windows (sardet) | ImageNet start, no SSL | +0.9 [+0.5, +1.4] | +3.1, +0.9, -1.3 | mixed | +0.4 (noise) | +0.4 (clear) | 7/9 | 0.1797 |
| DINO (fair_tiles) | ImageNet start, no SSL | +0.1 [-0.3, +0.6] | +0.4, +0.7, -0.7 | noise | +1.4 (clear) | +0.7 (clear) | 8/9 | 0.0391 |
| RegionDINO object-only (fair_tiles) | DINO | +1.4 [+1.0, +1.8] | +1.3, -0.8, +3.6 | mixed | -2.2 (clear) | -0.5 (clear) | 2/9 | 0.1797 |
| RegionDINO object-only (fair_tiles) | ImageNet start, no SSL | +1.5 [+1.1, +2.0] | +1.6, -0.1, +3.0 | mixed | -0.8 (clear) | +0.2 (noise) | 4/9 | 1.0 |
| object-only, random windows (fair_tiles) | DINO | +0.8 [+0.4, +1.3] | +0.8, +1.8, -0.1 | mixed | -1.2 (clear) | -0.5 (mixed) | 3/9 | 0.5078 |
| object-only, random windows (fair_tiles) | ImageNet start, no SSL | +1.0 [+0.5, +1.5] | +1.2, +2.5, -0.8 | mixed | +0.1 (noise) | +0.2 (noise) | 6/9 | 0.5078 |
| object-only, teacher regions (fair_tiles) | RegionDINO object-only | -1.5 [-1.9, -1.0] | -1.5, +0.3, -3.2 | mixed | +0.4 (noise) | +0.3 (noise) | 6/9 | 0.5078 |
| object-only, teacher regions (fair_tiles) | ImageNet start, no SSL | +0.0 [-0.5, +0.5] | +0.1, +0.2, -0.3 | noise | -0.4 (noise) | +0.5 (mixed) | 5/9 | 1.0 |
| teacher-size random windows (fair_tiles) | object-only, teacher regions | +0.5 [+0.1, +0.9] | +0.6, +0.2, +0.7 | clear | +0.7 (clear) | -0.2 (noise) | 7/9 | 0.1797 |
| teacher-size random windows (fair_tiles) | ImageNet start, no SSL | +0.5 [+0.0, +1.0] | +0.7, +0.4, +0.4 | clear | +0.3 (noise) | +0.3 (mixed) | 7/9 | 0.1797 |
| object-only, gradient regions (fair_tiles) | RegionDINO object-only | -1.9 [-2.3, -1.4] | -0.6, -2.1, -3.0 | clear | +0.5 (mixed) | +0.2 (noise) | 3/9 | 0.5078 |
| object-only, gradient regions (fair_tiles) | ImageNet start, no SSL | -0.4 [-0.9, +0.1] | +1.0, -2.1, -0.1 | noise | -0.2 (noise) | +0.5 (clear) | 5/9 | 1.0 |
| gradient-size random windows (fair_tiles) | object-only, gradient regions | +0.1 [-0.3, +0.5] | -2.1, +3.0, -0.6 | noise | +0.4 (mixed) | +0.1 (noise) | 5/9 | 1.0 |
| gradient-size random windows (fair_tiles) | ImageNet start, no SSL | -0.2 [-0.7, +0.2] | -1.0, +0.9, -0.7 | noise | +0.2 (noise) | +0.5 (clear) | 6/9 | 0.5078 |

## FAIR-CSAR chips (mean per-class accuracy, 4,486 chips, 22 classes, smallest class 12)

| method | vs | 1 % gain [95 % CI] | reps | verdict | 3 % gain | 10 % gain | wins | p |
|---|---|---|---|---|---|---|---|---|
| DINO (fair_tiles) | ImageNet start, no SSL | +1.3 [+0.2, +2.5] | +0.4, +0.6, +3.1 | clear | +1.4 (mixed) | +3.7 (clear) | 8/9 | 0.0391 |
| RegionDINO object-only (fair_tiles) | DINO | +1.7 [+0.5, +2.9] | +3.6, +1.0, +0.4 | clear | +2.9 (clear) | -0.9 (noise) | 7/9 | 0.1797 |
| RegionDINO object-only (fair_tiles) | ImageNet start, no SSL | +3.0 [+1.9, +4.3] | +4.0, +1.6, +3.5 | clear | +4.3 (clear) | +2.8 (clear) | 9/9 | 0.0039 |
| object-only, random windows (fair_tiles) | DINO | +1.2 [+0.1, +2.4] | +2.1, +2.4, -0.8 | mixed | +3.3 (clear) | -1.1 (noise) | 6/9 | 0.5078 |
| object-only, random windows (fair_tiles) | ImageNet start, no SSL | +2.6 [+1.6, +3.7] | +2.5, +2.9, +2.3 | clear | +4.7 (clear) | +2.6 (clear) | 9/9 | 0.0039 |
| DINO, 500 epochs (fair_tiles) | ImageNet start, no SSL | +2.4 [+1.1, +3.6] | +5.7, +1.5, -0.1 | mixed | +3.8 (clear) | +4.0 (clear) | 8/9 | 0.0391 |
| RegionDINO object-only, 500 epochs (fair_tiles) | DINO, 500 epochs | +1.3 [+0.2, +2.4] | -0.6, +1.5, +3.0 | mixed | +1.1 (noise) | +0.1 (noise) | 6/9 | 0.5078 |
| RegionDINO object-only, 500 epochs (fair_tiles) | ImageNet start, no SSL | +3.7 [+2.4, +5.0] | +5.2, +3.0, +2.9 | clear | +4.9 (clear) | +4.1 (clear) | 9/9 | 0.0039 |
| object-only, random windows, 500 epochs (fair_tiles) | DINO, 500 epochs | +1.5 [+0.4, +2.8] | -0.9, +3.2, +2.2 | mixed | -0.1 (noise) | -2.1 (mixed) | 4/9 | 1.0 |
| object-only, random windows, 500 epochs (fair_tiles) | ImageNet start, no SSL | +3.9 [+2.7, +5.3] | +4.8, +4.6, +2.2 | clear | +3.7 (clear) | +1.9 (mixed) | 8/9 | 0.0391 |
| object-only, teacher regions, 500 epochs (fair_tiles) | RegionDINO object-only, 500 epochs | -0.1 [-1.2, +1.1] | -0.7, +0.0, +0.2 | noise | -0.2 (noise) | -0.0 (noise) | 4/9 | 1.0 |
| object-only, teacher regions, 500 epochs (fair_tiles) | ImageNet start, no SSL | +3.5 [+2.4, +4.8] | +4.5, +3.0, +3.2 | clear | +4.6 (clear) | +4.1 (clear) | 9/9 | 0.0039 |
| teacher-size random windows, 500 epochs (fair_tiles) | object-only, teacher regions, 500 epochs | -3.5 [-4.8, -2.1] | -3.7, -4.0, -2.7 | clear | -2.4 (mixed) | -2.9 (clear) | 1/9 | 0.0391 |
| teacher-size random windows, 500 epochs (fair_tiles) | ImageNet start, no SSL | +0.1 [-1.1, +1.4] | +0.8, -1.0, +0.5 | noise | +2.2 (mixed) | +1.2 (noise) | 6/9 | 0.5078 |
| object-only, gradient regions, 500 epochs (fair_tiles) | RegionDINO object-only, 500 epochs | +0.3 [-0.8, +1.6] | +0.8, +0.1, +0.0 | noise | -0.0 (noise) | +1.0 (noise) | 7/9 | 0.1797 |
| object-only, gradient regions, 500 epochs (fair_tiles) | ImageNet start, no SSL | +4.0 [+2.6, +5.5] | +6.0, +3.0, +2.9 | clear | +4.8 (clear) | +5.1 (clear) | 9/9 | 0.0039 |
| gradient-size random windows, 500 epochs (fair_tiles) | object-only, gradient regions, 500 epochs | -2.6 [-3.8, -1.4] | -5.1, -2.1, -0.6 | clear | -2.8 (clear) | -3.3 (clear) | 0/9 | 0.0039 |
| gradient-size random windows, 500 epochs (fair_tiles) | ImageNet start, no SSL | +1.4 [+0.3, +2.6] | +0.9, +0.9, +2.3 | clear | +2.0 (mixed) | +1.8 (mixed) | 7/9 | 0.1797 |
| DINO (sardet) | ImageNet start, no SSL | -2.2 [-3.3, -1.1] | +0.1, -4.1, -2.6 | mixed | -1.5 (clear) | -2.8 (clear) | 1/9 | 0.0391 |
| RegionDINO object-only (sardet) | DINO | +3.9 [+2.8, +5.0] | +3.2, +4.2, +4.1 | clear | +4.2 (clear) | +4.1 (clear) | 9/9 | 0.0039 |
| RegionDINO object-only (sardet) | ImageNet start, no SSL | +1.7 [+0.5, +3.0] | +3.3, +0.2, +1.5 | clear | +2.7 (clear) | +1.3 (noise) | 8/9 | 0.0391 |
| object-only, random windows (sardet) | DINO | +3.1 [+2.0, +4.2] | +1.0, +3.5, +4.9 | clear | +1.5 (mixed) | +3.9 (clear) | 8/9 | 0.0391 |
| object-only, random windows (sardet) | ImageNet start, no SSL | +0.9 [-0.4, +2.2] | +1.1, -0.6, +2.3 | noise | +0.0 (noise) | +1.1 (noise) | 6/9 | 0.5078 |
