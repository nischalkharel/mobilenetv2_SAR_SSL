"""(c) situations: fine-tuned test scores split by sub-group. Strict bar and counts."""
import sys, json, csv, collections; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
from scipy.stats import spearmanr
D = json.load(open(ROOT / "CropPlacement/outputs/analysis/situations.json", encoding="utf-8"))["tests"]
def cell(test, sit, g, p, k, b):
    try:
        c = D[test]["situations"][sit][g][p]
        A = [c[str(k)][b][str(s)] for s in (1, 2, 3)]; R = [c["1"][b][str(s)] for s in (1, 2, 3)]
    except KeyError: return None
    return cmp3(A, R)
# ---------- ATRNet-STAR
T = "ATRNet-STAR"; sits = D[T]["situations"]
print("## ATRNet-STAR test, fine-tuned, by situation\n")
cond = [s for s in sits if s not in ("All test pictures", "Vehicle type")]
ng = sum(len(sits[s]) for s in cond)
print(f"Condition groups (size, background, band, polarization, look-down angle, viewing direction): {ng} groups; vehicle types: {len(sits['Vehicle type'])}.\n")
print("### Breadth over the condition groups: in how many of the %d groups is the finder higher in 3/3 repeats (and lower in 3/3)\n" % ng)
print("| SSL pool | Finder | 1 %: 3/3 higher / 0/3 | 3 %: 3/3 higher / 0/3 | 10 %: 3/3 higher / 0/3 |"); print("|---|---|---|---|---|")
for p in "SFV":
    for k in (2, 3, 4):
        row = []
        for b in BUD:
            cs = [cell(T, s, g, p, k, b) for s in cond for g in sits[s]]
            row.append(f"{sum(c['up']==3 for c in cs)} / {sum(c['up']==0 for c in cs)} of {len(cs)}")
        print(f"| {POOL[p]} | {FIND[k]} | " + " | ".join(row) + " |")
print("\n### Brightness rule vs random crops per condition group, all label amounts (score finder vs random, x/3)\n")
print("| Situation | Group | Pictures | " + " | ".join(f"SSL on {POOL[p]}, {BUDN[b]}" for p in "SF" for b in BUD) + " |"); print("|" + "---|" * 9)
for s in ["All test pictures"] + cond:
    for g in sits[s]:
        print(f"| {s} | {g} | {D[T]['pictures'][s][g]} | " + " | ".join(say(cell(T, s, g, p, 2, b)) for p in "SF" for b in BUD) + " |")
print("\n### Range of the brightness-rule gain over the condition groups (raw mean difference, points)\n")
print("| SSL pool | Label amount | smallest gain (group) | largest gain (group) | overall |"); print("|---|---|---|---|---|")
for p in "SFV":
    for b in BUD:
        cs = [(cell(T, s, g, p, 2, b)["raw"], f"{s}: {g}") for s in cond for g in sits[s]]
        lo, hi = min(cs), max(cs); o = cell(T, "All test pictures", "all", p, 2, b)
        print(f"| {POOL[p]} | {BUDN[b]} | {lo[0]:+.1f} ({lo[1]}) | {hi[0]:+.1f} ({hi[1]}) | {o['a']:.1f} vs {o['r']:.1f} ({o['up']}/3) |")
# vehicle types
types = list(sits["Vehicle type"])
meta = collections.defaultdict(list)
for r in csv.DictReader(open(ROOT / "Experiments/mobileNetv2_DINO_P4/outputs/compare/test_chips_cache.csv", encoding="utf-8")):
    a = (int(r["xmax"]) - int(r["xmin"]) + 1) * (int(r["ymax"]) - int(r["ymin"]) + 1) / 128 ** 2 * 100
    meta[r["class_name"]].append(a)
area = {t: mean(v) for t, v in meta.items()}
print("\n### Vehicle types: strict bar for the brightness rule (fine-tuned)\n")
for k in (2, 4, 3):
    print(f"\n**{FIND[k]} vs random crops**\n")
    for b in BUD:
        both_up = [t for t in types if all(cell(T, "Vehicle type", t, p, k, b)["up"] == 3 for p in "SF")]
        both_dn = [t for t in types if all(cell(T, "Vehicle type", t, p, k, b)["up"] == 0 for p in "SF")]
        nS = sum(cell(T, "Vehicle type", t, "S", k, b)["up"] == 3 for t in types); nF = sum(cell(T, "Vehicle type", t, "F", k, b)["up"] == 3 for t in types)
        dS = sum(cell(T, "Vehicle type", t, "S", k, b)["up"] == 0 for t in types); dF = sum(cell(T, "Vehicle type", t, "F", k, b)["up"] == 0 for t in types)
        posS = sum(cell(T, "Vehicle type", t, "S", k, b)["raw"] > 0 for t in types); posF = sum(cell(T, "Vehicle type", t, "F", k, b)["raw"] > 0 for t in types)
        print(f"- {BUDN[b]} labels: 3/3 higher in {nS} of 40 types (SSL on SARDet-100K) and {nF} of 40 (SSL on FAIR-CSAR); 0/3 in {dS} and {dF}; mean gain above zero in {posS} and {posF} of 40. "
              f"3/3 higher in BOTH scene pools: {len(both_up)} ({', '.join(both_up) or 'none'}); 0/3 in BOTH: {len(both_dn)} ({', '.join(both_dn) or 'none'}).")
