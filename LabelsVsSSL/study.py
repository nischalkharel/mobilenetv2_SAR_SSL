"""Names, locations and the few fixed rules of the LabelsVsSSL study. README.md explains the study.

Nothing here is machine-specific: the datasets are found by the modules of the studies this one reuses
(SARDet/shared/paths.py, SARDet_chips/chip_paths.py, FAIR_chips/fair_paths.py; each reads environment variables
with PC defaults). The only variable of its own:
    LABELS_VS_SSL_OUTPUT_ROOT   optional: write outputs here instead of LabelsVsSSL/outputs (for example a scratch disk)
"""
import csv
import json
import os
import sys
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent

SOURCES = {"sardet": "SARDet-100K", "fair": "FAIR-CSAR"}            # the two source datasets (SSL or labeled training happens here)
FORMS = {"chips": "object chips with class labels", "boxes": "whole pictures with boxes (detector)"}
SHARES = (1, 3, 10, 20, 30, 40, 50, 60, 70, 80, 90, 100)          # % of the source's SSL pictures that are treated as labeled
REPEATS = (1, 2, 3)                                                # repeat k: labeled list k, training seed k - 1, ATRNet-STAR label set k
PICTURE_KEY = {"sardet": "file_name", "fair": "slice"}             # the column that names one picture in a list

LISTS_DIR = HERE / "lists"                                         # committed: which pictures are labeled at each share
OUTPUT_ROOT = Path(os.environ["LABELS_VS_SSL_OUTPUT_ROOT"]) if os.environ.get("LABELS_VS_SSL_OUTPUT_ROOT") else HERE / "outputs"
TRAIN_DIR = OUTPUT_ROOT / "train"                                  # one folder per labeled-training run
SMOKE_DIR = OUTPUT_ROOT / "smoke"                                  # pipeline checks, never results
FROZEN_DIR = OUTPUT_ROOT / "frozen_atrnet"                         # frozen ATRNet-STAR scores of every backbone (main checkpoint)
SUMMARY_DIR = OUTPUT_ROOT / "summary"

# Which exported backbone of a labeled-training run is scored. The main result uses the LAST epoch: that is the rule of the
# SSL runs (they export the final epoch) and it uses no label beyond the labeled share. The others are side checks.
CHECKPOINT_FILES = {"last": "backbone_last.pth",       # main result: last epoch, no selection labels
                    "best": "backbone.pth",            # the epoch picked on the source's selection set (extra labels)
                    "quarter": "backbone_quarter.pth",  # 100 % runs only: after 1/4 of the epochs
                    "half": "backbone_half.pth"}       # 100 % runs only: after 1/2 of the epochs
MAIN_CHECKPOINT = "last"
MID_EXPORTS = {"quarter": 0.25, "half": 0.5}           # 100 % runs: does more labeled training still raise the ATRNet-STAR score?


def mid_epochs(epochs: int) -> dict:
    """{export name: epoch after which it is saved} for a 100 % run."""
    return {name: max(1, round(epochs * f)) for name, f in MID_EXPORTS.items()}


def frozen_dir(checkpoint: str) -> Path:
    return FROZEN_DIR if checkpoint == MAIN_CHECKPOINT else FROZEN_DIR.with_name(f"{FROZEN_DIR.name}_{checkpoint}")


def summary_dir(checkpoint: str) -> Path:
    return SUMMARY_DIR if checkpoint == MAIN_CHECKPOINT else SUMMARY_DIR.with_name(f"{SUMMARY_DIR.name}_{checkpoint}")


def seed_of(repeat: int) -> int:
    """Training seed of a repeat. The SSL runs use the same rule (SSL seed = split - 1)."""
    return repeat - 1


def order_csv(source: str, repeat: int) -> Path:
    """One file per source and repeat: every SSL picture with `first_share`, the smallest share whose labeled list holds
    it. The labeled list of share s is every picture with first_share <= s, so the lists nest by construction."""
    return LISTS_DIR / source / f"split{repeat}" / "labeled_order.csv"


def read_list(source: str, repeat: int, share: int) -> list:
    if share not in SHARES:
        raise ValueError(f"share must be one of {SHARES}, got {share}")
    p = order_csv(source, repeat)
    if not p.exists():
        raise SystemExit(f"labeled list not found: {p} (make it with: python LabelsVsSSL/make_lists.py)")
    with open(p, newline="", encoding="utf-8") as f:
        return [r for r in csv.DictReader(f) if int(r["first_share"]) <= share]


