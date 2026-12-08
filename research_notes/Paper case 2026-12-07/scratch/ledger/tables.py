"""Markdown tables from ledger.json (helper for write_md.py)."""
import json
from pathlib import Path

HERE = Path(__file__).resolve().parents[2]
L = json.loads((HERE / "ledger.json").read_text(encoding="utf-8"))
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
PLACE = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
BUD = {"1pct": "1 %", "3pct": "3 %", "10pct": "10 %"}
TEST = {"atrnet": "ATRNet-STAR test (overall accuracy, %)", "sardet_chips": "SARDet-100K chip test (mean per-class accuracy, %)",
        "fair_chips": "FAIR-CSAR chip test (mean per-class accuracy, %)", "detection": "SARDet-100K detection (mAP x 100)"}
MODES = {"fine-tuned": ["atrnet", "sardet_chips", "fair_chips", "detection"], "frozen probe": ["atrnet", "sardet_chips", "fair_chips"]}
SC = {(s["mode"], s["test"], s["model"], s["budget"]): s for s in L["scores"]}
CP = {(c["mode"], c["test"], c["first"], c["second"], c["budget"]): c for c in L["comparisons"]}


def f1(x):
    return f"{x:.1f}"


def sgn(x, nd=1):
    return f"{x:+.{nd}f}"


