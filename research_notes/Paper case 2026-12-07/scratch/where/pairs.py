"""(d) every pair SSL pool -> test, frozen and fine-tuned, each finder vs random crops. Both scores, x/3."""
import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
out = []
for mode in ("frozen probe", "fine-tuned"):
    for k in (2, 3, 4):
        out.append(f"\n#### {FIND[k]} vs random crops (plain DINO), {mode}\n")
        out.append("| SSL on | Test | 1 % labels | 3 % labels | 10 % labels | same dataset? |")
        out.append("|---|---|---|---|---|---|")
        for test in ("atrnet", "sardet_chips", "fair_chips", "detection"):
            if mode == "frozen probe" and test == "detection": continue
            for p in "SFV":
                cells = []
                for b in BUD:
                    if mode == "frozen probe": c = cmp3(fz_cp(test, p, k, b), fz_cp(test, p, 1, b))
                    else: c = cmp3(ft_cp(test, p, k, b), ft_cp(test, p, 1, b))
                    cells.append(say(c))
                same = {"atrnet": "V", "sardet_chips": "S", "fair_chips": "F", "detection": "S"}[test] == p
                out.append(f"| {POOL[p]} | {TESTNAME[test]} | " + " | ".join(cells) + f" | {'yes' if same else 'no'} |")
# references
out.append("\n#### Reference: ImageNet start (no SSL) and random crops (plain DINO), mean of 3 repeats\n")
out.append("| Test | Mode | Model | 1 % | 3 % | 10 % |"); out.append("|---|---|---|---|---|---|")
for test in ("atrnet", "sardet_chips", "fair_chips", "detection"):
    for mode in ("frozen probe", "fine-tuned"):
        if mode == "frozen probe" and test == "detection": continue
        g = (lambda b: fz(test, "imagenet", b)) if mode == "frozen probe" else (lambda b: ft_base(test, b))
        out.append(f"| {TESTNAME[test]} | {mode} | ImageNet start, no SSL | " + " | ".join(f"{r1(mean(g(b))):.1f}" for b in BUD) + " |")
        for p in "SFV":
            h = (lambda b: fz_cp(test, p, 1, b)) if mode == "frozen probe" else (lambda b: ft_cp(test, p, 1, b))
            if h("1pct") is None: out.append(f"| {TESTNAME[test]} | {mode} | SSL on {POOL[p]}, random crops | not run | not run | not run |"); continue
            out.append(f"| {TESTNAME[test]} | {mode} | SSL on {POOL[p]}, random crops | " + " | ".join(f"{r1(mean(h(b))):.1f}" for b in BUD) + " |")
# tallies
out.append("\n#### Tally of 3/3 and 0/3 results, brightness rule vs random crops\n")
out.append("| Mode | Pair kind | comparisons | higher in 3/3 | lower in 3/3 (0/3) | mixed |"); out.append("|---|---|---|---|---|---|")
for mode in ("frozen probe", "fine-tuned"):
    for kind in ("scene pool -> ATRNet-STAR test", "SSL on ATRNet-STAR -> ATRNet-STAR test", "any pool -> chip tests", "scene pool -> detection"):
        cs = []
        for test in ("atrnet", "sardet_chips", "fair_chips", "detection"):
            for p in "SFV":
                kd = ("scene pool -> ATRNet-STAR test" if p in "SF" else "SSL on ATRNet-STAR -> ATRNet-STAR test") if test == "atrnet" else \
                     ("scene pool -> detection" if test == "detection" else "any pool -> chip tests")
                if kd != kind: continue
                for b in BUD:
                    c = cmp3(fz_cp(test, p, 2, b), fz_cp(test, p, 1, b)) if mode == "frozen probe" else cmp3(ft_cp(test, p, 2, b), ft_cp(test, p, 1, b))
                    if c: cs.append(c)
        if cs: out.append(f"| {mode} | {kind} | {len(cs)} | {sum(c['up']==3 for c in cs)} | {sum(c['up']==0 for c in cs)} | {sum(0<c['up']<3 for c in cs)} |")
print("\n".join(out))
