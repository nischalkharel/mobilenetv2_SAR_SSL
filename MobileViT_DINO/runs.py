"""The SSL runs of this folder and where their finished backbones are.

A run is named by a short key: the letter is the SSL picture set, the digit is how DINO's crops are placed.
    S = SARDet-100K scenes      F = FAIR-CSAR tiles      V = ATRNet-STAR chips
    1 = random positions (plain DINO)      2 = on bright spots
The same keys name the MobileNetV2 runs in CropPlacement/, so S1 here is compared with S1 there.
"""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROWS = {"S1": "S1_dino_sardet", "S2": "S2_brightness_sardet", "F1": "F1_dino_fair_tiles", "F2": "F2_brightness_fair_tiles",
        "V1": "V1_dino_atrnet", "V2": "V2_brightness_atrnet"}
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR chips"}
CROPS = {"1": "random crops (plain DINO)", "2": "bright-spot crops"}
REPEATS = (1, 2, 3)


def config_file(key: str) -> Path:
    return HERE / "configs" / f"{ROWS[key]}.json"


def run_name(key: str) -> str:
    return json.loads(config_file(key).read_text(encoding="utf-8"))["run_name"]


def find_backbone(key: str, repeat: int, smoke: bool = False) -> Path:
    """The exported backbone of the newest COMPLETED SSL run of `key` for one repeat (repeat k trains with seed k - 1).
    Raises FileNotFoundError when there is none. smoke=True looks among the pipeline-check runs instead."""
    root = HERE / "outputs" / ("smoke" if smoke else "ssl")
    pattern = f"*_{run_name(key)}_split{repeat}_seed{repeat - 1}{'_SMOKE' if smoke else ''}"
    for run in sorted(root.glob(pattern), reverse=True):
        info = json.loads((run / "run_info.json").read_text(encoding="utf-8"))
        file = run / f"backbone_epoch{info['config']['common']['epochs']}.pth"
        if info.get("status") == "completed" and file.exists():
            return file
    raise FileNotFoundError(f"no completed SSL run with an exported backbone for {key} repeat {repeat} ({root / pattern})")


if __name__ == "__main__":      # python MobileViT_DINO/runs.py S1 2   -> prints the backbone file (used by the CRC scripts)
    import sys
    if len(sys.argv) != 3 or sys.argv[1] not in ROWS or sys.argv[2] not in ("1", "2", "3"):
        raise SystemExit(f"usage: runs.py {'|'.join(ROWS)} 1|2|3")
    try:
        print(find_backbone(sys.argv[1], int(sys.argv[2])))
    except FileNotFoundError as e:
        raise SystemExit(str(e))
