# PoolComposition: does what the scene pool contains set the sign of plain scene SSL?

Status 2026-11-27: done. 15 SSL runs (launched 2026-11-26 evening, all completed) and the 15 ATRNet fine-tunes are
in; results in section 6 and tracker conclusion c15. The prediction of section 1 did NOT hold: no subset moves plain
DINO out of the whole-pool band. Built and reviewed 2026-11-26.

## 1. The question

Tracker c03 said "SSL on SARDet-100K scenes transfers to ATRNet chips worse than no SSL". Tracker c13 (2026-11-26)
showed the opposite from a second scene archive: plain DINO on FAIR-CSAR tiles transfers +1.8 / +4.1 / +2.4 above no
SSL. So the sign is a property of the pool. `RegionSSL/pool_hit_rate.py` named a candidate cause, measured with the
method's own windows and the method's own label-free bright regions: on SARDet 27 % of DINO's global views and 42 %
of its local views hold no bright content at all, driven by the ship-at-sea sources (Shipdataset 45 / 65 %, HRSID
65 / 81 %), while the land sources sit near 1 to 20 %; on all 19,036 FAIR tiles the rates are 13 / 20 %. Annotated
objects point the other way (32 % of SARDet global views hold an object, 10 % of FAIR's), so plain DINO seems to
need structure in its views, not objects.

This study tests the cause inside one pool, with everything else held fixed: plain DINO trained on parts of the
SARDet pool that differ in how much structure a random view sees, each for the same number of steps as the full-pool
run, each tested on ATRNet chips exactly as the XA rows.

Prediction if the explanation is right: land and dense transfer at or above no SSL (and above the whole-pool DINO row,
17.8 / 41.8 / 72.3), sea and sparse transfer below it. If all four land near the whole-pool row, the view content is
not the cause and the FAIR difference must come from elsewhere (resolution, sensor, image repetition).

## 2. The five subsets (`make_pool_lists.py`, outputs in `data/`, committed)

| subset | scenes | rule | bright area median / mean | steps per epoch | matched epochs (warmup) |
|---|---|---|---|---|---|
| dense | 47,017 | bright-area fraction above the pool median (15.1 %) | 48.5 % / 51.0 % | 734 | 200 (146,800 steps; 20) |
| sparse | 47,017 | bright-area fraction at or below the median | 2.7 % / 4.1 % | 734 | 200 (146,800 steps; 20) |
| random | 47,017 | a random half of the pool (seed 0): the size control | about the pool's 15 % / 27 % | 734 | 200 (146,800 steps; 20) |
| land | 57,036 | source in OGSOD, MSAR, SAR-AIRcraft, SIVED, SADD | 34.0 % / 36.6 % | 891 | 165 (147,015 steps; 16) |
| sea | 36,998 | source in Shipdataset, HRSID, SSDD, AIR_SARShip | 3.1 % / 13.6 % | 578 | 254 (146,812 steps; 25) |

The primary test is dense vs sparse vs random: three pools of exactly 47,017 scenes, so image count and passes per
image are identical and only the content differs; the random half has the whole pool's content mix, so it also
shows what "fewer images, more passes" does on its own. Land vs sea is the interpretable pair a reader pictures
("ships on water versus airports and cities") but it changes image count as well as content, and sensor and
resolution travel with it (MSAR is HISEA-1, OGSOD and SAR-AIRcraft are Gaofen-3, Shipdataset is half Sentinel-1).

Bright-area fraction = share of the 512-px frame covered by the brightness-rule regions with extent >= 12 px (the
regions RegionDINO object-only trains on), from `RegionSSL/regions/regions.npz`. Land / sea read the pool manifest's
source column (metadata, no labels); dense / sparse read only the region file (pixels only); random reads nothing.
Dense / sparse keeps every source in both halves, but not in equal shares (Shipdataset 7,649 dense vs 24,085 sparse,
OGSOD 14,097 vs 567), so sensor and resolution still move with the split; it isolates the view content better than
land / sea, not perfectly. A per-source stratified median split would be the next refinement if the result asks for
it. `data/scene_bright_area.csv` holds the per-scene numbers for figures.

What DINO's own views see on each subset (`RegionSSL/pool_hit_rate.py --pool sardet_<subset>`, outputs in
`RegionSSL/outputs/pool_hit_rate_sardet_<subset>.json`; background-only = less than 1 % of the window bright):

