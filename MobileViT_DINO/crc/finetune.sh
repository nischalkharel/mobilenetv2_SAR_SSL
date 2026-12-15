#!/bin/bash
# Submit the ATRNet-STAR fine-tunes of MobileViT-XS, on a CRC login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash MobileViT_DINO/crc/finetune.sh      # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash MobileViT_DINO/crc/finetune.sh            # repeat 1
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && REPEATS="1 2 3" bash MobileViT_DINO/crc/finetune.sh
# One job per starting point and repeat; each job does 1 %, 3 % and 10 % labels. Starting points: the ImageNet weights
# (no SSL; needs no SSL run, so it can be submitted at any time) and every SSL run that has finished. Safe to run again:
# what is scored, queued or running is skipped; an SSL run that is not finished is reported. Needs 10 GB free on /ihome.
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
DIR=MobileViT_DINO; PREFIX=mvx; ARCH=mobilevit_xs
REPEATS=${REPEATS:-1}
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"
type check_space >/dev/null 2>&1 || { echo "ERROR: CropPlacement/crc/env.sh did not load (wrong python?)" >&2; exit 1; }
check_space 10 || exit 1
JOBS=$(squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null || true)
SUBMITTED=0; DONE=0; QUEUED=0; MISSING=0
for START in imagenet S1 S2 F1 F2 V1 V2; do
    for s in $REPEATS; do
        if [ "$START" != imagenet ] && ! python $DIR/runs.py "$START" "$s" >/dev/null 2>&1; then
            # silent for runs that were never started; reported for runs that exist but are not finished
            if ls -d $DIR/outputs/ssl/*_${START}_*_split${s}_seed$((s - 1)) >/dev/null 2>&1; then echo "NOT READY: SSL run $START repeat $s is not finished"; MISSING=$((MISSING + 1)); fi
            continue
        fi
        TAG=""; [ "$s" = 1 ] || TAG="_split$s"
        n=0
        for L in 1pct 3pct 10pct; do
            for d in $DIR/outputs/finetune/*_FT_${START}_${ARCH}_${L}${TAG}_seed0; do
                if [ -f "$d/eval_test/metrics.json" ]; then n=$((n + 1)); break; fi
            done
        done
        name="${PREFIX}_${START}_s$s"
        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); continue; fi
        if echo "$JOBS" | grep -qxF "$name"; then QUEUED=$((QUEUED + 1)); continue; fi
        SUBMITTED=$((SUBMITTED + 1))
        if [ -n "$DRY" ]; then echo "  would submit: $name"; else mkdir -p crc/logs; sbatch --job-name="$name" $DIR/crc/finetune.sbatch "$START" "$s"; fi
    done
done
echo "fine-tunes: $SUBMITTED $([ -n "$DRY" ] && echo 'would be submitted' || echo submitted), $QUEUED already queued or running, $DONE already done, $MISSING SSL runs not finished"
echo "watch with: squeue -M gpu -u \$USER"
