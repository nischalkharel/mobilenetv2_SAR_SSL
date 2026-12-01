# What the crops actually show: plain DINO vs brightness-rule windows (verification, 2026-12-01)

Question (Nischal): when we use the brightness-rule windows, how many of the crops DINO trains on have an object in
the middle, how many show bright things that are not labeled objects, and how many are plain background? The same
for plain DINO's own crops. In short: does the rule raise the chance that real objects reach DINO's training?

Answer: yes, clearly. On all 94,034 SARDet-100K SSL scenes, 27.1 % of the rule's crops have a labeled object in the
middle, against 4.2 % of plain DINO's crops and 4.0 % of same-size random windows (about 6.5 times more). Plain
background falls from 55.7 % (plain DINO) to 32.2 %. The gain is large on sea scenes (46 % vs 2.6 % object in the
middle) and small on land scenes (14.9 % vs 5.3 %), where the rule often lands on bright structure that SARDet-100K
does not label.

## How it was measured

- Script: `RegionSSL/crop_content.py` (CPU only, about 5 minutes on 16 processes). Output:
  `RegionSSL/outputs/crop_content/crop_content.json` and `.md`, plus six example figures.
- **Exact replay, not a re-implementation.** The real training datasets run unchanged:
  - plain DINO: `SARDet/shared/ssl_data.py` `SSLPoolDataset`, with DINO_SARDet's 2 large + 8 small crops;
  - rule windows: `RegionSSL/rssl/region_data.py` `RegionViewDataset`, with `RegionDINO_object/config_ssl.json`;
  - random control: the same, with `config_ssl_random.json`.

  Only the two functions that pick a window are wrapped to record each window on its way through. Images, random
  streams and augmentations are the training ones. The window counts are checked: 10 crops per image for plain DINO
  and 18 for the rule, exactly as in training.
- **Data:** all 94,034 pool scenes, seed 0 (split 1), epoch 0. That is 940,340 plain DINO crops and 1,692,612 rule
  crops. Annotations are read only here, never by training.
- **Region file:** the PC's copy of `RegionSSL/regions/regions.npz` (sha 8dbbd256...). It has 5,620,994 regions,
  one more than the CRC file used in training (5,620,993, sha a432dc76...). That is negligible here, but logged.

### The five labels (each crop gets exactly one; they add to 100 %)

| label | rule (checked in this order) |
|---|---|
| object in the middle | the crop's center lies inside a labeled object box |
| whole object, off-center | at least half of some labeled box is inside the crop, but it is not centered |
| part of an object only | only a smaller piece (under half) of a labeled box is inside |
| bright structure, no labeled object | no labeled object, but the crop holds a bright cluster (below) |
| plain background | no labeled object and no bright cluster |

