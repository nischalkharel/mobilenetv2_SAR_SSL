"""(c) part 2: SARDet-100K chip test, FAIR-CSAR chip test, detection: sub-groups against a strict bar."""
import sys, json; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
D = json.load(open(ROOT / "CropPlacement/outputs/analysis/situations.json", encoding="utf-8"))["tests"]
def cell(test, sit, g, p, k, b):
    try:
        c = D[test]["situations"][sit][g][p]
        A = [c[str(k)][b][str(s)] for s in (1, 2, 3)]; R = [c["1"][b][str(s)] for s in (1, 2, 3)]
    except KeyError: return None
    return cmp3(A, R)
for T in ("SARDet-100K", "FAIR-CSAR", "SARDet-100K detection"):
    sits = D[T]["situations"]; groups = [(s, g) for s in sits if s != "All test pictures" for g in sits[s]]
    pools = [p for p in "SFV" if cell(T, "All test pictures", "all", p, 2, "1pct")]
    scene = [p for p in pools if p in "SF"]
    print(f"\n## {T} ({'fine-tuned, detection AP' if 'det' in T else 'fine-tuned chip test, share of the group classified right'}): {len(groups)} sub-groups, SSL pools with runs: {', '.join(POOL[p] for p in pools)}\n")
    for k in (2, 3, 4):
        n33 = {b: [sum(cell(T, s, g, p, k, b)["up"] == 3 for s, g in groups) for p in pools] for b in BUD}
        n03 = {b: [sum(cell(T, s, g, p, k, b)["up"] == 0 for s, g in groups) for p in pools] for b in BUD}
        print(f"- {FIND[k]}: sub-groups higher in 3/3 [per pool {'/'.join(POOL[p] for p in pools)}]: " + "; ".join(f"{BUDN[b]}: {n33[b]}" for b in BUD) +
              ". Lower in 3/3: " + "; ".join(f"{BUDN[b]}: {n03[b]}" for b in BUD) + f" (of {len(groups)} each).")
    print()
    for k in (2, 3, 4):
        print(f"**{FIND[k]}: sub-groups passing a bar**\n")
        hit = False
        for s, g in groups:
            c = {(p, b): cell(T, s, g, p, k, b) for p in pools for b in BUD}
            both_up = [b for b in BUD if all(c[(p, b)]["up"] == 3 for p in scene)]
            both_dn = [b for b in BUD if all(c[(p, b)]["up"] == 0 for p in scene)]
            multi_up = [p for p in pools if sum(c[(p, b)]["up"] == 3 for b in BUD) >= 2]
            multi_dn = [p for p in pools if sum(c[(p, b)]["up"] == 0 for b in BUD) >= 2]
            if both_up or both_dn or multi_up or multi_dn:
                hit = True
                tags = []
                if both_up: tags.append("higher 3/3 in both scene pools at " + ", ".join(BUDN[b] for b in both_up))
                if both_dn: tags.append("lower 3/3 in both scene pools at " + ", ".join(BUDN[b] for b in both_dn))
                if multi_up: tags.append("higher 3/3 at two or more label amounts with SSL on " + ", ".join(POOL[p] for p in multi_up))
                if multi_dn: tags.append("lower 3/3 at two or more label amounts with SSL on " + ", ".join(POOL[p] for p in multi_dn))
                n = D[T]["pictures"].get(s, {}).get(g, "")
                print(f"- {s} / {g}" + (f" ({n} pictures)" if n != "" else "") + ": " + "; ".join(tags) + ". Scores (finder vs random, x/3): " +
                      "; ".join(f"SSL on {POOL[p]} " + ", ".join(f"{BUDN[b]} {say(c[(p,b)])}" for b in BUD) for p in pools))
        if not hit: print("- none")
        print()
    # full table for brightness rule
    print(f"**Full table, brightness rule vs random crops ({T})**\n")
    print("| Situation | Group | Pictures | " + " | ".join(f"SSL on {POOL[p]}, {BUDN[b]}" for p in pools for b in BUD) + " |"); print("|" + "---|" * (3 + 3 * len(pools)))
    for s in sits:
        for g in sits[s]:
            n = D[T]["pictures"].get(s, {}).get(g, "")
            print(f"| {s} | {g} | {n} | " + " | ".join(say(cell(T, s, g, p, 2, b)) for p in pools for b in BUD) + " |")
