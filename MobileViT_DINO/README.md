# MobileViT-XS with DINO

Status (2026-12-14): implemented and smoke-tested on the PC. No real run exists yet. Nothing here is a result.

## What this folder is for

Every result so far is MobileNetV2. This folder asks one question: **with the same DINO recipe, the same pictures and the
same tests, what changes when only the network changes?** MobileViT-XS is the same size as MobileNetV2 but is built
differently (convolutions plus small transformer blocks), so it also speaks to "MobileNetV2 or MobileViT on an edge device".

| | MobileNetV2 (existing runs) | MobileViT-XS (this folder) |
|---|---|---|
| Backbone parameters | 2,223,872 | 1,932,848 |
| Feature vector per picture | 1280 numbers | 384 numbers |
| ImageNet starting weights | torchvision IMAGENET1K_V2 | Apple's cvnets weights, through timm (`mobilevit_xs.cvnets_in1k`) |
| Code of the network | torchvision | timm 1.0.32 |

The sister folder `ResNet50_DINO/` does the same for a network about ten times larger.

## What is the same as the MobileNetV2 runs, and what is not

Nothing was copied. The scripts here import the files the MobileNetV2 runs used and only exchange the network.

| Part | Where it comes from | Same? |
|---|---|---|
| DINO crops: 2 x 224 px (area 0.4 to 1.0) + 8 x 96 px (area 0.05 to 0.4), flips, blur, solarization | `CropPlacement/crop_data.py` | same file |
| Bright-spot crop placement and its spot files | `CropPlacement/outputs/spots/` | same files |
| DINO head, loss, centering, teacher update (pieces from facebookresearch/dino) | `SARDet/DINO_SARDet/dino.py` | same file |
| DINO settings: out_dim 4096, AdamW, learning rate, weight decay, teacher momentum, temperatures, fp16, batch 64, number of steps | `MobileViT_DINO/configs/` | equal to `CropPlacement/configs/`, checked by `tests.py` |
| Run machinery (checkpoints, resume, records) | `RegionSSL/rssl/region_engine.py` | same file |
| Fine-tune on ATRNet-STAR (30 epochs, AdamW 0.0005, whole network trained) and scoring | `Experiments/mobileNetv2_DINO/train_supervised.py`, `evaluate.py`, `SARDet_to_ATR/config_finetune.json` | same files |
| Frozen test (one linear layer on frozen features) | `CropPlacement/analysis/frozen_probe.py` | same functions |
| **The network** | `MobileViT_DINO/backbone.py` | **different (the point)** |

Differences that come with the network, all in `backbone.py`:

1. **Input values.** These ImageNet weights were trained on pixel values 0 to 1. Our data code gives every network the
   ImageNet mean / spread version, so the network undoes that step in its first line. DINO never sees this.
2. **Odd feature-map sizes.** At 224 px the last map is 7 x 7 and at 96 px it is 3 x 3; the transformer blocks work on 2 x 2
   patches, so timm resizes the map to an even size inside the block and back. Nothing to change in DINO: it only needs one
   vector per crop, and it gets one (384 numbers) at both crop sizes.
3. **Feature size 384** instead of 1280. The DINO head takes whatever size the network gives (this is how the DINO code is written).
4. **Fine-tune class layer.** One new linear layer (384 to 40). MobileNetV2's standard classifier has a Dropout of 0.2 in front; this one has none.

Things that are NOT tuned for this network and should be said when results are shown: the DINO optimizer settings and the
fine-tune learning rate are the MobileNetV2 ones. If MobileViT-XS does worse, "the settings did not suit it" stays possible
until a small learning-rate check is done.

## Files

| File | What it does |
|---|---|
| `backbone.py` | The only file that knows the model: builds it, loads ImageNet or SSL weights, saves the backbone |
| `download_weights.py` | One-time download of the ImageNet starting weights |
| `train_ssl.py` | DINO SSL: exchanges the network, then runs the same code as the MobileNetV2 runs |
| `configs/` | Six runs: S = SARDet-100K, F = FAIR-CSAR, V = ATRNet-STAR chips; 1 = random crops (plain DINO), 2 = bright-spot crops |
| `runs.py` | Names of the runs and where their finished backbones are |
| `finetune.py` | Fine-tune on ATRNet-STAR (1 %, 3 %, 10 % labels), validation and test score |
| `frozen.py` | Frozen test on ATRNet-STAR |
| `tests.py` | Ten checks that protect the comparison (weights, shapes, input step, save/load, configs equal, network really exchanged) |
| `crc/` | Job scripts for the cluster |

## What was checked on the PC (2026-12-14)

- `tests.py`: all 10 checks pass.
- DINO smoke run (48 pictures, 2 epochs) for all six runs (random and bright-spot crops on SARDet-100K, FAIR-CSAR and ATRNet-STAR chips): each runs, loss finite, backbone exported.
- Stop after epoch 1 and resume: on the CPU the resumed run equals the uninterrupted run exactly (history and exported weights). On the GPU the two differ in the fifth digit, which is GPU rounding, not the resume.
- Fine-tune smoke from a smoke backbone, with validation and test scoring: runs.
- Frozen test on 64 chips per set: runs.
- Not checked on the PC: a full-length run, batch 64 on the GPU (needs 12.7 GB, the PC card has 12 GB).

## Once per machine

The PC is done. On CRC, on a login node (needs internet):

```bash
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && source crc/env.sh && pip install --no-deps timm==1.0.32
```

```bash
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && source crc/env.sh && python MobileViT_DINO/download_weights.py && python MobileViT_DINO/tests.py
```

`--no-deps` installs only timm and leaves torch untouched. The download is 9.4 MB from huggingface.co and is checked against a
fixed hash; the tests then confirm CRC starts from the same weights as the PC.

## Running on CRC

Show what would be submitted, then submit. Example: plain DINO and bright-spot crops on SARDet-100K, one repeat.

```bash
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash MobileViT_DINO/crc/launch.sh S1 S2
```

```bash
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash MobileViT_DINO/crc/launch.sh S1 S2
```

The no-SSL baseline (fine-tune straight from ImageNet) needs no SSL run and can go at once; the same command later picks up every finished SSL run:

```bash
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash MobileViT_DINO/crc/finetune.sh
```

Frozen test (ImageNet start + every finished SSL run):

```bash
cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=mv_frozen MobileViT_DINO/crc/frozen.sbatch
```

Watch:

```bash
squeue -M gpu -u $USER
```

More repeats: put `REPEATS="1 2 3"` in front of `bash MobileViT_DINO/crc/launch.sh ...` and `bash MobileViT_DINO/crc/finetune.sh`.

## Cost (rough, not measured on CRC)

One MobileNetV2 SSL run took about 15 A100-hours. On the PC GPU, one DINO step of MobileViT-XS (network part only, batch 32)
took 1.7 times as long as MobileNetV2 (0.198 s against 0.114 s). Picture loading does not get slower, so one run should
land between about 18 and 26 A100-hours. The job continues itself after the 23.5-hour limit. Each run prints its measured
speed in the first minutes of its log; use that number, not this one. GPU memory at batch 64: 12.7 GB on the PC measurement.

## Results

Outputs: `outputs/ssl/` (SSL runs), `outputs/finetune/` (fine-tunes), `outputs/frozen/frozen.md` (frozen test).
Compare with the MobileNetV2 numbers only from the clean runs (`CropPlacement/`), same SSL pictures, same crops, same repeat.
