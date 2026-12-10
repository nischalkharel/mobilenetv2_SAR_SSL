#!/bin/bash
# Launch the LeJEPA and SparK runs (rows 5-7) on CRC, on a login node. Nothing is submitted without a stage name:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash SSLMethods/crc/launch.sh random       # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash SSLMethods/crc/launch.sh random             # rows 5 and 7: 18 chains, about 275 GPU-hours
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash SSLMethods/crc/launch.sh brightness         # row 6: 9 chains, about 135 GPU-hours
# Stages:   random      LeJEPA (row 5) and SparK (row 7) with random crop positions, on SARDet-100K, FAIR-CSAR and ATRNet-STAR, 3 repeats each
#           brightness  LeJEPA with crops placed on brightness spots (row 6), same three picture sets, 3 repeats each
#           lejepa | spark   only that method's random-crop row (9 chains each)
# POOLS="S V" in front limits the picture sets (S SARDet-100K, F FAIR-CSAR, V ATRNet-STAR), for example
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && POOLS="S V" bash SSLMethods/crc/launch.sh random
# Safe to run again: completed runs and chains already queued or running are skipped. Needs 15 GB free on /ihome.
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
STAGE=${1:?stage: random | brightness | lejepa | spark}
case "$STAGE" in random) ROWS="5 7" ;; brightness) ROWS="6" ;; lejepa) ROWS="5" ;; spark) ROWS="7" ;; *) echo "usage: launch.sh random|brightness|lejepa|spark" >&2; exit 1 ;; esac
POOLS=${POOLS:-S F V}
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"                                                # env.sh can leave us in SARDet/ when one of its checks fails
type check_space >/dev/null 2>&1 || { echo "ERROR: CropPlacement/crc/env.sh did not load (wrong python?)" >&2; exit 1; }
queued() { squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -qxF "$1"; }
sub() { if [ -n "$DRY" ]; then echo "  would submit: sbatch $*"; else sbatch "$@"; fi; }
check_space 15 || exit 1
N=0
for P in $POOLS; do
    for K in $ROWS; do
        cfg=$(ls SSLMethods/configs/${P}${K}_*.json 2>/dev/null | head -1)
        [ -n "$cfg" ] || { echo "ERROR: no config for row ${P}${K}" >&2; exit 1; }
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
        if [ "$state" != ready ]; then echo "${P}${K}: $state"; continue; fi
        run_name=$(python -c "import json; print(json.load(open('$cfg'))['run_name'])")
        for s in 1 2 3; do
            name="sm_${P}${K}_s$s"
            done_dir=$(for d in $(ls -td SSLMethods/outputs/ssl/*_${run_name}_split${s}_seed$((s - 1)) 2>/dev/null); do
                           python -c "import json,sys; sys.exit(0 if json.load(open('$d/run_info.json'))['status']=='completed' else 1)" && echo "$d" && break; done || true)
            if [ -n "$done_dir" ]; then echo "$name: done ($done_dir)"; continue; fi
            if queued "$name"; then echo "$name: already queued or running"; continue; fi
            sub --job-name="$name" SSLMethods/crc/ssl.sbatch "$cfg" "$s"; N=$((N + 1))
        done
    done
done
echo "$N chain(s) $([ -n "$DRY" ] && echo 'would be submitted' || echo submitted) (about 15 GPU-hours each). Watch with: squeue -M gpu -u \$USER"
