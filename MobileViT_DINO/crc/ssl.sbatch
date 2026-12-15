#!/bin/bash
# One DINO SSL run of MobileViT-XS (one config, one repeat), self-resuming across the time limit: the same job script as
# CropPlacement/crc/ssl.sbatch (the MobileNetV2 runs), for this folder.
# Normally submitted by MobileViT_DINO/crc/launch.sh. By hand, from the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=mv_S1_s1 MobileViT_DINO/crc/ssl.sbatch MobileViT_DINO/configs/S1_dino_sardet.json 1
# At its start the job submits a copy of itself (afterany) that resumes an unfinished run or exits at once when the run is
# complete, so the chain ends by itself. Before that it checks /ihome has at least 5 GB free and stops the chain if not.
# Cancel a whole chain: scancel -M gpu --name=<job-name>
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=10
#SBATCH --mem=64G
#SBATCH --time=0-23:30:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
CFG=${1:?config file, e.g. MobileViT_DINO/configs/S1_dino_sardet.json}
export SAR_SPLIT=${2:?repeat 1, 2 or 3}
case "$SAR_SPLIT" in 1|2|3) ;; *) echo "ERROR: repeat must be 1, 2 or 3" >&2; exit 1 ;; esac
DIR=MobileViT_DINO
ROOT=$(pwd)
source CropPlacement/crc/env.sh
cd "$ROOT"
SEED=$((SAR_SPLIT - 1))
RUN_NAME=$(python -c "import json; print(json.load(open('$CFG'))['run_name'])")
POOL=$(python -c "import json; print(json.load(open('$CFG'))['pool'])")
# the model library and the ImageNet starting weights must be there, and be the expected weights (content hash)
python -c "import sys; sys.path.insert(0, '$DIR'); import backbone as B; B.load_imagenet_state(); print('starting weights:', B.IMAGENET_NAME, 'ok')" \
    || { echo "ERROR: see $DIR/README.md, section 'Once per machine'" >&2; exit 1; }
# the spot file must exist and match the sha256 in its summary (the file the MobileNetV2 runs used)
SPOTCHECK=$(python - "$CFG" <<'EOF'
import hashlib, json, sys
from pathlib import Path
f = json.load(open(sys.argv[1]))["crops"]["spots_file"]
if not f:
    print("ready"); sys.exit()
p = Path("CropPlacement/outputs/spots") / f
s = p.with_name(p.stem + "_summary.json")
if not p.exists() or not s.exists():
    print(f"spot file {p} or its summary is missing"); sys.exit()
print("ready" if hashlib.sha256(p.read_bytes()).hexdigest() == json.load(open(s))["sha256"] else f"{p} does not match the sha256 in its summary")
EOF
)
if [ "$SPOTCHECK" != ready ]; then echo "ERROR: $SPOTCHECK" >&2; exit 1; fi
echo "spot file check: $SPOTCHECK"

UNFINISHED=""; NEWEST_STATUS=""
for d in $(ls -td $DIR/outputs/ssl/*_${RUN_NAME}_split${SAR_SPLIT}_seed${SEED} 2>/dev/null); do
    status=$(python -c "import json; print(json.load(open('$d/run_info.json'))['status'])")
    [ -z "$NEWEST_STATUS" ] && NEWEST_STATUS=$status
    # RESUME_FAILED=1: a run that crashed for an outside reason (e.g. a full disk) continues from its last checkpoint
    if [ "$status" = "failed" ] && [ -n "$RESUME_FAILED" ]; then echo "resuming the failed run $d (RESUME_FAILED=1)"; UNFINISHED=$d; break; fi
    if [ "$status" != "completed" ] && [ "$status" != "failed" ]; then UNFINISHED=$d; break; fi
    if [ "$status" = "completed" ] && [ -z "$FORCE_NEW" ]; then
        echo "run $d is complete; nothing to do (set FORCE_NEW=1 to start another)"; exit 0
    fi
done
if [ -z "$UNFINISHED" ] && [ "$NEWEST_STATUS" = failed ] && [ -z "$FORCE_NEW" ]; then
    echo "ERROR: the newest run of $RUN_NAME repeat $SAR_SPLIT FAILED (see its run_info.json); fix the cause, then resubmit with RESUME_FAILED=1 or FORCE_NEW=1" >&2
    exit 1
fi
check_space 5 || exit 1                                   # stops the chain (no continuation) instead of crashing mid-epoch
if [ -n "$SLURM_JOB_ID" ] && [ -z "$NO_CHAIN" ]; then
    if [ -z "$(squeue -M gpu -h --name="$SLURM_JOB_NAME" -t PD 2>/dev/null | grep -v '^CLUSTER')" ]; then
        RESUME_FAILED= sbatch --dependency=afterany:$SLURM_JOB_ID --job-name="$SLURM_JOB_NAME" $DIR/crc/ssl.sbatch "$CFG" "$SAR_SPLIT"
    else
        echo "a continuation of $SLURM_JOB_NAME is already pending; not submitting another"
    fi
fi
mkdir -p crc/logs
case "$POOL" in
    sardet) stage_sardet ;;
    fair_tiles) stage_fair ;;
    atrnet) source crc/env.sh; stage_atrnet ;;              # repository env: ATRNET_GROUND_RANGE (the chips)
    *) echo "ERROR: unknown pool $POOL" >&2; exit 1 ;;
esac
cd "$ROOT"
if [ -n "$UNFINISHED" ] && [ ! -f "$UNFINISHED/checkpoint.pth" ]; then
    echo "$UNFINISHED has no checkpoint (killed before its first epoch ended); setting it aside and starting fresh"
    mv "$UNFINISHED" "${UNFINISHED}_nockpt"; UNFINISHED=""
fi
if [ -n "$UNFINISHED" ]; then
    echo "resuming $UNFINISHED"
    python $DIR/train_ssl.py --resume "$UNFINISHED"
else
    python $DIR/train_ssl.py --config "$CFG"
fi
crc-job-stats || echo "(crc-job-stats failed; the work above is not affected)"
