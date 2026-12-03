#!/bin/bash
# Fine-tune the 36 CropPlacement backbones (12 rows x 3 splits; V = SSL on the ATRNet-STAR chips) with 1, 3 and 10 % labels. Run on a CRC login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash CropPlacement/crc/finetune.sh      # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash CropPlacement/crc/finetune.sh            # up to 108 classification jobs
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash CropPlacement/crc/finetune.sh detection  # up to 36 SARDet-100K detection jobs
# classification: 3 no-SSL jobs (ATRNet-STAR, same script) + every backbone x 3 tests (ATRNet-STAR, SARDet-100K chips, FAIR-CSAR chips); each job runs all 3 label amounts
# and scores them with the same scripts and settings as every earlier fine-tune. Safe to run again: anything already scored,
# queued or running is skipped, a backbone that is not finished is reported, and /ihome must have 10 GB free (detection: 20 GB).
# Cancel one job: scancel -M gpu --name=cpx_S1_s1
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
WHAT=${1:-classification}
case "$WHAT" in classification) NEED=10 ;; detection) NEED=20 ;; *) echo "usage: finetune.sh [classification|detection]" >&2; exit 1 ;; esac
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"                                                # env.sh can leave us in SARDet/ when one of its checks fails
type check_space >/dev/null 2>&1 || { echo "ERROR: CropPlacement/crc/env.sh did not load (wrong python?)" >&2; exit 1; }
check_space "$NEED" || exit 1
JOBS=$(squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null || true)
SUBMITTED=0; DONE=0; QUEUED=0; MISSING=0
n_done() { local c=0 d; for d in $1; do if [ -f "$d/$2" ]; then c=$((c + 1)); fi; done; echo "$c"; }
sub() {   # sub <folder to submit from> <job name> <sbatch arguments...>
    local dir=$1 name=$2; shift 2
    if echo "$JOBS" | grep -qxF "$name"; then QUEUED=$((QUEUED + 1)); return 0; fi
    SUBMITTED=$((SUBMITTED + 1))
    if [ -n "$DRY" ]; then echo "  would submit: $name: $*"; else (cd "$dir" && mkdir -p crc/logs && sbatch --job-name="$name" "$@"); fi
}
if [ "$WHAT" = classification ]; then     # no SSL on ATRNet-STAR through the same script as every SSL row (the two chip tests already have it)
    for s in 1 2 3; do
        TAG=""; [ "$s" = 1 ] || TAG="_split$s"
        O=SARDet_to_ATR/outputs/finetune; STEM=XN_imagenet_mobilenetv2
        n=$(( $(n_done "$O/*_${STEM}${TAG}_seed0" eval_test/metrics.json) + $(n_done "$O/*_${STEM}_labeled_set_1pct${TAG}_seed0" eval_test/metrics.json) + $(n_done "$O/*_${STEM}_labeled_set_10pct${TAG}_seed0" eval_test/metrics.json) ))
        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub . "cpx_none_s$s" SARDet_to_ATR/crc.sbatch imagenet "$s"; fi
    done
fi
for row in S1_dino_sardet S2_brightness_sardet S3_sarmae_sardet S4_dinosar_sardet F1_dino_fair_tiles F2_brightness_fair_tiles F3_sarmae_fair_tiles F4_dinosar_fair_tiles V1_dino_atrnet V2_brightness_atrnet V3_sarmae_atrnet V4_dinosar_atrnet; do
    r=${row%%_*}; m=cp_$r
    case "$r" in S*) STEM="XA_${m}_sardetssl_mobilenetv2" ;; V*) STEM="XI_${m}_atrssl_mobilenetv2" ;; *) STEM="XF_${m}_fairssl_mobilenetv2" ;; esac
    for s in 1 2 3; do
        if ! python SARDet_to_ATR/find_backbone.py "$m" "$s" >/dev/null 2>&1; then
            echo "NOT READY: $r split $s has no finished backbone"; MISSING=$((MISSING + 1)); continue
        fi
        if [ "$WHAT" = detection ]; then
            n=$(n_done "CropPlacement/outputs/finetune/*_${row}_mobilenetv2_*pct_split${s}_seed0" eval_best_test/metrics.json)
            if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub SARDet "cpd_${r}_s$s" crc/finetune.sbatch ../CropPlacement "$s" auto "$row"; fi
            continue
        fi
        TAG=""; [ "$s" = 1 ] || TAG="_split$s"
        O=SARDet_to_ATR/outputs/finetune
        n=$(( $(n_done "$O/*_${STEM}${TAG}_seed0" eval_test/metrics.json) + $(n_done "$O/*_${STEM}_labeled_set_1pct${TAG}_seed0" eval_test/metrics.json) + $(n_done "$O/*_${STEM}_labeled_set_10pct${TAG}_seed0" eval_test/metrics.json) ))
        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub . "cpx_${r}_s$s" SARDet_to_ATR/crc.sbatch "$m" "$s"; fi
        n=$(n_done "SARDet_chips/outputs/finetune/*_S1_${m}_mobilenetv2_*pct_split${s}_seed0" eval_test/metrics.json)
        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub . "cps_${r}_s$s" SARDet_chips/crc/finetune.sbatch "$m" "$s"; fi
        n=$(n_done "FAIR_chips/outputs/finetune/*_F1_${m}_mobilenetv2_*pct_split${s}_seed0" eval_test/metrics.json)
        if [ "$n" -ge 3 ]; then DONE=$((DONE + 1)); else sub . "cpf_${r}_s$s" FAIR_chips/crc/finetune.sbatch "$m" "$s"; fi
    done
done
echo "$WHAT: $SUBMITTED $([ -n "$DRY" ] && echo 'would be submitted' || echo submitted), $QUEUED already queued or running, $DONE already done, $MISSING backbones not ready"
