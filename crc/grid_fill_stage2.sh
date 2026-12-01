#!/bin/bash
# Grid fill (2026-11-29), stage 2: fine-tune the 18 new backbones from stage 1 (6 methods x 3 splits) on all three tests.
# Run from the repository root on a login node once the stage-1 SSL chains have finished; safe to run again: a backbone
# that is not finished yet is reported and skipped, a method/split whose three label budgets are already scored is skipped,
# and a fine-tune job that is still queued or running is not submitted again (so it can run once now and once later).
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash crc/grid_fill_stage2.sh     # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash crc/grid_fill_stage2.sh
# Per ready backbone: ATRNet-STAR test (SARDet_to_ATR/crc.sbatch), SARDet-100K chips and FAIR-CSAR chips (finetune.sbatch).
set -eo pipefail
cd "$(dirname "$0")/.."
source crc/env.sh >/dev/null 2>&1  # the project python (find_backbone.py); quiet (nvidia-smi is missing on login nodes)

sub() {   # sub --job-name=<name> <script> <args>; skips a job whose name is already queued or running (no duplicates on a rerun)
    local name=${1#--job-name=}
    if squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -qxF "$name"; then echo "  already queued or running: $name"; return; fi
    if [ -n "$DRY" ]; then echo "  would submit: sbatch $*"; else sbatch "$@"; fi
}
# n_done <glob>: how many matching run folders have test metrics. A plain loop, not ls | while | wc: under set -eo pipefail
# that pipeline failed when nothing matched yet and stopped the whole script silently (2026-11-30).
n_done() { local c=0 d; for d in $1; do [ -f "$d/eval_test/metrics.json" ] && c=$((c + 1)); done; echo "$c"; }

NEW="fair_lejepa_tiles500 fair_spark_tiles500 atr_regiondino_o_teacher atr_regiondino_o_teacher_random atr_regiondino_o_gradient atr_regiondino_o_gradient_random"
for s in 1 2 3; do
    TAG=""; [ "$s" = 1 ] || TAG="_split$s"
    for m in $NEW; do
        if ! python SARDet_to_ATR/find_backbone.py "$m" "$s" >/dev/null 2>&1; then
            echo "not ready yet: $m split $s (SSL run not completed)"; continue
        fi
        case "$m" in atr_*) STEM="XI_${m#atr_}_atrssl_mobilenetv2" ;; *) STEM="XF_${m#fair_}_fairssl_mobilenetv2" ;; esac
        # ATRNet-STAR test: run names <stem>[_labeled_set_1pct|_labeled_set_10pct][_split<s>]_seed0
        n=$(( $(n_done "SARDet_to_ATR/outputs/finetune/*_${STEM}${TAG}_seed0") + $(n_done "SARDet_to_ATR/outputs/finetune/*_${STEM}_labeled_set_1pct${TAG}_seed0") + $(n_done "SARDet_to_ATR/outputs/finetune/*_${STEM}_labeled_set_10pct${TAG}_seed0") ))
        if [ "$n" -ge 3 ]; then echo "done: ATRNet-STAR $m split $s"; else sub --job-name="gf_x_${m}_s$s" SARDet_to_ATR/crc.sbatch "$m" "$s"; fi
        n=$(n_done "SARDet_chips/outputs/finetune/*_S1_${m}_mobilenetv2_*pct_split${s}_seed0")
        if [ "$n" -ge 3 ]; then echo "done: SARDet chips $m split $s"; else sub --job-name="gf_ch_${m}_s$s" SARDet_chips/crc/finetune.sbatch "$m" "$s"; fi
        n=$(n_done "FAIR_chips/outputs/finetune/*_F1_${m}_mobilenetv2_*pct_split${s}_seed0")
        if [ "$n" -ge 3 ]; then echo "done: FAIR chips $m split $s"; else sub --job-name="gf_fch_${m}_s$s" FAIR_chips/crc/finetune.sbatch "$m" "$s"; fi
    done
done
