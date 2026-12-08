"""Make the nested lists of labeled pictures: 1, 3, 10, 20, ..., 100 % of each source's SSL pictures, three repeats.

    python LabelsVsSSL/make_lists.py              # writes LabelsVsSSL/lists/ (refuses to overwrite)
    python LabelsVsSSL/make_lists.py --overwrite

Why a new script and not new files in the old folders: the old studies' 1 %, 3 % and 10 % lists stay untouched. This
script runs the SAME drawing rule as the old ones with more steps, and stops unless its 1 %, 3 % and 10 % lists hold
exactly the pictures of the committed ones. So every list here continues an old list: 1 % is inside 3 % is inside
10 % is inside 20 % ... and 100 % is every SSL picture.

SARDet-100K (rule of SARDet/data/make_splits.py): the unit is a group (pictures cut from the same parent picture stay
together); per source dataset, the groups are shuffled once with seed = repeat - 1 and taken in that order until the
share of that source's official training pictures is reached.
FAIR-CSAR (rule of FAIR_chips/make_manifests.py): the unit is a slice (a 1024-px picture); the pool slices are shuffled
once with seed = repeat - 1 and taken until the share of the pool's objects is reached; a class with fewer than 5
objects is topped up with the next slices that hold it. At 100 % every pool slice is taken (also those that own no
object), so the labeled pictures are exactly the SSL pictures.

Writes, per source and repeat: lists/<source>/split<k>/labeled_order.csv (every SSL picture with `first_share`, the
smallest share whose list holds it; the list of share s is every picture with first_share <= s) and counts.json
(pictures and labeled objects per share), and lists/hashes.json. No picture is opened; only the committed tables of the old studies are read.
"""
import argparse
import csv
import hashlib
import json
import random
import sys
from collections import Counter, defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402

study.add_code_paths()
import chip_paths  # noqa: E402  SARDet_chips/chip_paths.py
import fair_paths as fp  # noqa: E402  FAIR_chips/fair_paths.py
from shared import manifests, metadata  # noqa: E402  SARDet/shared



def sha256_file(p: Path) -> str:
    return hashlib.sha256(Path(p).read_bytes()).hexdigest()


def names_in(csv_path: Path, key: str) -> set:
    with open(csv_path, newline="", encoding="utf-8") as f:
        return {r[key] for r in csv.DictReader(f)}


# ---- SARDet-100K ---------------------------------------------------------------------------------------------------------
def sardet_lists(repeat: int) -> dict:
    """{share: [manifest rows]} with the drawing rule of SARDet/data/make_splits.py, continued to 100 %."""
    pool = manifests.read(manifests.ssl_pool_csv())                                   # sorted by file name, as written there
    train_per_source = Counter(r["source"] for r in metadata.read_metadata() if r["official_split"] == "train")
    pool_groups = defaultdict(lambda: defaultdict(list))                              # source -> group -> rows
    for r in pool:
        pool_groups[r["source"]][r["group"]].append(r)
    rng = random.Random(repeat - 1)
    chosen = {s: [] for s in study.SHARES}
    for source in sorted(pool_groups):
        group_ids = sorted(pool_groups[source])
        rng.shuffle(group_ids)
        taken, k = [], 0
        for share in study.SHARES:                                                    # in order, so the lists nest
            quota = round(share / 100 * train_per_source[source])
            while len(taken) < quota and k < len(group_ids):
                taken.extend(pool_groups[source][group_ids[k]])
                k += 1
            chosen[share].extend(taken)
    return {s: sorted(rows, key=lambda r: r["file_name"]) for s, rows in chosen.items()}, pool


def sardet_chip_counts():
    """{file name: Counter(class)} for the official training pictures, from the chip table when it is on this machine."""
    p = chip_paths.CHIPS_CSV
    if not p.exists():
        return None
    per = defaultdict(Counter)
    with open(p, newline="", encoding="utf-8") as f:
        for r in csv.DictReader(f):
            if r["official_split"] == "train":
                per[r["file_name"]][r["class_name"]] += 1
    return per


# ---- FAIR-CSAR -----------------------------------------------------------------------------------------------------------
def fair_lists(repeat: int):
    """{share: [slice rows]} with the drawing rule of FAIR_chips/make_manifests.draw_labeled, continued to 100 %."""
    with open(fp.SSL_POOL_CSV, newline="", encoding="utf-8") as f:
        pool = list(csv.DictReader(f))                                                # sorted by slice name, as written there
    owned = defaultdict(Counter)
    with open(fp.OBJECTS_CSV, newline="", encoding="utf-8") as f:
        for o in csv.DictReader(f):
            if o["split"] == "trainval":
                owned[o["owner_slice"]][o["class_name"]] += 1
    for s in pool:
        s["owned"] = owned.get(s["slice"], Counter())
        if sum(s["owned"].values()) != int(s["n_obj"]):
            raise ValueError(f"objects.csv and ssl_pool.csv disagree for slice {s['slice']}")
    order = list(pool)
    random.Random(repeat - 1).shuffle(order)
    total = sum(sum(s["owned"].values()) for s in pool)
    chosen, counts, remaining, out = [], Counter(), order, {}
    for share in study.SHARES:
        target = round(share / 100 * total)
        while sum(counts.values()) < target and remaining:
            s = remaining.pop(0); chosen.append(s); counts.update(s["owned"])
        for c in fp.CLASS_NAMES:                                                      # the floor of 5 objects per class
            while counts[c] < fp.LABEL_FLOOR:
                k = next((i for i, s in enumerate(remaining) if s["owned"].get(c)), None)
                if k is None:
                    break
                s = remaining.pop(k); chosen.append(s); counts.update(s["owned"])
        if share == 100:                                                              # every SSL picture, also slices that own no object
            chosen.extend(remaining); remaining = []
        out[share] = sorted(chosen, key=lambda s: s["slice"])
    return out, pool


