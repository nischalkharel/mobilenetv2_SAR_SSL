import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from core import *
import math
from scipy.stats import spearmanr
ft, md, n, prob = load_ft(); fz = load_frozen()
# ---- 180 finder vs random comparisons: solid / likely / noise (rule as stated in 1_ledger.md section 4)
comps = []
for mode, tab in (("frozen", fz), ("fine-tuned", ft)):
    for t in tab:
        for P in "SFV":
            if P + "1" not in tab[t]: continue
            for f in "234":
                for b in BUD:
                    d = [x - y for x, y in zip(tab[t][P + f][b], tab[t][P + "1"][b])]
                    comps.append(dict(mode=mode, test=t, P=P, f=f, b=b, d=d))
print("comparisons:", len(comps))
groups = {}
for c in comps: groups.setdefault((c["mode"], c["test"], c["b"]), []).append(c)
sd = {}
for k, cs in groups.items():
    ss = sum(sum((x - mean(c["d"])) ** 2 for x in c["d"]) for c in cs)
    sd[k] = math.sqrt(ss / (2 * len(cs)))
    print("pooled SD", k, round(sd[k], 2), "n comps", len(cs))
cnt = {"solid": 0, "likely": 0, "noise": 0}
for c in comps:
    s = sd[(c["mode"], c["test"], c["b"])]; d = c["d"]
    same = all(x > 0 for x in d) or all(x < 0 for x in d)
    if same and min(abs(x) for x in d) >= 2 * s: c["cls"] = "solid"
    elif same and abs(mean(d)) >= 3 * s / math.sqrt(3): c["cls"] = "likely"
    else: c["cls"] = "noise"
    cnt[c["cls"]] += 1
print(cnt)
for c in comps:
    if c["cls"] != "noise": print("  ", c["cls"], c["mode"], c["test"], c["P"] + c["f"], c["b"], [round(x, 2) for x in c["d"]])

# ---- rank agreement: drop in plain-background small crops vs frozen gain (9 combos)
MEAS = {"S": "sardet", "F": "fair_tiles", "V": "atrnet"}
bg = {}
for P, fn in MEAS.items():
    d = rj(ROOT / f"CropPlacement/outputs/measure/{fn}.json")
    crops = d["summary"]["all"]["crops"]
    for row, v in crops.items():
        bg[row[:2]] = v["local"]["share"]["background"] * 100
    print(P, "pictures", d["summary"]["all"]["pictures"], "without labeled object", d["summary"]["all"]["pictures_without_labeled_object"],
          {r[:2]: round(v["local"]["share"]["background"] * 100, 2) for r, v in crops.items()})
    for fnd, s in d["summary"]["all"]["spots"].items():
        pc = s["pictures_by_spot_count"]; tot = sum(pc.values())
        print("    spots", fnd, "on labeled object %.2f %%" % (100 * s["spots_on_labeled_object"]), "pictures with >=1 spot %.2f %%" % (100 * (tot - pc["0"]) / tot),
              "with 5 spots %.2f %%" % (100 * pc["5"] / tot), "with 1: %.1f %% none: %.1f %%" % (100 * pc["1"] / tot, 100 * pc["0"] / tot), "total", tot)
drops = []; keys = []
for P in "SFV":
    for f in "234":
        drops.append(bg[P + "1"] - bg[P + f]); keys.append(P + f)
print("drops:", dict(zip(keys, [round(x, 1) for x in drops])), "distinct rounded levels:", sorted(set(round(x) for x in drops)))
for mode, tab in (("frozen", fz), ("fine-tuned", ft)):
    for b in BUD:
        gains = [mean(tab["atrnet"][k][b]) - mean(tab["atrnet"][k[0] + "1"][b]) for k in keys]
        rho, p = spearmanr(drops, gains)
        i6 = [i for i, k in enumerate(keys) if k[0] in "SF"]
        rho6, p6 = spearmanr([drops[i] for i in i6], [gains[i] for i in i6])
        print(f"Spearman drop vs {mode} gain {b}: 9 points {rho:+.3f} (p {p:.4f}); 6 scene points {rho6:+.3f}")
# ---- frozen vs fine-tuned rank agreement, 24 scene-pool models, pool-and-repeat mean removed
for t in ("atrnet",):
    for b in BUD:
        da, dc, ra, rc = [], [], [], []
        for P in "SF":
            for s in range(3):
                mf = mean([fz[t][P + f][b][s] for f in "1234"]); mt = mean([ft[t][P + f][b][s] for f in "1234"])
                for f in "1234":
                    da.append(fz[t][P + f][b][s] - mf); dc.append(ft[t][P + f][b][s] - mt)
                    ra.append(fz[t][P + f][b][s]); rc.append(ft[t][P + f][b][s])
        print(f"frozen vs fine-tuned Spearman {t} {b}: demeaned {spearmanr(da, dc)[0]:+.3f} (n={len(da)}); raw {spearmanr(ra, rc)[0]:+.3f}")
