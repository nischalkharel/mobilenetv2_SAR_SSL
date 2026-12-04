#!/bin/bash
# The two analysis scripts of CropPlacement/analysis (no training): what the frozen SSL models look at (looks.py, GPU) and
# every test split into situations (situations.py, CPU; on CRC it can read the FAIR-CSAR chip sizes).
# Submit from the repository root:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=cp_looks CropPlacement/crc/analysis.sbatch            # every pool
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && sbatch --job-name=cp_looks CropPlacement/crc/analysis.sbatch S,F        # only SSL on SARDet-100K and FAIR-CSAR
# Models that are not finished are left out and listed in looks.md; run it again later to add them (it rewrites the files).
# Writes CropPlacement/outputs/analysis/{looks.md, looks_per_model.csv, looks_per_picture.csv, situations.md, situations.json, fair_test_sizes.csv}.
#SBATCH --cluster=gpu
#SBATCH --partition=a100
#SBATCH --gres=gpu:1
#SBATCH --cpus-per-task=8
#SBATCH --mem=48G
#SBATCH --time=0-04:00:00
#SBATCH --qos=short
#SBATCH --output=crc/logs/%x_%j.out

set -eo pipefail
POOLS=${1:-S,F,V}
ROOT=$(pwd)
source crc/env.sh                         # ATRNet-STAR paths and the python env
source CropPlacement/crc/env.sh           # SARDet-100K and FAIR-CSAR paths
cd "$ROOT"                                # env.sh can leave the shell in SARDet/ when one of its checks fails
mkdir -p crc/logs
python CropPlacement/analysis/looks.py --pools "$POOLS" --pictures 1000 --device cuda
python CropPlacement/analysis/situations.py
crc-job-stats
