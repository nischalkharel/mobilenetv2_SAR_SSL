#!/bin/bash
# Labeled training of LabelsVsSSL on CRC: one source, one label form, one repeat, a list of shares (in % of the SSL
# pictures). Each share is one run; a share whose completed run exists is skipped, so the job is safe to resubmit.
# Submit from the repository root (LabelsVsSSL/crc/launch.sh submits the whole study):
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_sardet_chips_s1 LabelsVsSSL/crc/train.sbatch sardet chips 1 "1 3 10 20 30 40 50 60 70 80 90 100"
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_sardet_boxes_s1 LabelsVsSSL/crc/train.sbatch sardet boxes 1 "1 3 10 30"
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_fair_boxes_s2 LabelsVsSSL/crc/train.sbatch fair boxes 2 "1 3 10 30 100"
# SMOKE=1 runs every share as a pipeline check instead (a few pictures, 1 or 2 epochs; written to outputs/smoke).
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=10
#SBATCH --mem=64G
#SBATCH --time=0-23:30:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
SOURCE=${1:?sardet | fair}
FORM=${2:?chips | boxes}
REPEAT=${3:?repeat 1, 2 or 3}
SHARES=${4:?shares in % of the SSL pictures, for example "1 3 10 30 100"}
ROOT=$(pwd)
source LabelsVsSSL/crc/env.sh
cd "$ROOT"
mkdir -p crc/logs
check_space 5 || exit 1
# copy the data this job reads to the node's local disk once
if [ "$FORM" = chips ]; then
    if [ "$SOURCE" = sardet ]; then stage_chips; else stage_fair_chips; fi
else
    if [ "$SOURCE" = sardet ]; then stage_sardet; else stage_fair; fi
fi
cd "$ROOT"
for SHARE in $SHARES; do
    echo "================ $SOURCE $FORM $SHARE % repeat $REPEAT ================"
    if [ -n "$SMOKE" ]; then
        if [ "$FORM" = chips ]; then python LabelsVsSSL/train_chips.py --source "$SOURCE" --share "$SHARE" --repeat "$REPEAT" --smoke --device cuda
        else python LabelsVsSSL/train_boxes.py --source "$SOURCE" --share "$SHARE" --repeat "$REPEAT" --smoke 16 --device cuda; fi
    else
        python "LabelsVsSSL/train_$FORM.py" --source "$SOURCE" --share "$SHARE" --repeat "$REPEAT" --device cuda    # no GPU = stop at once, never a CPU run
    fi
done
crc-job-stats || echo "(crc-job-stats failed; the work above is not affected)"    # a hiccup of the statistics tool must not mark the job failed
