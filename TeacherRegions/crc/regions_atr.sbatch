#!/bin/bash
# Grid fill (2026-11-29): both finders' region files for the ATRNet-STAR SSL pool (the union of the three splits' pools,
# about 68k chips at their native 128 px), in one GPU job: the frozen SARMAE teacher (GPU), then DINOSAR's gradient
# content map (CPU workers on the same node). Submit from the repository root (crc/grid_fill_stage1.sh does it):
#   sbatch --job-name=regions_atr_finders TeacherRegions/crc/regions_atr.sbatch
# Writes TeacherRegions/outputs/regions_cls_atrnet/regions_atrnet.npz (+ the norm twin in regions_norm_atrnet/) and
# GradientRegions/outputs/regions_atrnet/regions_atrnet.npz, each with a summary, box-agreement and preview file (commit
# those, not the .npz). The four ATRNet-STAR finder SSL chains wait for this job (afterok).
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=16
#SBATCH --mem=64G
#SBATCH --time=0-06:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
export STAGE_DATA=0            # the suite env must not stage SARDet-100K: only the ATRNet chips are read here
source TeacherRegions/crc/env.sh   # suite env (python) + SARMAE_CHECKPOINT
source crc/env.sh                  # repository env: ATRNET_GROUND_RANGE, stage_atrnet
mkdir -p crc/logs
stage_atrnet
python TeacherRegions/teacher_saliency.py --pool atrnet --device cuda --diagnose --preview 12 --out-dir TeacherRegions/outputs/regions_cls_atrnet
python GradientRegions/make_regions.py --pool atrnet --diagnose --preview 12 --workers "$SLURM_CPUS_PER_TASK"
ls -la TeacherRegions/outputs/regions_cls_atrnet/ GradientRegions/outputs/regions_atrnet/
crc-job-stats
