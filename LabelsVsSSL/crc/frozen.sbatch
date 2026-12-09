#!/bin/bash
# Frozen ATRNet-STAR test of every finished backbone of LabelsVsSSL (labeled-training runs, the SSL reference runs and
# the ImageNet start), then the table and chart. No backbone is trained. Safe to run again as more runs finish: rows
# already scored with the same backbone file are kept.
# Submit from the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_frozen LabelsVsSSL/crc/frozen.sbatch
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_frozen LabelsVsSSL/crc/frozen.sbatch cp_S1,cp_F1,cp_S2,cp_F2    # also the brightness-rule SSL runs
# Writes LabelsVsSSL/outputs/frozen_atrnet/ and outputs/summary/ (the main result: the last epoch of every labeled
# training), then the side checks: frozen_atrnet_best + summary_best (epoch picked on the source's selection set) and
# _quarter / _half (100 % runs after 1/4 and 1/2 of their epochs).
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=0-12:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
SSL=${1:-cp_S1,cp_F1}
ROOT=$(pwd)
source crc/env.sh                         # ATRNet-STAR paths, ImageNet weights, the python env, stage_atrnet
cd "$ROOT"
source LabelsVsSSL/crc/env.sh
cd "$ROOT"
mkdir -p crc/logs
stage_atrnet                              # the test reads every ATRNet-STAR picture once per backbone
for CKPT in last best quarter half; do
    echo "================ labeled-training backbone: $CKPT ================"
    python LabelsVsSSL/frozen_atrnet.py --ssl "$SSL" --device cuda --checkpoint "$CKPT"
    python LabelsVsSSL/summarize.py --checkpoint "$CKPT"
done
crc-job-stats || echo "(crc-job-stats failed; the work above is not affected)"    # a hiccup of the statistics tool must not mark the job failed
