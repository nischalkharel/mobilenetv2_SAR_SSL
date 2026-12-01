#!/bin/bash
# Launch the approved rows S1-S4 / F1-F4 (3 splits each = 24 SSL chains) on CRC. Run on a login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash CropPlacement/crc/launch.sh spots   # show the FAIR spot job
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash CropPlacement/crc/launch.sh spots         # FAIR-CSAR spot files + measurement (1 GPU job)
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash CropPlacement/crc/launch.sh ssl     # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash CropPlacement/crc/launch.sh ssl           # submit every row that is ready
# "ssl" is safe to run again: a row whose spot file is not there yet is reported and skipped (S1-S4 and F1 are ready at once;
# F2-F4 after the spot job), a chain already queued or running is skipped, a completed run is skipped. Before submitting it
# checks /ihome has at least 15 GB free (24 runs need about 10 GB at most) and that every spot file matches the sha256 in its
# committed summary (so CRC trains on exactly the file that was measured).
set -eo pipefail
cd "$(dirname "$0")/../.."
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
STAGE=${1:?give: spots or ssl}
queued() { squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -qxF "$1"; }
sub() { if [ -n "$DRY" ]; then echo "  would submit: sbatch $*"; else sbatch "$@"; fi; }

if [ "$STAGE" = spots ]; then
    if queued cp_spots_fair; then echo "cp_spots_fair is already queued or running"; exit 0; fi
    sub --job-name=cp_spots_fair CropPlacement/crc/spots_fair.sbatch
    exit 0
fi
[ "$STAGE" = ssl ] || { echo "ERROR: stage must be spots or ssl" >&2; exit 1; }
check_space 15 || exit 1
for cfg in CropPlacement/configs/S1_dino_sardet.json CropPlacement/configs/S2_brightness_sardet.json CropPlacement/configs/S3_sarmae_sardet.json \
           CropPlacement/configs/S4_dinosar_sardet.json CropPlacement/configs/F1_dino_fair_tiles.json CropPlacement/configs/F2_brightness_fair_tiles.json \
           CropPlacement/configs/F3_sarmae_fair_tiles.json CropPlacement/configs/F4_dinosar_fair_tiles.json; do
    row=$(basename "$cfg" .json | cut -d_ -f1)
    state=$(python - "$cfg" <<'EOF'
import hashlib, json, sys
from pathlib import Path
c = json.load(open(sys.argv[1]))
f = c["crops"]["spots_file"]
if not f:
    print("ready"); sys.exit()
p = Path("CropPlacement/outputs/spots") / f
s = p.with_name(p.stem + "_summary.json")
if not p.exists() or not s.exists():
    print(f"not ready: {p} missing"); sys.exit()
h = hashlib.sha256(p.read_bytes()).hexdigest()
print("ready" if h == json.load(open(s))["sha256"] else f"MISMATCH: {p} sha256 differs from its summary")
EOF
)
    if [ "$state" != ready ]; then echo "$row: $state"; continue; fi
    run_name=$(python -c "import json; print(json.load(open('$cfg'))['run_name'])")
    for s in 1 2 3; do
        name="cp_${row}_s$s"
        done_dir=$(for d in $(ls -td CropPlacement/outputs/ssl/*_${run_name}_split${s}_seed$((s - 1)) 2>/dev/null); do
                       python -c "import json,sys; sys.exit(0 if json.load(open('$d/run_info.json'))['status']=='completed' else 1)" && echo "$d" && break; done || true)
        if [ -n "$done_dir" ]; then echo "$name: done ($done_dir)"; continue; fi
        if queued "$name"; then echo "$name: already queued or running"; continue; fi
        sub --job-name="$name" CropPlacement/crc/ssl.sbatch "$cfg" "$s"
    done
done
echo "watch with: squeue -M gpu -u \$USER"
