#!/bin/bash
# FAIR-CSAR spot files (the pictures live on CRC only). Submitted by launch.sh (stage spots). By hand, from the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=cp_spots_fair CropPlacement/crc/spots_fair.sbatch
# brightness + DINOSAR map on CPU (minutes), then SARMAE attention on the GPU (about 1 h for 19,036 tiles), then the
# measurement of all four FAIR rows (spots and crops; annotations read only there). Commit the outputs afterwards:
#   CropPlacement/outputs/spots/*_fair_tiles.npz + summaries, CropPlacement/outputs/measure/fair_tiles.* + example figures.
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=10
#SBATCH --mem=64G
#SBATCH --time=0-06:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
source CropPlacement/crc/env.sh
mkdir -p crc/logs
check_space 2 || exit 1
stage_fair
python CropPlacement/make_spots.py --finder brightness --pool fair_tiles --workers "$SLURM_CPUS_PER_TASK"
python CropPlacement/make_spots.py --finder dinosar --pool fair_tiles --workers "$SLURM_CPUS_PER_TASK"
python CropPlacement/make_spots.py --finder sarmae --pool fair_tiles --device cuda
# the measurement is a record, not a prerequisite: if it fails, the job still succeeds so F2-F4 (afterok) start
python CropPlacement/measure.py --pool fair_tiles --workers "$SLURM_CPUS_PER_TASK" || echo "WARNING: measure.py failed; the spot files are complete. Rerun it by hand."
ls -la CropPlacement/outputs/spots CropPlacement/outputs/measure || true
crc-job-stats || true
