#!/bin/bash
# Grid fill (2026-11-30): resubmit the 18 SSL chains of stage 1 after the CRC outage of 2026-11-30 06:29, when every
# running SSL job (13 nodes) stopped within one minute and the automatic continuations could not even open their logs.
# Each run continues from its last per-epoch checkpoint (RESUME_FAILED=1 in the two chain scripts), so at most the
# epoch in progress is lost. Runs that already completed are skipped by the chain scripts.
# Run on a login node:
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && DRY=1 bash crc/grid_fill_resume.sh   # show each run's state only
#   cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && bash crc/grid_fill_resume.sh         # show the states and resubmit
set -eo pipefail
cd "$(dirname "$0")/.."
source crc/env.sh 2>/dev/null || true   # python for reading run_info.json (nvidia-smi is missing on login nodes)

state() {   # state <experiment folder> <config> <split>: newest run folder, its status, epochs done, first error line
    local dir=$1 cfg=$2 s=$3 name d
    name=$(python -c "import json; print(json.load(open('$dir/$cfg'))['run_name'])")
    d=$(ls -td $dir/outputs/ssl/*_${name}_split${s}_seed$((s - 1)) 2>/dev/null | head -1 || true)
    if [ -z "$d" ]; then echo "  $name split $s: no run folder yet"; return; fi
    python - "$d" <<'EOF'
import json, sys
from pathlib import Path
d = Path(sys.argv[1])
i = json.loads((d / "run_info.json").read_text())
err = [l for l in i.get("error", "").strip().splitlines() if l.strip()]
print(f"  {d.name}: {i['status']}, epochs done {i.get('cost', {}).get('epochs_done', 0)}, "
      f"checkpoint {'yes' if (d / 'checkpoint.pth').exists() else 'NO'}" + (f"\n      error: {err[-1][:160]}" if err else ""))
EOF
}

echo "== state of the 18 SSL runs"
for s in 1 2 3; do
    for spec in "TeacherRegions config_ssl_atr.json" "TeacherRegions config_ssl_atr_random.json" \
                "GradientRegions config_ssl_atr.json" "GradientRegions config_ssl_atr_random.json"; do
        set -- $spec; state "$1" "$2" "$s"
    done
    state FAIR_chips config_ssl_lejepa_tiles500.json "$s"
    state FAIR_chips config_ssl_spark_tiles500.json "$s"
done
if [ -n "$DRY" ]; then echo "(DRY=1: nothing submitted)"; exit 0; fi

if [ -n "$(squeue -M gpu -h -u "$USER" -o '%j' 2>/dev/null | grep -E '^gf_(atro|flej|fspk)')" ]; then
    echo "ERROR: some of these SSL chains are already queued or running (squeue -M gpu -u \$USER); not submitting twice" >&2
    exit 1
fi
export RESUME_FAILED=1
echo "== resubmitting (RESUME_FAILED=1)"
for s in 1 2 3; do
    for spec in "TeacherRegions config_ssl_atr.json gf_atrot" "TeacherRegions config_ssl_atr_random.json gf_atrotr" \
                "GradientRegions config_ssl_atr.json gf_atrog" "GradientRegions config_ssl_atr_random.json gf_atrogr"; do
        set -- $spec
        (cd SARDet && sbatch --job-name="${3}_s$s" ../RegionSSL/crc/ssl_atr.sbatch "../$1" "$s" "$2")
    done
    sbatch --job-name="gf_flej_s$s" FAIR_chips/crc/ssl.sbatch config_ssl_lejepa_tiles500.json "$s"
    sbatch --job-name="gf_fspk_s$s" FAIR_chips/crc/ssl.sbatch config_ssl_spark_tiles500.json "$s"
done
echo "submitted 18 jobs. Watch with: squeue -M gpu -u \$USER"
