import json, numpy as np
d = json.load(open("C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/CropPlacement/outputs/analysis/situations.json"))
PN = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
def cell(x, p, f, b):
    r, a = x[p]["1"].get(b, {}), x[p][str(f)].get(b, {})
    ks = sorted(set(r) & set(a))
    if not ks: return "n/a"
    rv = [r[k] for k in ks]; av = [a[k] for k in ks]
    return f"{np.mean(rv):5.1f} -> {np.mean(av):5.1f} ({sum(x_>y_ for x_,y_ in zip(av,rv))}/{len(ks)})"
for test, sits in (("ATRNet-STAR", ["Vehicle size (share of the chip)", "Background scene"]), ("SARDet-100K", ["Object type", "Other objects in the chip", "Object size (longer side)", "Surroundings"]), ("FAIR-CSAR", None)):
    T = d["tests"][test]
    for sit in (sits or [s for s in T["situations"] if s != "Object type" or True][:4]):
        if sit not in T["situations"]: continue
        for p in "SF":
            print(f"\n[{test} test, fine-tuned] {sit} | SSL on {PN[p]} | random -> brightness rule at 1 % / 3 % / 10 % labels")
            for gname, x in T["situations"][sit].items():
                if len(T["situations"][sit]) > 12: break
                print(f"   {gname:32s} n={T['pictures'][sit][gname]:6d}: " + " | ".join(cell(x, p, 2, b) for b in ("1pct", "3pct", "10pct")))
# ATRNet vehicle types: spread of the gain
T = d["tests"]["ATRNet-STAR"]["situations"]["Vehicle type"]
for p in "SF":
    for b in ("1pct", "3pct", "10pct"):
        g = []; w3 = 0
        for cls, x in T.items():
            r = [x[p]["1"][b][k] for k in "123"]; a = [x[p]["2"][b][k] for k in "123"]
            g.append(np.mean(a) - np.mean(r)); w3 += all(ai > ri for ai, ri in zip(a, r))
        g = np.array(g)
        print(f"ATRNet vehicle types, fine-tuned {b}, SSL on {PN[p]}: brightness minus random per type: {np.sum(g>0)}/40 types higher on the mean, {w3}/40 higher in all 3 repeats; gain min {g.min():+.1f}, median {np.median(g):+.1f}, max {g.max():+.1f}")
