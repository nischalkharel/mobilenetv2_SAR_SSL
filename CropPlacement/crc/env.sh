# CRC environment for CropPlacement: the SARDet suite env (python, SARDET100K_ROOT, stage_dataset), the FAIR-CSAR paths
# (stage_fair), the SARMAE weights, and a free-space guard for /ihome.
#   source CropPlacement/crc/env.sh      (from the repository root, inside a job script)
_REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
source "$_REPO/FAIR_chips/crc/env.sh"                  # also sources SARDet/crc/env.sh (python env, SAR_SPLIT, stage_dataset)
export SARMAE_CHECKPOINT=${SARMAE_CHECKPOINT:-/ix/ageorge/nik96/data/models/SARMAE/SARMAE_vitb_checkpoint-last.pth}
stage_sardet() { pushd "$_REPO/SARDet" >/dev/null && stage_dataset && popd >/dev/null; }

# /ihome has a 75 GB quota and every run writes its checkpoints into the repository (on 2026-11-30 a full /ihome stopped
# 18 runs at once). check_space MIN_GB: stop (exit 1) when less than MIN_GB is free; read from crc-quota.
check_space() {
    local min=${1:-10} line used total free
    line=$(crc-quota 2>/dev/null | grep -m1 'ihome:' || true)
    used=$(echo "$line" | awk '{print $3}'); total=$(echo "$line" | awk '{print $6}')
    if [ -z "$used" ] || [ -z "$total" ]; then
        echo "WARNING: could not read the /ihome quota from crc-quota; continuing without the free-space check" >&2
        return 0
    fi
    free=$(awk -v u="$used" -v t="$total" 'BEGIN {printf "%.1f", t - u}')
    echo "/ihome: $used of $total GB used, $free GB free (need at least $min GB)"
    if awk -v f="$free" -v m="$min" 'BEGIN {exit !(f < m)}'; then
        echo "ERROR: only $free GB free on /ihome. Free space first:" >&2
        echo "  cd /ihome/ageorge/nik96/mobilenetv2_SAR_SSL && /ix/ageorge/nik96/envs/sarssl/bin/python crc/offload_ihome.py --delete && crc-quota" >&2
        return 1
    fi
}