| pool | global view background-only | local view background-only | near-empty scenes | global views with an annotated object |
|---|---|---|---|---|
| whole pool | 27.0 % | 42.3 % | 9.5 % | 32 % |
| land | 14.4 % | 27.0 % | 4.3 % | 35 % |
| sea | 46.2 % | 65.6 % | 17.5 % | 30 % |
| dense | 2.5 % | 11.0 % | 0.0 % | 38 % |
| sparse | 51.4 % | 73.5 % | 19.0 % | 27 % |
| random half | 27.0 % | 42.3 % | 9.4 % | 33 % |
| FAIR-CSAR tiles (all 19,036) | 13.4 % | 19.8 % | 7.3 % | 10 % |

So the land subset sits at FAIR's level, dense is cleaner than FAIR, and sparse and sea are the opposite; the object
column barely moves, which is the point: the subsets differ in structure per view, not in objects per view. The
sharpest prediction from this table: DINO on land should transfer about like DINO on FAIR did (+1.8 / +4.1 / +2.4).

Matched steps: the whole-pool DINO run did 100 epochs x 1,469 = 146,900 steps with a 10-epoch (14,690-step) lr
warmup; each subset gets round(146,900 / steps_per_epoch) epochs and round(14,690 / steps_per_epoch) warmup epochs,
both recorded in `data/counts.json` and checked by `train_ssl.py` against the config (a config that disagrees refuses
to start). The cosine schedule then covers the same number of steps everywhere. One schedule item is not matched:
`freeze_last_layer` is 1 epoch, so the head's last layer stays frozen for 578 to 891 steps instead of 1,469; at
this scale that is cosmetic. Caveat, as in the FAIR 500-epoch runs: a smaller pool means more passes over each
image (land 165, sea 254, halves 200, whole pool 100); the random half measures that effect on its own.

## 3. Method and pairing

`train_ssl.py` runs RegionDINO in mode "scene" with the RegionSSL engine: whole-scene views only, global 224 px and
local 96 px with zoom 0.75 to 1.33, 8 local crops, the DINO head, loss and optimizer of `SARDet/DINO_SARDet/config_ssl.json`
(the configs agree key for key; `RegionSSL/DINO_reference` records that this mode is DINO_SARDet). The paired
reference is therefore the existing "XA DINO on SARDet" row (whole pool, 100 epochs), and `SARDet_to_ATR/compare.py`
pairs the four new rows against it per split. No new baseline run is needed. The pools are `sardet_land / sea /
dense / sparse / random` (`RegionSSL/rssl/pools.py`, `SARDetSubsetPool`): the same images, frame and exclusions as
`sardet` (the audited SSL pool: official train scenes only, as `shared/manifests.quick_audit` asserts; val and test
never read), only the scene list differs; the run's manifest records the list file and its hash.

Fine-tune: `SARDet_to_ATR/finetune_atr.py --method dino_<subset>` on the same ATRNet labeled sets and splits as every
XA row (run names `XA_dino_<subset>_sardetssl_mobilenetv2`; the run record names the subset). Three splits, three
budgets. The SARDet chip test and detection are not planned for these rows (c09: the chip test cannot separate
methods; detection would need the detector fine-tune and is a different question).

## 4. Cost and order

15 SSL chains of about 7 GPU-h each (the three whole-pool DINO_SARDet runs record 7.0 to 7.2 GPU-h for the same
146,900 steps; one slower node took 23 h), about 105 GPU-h in all, then 15 fine-tune jobs of about 20 minutes.
Order: dense, sparse and random first (the clean test, 9 chains, about 63 GPU-h), land and sea next (6 chains, about
42 GPU-h); both pairs are wanted for the paper figure. With three splits and about 1 point of split noise, the sign
of an effect and differences of 2 points or more are detectable; finer differences are not.

## 5. Where things are

See WHAT_IS_THIS.txt. Run folders `outputs/ssl/<stamp>_dino_<subset>_ssl_mobilenetv2_split<s>_seed<s-1>/`; fine-tunes
in `SARDet_to_ATR/outputs/finetune/<stamp>_XA_dino_<subset>_sardetssl_mobilenetv2[_labeled_set_<b>pct][_split<s>]_seed0/`.

## 6. Results (2026-11-27, tracker c15)

ATRNet-STAR SOC-40 test accuracy, mean over three splits at 1 / 3 / 10 % labels (`SARDet_to_ATR/outputs/compare/cross_dataset.md`):