**Bright cluster** is a definition independent of the brightness rule:
- start from the pixels brighter than the image's own top 1 %;
- group them into connected clusters, and keep clusters of at least 16 pixels (isolated speckle peaks don't count);
- a crop is "bright" if at least 16 of its pixels belong to such clusters.

Sensitivity (8 or 32 pixels instead of 16) changes only how the no-object crops split between "bright" and
"background". It never changes the object columns or the ordering of the methods (see below).

## Results, all 94,034 scenes

Shares of crops. "Large / small" are plain DINO's 2 large and 8 small crops. "Wide / close-up" are the rule's 2 wide
and 4 close-up windows per spot, 3 spots per image.

| crops | object in the middle | whole object, off-center | part of object only | bright, no labeled object | plain background | window side in 512-px frame, median (5-95 %) |
|---|---|---|---|---|---|---|
| **plain DINO, all crops** | **4.2 %** | 8.7 % | 10.0 % | 21.4 % | **55.7 %** | 107 (75-265) |
| plain DINO, large (224 px) | 4.5 % | 27.3 % | 14.1 % | 26.6 % | 27.5 % | 233 (175-291) |
| plain DINO, small (96 px) | 4.2 % | 4.0 % | 9.0 % | 20.1 % | 62.7 % | 100 (75-125) |
| **rule windows, all crops** | **27.1 %** | 13.6 % | 6.8 % | 20.2 % | **32.2 %** | 56 (32-380) |
| rule, wide (96 px) | 26.4 % | 23.0 % | 4.1 % | 19.3 % | 27.2 % | 104 (48-512) |
| rule, close-up (64 px) | 27.5 % | 8.9 % | 8.2 % | 20.7 % | 34.7 % | 43 (32-278) |
| **random windows, same sizes, all crops** | **4.0 %** | 12.8 % | 6.1 % | 12.7 % | **64.3 %** | 54 (32-477) |
| random, wide | 4.1 % | 22.6 % | 6.6 % | 14.5 % | 52.2 % | 96 (48-512) |
| random, close-up | 4.0 % | 8.0 % | 5.8 % | 11.9 % | 70.3 % | 40 (32-340) |

95 % intervals (image level) are about ±0.1 to 0.2 points: with 94,034 scenes, sampling noise is not an issue.

Grouped:

| | any labeled object in the crop | a whole object (middle or off-center) | plain background |
|---|---|---|---|
| plain DINO | 22.9 % | 12.9 % | 55.7 % |
| rule windows | 47.5 % | 40.7 % | 32.2 % |
| random, same sizes | 22.9 % | 16.8 % | 64.3 % |

**Size matters as well as count.** Plain DINO's large crops show a whole object 32 % of the time, but in a crop of
about 233 px, while the median object is 58 px long in the frame. So the object fills only a small corner. The
rule's wide windows (median 104 px) are cut around the spot and centered on it.

## Why 18 crops per image for the rule but 10 for plain DINO

The two recipes are structured differently.

**Plain DINO:** 1 image = 1 training example with 10 crops: 2 large crops (224 px) for the teacher, and all 10 for
the student.

**Rule windows** (and the random control): 1 image = 3 training examples, one per chosen spot, each with 6 crops:
2 wide crops (96 px) for the teacher, and all 6 for the student.

| per image per epoch | plain DINO | rule windows / random control |
|---|---|---|
| training examples | 1 | 3 (one per spot) |
| crops per example | 10 (2 large + 8 small) | 6 (2 wide + 4 close-up) |
| crops per image | 10 | 18 |
| crop sizes the network sees | 224 and 96 px | 96 and 64 px |
| pixels through the network | 2 x 224² + 8 x 96² = 174,080 | 3 x (2 x 96² + 4 x 64²) = 104,448 (60 %) |
| crop pairs the loss compares | 2 x 10 - 2 = 18 | 3 x (2 x 6 - 2) = 30 |
| examples per batch of 64 images | 64 | 192 |

The numbers 3 spots and 4 close-ups were set when the method was built (DESIGN.md section 7, 2026-11-17). They were
not tuned, and no reason is recorded beyond the design table.

**Consequence for comparisons:**
- **Rule vs random windows:** one-variable. Only the placement differs; counts, sizes and loss structure are
  identical.
- **Rule vs plain DINO:** changes several things at once: placement, crop sizes, crops per example, examples per
  batch and compute. The window-size sweep (ViewScale, fixed windows 32 to 512 px) covers crop size.
- **Not yet covered:** the effect of the view count and examples-per-batch structure on its own. Verification item.

## Sea vs land

| crops | object in the middle | whole object, off-center | part | bright, no labeled object | plain background |
|---|---|---|---|---|---|
| sea sources, plain DINO | 2.6 % | 7.9 % | 9.4 % | 9.2 % | 70.8 % |
| sea sources, rule windows | **46.0 %** | 15.3 % | 8.0 % | 10.3 % | 20.4 % |
| sea sources, random windows | 2.5 % | 12.6 % | 5.7 % | 5.6 % | 73.7 % |
| land sources, plain DINO | 5.3 % | 9.2 % | 10.4 % | 29.3 % | 45.8 % |
| land sources, rule windows | **14.9 %** | 12.5 % | 6.1 % | 26.6 % | 39.9 % |
| land sources, random windows | 5.0 % | 13.0 % | 6.3 % | 17.4 % | 58.2 % |

Sea = Shipdataset, HRSID, SSDD, AIR_SARShip (36,998 scenes). Land = MSAR, OGSOD, SAR-AIRcraft, SIVED, SADD (57,036).

Per source, all crops: object in the middle / whole off-center / part / bright no object / background (%):

| source | scenes | plain DINO | rule windows | random windows |
|---|---|---|---|---|
| Shipdataset | 31,734 | 3 / 7 / 10 / 10 / 71 | 45 / 15 / 8 / 11 / 22 | 3 / 12 / 6 / 6 / 74 |
| MSAR | 27,159 | 5 / 8 / 9 / 23 / 56 | 18 / 13 / 6 / 18 / 45 | 4 / 12 / 6 / 13 / 65 |
| OGSOD | 14,664 | 4 / 12 / 7 / 48 / 29 | 5 / 14 / 4 / 34 / 42 | 4 / 15 / 4 / 29 / 48 |
| SAR-AIRcraft | 13,581 | 7 / 7 / 16 / 25 / 46 | 17 / 9 / 9 / 38 / 28 | 6 / 12 / 9 / 15 / 58 |
| HRSID | 3,640 | 1 / 13 / 5 / 5 / 76 | 60 / 20 / 7 / 6 / 8 | 1 / 16 / 3 / 3 / 77 |
| SSDD | 916 | 3 / 20 / 12 / 6 / 58 | 41 / 18 / 9 / 8 / 24 | 3 / 17 / 7 / 4 / 69 |
| SIVED | 837 | 10 / 37 / 18 / 9 / 27 | 20 / 28 / 10 / 7 / 36 | 11 / 22 / 15 / 5 / 47 |
| SADD | 795 | 15 / 15 / 19 / 14 / 37 | 46 / 9 / 8 / 20 / 17 | 16 / 14 / 13 / 9 / 48 |
| AIR_SARShip | 708 | 5 / 12 / 13 / 5 / 64 | 41 / 12 / 7 / 10 / 30 | 5 / 14 / 8 / 3 / 70 |

- On ship scenes (bright ship on dark water), the rule centers about half of all crops on the labeled ship.
- On OGSOD (bridges, oil tanks, harbors on land), the rule does not raise the object-in-the-middle share at all
  (5 % vs 4 %). It lands on other bright structure.
- On SAR-AIRcraft airports, the rule mostly picks bright lights, buildings and markings, not the labeled aircraft.
  See the airport figure.

Sensitivity of the bright-cluster size, all crops (bright no object / background):

| | 8 px | 16 px (main) | 32 px |
|---|---|---|---|
| plain DINO | 30.6 / 46.5 | 21.4 / 55.7 | 12.7 / 64.4 |
| rule windows | 26.7 / 25.7 | 20.2 / 32.2 | 14.2 / 38.2 |
| random windows | 18.8 / 58.2 | 12.7 / 64.3 | 7.5 / 69.5 |

## Sizes, cleared up

**The 512-px working frame.**
- Every SARDet-100K image is scaled so that its LONGER side is 512 px. The code computes
  `scale = min(512 / shorter, 512 / longer)`, which equals 512 / longer, matching the detector's
  `min_size = max_size = 512`.
- The docstring of `SARDet/shared/ssl_data.py` says "shorter side 512, longer side <= 512". That holds for square
  images but is misleading for non-square ones (SSDD is 500 x about 320 and becomes 512 x about 330). Note for the
  write-up: say "longer side 512".

| source | scenes | native size (most common) | scale to the frame |
|---|---|---|---|
| Shipdataset | 31,734 | 256 x 256 (all) | x2.00 (upscaled) |
| MSAR | 27,159 | 256 x 256 (25,339), 512 x 512 (1,820) | x2.00 / x1.00 |
| OGSOD | 14,664 | 256 x 256 (all) | x2.00 (upscaled) |
| SAR-AIRcraft | 13,581 | 512 x 512 (all) | x1.00 |
| HRSID | 3,640 | 800 x 800 (all) | x0.64 |
| SSDD | 916 | about 500 x 300-330 | about x1.02 |
| SIVED | 837 | 512 x 512 | x1.00 |
| SADD | 795 | 224 x 224 | x2.29 (upscaled) |
| AIR_SARShip | 708 | 512 x 512 (438), 1000 x 1000 (270) | x1.00 / x0.51 |

So 72,532 of the 94,034 scenes (77 %) are small pictures enlarged 2 to 2.3 times before any crop is cut. In those, 1
original pixel is about 2 frame pixels.

**Objects:**
- 0 of 94,034 scenes have no labeled object; the mean is 2.10 objects per scene, the median 1.
- Object longest side in the frame: 14 / 33 / 58 / 87 / 154 px at the 5 / 25 / 50 / 75 / 95 % points.

**Brightness-rule spots:**
- 59.8 per scene on average; a median of 16 are at least 12 px across (only those are used).
- 165 scenes (0.18 %) have no usable spot and fall back to random windows.

**The crops:**

| crop | window side in the frame | resized to | per image per epoch |
|---|---|---|---|
| plain DINO, large | 224 x 0.75 to 1.33 = 168 to 298 px (measured median 233) | 224 x 224 | 2 |
| plain DINO, small | 96 x 0.75 to 1.33 = 72 to 128 px (median 100) | 96 x 96 | 8 |
| rule, wide | spot's longest side x 1.4 to 2.2, at least 48 px, at most the frame (median 104) | 96 x 96 | 2 per spot, 3 spots |
| rule, close-up | spot's longest side x 0.5 to 1.0, at least 32 px (median 43) | 64 x 64 | 4 per spot, 3 spots |
| random control | same size recipe, sizes drawn from all spots pooled, random places (median 96 / 40) | 96 / 64 | same |

The rule's floors (48 px wide, 32 px close-up) come from max_magnification = 2, so no crop is enlarged more than 2
times. In a 256-px source picture, 48 frame px is 24 original pixels.

**Fine-tune and test inputs** (for comparison):
- **ATRNet-STAR:** 128 x 128 chips (all 400 sampled of the 97,375 SOC-40 chips), resized to 224.
- **FAIR-CSAR chip test and SARDet-100K chip test:** we cut these ourselves. Each is a square centered on a labeled
  object, with side max(64, 1.5 x the box's longer side) in original pixels, resized to 128 and then 224.
- **FAIR-CSAR SSL pool:** 1024 x 1024 slices at 1 m, cut 2 x 2 into 512-px tiles (19,036 unique tiles); scale x1.00.

## Are the datasets alike?

- **ATRNet-STAR:** object-centered by design. Every chip is 128 x 128 with one vehicle in the middle, as published.
- **FAIR-CSAR:** not object-centered as published. It is large 1 m Gaofen-3 scenes (1024 x 1024 slices) with many
  objects or none; in a 2,000-tile sample, 68 % of the 512-px tiles have no labeled object. It becomes
  object-centered only in our chip test, because we cut a chip around each labeled object.
- **SARDet-100K:** scene pictures, but not raw SAR.
  - It merges 9 detection datasets whose authors already cut big scenes into small patches (224 to 1000 px), and
    every patch kept has at least one labeled object.
  - The objects are small (median 58 of 512 px) and off-center, surrounded by sea, land, port or city.
  - The pictures are 8-bit JPG/PNG from several sensors (Sentinel-1, Gaofen-3, HISEA-1, TerraSAR-X and others) at
    very different resolutions.
  - So: curated to contain targets, but not centered on them, unlike ATRNet-STAR chips.

## Figures (`RegionSSL/outputs/crop_content/`)

Each figure shows:
- the original scene with its labeled objects and the rule's spots;
- the windows of all three methods drawn on the scene;
- every crop as the network receives it, labeled with its window size, output size and content.

The scenes, all at seed 0, epoch 0:

| file | scene |
|---|---|
| `example_0000042_HRSID.png` | ship at sea: the rule puts all 18 crops on the ship; plain DINO shows it in 2 small crops of 10 |
| `example_0000110_HRSID.png` | harbor with a city: the rule lands on bright port and city blocks; many crops get labeled "background" because the "bright" test is relative to this already bright image |
| `example_0000312_SAR-AIRcraft.png` | airport: the rule picks lights and buildings, not the labeled aircraft |
| `example_0000006_Shipdataset.png` | 256-px picture upscaled 2x: 2 of the 3 spots drawn are speckle blobs (enlarged speckle passes the 12 px minimum), and the ship's spot box is much larger than the ship, so its windows are huge |
| `example_0000003_MSAR.png` | land scene |
| `example_0000002_OGSOD.png` | land scene |

## Caveats and follow-ups for the verification list

1. **"Labeled object" means one of SARDet-100K's six classes.** Many "bright, no labeled object" crops are real
   unlabeled structure, which can still teach useful SAR features.
2. **The bright test is relative to each image's own top 1 %.** In very bright scenes (cities, ports), moderately
   bright crops count as "background". The per-source table and the sensitivity table bound this. Pictures are the
   check.
3. **The 12 px spot minimum is in frame pixels.** On the 77 % of scenes enlarged 2 times, that is 6 original
   pixels, so enlarged speckle blobs pass it (see the Shipdataset figure). A candidate fix to test: a minimum in
   original pixels, or a contrast test on the spot.
4. **"Middle" for the rule's close-ups:** the close-up center is drawn anywhere inside the spot box. When the spot
   box is much larger than the object (merged bright areas), "middle" is missed even though the object is in view.
5. **One seed and one epoch** (seed 0, epoch 0). Other epochs redraw the spots, but with 94,034 scenes the shares
   will not move noticeably.
6. **Not yet measured this way:** the SARMAE and DINOSAR-map finders (their full SARDet-100K region files are only
   on CRC), and the FAIR-CSAR tiles (likewise). The script can take them once the files are on the PC.
7. **The random control draws window sizes from all spots pooled,** so its median window differs slightly from the
   rule's (96 vs 104 px wide, 40 vs 43 px close-up), as noted before in `finder_windows.md`.

## TL;DR

- **What we tested and why:** whether the brightness rule really puts more objects into DINO's training crops than
  plain DINO's whole-image crops. We replayed the exact training crops on all 94,034 SARDet-100K scenes and labeled
  every crop.
- **What we found:**
  - 27 % of the rule's crops have a labeled object in the middle, against 4 % for plain DINO and 4 % for same-size
    random windows.
  - Plain background drops from 56 % to 32 %.
  - On ship-at-sea scenes the rule centers about half its crops on the ship. On land scenes it mostly finds bright
    unlabeled structure instead.
- **How good or bad for the story:** good. The rule does what we claimed, measured on every scene with the real
  training code, not a sample. It also shows where the rule is weak: enlarged speckle, airports, OGSOD.
- **What is next:**
  - review the six figures;
  - decide whether the speckle issue on enlarged pictures is worth a rule fix;
  - run the same measure for the other two finders and for FAIR-CSAR once their region files are on the PC.
