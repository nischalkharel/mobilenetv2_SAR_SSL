#!/bin/bash
# Fine-tune MobileViT-XS on ATRNet-STAR with 1 %, 3 % and 10 % labels of one repeat, validation + test score for each.
# Normally submitted by MobileViT_DINO/crc/finetune.sh. By hand, from the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=mvx_imagenet_s1 MobileViT_DINO/crc/finetune.sbatch imagenet 1
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=mvx_S1_s1 MobileViT_DINO/crc/finetune.sbatch S1 1
# First argument: imagenet (no SSL) or an SSL run (S1 S2 F1 F2 V1 V2); second: repeat 1, 2 or 3.
# A label amount that is already trained and scored is skipped. Test rule as always: choices on validation only.
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=0-06:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
START=${1:?imagenet | S1 | S2 | F1 | F2 | V1 | V2}
export SAR_SPLIT=${2:?repeat 1, 2 or 3}
DIR=MobileViT_DINO
source crc/env.sh                         # ATRNet-STAR paths, the python env, stage_atrnet
mkdir -p crc/logs
stage_atrnet                              # copy the SOC-40 chips to the node disk: the test pass reads them per batch
for LABELS in 1pct 3pct 10pct; do
    echo "================ $DIR  start $START  repeat $SAR_SPLIT  labels $LABELS ================"
    python $DIR/finetune.py --start "$START" --labels "$LABELS"
done
crc-job-stats || echo "(crc-job-stats failed; the work above is not affected)"