| pool for plain DINO | scenes | epochs | 1 % | 3 % | 10 % | minus whole pool | minus no SSL |
|---|---|---|---|---|---|---|---|
| whole SARDet pool (reference) | 94,034 | 100 | 17.8 | 41.8 | 72.3 | - | -3.0 / -1.6 / +0.5 |
| dense scenes only | 47,017 | 200 | 16.9 | 42.3 | 72.0 | -0.9 / +0.4 / -0.3 | -3.9 / -1.2 / +0.2 |
| sparse scenes only | 47,017 | 200 | 15.6 | 40.3 | 72.2 | -2.2 / -1.6 / -0.1 | -5.2 / -3.2 / +0.4 |
| random half (size control) | 47,017 | 200 | 17.4 | 42.9 | 72.1 | -0.3 / +1.1 / -0.1 | -3.3 / -0.5 / +0.4 |
| land sources only | 57,036 | 165 | 15.8 | 40.6 | 72.1 | -2.0 / -1.3 / -0.2 | -5.0 / -2.8 / +0.4 |
| sea sources only | 36,998 | 254 | 16.4 | 42.5 | 72.0 | -1.4 / +0.6 / -0.3 | -4.3 / -0.9 / +0.3 |
| no SSL (ImageNet start) | - | - | 20.7 | 43.4 | 71.7 | | |
| plain DINO on FAIR-CSAR tiles, 500 epochs (the comparison point) | 19,036 | 500 | 22.6 | 47.5 | 74.2 | +4.8 / +5.6 / +1.9 | +1.8 / +4.1 / +2.4 |

Spread across the six SARDet pools: 2.2 / 2.7 / 0.3 points. Every subset is below no SSL at 1 % on every split (0 of 15
pairs positive); at 3 % clearly only the sparse half (-2.9 / -2.1 / -4.5), the other four within three-split noise
of it (2 of 15 pairs positive); at 10 % all within half a point of it. Dense minus sparse (disjoint halves of the
same size, same passes): +1.3 / +2.0 / -0.2, splits positive 2 of 3 / 3 of 3 / 1 of 3: a small effect in the predicted direction at 1 and 3 %, far short of the 4.8 /
5.6-point gap to the FAIR row. Land minus sea: -0.6 / -1.9 / +0.1 (1 of 3, 0 of 3, 2 of 3): a tie at 1 %, opposite to the prediction at 3 %. Random half
minus whole pool: -0.3 / +1.1 / -0.1: half the images with twice the passes costs nothing. Land, whose view statistics
match FAIR's (background-only views 14 / 27 % vs 13 / 20 %), is 6.8 / 6.9 / 2.1 below DINO on FAIR (9 of 9 pairs);
dense, cleaner than FAIR in that respect (2.5 / 11 %), is still 3.9 below no SSL at 1 % on every split; the sparse
half is 2.2 / 1.6 below the whole pool, so the empty-view share has a small effect in the predicted direction.

Reading: the empty-view explanation of section 1 is at most a minor part of the cause. At the precision three splits give (differences of
about 2 points are detectable), no re-selection of the SARDet pool by bright-area density, by land or sea source, or by
size changes the sign of plain DINO's transfer; whatever makes this archive a poor pool for plain DINO is shared by all
five of its large, overlapping parts. Candidates not tested here: the mix of sensors and resolutions (0.1 to 25 m)
across nine detection datasets, and the one property every part keeps and FAIR lacks: 78 % of the pool's images are
smaller than 512 px (76 % are 256 x 256) and are upscaled to 512 px before views are cut (72 to 88 % in every part),
against FAIR-CSAR's single sensor, single 1 m resolution and native 512-px tiles. The constructive side is unchanged: the object-only view policy lifts
the same whole pool to 27.2 / 49.0 / 73.7, so changing where the views are cut inside each image does what changing
which images are in the pool did not. Limits: one architecture, one target test, three splits; dense / sparse moves
source shares as well as content (section 2); FAIR had 500 epochs on 19k tiles, these pools 100 to 254 epochs on 37k
to 94k scenes (steps matched, repetitions not). Cheapest next probes of the archive-level cause: plain DINO on the one
SARDet source that matches FAIR-CSAR in sensor, resolution and native size (SAR-AIRcraft: Gaofen-3, 1 m, native 512-px
scenes; OGSOD is 3 m and 256-px), the downsampled FAIR pool (configs exist), the
reverse direction. None is needed for the method claim.
