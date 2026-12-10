# SSLMethods: clean LeJEPA and SparK runs next to the clean DINO runs

Started 2026-12-10. Status: **implemented and smoke-tested on the PC; no full run has been made.** The crop
measurement (no training) is complete for SARDet-100K and ATRNet-STAR; FAIR-CSAR needs one CRC job.

## Why

The clean results (CropPlacement, rows 1 to 4) are DINO only. The story also needs the other two SSL methods under
the same conditions: same start (MobileNetV2 from ImageNet), same pictures, same number of training steps, same
tests. The older LeJEPA and SparK runs used a different view recipe (pictures first resized to 512 px, fixed-size
windows), so they cannot stand next to the clean DINO numbers.

## What is the same as the clean DINO runs, and what differs

| | Clean DINO rows (CropPlacement) | Rows here |
|---|---|---|
| Start | MobileNetV2, ImageNet weights | same |
| SSL pictures | SARDet-100K (94,034), FAIR-CSAR tiles (19,036), ATRNet-STAR chips (about 65,400) | same lists |
| Training length | 100 / 500 / 144 epochs = about 147,000 steps, batch 64 | same |
| Crops cut from | the original picture, `CropPlacement/crop_data.py` | same code |
| Number and size of crops | DINO: 2 crops of 40-100 % of the picture + 8 crops of 5-40 %, to 224 and 96 px | LeJEPA: 8 crops of 30-100 %, all to 224 px. SparK: 1 crop of 67-100 %, to 224 px |
| After the crop | flip, brightness and contrast change, blur | LeJEPA: same. SparK: flip only (its published recipe) |
| Method settings | published DINO | every value of `SARDet/LeJEPA_SARDet/config_ssl.json` and `SARDet/SparK_SARDet/config_ssl.json`; warm-up covers the same share of training in every picture set |
| Engine, records, resume, export | `RegionSSL/rssl/region_engine.py` | same |

Rows (letter = SSL pictures: S SARDet-100K, F FAIR-CSAR, V ATRNet-STAR chips):

| Row | Method | Crop positions |
|---|---|---|
| 5 | LeJEPA | random |
| 6 | LeJEPA | on up to 5 brightness spots (the spot files of DINO row 2; crop sizes come from the same rule, only positions move) |
| 7 | SparK | random |

There is no placed SparK row. The measurement below shows why: SparK's one large crop almost always contains an
object already.

## Files

- `train_ssl.py`: the trainer. Reuses the LeJEPA and SparK method code through `FAIR_chips/scene_ssl_methods.py`; the
  only new code hands each method's crop plan to `CropPlacement/crop_data.py`.
- `configs/`: nine settings files, `<row>_<method>_<pictures>.json`.
- `measure.py`: what each method's crops show (CPU, no training). Outputs in `outputs/measure/`.
- `frozen.py`: frozen test of rows 5 to 7 next to DINO rows 1 and 2 and the ImageNet start, with the functions of
  `CropPlacement/analysis/frozen_probe.py`. It scores the DINO rows again and stops with an error if they do not
  reproduce the earlier file.
- `crc/`: `launch.sh` (SSL chains), `ssl.sbatch`, `tests.sh` (fine-tunes on the three classification tests),
  `frozen.sbatch`, `measure_fair.sbatch`.
- Registered in the shared lookups as `cp_<S|F|V><5|6|7>` (`SARDet_to_ATR/find_backbone.py`, `finetune_atr.py`,
  `SARDet_chips/finetune_chips.py`, `FAIR_chips/fair_paths.py`, `FAIR_chips/compare.py`), so every existing test
  script accepts them. `CropPlacement/verify.py` and the clean results page list rows 1 to 4 only and are unchanged.

## Crop measurement (complete for two picture sets)

`python SSLMethods/measure.py --pool sardet` replays the exact crops of one epoch (default the first), repeat 1, for
every picture of the pool. Crop positions depend only on the repeat's seed, the epoch number and the picture, never
on the network, so the epoch only changes which random draws are counted (`--epoch 37` was measured as a check and
gives the same shares within 0.1 point on SARDet-100K and 0.3 point on ATRNet-STAR). Numbers: `outputs/measure/*.md`.

Two counts per crop:

1. **Two-way (the headline).** For every labeled box, the share of that box's area inside the crop; the crop keeps
   the largest share (one object at a time, shares of different objects are never added). "At least 50 % of a box"
   or "less than 50 % of every box, or no object" (the latter split into "touches a box" and "no labeled object").
   Example: 10 % of object A and 41 % of object B = less than 50 %. Two objects at 55 % each = one crop with at
   least 50 % (how often two or more objects reach 50 % is its own column).
2. **Five labels** (the code of `CropPlacement/measure.py`, checked in this order): crop center inside a box; else
   at least 50 % of one box inside; else any overlap; else no box touched but a bright cluster; else plain
   background. The DINO lines reproduce the earlier measurement exactly (40.7 % and 8.4 % plain background on
   SARDet-100K), which checks the replay.

## Checks run on the PC (2026-12-10)

- Smoke runs (48 pictures, 2 epochs, export): SparK on SARDet-100K, LeJEPA on SARDet-100K, LeJEPA with brightness
  placement on ATRNet-STAR chips. All completed with finite losses and an exported backbone.
- SparK views are the plain crop or its mirror in 60 of 60 checked views (no brightness change, no blur). LeJEPA
  views equal the plain crop in 62 of 480 (expected about 10 %: no jitter and no blur drawn).
- LeJEPA rows 5 and 6 have the same crop-size distribution (5 / 50 / 95 % of crop side: 148 / 209 / 474 px in both).
- `frozen.py --limit 64 --smoke-backbones`: runs end to end on the smoke backbones (a pipeline check, not a result).
- Not checked on the PC: a full-length run, stop and resume of these two methods in this folder (the engine's resume
  is the one the earlier LeJEPA and SparK runs on FAIR-CSAR used), anything on FAIR-CSAR (pictures are on CRC only).

## Commands (CRC)

Cost, measured on the earlier runs of the same length: about 15 hours on one A100 per run for both methods.

    cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=sm_measure_fair SSLMethods/crc/measure_fair.sbatch
    cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash SSLMethods/crc/launch.sh random
    cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash SSLMethods/crc/launch.sh random        # rows 5 and 7: 18 runs, about 275 GPU-hours
    cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash SSLMethods/crc/launch.sh brightness    # row 6: 9 runs, about 135 GPU-hours
    cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash SSLMethods/crc/tests.sh                # after the SSL runs: fine-tunes
    cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=sm_frozen SSLMethods/crc/frozen.sbatch

`POOLS="S V"` in front of `launch.sh` limits the picture sets.
