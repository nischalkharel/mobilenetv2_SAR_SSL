# CRC environment for LabelsVsSSL: nothing of its own. It sources the environments of the studies it reuses, so the
# dataset locations, the python environment and the staging helpers have one home each.
#   source LabelsVsSSL/crc/env.sh      (from the repository root, inside a job script)
_LVS_REPO=$(cd "$(dirname "${BASH_SOURCE[0]}")/../.." && pwd)
source "$_LVS_REPO/CropPlacement/crc/env.sh"       # python env, SARDET100K_ROOT, FAIR_CSAR_ROOT, FAIR_CHIPS_ROOT, stage_sardet, stage_fair, stage_fair_chips, check_space
cd "$_LVS_REPO"                                    # the sourced files can leave the shell in SARDet/
source "$_LVS_REPO/SARDet_chips/crc/env.sh"        # SARDET_CHIPS_ROOT and stage_chips
cd "$_LVS_REPO"
