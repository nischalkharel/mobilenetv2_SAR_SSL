import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from core import *
ft, md, n, prob = load_ft(); fz = load_frozen()
print("fine-tune scores read from raw:", n, "max |raw - tracker| =", round(md, 5), "problems:", prob[:10], len(prob))
for t in ft: print(t, sorted(ft[t]))
for t in fz: print("frozen", t, sorted(fz[t]))
print("\n== Section 1 table, brightness (2) vs random (1), ATRNet test")
for P in "SFV":
    for mode, tab in (("frozen", fz), ("fine-tuned", ft)):
        print(P, mode, " | ".join(cmp(tab, "atrnet", P + "2", P + "1", b) for b in BUD))
print("\n== chip tests frozen, brightness vs random: 18 comparisons")
hi = lo = 0
for t in ("sardet_chips", "fair_chips"):
    for P in "SFV":
        for b in BUD:
            A, B = fz[t][P + "2"][b], fz[t][P + "1"][b]; w = wins(A, B)
            hi += w == 3; lo += w == 0
            print(t, P, b, cmp(fz, t, P + "2", P + "1", b))
print("higher 3/3:", hi, "lower 3/3 (0/3):", lo)
print("\n== same, fine-tuned chip tests (for 'two chip tests: null')")
for t in ("sardet_chips", "fair_chips"):
    for P in "SFV":
        for b in BUD: print(t, P, b, cmp(ft, t, P + "2", P + "1", b))
print("\n== plain DINO vs ImageNet start")
for mode, tab in (("frozen", fz), ("fine-tuned", ft)):
    cnt = {0: 0, 1: 0, 2: 0, 3: 0}; tot = 0
    for t in tab:
        for P in "SFV":
            if P + "1" not in tab[t]: continue
            for b in BUD:
                w = wins(tab[t][P + "1"][b], tab[t]["base"][b]); cnt[w] += 1; tot += 1
                if w < 3: print("   not 3/3:", mode, t, P, b, cmp(tab, t, P + "1", "base", b))
    print(mode, "total", tot, "by wins", cnt)
print("\n== which SSL images, ATRNet fine-tuned 1 %")
for m in ("V1", "S1", "F1", "base"): print(m, r1(mean(ft["atrnet"][m]["1pct"])), ft["atrnet"][m]["1pct"])
print("\n== S1 vs base ATRNet fine-tuned")
for b in BUD: print(b, cmp(ft, "atrnet", "S1", "base", b))
print("F1 vs base", [cmp(ft, "atrnet", "F1", "base", b) for b in BUD])
print("\n== brightness vs DINOSAR frozen ATRNet")
for P in "SFV":
    for b in BUD: print(P, b, cmp(fz, "atrnet", P + "2", P + "4", b))
print("\n== SARMAE vs random frozen ATRNet")
for P in "SFV":
    for b in BUD: print(P, b, cmp(fz, "atrnet", P + "3", P + "1", b))
print("\n== detection brightness vs random")
for P in "SF":
    for b in BUD: print(P, b, cmp(ft, "detection", P + "2", P + "1", b))
print("\n== gap closed frozen 10 %")
V = mean(fz["atrnet"]["V1"]["10pct"])
for P in "SF":
    r, br = mean(fz["atrnet"][P + "1"]["10pct"]), mean(fz["atrnet"][P + "2"]["10pct"])
    print(P, f"random {r:.2f} brightness {br:.2f} V1 {V:.2f} share {(br-r)/(V-r):.3f}; from rounded: {(round(br,1)-round(r,1))/(round(V,1)-round(r,1)):.3f}")
print("V2 10pct", mean(fz["atrnet"]["V2"]["10pct"]))
print("\n== frozen scores no-SSL / S1 / S2 at 10 % (3_why)", [r1(mean(fz["atrnet"][m]["10pct"])) for m in ("base", "S1", "S2")])
