#!/bin/bash
# Frozen test (one linear layer on frozen features) of MobileViT-XS on ATRNet-STAR: the ImageNet start and every finished
# SSL run, all repeats and label amounts in one GPU job. From the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=mv_frozen MobileViT_DINO/crc/frozen.sbatch
# SSL runs that are not finished are left out and listed; run it again later (it rewrites the files).
# Writes MobileViT_DINO/outputs/frozen/{frozen.csv, frozen.md}.
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=0-06:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
ROOT=$(pwd)
source crc/env.sh                         # ATRNet-STAR paths, the python env, stage_atrnet
source CropPlacement/crc/env.sh           # paths the shared frozen-test code reads when it is imported
cd "$ROOT"                                # env.sh can leave the shell in SARDet/ when one of its checks fails
source SARDet_chips/crc/env.sh
cd "$ROOT"
mkdir -p crc/logs
stage_atrnet
python MobileViT_DINO/frozen.py --device cuda
crc-job-stats || echo "(crc-job-stats failed; the work above is not affected)"