def picture_names(source: str, repeat: int, share: int) -> list:
    return [r[PICTURE_KEY[source]] for r in read_list(source, repeat, share)]


# ---- training length: one table per label form, the same for both sources ------------------------------------------------
# The existing recipes are kept exactly where they exist (1 %, 3 %, 10 % of SARDet-100K); larger sets get fewer epochs,
# as the detection suite already does, so a run on every picture stays affordable. Every run records epochs and steps.
# The steps between the tables' levels sit between two shares, never inside one: the three repeats of a share must train
# equally long (same_epochs_in_every_repeat checks it before every run). So epochs, not steps, are what is fixed.
def chip_epochs(n_chips: int) -> int:
    """Chip classification: 30 epochs up to 30,000 chips (the chip studies' recipe), then 20, 15 and 12."""
    return 30 if n_chips <= 30000 else 20 if n_chips <= 70000 else 15 if n_chips <= 90000 else 12


def box_epochs(n_pictures: int) -> int:
    """Detector: 60 / 40 / 24 epochs reproduce the detection suite at 1 / 3 / 10 % of SARDet-100K (962 / 2,841 / 9,460
    pictures); then 16 epochs up to 35,000 pictures and 12 (the usual detection schedule) beyond. Pictures x epochs grows
    with the share for the shares the detector runs (1, 3, 10, 30, 100 %); it would not for every in-between share."""
    return 60 if n_pictures <= 1500 else 40 if n_pictures <= 4000 else 24 if n_pictures <= 12000 else 16 if n_pictures <= 35000 else 12


def same_epochs_in_every_repeat(source: str, form: str, share: int) -> int:
    """The epochs of this source, form and share, after checking that the three repeats get the same number (the lists of
    the repeats differ a little in size, and a step of the table inside that spread would train one repeat shorter)."""
    sizes = []
    for k in REPEATS:
        c = json.loads((LISTS_DIR / source / f"split{k}" / "counts.json").read_text(encoding="utf-8"))["shares"][f"{share}pct"]
        sizes.append(c["objects"] if form == "chips" else c["ssl_tiles"] if source == "fair" else c["pictures"])
    epochs = {(chip_epochs if form == "chips" else box_epochs)(n) for n in sizes}
    if len(epochs) != 1:
        raise SystemExit(f"{source} {form} {share} %: the repeats would train {sorted(epochs)} epochs (set sizes {sizes}); move the table's step")
    return epochs.pop()


# ---- run folders ---------------------------------------------------------------------------------------------------------
def run_name(source: str, form: str, share: int, repeat: int) -> str:
    return f"{source}_{form}_{share}pct_split{repeat}_seed{seed_of(repeat)}"


def find_run(source: str, form: str, share: int, repeat: int, root: Path = None):
    """Newest COMPLETED run folder with an exported backbone, or None."""
    for run in sorted((root or TRAIN_DIR).glob(f"*_{run_name(source, form, share, repeat)}"), reverse=True):
        info = run / "run_info.json"
        if info.exists() and (run / "backbone.pth").exists() and json.loads(info.read_text(encoding="utf-8")).get("status") == "completed":
            return run
    return None


# ---- the code this study reuses --------------------------------------------------------------------------------------------
def add_code_paths():
    """Put the reused modules on sys.path: SARDet_chips (chip_paths, chip_data; importing chip_paths also adds SARDet/ for
    the `shared` package and Experiments/mobileNetv2_DINO/ for model, engine, data, utils) and FAIR_chips (fair_paths,
    fair_chip_data, fair_annotations; appended, so it shadows nothing)."""
    p = str(REPO / "SARDet_chips")
    if p not in sys.path:
        sys.path.insert(0, p)
    import chip_paths  # noqa: F401  (side effect: SARDet/ and Experiments/mobileNetv2_DINO/ at the front of sys.path)
    p = str(REPO / "FAIR_chips")
    if p not in sys.path:
        sys.path.append(p)


def load_by_path(name: str, file: Path):
    """Import one script under its own module name (both chip studies have a finetune_chips.py; neither is edited)."""
    import importlib.util
    spec = importlib.util.spec_from_file_location(name, file)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod
