#!/bin/bash
# What the crops of DINO, LeJEPA and SparK show on the FAIR-CSAR tiles (the pictures live on CRC only): SSLMethods/measure.py.
# CPU work only (no network); it runs on a GPU node because the FAIR-CSAR staging and environment are set up there.
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=sm_measure_fair SSLMethods/crc/measure_fair.sbatch
# Writes SSLMethods/outputs/measure/fair_tiles.{json,md} and three example pictures (commit them afterwards).
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=10
#SBATCH --mem=64G
#SBATCH --time=0-02:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
source CropPlacement/crc/env.sh
mkdir -p crc/logs
check_space 2 || exit 1
stage_fair
export SAR_SPLIT=1
python SSLMethods/measure.py --pool fair_tiles --workers "$SLURM_CPUS_PER_TASK"
ls -la SSLMethods/outputs/measure || true
crc-job-stats || true
