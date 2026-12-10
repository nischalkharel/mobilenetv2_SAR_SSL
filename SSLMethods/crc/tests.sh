#!/bin/bash
# Fine-tune every finished LeJEPA / SparK backbone (rows 5-7) with 1, 3 and 10 % labels on the three classification tests
# (ATRNet-STAR, SARDet-100K chips, FAIR-CSAR chips), with the same job scripts as the clean DINO rows. On a CRC login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash SSLMethods/crc/tests.sh      # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash SSLMethods/crc/tests.sh            # up to 81 jobs (27 backbones x 3 tests)
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && TESTS=atrnet bash SSLMethods/crc/tests.sh   # only the ATRNet-STAR test (27 jobs)
# Safe to run again: anything already scored, queued or running is skipped; a backbone that is not finished is reported.
# The frozen test is one separate job: sbatch --job-name=sm_frozen SSLMethods/crc/frozen.sbatch
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
TESTS=${TESTS:-atrnet sardet_chips fair_chips}
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"
type check_space >/dev/null 2>&1 || { echo "ERROR: CropPlacement/crc/env.sh did not load (wrong python?)" >&2; exit 1; }
check_space 10 || exit 1
JOBS=$(squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null || true)
SUBMITTED=0; DONE=0; QUEUED=0; MISSING=0
n_done() { local c=0 d; for d in $1; do if [ -f "$d/$2" ]; then c=$((c + 1)); fi; done; echo "$c"; }
sub() {   # sub <job name> <sbatch arguments...>
    local name=$1; shift
    if echo "$JOBS" | grep -qxF "$name"; then QUEUED=$((QUEUED + 1)); return 0; fi
    SUBMITTED=$((SUBMITTED + 1))
    if [ -n "$DRY" ]; then echo "  would submit: $name: $*"; else mkdir -p crc/logs && sbatch --job-name="$name" "$@"; fi
}
for P in S F V; do
    for K in 5 6 7; do
        r=$P$K; m=cp_$r
        case "$P" in S) STEM="XA_${m}_sardetssl_mobilenetv2" ;; V) STEM="XI_${m}_atrssl_mobilenetv2" ;; *) STEM="XF_${m}_fairssl_mobilenetv2" ;; esac
        for s in 1 2 3; do
            if ! python SARDet_to_ATR/find_backbone.py "$m" "$s" >/dev/null 2>&1; then
                echo "NOT READY: row $r repeat $s has no finished backbone"; MISSING=$((MISSING + 1)); continue
            fi
            TAG=""; [ "$s" = 1 ] || TAG="_split$s"
            for T in $TESTS; do
                case "$T" in
                    atrnet) O=SARDet_to_ATR/outputs/finetune
                        n=$(( $(n_done "$O/*_${STEM}${TAG}_seed0" eval_test/metrics.json) + $(n_done "$O/*_${STEM}_labeled_set_1pct${TAG}_seed0" eval_test/metrics.json) + $(n_done "$O/*_${STEM}_labeled_set_10pct${TAG}_seed0" eval_test/metrics.json) ))
                        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub "smx_${r}_s$s" SARDet_to_ATR/crc.sbatch "$m" "$s"; fi ;;
                    sardet_chips)
                        n=$(n_done "SARDet_chips/outputs/finetune/*_S1_${m}_mobilenetv2_*pct_split${s}_seed0" eval_test/metrics.json)
                        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub "sms_${r}_s$s" SARDet_chips/crc/finetune.sbatch "$m" "$s"; fi ;;
                    fair_chips)
                        n=$(n_done "FAIR_chips/outputs/finetune/*_F1_${m}_mobilenetv2_*pct_split${s}_seed0" eval_test/metrics.json)
                        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub "smf_${r}_s$s" FAIR_chips/crc/finetune.sbatch "$m" "$s"; fi ;;
                    *) echo "unknown test $T (atrnet sardet_chips fair_chips)" >&2; exit 1 ;;
                esac
            done
        done
    done
done
echo "$SUBMITTED $([ -n "$DRY" ] && echo 'would be submitted' || echo submitted), $QUEUED already queued or running, $DONE already done, $MISSING backbones not ready"
