#!/bin/bash
# Frozen-feature (linear probe) scores of the CropPlacement SSL models on the three classification tests (no backbone
# training): CropPlacement/analysis/frozen_probe.py. One GPU job covers every finished model, test, repeat and label amount.
# Submit from the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=cp_frozen CropPlacement/crc/frozen_probe.sbatch
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=cp_frozen CropPlacement/crc/frozen_probe.sbatch S,F     # only SSL on SARDet-100K and FAIR-CSAR
# Models that are not finished are left out and listed in frozen_probe.md; run it again later to add them (it rewrites the files).
# Writes CropPlacement/outputs/frozen_probe/{frozen_probe.csv, frozen_probe.md}.
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=0-12:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
POOLS=${1:-S,F,V}
ROOT=$(pwd)
source crc/env.sh                         # ATRNet-STAR paths, ImageNet weights, the python env, stage_atrnet
source CropPlacement/crc/env.sh           # SARDet-100K and FAIR-CSAR paths (FAIR_CHIPS_ROOT, stage_fair_chips)
cd "$ROOT"                                # env.sh can leave the shell in SARDet/ when one of its checks fails
source SARDet_chips/crc/env.sh            # SARDET_CHIPS_ROOT and stage_chips (the chip array of the SARDet-100K chip test)
cd "$ROOT"
mkdir -p crc/logs
# copy the test data to the node's local disk once (the probe reads every test image once per model)
stage_atrnet
stage_chips
stage_fair_chips
python CropPlacement/analysis/frozen_probe.py --pools "$POOLS" --device cuda
crc-job-stats
