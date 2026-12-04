"""Split every clean test into situations and compare the crop placements inside each one. No GPU, no training.

    python CropPlacement/analysis/situations.py               -> CropPlacement/outputs/analysis/situations.json + situations.md

What it reads:
  - predictions.csv of every finished clean fine-tune, picked exactly like CropPlacement/verify.py picks them
    (verify.TESTS: the newest finished run of each SSL model x label amount x repeat).
  - facts about each test picture, to sort it into situations:
      ATRNet-STAR test chips : Experiments/mobileNetv2_DINO_P4/analysis_data.test_rows (read-only reuse): radar band,
                               polarization, look-down angle, viewing direction, background scene, vehicle box
      SARDet-100K chips      : SARDet_chips chips.csv: source dataset, object box, other objects inside the chip
      FAIR-CSAR chips        : FAIR_chips chips.csv: object size (this file is on CRC only; without it the size split
                               is skipped) + the satellite from the picture name
      SARDet-100K detection  : metrics.json already holds per-class, per-size and per-source scores
Score inside a group = share of the group's test pictures classified right (detection: average precision), per
repeat; the table shows the mean of the 3 repeats and in how many repeats the finder beat random crops.
Groups with fewer than MIN_PICTURES test pictures are left out (listed in the json).
"""
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np

HERE = Path(__file__).resolve().parent
CP = HERE.parent
REPO = CP.parent
OUT = CP / "outputs" / "analysis"
sys.path.insert(0, str(CP))
import verify as V  # noqa: E402  (TESTS, finished, NAMES, BUDGETS, SPLITS)

MIN_PICTURES = 30
FINDERS = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
SEA = {"Shipdataset", "HRSID", "SSDD", "AIR_SARShip"}               # same list as CropPlacement/measure.py
BIG_DROP = {"HRSID", "Shipdataset", "MSAR", "SSDD"}                  # PREDICTIONS_2026-12-04_note3.md, P5
SMALL_DROP = {"SADD", "SAR-AIRcraft", "SIVED", "OGSOD"}


