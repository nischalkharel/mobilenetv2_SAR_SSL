#!/bin/bash
# Launch the approved rows S1-S4 / F1-F4 / V1-V4 (3 splits each = 36 SSL chains; V = ATRNet-STAR, added 2026-12-03) on CRC with ONE command, on a login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash CropPlacement/crc/launch.sh     # show what would be submitted
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash CropPlacement/crc/launch.sh           # submit everything
# What it does: checks /ihome has at least 15 GB free (24 runs needed about 10 GB at most); submits the FAIR-CSAR spot job
# (spot files + measurement; the FAIR pictures live on CRC only) unless its files already exist; submits every row whose
# spot file is there (S1-S4, F1); and submits F2-F4 with --dependency=afterok on the spot job, so they start by themselves
# once the spot files exist. Every spot file is checked against the sha256 in its summary (here, or in the job itself for
# F2-F4), so the runs train on exactly the files that were measured. Safe to run again: completed runs and chains already
# queued or running are skipped. If the spot job fails, F2-F4 stay pending with "DependencyNeverSatisfied": cancel them with
#   scancel -M gpu --name=cp_F2_s1   (and so on), fix the cause, run this script again.
set -eo pipefail
cd "$(dirname "$0")/../.."; ROOT=$(pwd)
source CropPlacement/crc/env.sh >/dev/null 2>&1 || true
cd "$ROOT"                                                # env.sh can leave us in SARDet/ when one of its checks fails
queued() { squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -qxF "$1"; }
sub() { if [ -n "$DRY" ]; then echo "  would submit: sbatch $*"; else sbatch "$@"; fi; }

check_space 15 || exit 1

# the FAIR-CSAR spot job: needed unless all three FAIR spot files exist
SPOTJOB=""
if [ -f CropPlacement/outputs/spots/brightness_fair_tiles.npz ] && [ -f CropPlacement/outputs/spots/dinosar_fair_tiles.npz ]    && [ -f CropPlacement/outputs/spots/sarmae_fair_tiles.npz ]; then
    echo "FAIR-CSAR spot files: present"
else
    SPOTJOB=$(squeue -M gpu -h -u "$USER" -n cp_spots_fair -o '%i' 2>/dev/null | grep -v CLUSTER | head -1 || true)
    if [ -n "$SPOTJOB" ]; then
        echo "FAIR-CSAR spot job already queued or running: $SPOTJOB"
    elif [ -n "$DRY" ]; then
        echo "  would submit: sbatch --job-name=cp_spots_fair CropPlacement/crc/spots_fair.sbatch"; SPOTJOB=DRY
    else
        SPOTJOB=$(sbatch --parsable --job-name=cp_spots_fair CropPlacement/crc/spots_fair.sbatch | cut -d';' -f1)
        echo "submitted the FAIR-CSAR spot job: $SPOTJOB"
    fi
fi
for cfg in CropPlacement/configs/S1_dino_sardet.json CropPlacement/configs/S2_brightness_sardet.json CropPlacement/configs/S3_sarmae_sardet.json \
           CropPlacement/configs/S4_dinosar_sardet.json CropPlacement/configs/F1_dino_fair_tiles.json CropPlacement/configs/F2_brightness_fair_tiles.json \
           CropPlacement/configs/F3_sarmae_fair_tiles.json CropPlacement/configs/F4_dinosar_fair_tiles.json \
           CropPlacement/configs/V1_dino_atrnet.json CropPlacement/configs/V2_brightness_atrnet.json CropPlacement/configs/V3_sarmae_atrnet.json \
           CropPlacement/configs/V4_dinosar_atrnet.json; do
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
    DEP=()
    if [ "$state" != ready ]; then
        if [ "${state#not ready}" != "$state" ] && [ -n "$SPOTJOB" ] && [ "${cfg#*fair_tiles}" != "$cfg" ]; then
            DEP=(--dependency=afterok:$SPOTJOB); echo "$row: waits for the FAIR-CSAR spot job ($SPOTJOB)"
        else
            echo "$row: $state"; continue
        fi
    fi
    run_name=$(python -c "import json; print(json.load(open('$cfg'))['run_name'])")
    for s in 1 2 3; do
        name="cp_${row}_s$s"
        done_dir=$(for d in $(ls -td CropPlacement/outputs/ssl/*_${run_name}_split${s}_seed$((s - 1)) 2>/dev/null); do
                       python -c "import json,sys; sys.exit(0 if json.load(open('$d/run_info.json'))['status']=='completed' else 1)" && echo "$d" && break; done || true)
        if [ -n "$done_dir" ]; then echo "$name: done ($done_dir)"; continue; fi
        if queued "$name"; then echo "$name: already queued or running"; continue; fi
        sub "${DEP[@]}" --job-name="$name" CropPlacement/crc/ssl.sbatch "$cfg" "$s"
    done
done
echo "watch with: squeue -M gpu -u \$USER"
