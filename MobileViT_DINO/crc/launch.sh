#!/bin/bash
# Launch DINO SSL runs of MobileViT-XS on CRC, on a login node. Name the runs; nothing is submitted without a name:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash MobileViT_DINO/crc/launch.sh S1 S2      # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash MobileViT_DINO/crc/launch.sh S1 S2            # plain DINO and bright-spot crops on SARDet-100K, repeat 1
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && REPEATS="1 2 3" bash MobileViT_DINO/crc/launch.sh V1   # three repeats
# Runs: letter = SSL pictures (S SARDet-100K, F FAIR-CSAR, V ATRNet-STAR chips), digit = crops (1 random, 2 on bright spots).
# REPEATS defaults to "1" (one run each). Safe to run again: completed runs and chains already queued or running are skipped.
# Needs 15 GB free on /ihome. Cancel one chain: scancel -M gpu --name=mv_S1_s1
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
DIR=MobileViT_DINO; PREFIX=mv
[ $# -ge 1 ] || { echo "usage: launch.sh <run> [<run> ...]   runs: S1 S2 F1 F2 V1 V2   (REPEATS=\"1 2 3\" in front for more repeats)" >&2; exit 1; }
REPEATS=${REPEATS:-1}
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"                                                # env.sh can leave us in SARDet/ when one of its checks fails
type check_space >/dev/null 2>&1 || { echo "ERROR: CropPlacement/crc/env.sh did not load (wrong python?)" >&2; exit 1; }
python -c "import sys; sys.path.insert(0, '$DIR'); import backbone as B; B.load_imagenet_state()" \
    || { echo "ERROR: the model library or the ImageNet starting weights are missing; see $DIR/README.md, section 'Once per machine'" >&2; exit 1; }
queued() { squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -qxF "$1"; }
sub() { if [ -n "$DRY" ]; then echo "  would submit: sbatch $*"; else sbatch "$@"; fi; }
check_space 15 || exit 1
N=0
for KEY in "$@"; do
    cfg=$(ls $DIR/configs/${KEY}_*.json 2>/dev/null | head -1)
    [ -n "$cfg" ] || { echo "ERROR: no config for run $KEY in $DIR/configs" >&2; exit 1; }
    state=$(python - "$cfg" <<'PY'
import hashlib, json, sys
from pathlib import Path
f = json.load(open(sys.argv[1]))["crops"]["spots_file"]
if not f:
    print("ready"); sys.exit()
p = Path("CropPlacement/outputs/spots") / f
s = p.with_name(p.stem + "_summary.json")
if not p.exists() or not s.exists():
    print(f"not ready: {p} or its summary is missing"); sys.exit()
print("ready" if hashlib.sha256(p.read_bytes()).hexdigest() == json.load(open(s))["sha256"] else f"MISMATCH: {p} sha256 differs from its summary")
PY
)
    if [ "$state" != ready ]; then echo "$KEY: $state"; continue; fi
    run_name=$(python -c "import json; print(json.load(open('$cfg'))['run_name'])")
    for s in $REPEATS; do
        name="${PREFIX}_${KEY}_s$s"
        done_dir=$(for d in $(ls -td $DIR/outputs/ssl/*_${run_name}_split${s}_seed$((s - 1)) 2>/dev/null); do
                       python -c "import json,sys; sys.exit(0 if json.load(open('$d/run_info.json'))['status']=='completed' else 1)" && echo "$d" && break; done || true)
        if [ -n "$done_dir" ]; then echo "$name: done ($done_dir)"; continue; fi
        if queued "$name"; then echo "$name: already queued or running"; continue; fi
        sub --job-name="$name" $DIR/crc/ssl.sbatch "$cfg" "$s"; N=$((N + 1))
    done
done
echo "$N chain(s) $([ -n "$DRY" ] && echo 'would be submitted' || echo submitted). Watch with: squeue -M gpu -u \$USER"
