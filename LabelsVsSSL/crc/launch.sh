#!/bin/bash
# Submit the labeled-training runs of LabelsVsSSL with ONE command, on a CRC login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash LabelsVsSSL/crc/launch.sh      # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && SMOKE=1 bash LabelsVsSSL/crc/launch.sh    # pipeline check of every job first (minutes)
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash LabelsVsSSL/crc/launch.sh            # the real runs
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && BOX_FILL=1 bash LabelsVsSSL/crc/launch.sh # later: the detector shares the first round leaves out
# Optional: SOURCES="sardet" FORMS="chips" REPEATS="1" to submit a part. BOX_SHARES / CHIP_SHARES change the shares.
# BOX_FILL=1 submits ONLY the detector at 20, 40, 50, 60 % (one job) and 70, 80, 90 % (a second job) per source and
# repeat, so the detector has the same 12 shares as the chips. Two jobs because one would not fit the one-day limit.
# Jobs (per source, form and repeat): chips = every share in one job; boxes = the small shares in one job and the
# 100 % run in its own job (it is the long one). A job already queued or running under the same name is not resubmitted,
# and a share whose completed run exists is skipped inside the job. When the jobs are done:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=lvs_frozen LabelsVsSSL/crc/frozen.sbatch
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
source LabelsVsSSL/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"
SOURCES=${SOURCES:-"sardet fair"}
FORMS=${FORMS:-"chips boxes"}
REPEATS=${REPEATS:-"1 2 3"}
CHIP_SHARES=${CHIP_SHARES:-"1 3 10 20 30 40 50 60 70 80 90 100"}
BOX_SHARES=${BOX_SHARES:-"1 3 10 30"}                  # plus 100 in its own job
queued() { squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -qxF "$1"; }
sub() {  # sub <job name> <args...>
    local name=$1; shift
    if queued "$name"; then echo "  already queued or running: $name"; return 0; fi
    if [ -n "$DRY" ]; then printf '  would submit: sbatch --job-name=%s LabelsVsSSL/crc/train.sbatch %s %s %s "%s"\n' "$name" "$@"
    else sbatch --job-name="$name" ${SMOKE:+--export=ALL,SMOKE=1 --time=0-01:00:00} LabelsVsSSL/crc/train.sbatch "$@"; fi
}
[ -n "$DRY" ] || check_space 8 || exit 1
for S in $SOURCES; do for F in $FORMS; do for R in $REPEATS; do
    P=lvs${SMOKE:+smoke}_${S}_${F}_s${R}
    if [ -n "$BOX_FILL" ]; then
        if [ "$F" = boxes ]; then
            sub "${P}_fill1" "$S" boxes "$R" "20 40 50 60"
            sub "${P}_fill2" "$S" boxes "$R" "70 80 90"
        fi
    elif [ "$F" = chips ]; then
        sub "$P" "$S" chips "$R" "$CHIP_SHARES"
    else
        sub "${P}_small" "$S" boxes "$R" "$BOX_SHARES"
        sub "${P}_all" "$S" boxes "$R" "100"
    fi
done; done; done
