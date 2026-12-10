#!/bin/bash
# Frozen test (straight-line classifier on frozen features) of the LeJEPA / SparK backbones next to DINO rows 1-2 and the
# ImageNet start, on the three classification tests: SSLMethods/frozen.py. One GPU job covers every finished backbone.
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=sm_frozen SSLMethods/crc/frozen.sbatch
# Backbones that are not finished are left out and listed; run it again later (it rewrites the files).
# Writes SSLMethods/outputs/frozen/{frozen.csv, frozen.md, check_against_cropplacement.json}.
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
source SARDet_chips/crc/env.sh            # SARDET_CHIPS_ROOT and stage_chips
cd "$ROOT"
mkdir -p crc/logs
stage_atrnet
stage_chips
stage_fair_chips
python SSLMethods/frozen.py --pools "$POOLS" --device cuda
crc-job-stats || echo "(crc-job-stats failed; the work above is not affected)"