def write_rows(path: Path, rows, columns):
    path.parent.mkdir(parents=True, exist_ok=True)
    with open(path, "w", newline="", encoding="utf-8") as f:
        w = csv.DictWriter(f, fieldnames=columns, extrasaction="ignore")
        w.writeheader()
        w.writerows(rows)


def check_and_write(source, repeat, lists, pool, key, columns, committed_csv, extra_counts):
    """The checks every list must pass, then the files of one repeat."""
    pool_names = {r[key] for r in pool}
    previous = set()
    for share in study.SHARES:
        names = {r[key] for r in lists[share]}
        if len(names) != len(lists[share]):
            raise AssertionError(f"{source} repeat {repeat} {share} %: a picture is listed twice")
        if not previous <= names <= pool_names:
            raise AssertionError(f"{source} repeat {repeat} {share} %: not nested inside the SSL pictures")
        previous = names
    if previous != pool_names:
        raise AssertionError(f"{source} repeat {repeat}: the 100 % list is not every SSL picture ({len(previous)} of {len(pool_names)})")
    for share, budget in ((1, "1pct"), (3, "3pct"), (10, "10pct")):                   # must continue the committed lists
        old = names_in(committed_csv(repeat, budget), key)
        new = {r[key] for r in lists[share]}
        if old != new:
            raise AssertionError(f"{source} repeat {repeat} {share} %: differs from the committed list "
                                 f"({len(old - new)} missing, {len(new - old)} extra); the drawing rule was not reproduced")
    first = {}
    for share in study.SHARES:
        for r in lists[share]:
            first.setdefault(r[key], share)
    write_rows(study.order_csv(source, repeat), [{**r, "first_share": first[r[key]]} for r in lists[100]], columns + ["first_share"])
    for share in study.SHARES:                                                        # read back exactly as the trainers will
        if set(study.picture_names(source, repeat, share)) != {r[key] for r in lists[share]}:
            raise AssertionError(f"{source} repeat {repeat} {share} %: the written file does not give back the list")
    counts = {f"{share}pct": {"pictures": len(lists[share]), **extra_counts(lists[share])} for share in study.SHARES}
    (study.LISTS_DIR / source / f"split{repeat}" / "counts.json").write_text(json.dumps(
        {"source": study.SOURCES[source], "repeat": repeat, "seed": repeat - 1, "ssl_pictures": len(pool),
         "same_pictures_as_committed_1_3_10pct": True, "shares": counts}, indent=1), encoding="utf-8")
    return counts


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--overwrite", action="store_true")
    a = ap.parse_args()
    if study.LISTS_DIR.exists() and any(study.LISTS_DIR.rglob("*.csv")) and not a.overwrite:
        raise SystemExit(f"{study.LISTS_DIR} already holds lists; pass --overwrite to redraw (the committed lists are the study's fixed sets)")

    chips_of = sardet_chip_counts()
    if chips_of is None:
        print(f"note: {chip_paths.CHIPS_CSV} not found, so the SARDet-100K object counts are left empty", flush=True)

    def sardet_extra(rows):
        if chips_of is None:
            return {"objects": None}
        c = Counter()
        for r in rows:
            c.update(chips_of.get(r["file_name"], {}))
        return {"objects": sum(c.values()), "objects_per_class": {k: c.get(k, 0) for k in chip_paths.CLASS_NAMES},
                "pictures_per_source": dict(sorted(Counter(r["source"] for r in rows).items()))}

    tiles_of = Counter()                                                              # unique SSL tiles credited to each slice
    with open(fp.SSL_TILES_CSV, newline="", encoding="utf-8") as f:
        for t in csv.DictReader(f):
            tiles_of[t["slice"]] += 1
    select = names_in(fp.SELECT_CSV, "slice")

    def fair_extra(rows):
        c = Counter()
        for r in rows:
            c.update(r["owned"])
        return {"objects": sum(c.values()), "objects_per_class": {k: c.get(k, 0) for k in fp.CLASS_NAMES},
                "ssl_tiles": sum(tiles_of[r["slice"]] for r in rows)}

    for repeat in study.REPEATS:
        lists, pool = sardet_lists(repeat)
        counts = check_and_write("sardet", repeat, lists, pool, "file_name", ["file_name"],
                                 lambda k, b: manifests.labeled_csv(b, k), sardet_extra)
        print(f"SARDet-100K repeat {repeat}: " + ", ".join(f"{s} {c['pictures']}" for s, c in counts.items()), flush=True)
    for repeat in study.REPEATS:
        lists, pool = fair_lists(repeat)
        if {r["slice"] for r in pool} & select:
            raise AssertionError("FAIR-CSAR: a pool slice is also a selection slice")
        counts = check_and_write("fair", repeat, lists, pool, "slice", ["slice"], lambda k, b: fp.labeled_csv(k, b), fair_extra)
        print(f"FAIR-CSAR repeat {repeat}: " + ", ".join(f"{s} {c['pictures']} slices / {c['objects']} objects" for s, c in counts.items()), flush=True)

    files = sorted(study.LISTS_DIR.rglob("labeled_order.csv")) + sorted(study.LISTS_DIR.rglob("counts.json"))
    (study.LISTS_DIR / "hashes.json").write_text(json.dumps(
        {str(p.relative_to(study.LISTS_DIR)).replace("\\", "/"): sha256_file(p) for p in files}, indent=1), encoding="utf-8")
    print(f"wrote {len(files) + 1} files under {study.LISTS_DIR}; every 1 %, 3 % and 10 % list holds the pictures of the committed one")


if __name__ == "__main__":
    main()
