#!/bin/bash
# Grid fill (2026-11-29), stage 1: every job that can start today, so that all nine cells of the three classification
# grids (SSL on ATRNet-STAR / SARDet-100K / FAIR-CSAR x tested on ATRNet-STAR chips / SARDet-100K chips / FAIR-CSAR chips)
# hold the same methods. Run once, from the repository root, on a login node, after git pull:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash crc/grid_fill_stage1.sh     # print the sbatch lines only
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash crc/grid_fill_stage1.sh           # submit
# What it submits (about 235 GPU-hours in all; the fine-tunes finish within hours, the SSL chains take 1 to 2 days):
#   A. 54 fine-tune jobs of backbones that already exist (each job = 1 %, 3 %, 10 % labels of one split):
#      SARDet-100K chips <- the six ATRNet-STAR-pool backbones                                      18 jobs, ~0.6 GPU-h each
#      FAIR-CSAR chips   <- the same six + six SARDet-100K backbones the ATRNet-STAR test already has  36 jobs, ~0.2 GPU-h each
#   B. 1 job: both finders' region files on the ATRNet-STAR pool (TeacherRegions/crc/regions_atr.sbatch, < 1 h)
#   C. 12 SSL chains: the two finders + their size-matched random controls on the ATRNet-STAR pool, 3 splits
#      (start after B succeeds; same recipe as the brightness-rule run there, ~6 GPU-h each)
#   D. 6 SSL chains: LeJEPA and SparK on the FAIR-CSAR tiles, 3 splits (500 epochs = matched steps; ~24 GPU-h each,
#      so each chain resubmits itself once across the 23.5 h limit)
# When C and D have finished, run crc/grid_fill_stage2.sh (fine-tunes of the 18 new backbones on all three tests).
set -eo pipefail
cd "$(dirname "$0")/.."

sub() {   # sbatch, returning the job id (or a placeholder in dry mode)
    if [ -n "$DRY" ]; then echo "sbatch $*" >&2; echo 0; else sbatch --parsable "$@" | cut -d';' -f1; fi
}

ATR_POOL="atr_a_dino atr_a_lejepa atr_a_spark atr_dino atr_regiondino_o atr_regiondino_o_random"
SARDET_FOR_FAIR="sardet_lejepa sardet_spark sardet_regiondino_o_teacher sardet_regiondino_o_teacher_random sardet_regiondino_o_gradient sardet_regiondino_o_gradient_random"

echo "== A. fine-tunes of existing backbones"
for s in 1 2 3; do
    for m in $ATR_POOL; do
        sub --job-name="gf_ch_${m}_s$s" SARDet_chips/crc/finetune.sbatch "$m" "$s" >/dev/null
        sub --job-name="gf_fch_${m}_s$s" FAIR_chips/crc/finetune.sbatch "$m" "$s" >/dev/null
    done
    for m in $SARDET_FOR_FAIR; do
        sub --job-name="gf_fch_${m}_s$s" FAIR_chips/crc/finetune.sbatch "$m" "$s" >/dev/null
    done
done

echo "== B. finder regions on the ATRNet-STAR pool"
REG=$(sub --job-name=gf_regions_atr TeacherRegions/crc/regions_atr.sbatch)
echo "region job: $REG"

echo "== C. finder SSL chains on the ATRNet-STAR pool (wait for job $REG)"
for s in 1 2 3; do
    for spec in "TeacherRegions config_ssl_atr.json gf_atrot" "TeacherRegions config_ssl_atr_random.json gf_atrotr" \
                "GradientRegions config_ssl_atr.json gf_atrog" "GradientRegions config_ssl_atr_random.json gf_atrogr"; do
        set -- $spec
        # the chain script runs from SARDet/ (as for every arm-I run); it resubmits itself if a run needs more time
        (cd SARDet && sub --dependency=afterok:$REG --job-name="${3}_s$s" ../RegionSSL/crc/ssl_atr.sbatch "../$1" "$s" "$2" >/dev/null)
    done
done

echo "== D. LeJEPA and SparK SSL chains on the FAIR-CSAR tiles"
for s in 1 2 3; do
    sub --job-name="gf_flej_s$s" FAIR_chips/crc/ssl.sbatch config_ssl_lejepa_tiles500.json "$s" >/dev/null
    sub --job-name="gf_fspk_s$s" FAIR_chips/crc/ssl.sbatch config_ssl_spark_tiles500.json "$s" >/dev/null
done
echo "submitted. Watch with: squeue -M gpu -u \$USER --format='%.10i %.28j %.8T %.10M %R'"