print("\n### Vehicle types that pass the bar for the brightness rule at more than one label amount in both scene pools\n")
for t in types:
    ups = [b for b in BUD if all(cell(T, "Vehicle type", t, p, 2, b)["up"] == 3 for p in "SF")]
    dns = [b for b in BUD if all(cell(T, "Vehicle type", t, p, 2, b)["up"] == 0 for p in "SF")]
    if len(ups) > 1 or len(dns) > 1: print(f"- {t}: higher 3/3 in both pools at {ups}; lower 3/3 in both pools at {dns}")
print("(end of list)")
print("\n### Per-type table, brightness rule vs random crops, 1 % and 3 % labels, with the mean vehicle box area\n")
print("| Vehicle type | test pictures | mean box area (% of chip) | SSL on SARDet-100K, 1 % | SSL on FAIR-CSAR, 1 % | SSL on SARDet-100K, 3 % | SSL on FAIR-CSAR, 3 % | SSL on SARDet-100K, 10 % | SSL on FAIR-CSAR, 10 % |"); print("|" + "---|" * 9)
for t in sorted(types, key=lambda t: -area[t]):
    print(f"| {t} | {D[T]['pictures']['Vehicle type'][t]} | {area[t]:.1f} | " + " | ".join(say(cell(T, "Vehicle type", t, p, 2, b)) for b in BUD for p in "SF") + " |")
print("\n### Is the per-type gain a property of the type? Spearman over the 40 types (raw mean gain of the brightness rule)\n")
print("| Compared | 1 % | 3 % | 10 % |"); print("|---|---|---|---|")
g = lambda p, b, k=2: [cell(T, "Vehicle type", t, p, k, b)["raw"] for t in types]
f = lambda x, y: "%+.2f (p %.3f)" % spearmanr(x, y)
print("| gain with SSL on SARDet-100K vs gain with SSL on FAIR-CSAR | " + " | ".join(f(g("S", b), g("F", b)) for b in BUD) + " |")
print("| gain, brightness rule vs gain, DINOSAR map (SSL on SARDet-100K) | " + " | ".join(f(g("S", b), g("S", b, 4)) for b in BUD) + " |")
print("| gain, brightness rule vs gain, DINOSAR map (SSL on FAIR-CSAR) | " + " | ".join(f(g("F", b), g("F", b, 4)) for b in BUD) + " |")
ar = [area[t] for t in types]
print("| gain (SSL on SARDet-100K) vs mean box area of the type | " + " | ".join(f(g("S", b), ar) for b in BUD) + " |")
print("| gain (SSL on FAIR-CSAR) vs mean box area of the type | " + " | ".join(f(g("F", b), ar) for b in BUD) + " |")
base = lambda p, b: [mean([D[T]["situations"]["Vehicle type"][t][p]["1"][b][str(s)] for s in (1, 2, 3)]) for t in types]
print("| gain (SSL on SARDet-100K) vs the type's random-crop score | " + " | ".join(f(g("S", b), base("S", b)) for b in BUD) + " |")
print("| gain (SSL on FAIR-CSAR) vs the type's random-crop score | " + " | ".join(f(g("F", b), base("F", b)) for b in BUD) + " |")
print("| gain (SSL on ATRNet-STAR) vs gain (SSL on SARDet-100K) | " + " | ".join(f(g("V", b), g("S", b)) for b in BUD) + " |")
# share of gain: top types
print("\n### How concentrated is the 1 % gain? (brightness rule, correct test pictures gained per type, mean of 3 repeats)\n")
for p in "SF":
    for b in ("1pct", "3pct"):
        n = D[T]["pictures"]["Vehicle type"]
        gains = sorted(((cell(T, "Vehicle type", t, p, 2, b)["raw"] * n[t] / 100, t) for t in types), reverse=True)
        tot = sum(x for x, _ in gains); pos = sum(x for x, _ in gains if x > 0); neg = sum(x for x, _ in gains if x < 0)
        top5 = gains[:5]
        print(f"- SSL on {POOL[p]}, {BUDN[b]} labels: net {tot:+.0f} pictures of 29,284 ({100*tot/29284:+.2f} points); types with a gain add {pos:+.0f}, types with a loss {neg:+.0f}; "
              f"top 5 gainers ({', '.join(f'{t} {x:+.0f}' for x, t in top5)}) give {sum(x for x,_ in top5):+.0f}; top 5 losers: {', '.join(f'{t} {x:+.0f}' for x, t in gains[-5:])}.")
# large vs small types
print("\n### Types grouped by mean box area (thirds of the 40 types), brightness rule gain, unweighted mean over types (points)\n")
st = sorted(types, key=lambda t: area[t]); grp = {"13 smallest types": st[:13], "14 middle types": st[13:27], "13 largest types": st[27:]}
print("| Group | mean box area range | " + " | ".join(f"SSL on {POOL[p]}, {BUDN[b]}" for p in "SF" for b in BUD) + " |"); print("|" + "---|" * 8)
for nm, ts in grp.items():
    print(f"| {nm} | {area[ts[0]]:.1f} to {area[ts[-1]]:.1f} | " + " | ".join(
        f"{mean([cell(T,'Vehicle type',t,p,2,b)['raw'] for t in ts]):+.1f} ({sum(cell(T,'Vehicle type',t,p,2,b)['raw']>0 for t in ts)}/{len(ts)} types up)" for p in "SF" for b in BUD) + " |")