def score_table(mode, test):
    out = [f"**{TEST[test]}, {mode}.** Each entry: mean of 3 repeats (repeat 1, repeat 2, repeat 3).", "",
           "| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |", "|---|---|---|---|---|"]
    for model in ["base"] + [f"{p}{k}" for p in POOLS for k in PLACE]:
        cells = []
        for b in BUD:
            s = SC.get((mode, test, model, b))
            cells.append("not run" if s is None else f"**{f1(s['mean_rounded'])}** ({', '.join(f'{x:.2f}' for x in s['splits'])})")
        if all(c == "not run" for c in cells):
            if model != "base":
                out.append(f"| {POOLS[model[0]]} | {PLACE[int(model[1])]} | not run | not run | not run |")
            continue
        out.append(f"| {'none (ImageNet start)' if model == 'base' else POOLS[model[0]]} | {'-' if model == 'base' else PLACE[int(model[1])]} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def comp_cell(c):
    if c is None:
        return "not run"
    t = {"solid": " **SOLID**", "likely": " *likely*", "noise": ""}.get(c.get("tier", ""), "")
    return (f"{f1(c['first_mean_rounded'])} vs {f1(c['second_mean_rounded'])} ({sgn(c['diff_of_rounded_means'])}); "
            f"{', '.join(sgn(x, 2) for x in c['paired_diffs'])}; {c['higher_in']}/3{t}")


def finder_table(mode, test):
    out = [f"**{TEST[test]}, {mode}: each finder vs random crops (plain DINO) of the same SSL images.** Entry: finder mean vs random-crop mean "
           "(difference of the rounded means); paired difference in repeat 1, 2, 3; repeats in which the finder is higher; tier.", "",
           "| SSL images | Finder | 1 % labels | 3 % labels | 10 % labels |", "|---|---|---|---|---|"]
    for p in POOLS:
        for k in (2, 3, 4):
            cells = [comp_cell(CP.get((mode, test, f"{p}{k}", f"{p}1", b))) for b in BUD]
            out.append(f"| {POOLS[p]} | {PLACE[k]} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def base_table(mode, test, ks=(1, 2, 4)):
    out = [f"**{TEST[test]}, {mode}: SSL vs no SSL (ImageNet start).** Entry: SSL mean vs no-SSL mean (difference of the rounded means); "
           "paired difference in repeat 1, 2, 3; repeats in which SSL is higher.", "",
           "| SSL images | Crops placed by | 1 % labels | 3 % labels | 10 % labels |", "|---|---|---|---|---|"]
    for p in POOLS:
        for k in ks:
            cells = []
            for b in BUD:
                c = CP.get((mode, test, f"{p}{k}", "base", b))
                cells.append("not run" if c is None else f"{f1(c['first_mean_rounded'])} vs {f1(c['second_mean_rounded'])} ({sgn(c['diff_of_rounded_means'])}); "
                             f"{', '.join(sgn(x, 2) for x in c['paired_diffs'])}; {c['higher_in']}/3")
            out.append(f"| {POOLS[p]} | {PLACE[k]} | " + " | ".join(cells) + " |")
    return "\n".join(out)


def noise_table():
    out = ["| Mode | Test | Label amount | Pooled SD of one paired difference | Standard error of a 3-repeat mean difference | Median max-minus-min of the random-crop scores over the 3 repeats |",
           "|---|---|---|---|---|---|"]
    for key, v in L["noise"].items():
        m, t, b = key.split("|")
        out.append(f"| {m} | {TEST[t].split(' (')[0]} | {BUD[b]} | {v['pooled_sd_of_a_paired_diff']:.2f} | {v['pooled_sd_of_a_paired_diff'] / 3 ** 0.5:.2f} | {v['median_range_of_random_crop_scores']:.2f} |")
    return "\n".join(out)


def pooled_table(first_filter=None, second="random crops (plain DINO)"):
    out = ["| Mode | Test | SSL images | First | 9 pairs higher (3 label amounts x 3 repeats) | Sign p if the 9 were independent (they are not) | Independent units higher | Sign p on independent units | Mean difference | Smallest / largest single pair |",
           "|---|---|---|---|---|---|---|---|---|---|"]
    for r in L["pooled"]:
        if r["second"] != second or (first_filter and r["first"] not in first_filter):
            continue
        pool = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR", "S+F": "SARDet-100K and FAIR-CSAR together"}[r["pool"]]
        nine = f"{r['pairs_up']}/9" if "pairs" in r else "-"
        p9 = f"{r['sign_p_if_independent']:.4f}" if "pairs" in r else "-"
        out.append(f"| {r['mode']} | {TEST[r['test']].split(' (')[0]} | {pool} | {r['first']} | {nine} | {p9} | {r['independent_units_up']}/{r['independent_units']} | "
                   f"{r['sign_p_independent_units']:.4f} | {sgn(r['mean_diff'], 2)} | {sgn(r['min_pair'], 2)} / {sgn(r['max_pair'], 2)} |")
    return "\n".join(out)


def tier_list(tier, kind="finder vs random crops"):
    rows = [c for c in L["comparisons"] if c["kind"] == kind and c.get("tier") == tier]
    out = ["| Mode | Test | SSL images | Label amount | First vs second | Means (difference of rounded means) | Paired differences | x/3 | Pooled SD of a paired difference | Smallest paired difference above the max-minus-min of the random-crop scores? | Paired t p (2 df) |",
           "|---|---|---|---|---|---|---|---|---|---|---|"]
    for c in rows:
        out.append(f"| {c['mode']} | {TEST[c['test']].split(' (')[0]} | {POOLS[c['first'][0]]} | {BUD[c['budget']]} | {c['placement']} vs {PLACE[int(c['second'][1])] if c['second'] != 'base' else 'no SSL'} | "
                   f"{f1(c['first_mean_rounded'])} vs {f1(c['second_mean_rounded'])} ({sgn(c['diff_of_rounded_means'])}) | {', '.join(sgn(x, 2) for x in c['paired_diffs'])} | {c['higher_in']}/3 | "
                   f"{c['noise_sd']:.2f} | {'yes' if c['smallest_diff_exceeds_reference_range'] else 'no'} ({c['second_range']:.2f}) | {c['paired_t_p_two_sided']:.3f} |")
    return "\n".join(out), len(rows)


if __name__ == "__main__":
    for mode, tests in MODES.items():
        for t in tests:
            print(score_table(mode, t), "\n")
            print(finder_table(mode, t), "\n")
            print(base_table(mode, t), "\n")
    print(noise_table(), "\n")
    print(pooled_table(), "\n")
    print(pooled_table(second="no SSL (ImageNet start)"), "\n")
    for tier in ("solid", "likely"):
        print(tier_list(tier)[0], "\n")