def read_csv(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


def thirds(values):
    """Cut points that split the values into three equal-sized groups (computed once on the whole test set)."""
    return [float(np.quantile(values, 1 / 3)), float(np.quantile(values, 2 / 3))]


def third_name(v, cuts, unit):
    if v <= cuts[0]:
        return f"small (up to {cuts[0]:.0f} {unit})"
    if v <= cuts[1]:
        return f"medium ({cuts[0]:.0f} to {cuts[1]:.0f} {unit})"
    return f"large (over {cuts[1]:.0f} {unit})"


# ---- situations of each test: {picture key: {situation: group}} ------------------------------------------------------
def atr_situations():
    sys.path.insert(0, str(REPO / "Experiments" / "mobileNetv2_DINO_P4"))
    import analysis_data as ad
    rows = ad.test_rows()
    area = {r["relative_path"]: (r["xmax"] - r["xmin"] + 1) * (r["ymax"] - r["ymin"] + 1) / 128 ** 2 * 100 for r in rows}
    cuts = thirds(list(area.values()))
    out = {}
    for r in rows:
        az = int(r["azimuth"]) % 360
        out[r["relative_path"]] = {
            "Vehicle size (share of the chip)": third_name(area[r["relative_path"]], cuts, "%"),
            "Background scene": r["scene"],
            "Radar band": r["band"],
            "Polarization": r["polarization"],
            "Look-down angle": f"{int(r['depression'])} degrees",
            "Viewing direction": f"{az // 45 * 45}-{az // 45 * 45 + 44} degrees",
            "Vehicle type": r["class_name"],
        }
    return out, "relative_path"


def sardet_chip_situations():
    sys.path.insert(0, str(REPO / "SARDet_chips"))
    import chip_paths as cp
    rows = read_csv(cp.CHIPS_CSV)
    side = {r["idx"]: max(float(r["box_w"]), float(r["box_h"])) for r in rows if r["official_split"] == "test"}
    cuts = thirds(list(side.values()))
    out = {}
    for r in rows:
        if r["official_split"] != "test":
            continue
        src = r["source"]
        out[r["idx"]] = {
            "Object size (longer side)": third_name(side[r["idx"]], cuts, "px"),
            "Surroundings": "sea sources" if src in SEA else "land sources",
            "Crop waste of the source (note 3, P5)": ("big drop: HRSID, Shipdataset, MSAR, SSDD" if src in BIG_DROP else
                                                      "small drop: SADD, SAR-AIRcraft, SIVED, OGSOD" if src in SMALL_DROP else "in between (AIR_SARShip)"),
            "Source dataset": src,
            "Other objects in the chip": "alone" if int(r["n_others_inside"]) == 0 else "with neighbors",
            "Object type": r["class_name"],
        }
    return out, "idx"


FAIR_SIZES = OUT / "fair_test_sizes.csv"     # idx, box_long of the FAIR-CSAR test chips: written on CRC, committed, read on the PC


def fair_chip_situations():
    sys.path.insert(0, str(REPO / "FAIR_chips"))
    import fair_paths as fp
    if fp.CHIPS_CSV.exists():
        rows = [{"idx": r["idx"], "box_long": r["box_long"]} for r in read_csv(fp.CHIPS_CSV) if r["official_split"] == "test"]
        OUT.mkdir(parents=True, exist_ok=True)
        with open(FAIR_SIZES, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=["idx", "box_long"])
            w.writeheader()
            w.writerows(rows)
    elif FAIR_SIZES.exists():
        rows = read_csv(FAIR_SIZES)
    else:
        return None, "idx"
    cuts = thirds([float(r["box_long"]) for r in rows])
    return {r["idx"]: {"Object size (longer side)": third_name(float(r["box_long"]), cuts, "px")} for r in rows}, "idx"


def fair_from_prediction(p):
    """Situations that FAIR-CSAR's predictions.csv carries itself."""
    return {"Object category": p["major"], "Object type": p["true"], "Satellite": p["slice"].split("_")[0]}


# ---- scores ----------------------------------------------------------------------------------------------------------
def group_scores(run_dir, metric, situations, key, extra=None):
    """{situation: {group: (correct, total)}} for one finished classification run."""
    preds = read_csv(run_dir / Path(metric).parent / "predictions.csv")
    out = defaultdict(lambda: defaultdict(lambda: [0, 0]))
    for p in preds:
        facts = dict(situations.get(p[key], {})) if situations else {}
        if extra:
            facts.update(extra(p))
        ok = int(p["correct"])
        out["All test pictures"]["all"][0] += ok
        out["All test pictures"]["all"][1] += 1
        for sit, grp in facts.items():
            out[sit][grp][0] += ok
            out[sit][grp][1] += 1
    return out


def detection_scores(run_dir, metric):
    m = json.loads((run_dir / metric).read_text(encoding="utf-8"))
    out = {"All test pictures": {"all": m["map"]},
           "Object size": {"small": m["map_small"], "medium": m["map_medium"], "large": m["map_large"]},
           "Object type": {c: v["ap"] for c, v in m["per_class"].items()},
           "Source dataset": {s: v["map"] for s, v in m["per_source"].items()}}
    return {s: {g: v for g, v in d.items() if v is not None and v == v and v >= 0} for s, d in out.items()}   # drop NaN / -1


def collect():
    facts = {"ATRNet-STAR": atr_situations(), "SARDet-100K": sardet_chip_situations(), "FAIR-CSAR": fair_chip_situations()}
    result, skipped, missing = {}, [], []
    for test, (find, base, metric) in V.TESTS.items():
        det = test == "SARDet-100K detection"
        situ, key = (None, None) if det else facts[test]
        extra = fair_from_prediction if test == "FAIR-CSAR" else None
        if test == "FAIR-CSAR" and situ is None:
            missing.append("FAIR-CSAR object size (needs FAIR_chips chips.csv, on CRC, or outputs/analysis/fair_test_sizes.csv)")
        table = {}                                            # table[sit][group][pool][finder][budget] = [score per repeat]
        sizes = {}                                            # sizes[sit][group] = test pictures
        for row in V.NAMES:
            pool, k = row[0], int(row[1])
            for b in V.BUDGETS:
                for s in V.SPLITS:
                    ok = V.finished(find(row, b, s), metric)
                    if not ok:
                        continue
                    if det:
                        for sit, groups in detection_scores(ok[-1], metric).items():
                            for g, v in groups.items():
                                table.setdefault(sit, {}).setdefault(g, {}).setdefault(pool, {}).setdefault(k, {}).setdefault(b, {})[s] = round(100 * v, 2)
                        continue
                    for sit, groups in group_scores(ok[-1], metric, situ, key, extra).items():
                        for g, (c, n) in groups.items():
                            sizes.setdefault(sit, {})[g] = n
                            table.setdefault(sit, {}).setdefault(g, {}).setdefault(pool, {}).setdefault(k, {}).setdefault(b, {})[s] = round(100 * c / n, 2)
        if not det:
            for sit in list(table):
                for g in list(table[sit]):
                    if sizes[sit][g] < MIN_PICTURES:
                        skipped.append(f"{test} / {sit} / {g}: {sizes[sit][g]} pictures")
                        del table[sit][g]
        result[test] = {"score": "average precision (COCO)" if det else "share of test pictures classified right", "pictures": sizes, "situations": table}
    return result, skipped, missing


# ---- summary: finder vs random inside each group ------------------------------------------------------------------------
def compare(cell, k, b):
    """Mean of the repeats both finders have; (random mean, finder mean, repeats where finder > random, repeats)."""
    r, f = cell.get(1, {}).get(b, {}), cell.get(k, {}).get(b, {})
    both = sorted(set(r) & set(f))
    if not both:
        return None
    rm, fm = np.mean([r[s] for s in both]), np.mean([f[s] for s in both])
    return round(float(rm), 1), round(float(fm), 1), sum(f[s] > r[s] for s in both), len(both)


def group_order(g):
    """Size groups in the order small, medium, large; every other group alphabetically."""
    for i, w in enumerate(("small", "medium", "large")):
        if g.startswith(w):
            return (0, i, g)
    return (1, 0, g)


def write_md(result, skipped, missing, budget="1pct"):
    L = ["# Where crop placement helps: every test split into situations", "",
         f"Made by `CropPlacement/analysis/situations.py`. Label amount shown: {budget[:-3]} % (all three are in situations.json).",
         "Each cell: score with random crops (plain DINO) -> score with the finder, then in how many repeats the finder scored higher.",
         "Score = share of the group's test pictures classified right (detection: average precision). Mean of the repeats both have.",
         "The results page scores the two chip tests by the average over object types, so their 'All test pictures' line can differ a little from the page.", ""]
    if missing:
        L += ["Not available on this machine: " + "; ".join(missing), ""]
    for test, res in result.items():
        for pool, pname in POOLS.items():
            sits = res["situations"]
            if not any(pool in grp for sit in sits.values() for grp in sit.values()):
                continue
            L += [f"## Test: {test}. SSL on {pname}", "",
                  "| Situation | Group | Pictures | Brightness rule | DINOSAR map | SARMAE |", "|---|---|---|---|---|---|"]
            for sit, groups in sits.items():
                for g, cell in sorted(groups.items(), key=lambda kv: group_order(kv[0])):
                    c = cell.get(pool, {})
                    parts = []
                    for k in (2, 4, 3):
                        x = compare(c, k, budget)
                        parts.append(f"{x[0]} -> {x[1]} ({x[2]}/{x[3]})" if x else "not run yet")
                    n = res["pictures"].get(sit, {}).get(g, "")
                    L.append(f"| {sit} | {g} | {n} | " + " | ".join(parts) + " |")
            L.append("")
    if skipped:
        L += [f"Groups left out (fewer than {MIN_PICTURES} test pictures): {len(skipped)}", ""]
    return "\n".join(L)


def main():
    result, skipped, missing = collect()
    OUT.mkdir(parents=True, exist_ok=True)
    meta = {"finders": FINDERS, "pools": POOLS, "min_pictures": MIN_PICTURES, "skipped_groups": skipped, "missing": missing,
            "run_choice": "CropPlacement/verify.py TESTS, newest finished run per place"}
    (OUT / "situations.json").write_text(json.dumps({"meta": meta, "tests": result}, indent=1), encoding="utf-8")
    (OUT / "situations.md").write_text(write_md(result, skipped, missing), encoding="utf-8")
    n = sum(len(g) for r in result.values() for g in r["situations"].values())
    print(f"wrote {OUT / 'situations.json'} and situations.md: {n} groups over {len(result)} tests; {len(skipped)} small groups left out")
    for m in missing:
        print("  not available here:", m)


if __name__ == "__main__":
    main()
