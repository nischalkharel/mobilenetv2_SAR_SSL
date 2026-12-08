"""Check every 'a vs b (x/3)' score comparison stated in the three stories against RAW sources.
Each entry: (story ids, test, mode, methodA, methodB, {budget: (a, b, x or None)}, optional per-repeat diffs)
"""
import aud
from aud import r1, mean

S, extra, FR = aud.load_raw()
TR = aud.tracker_scores()   # page convention for fine-tuned scores: tracker values (2 decimals; detection 4-decimal fraction)
def page(k):
    return TR[k] if k[1] == "ft" else S[k]
N = None
C = []
def add(ids, test, mode, A, B, st, diffs=None):
    C.append((ids, test, mode, A, B, st, diffs))

T3 = lambda t: {1: t[0], 3: t[1], 10: t[2]}
# ---------------- plain DINO vs no SSL
add("A:B1 B:G1 C:B1", "atr", "ft", "S1", "base", T3([(23.3, 20.7, 3), (46.6, 43.2, 3), (73.5, 72.0, 3)]))
add("A:B2 B:G1 C:B1", "atr", "ft", "F1", "base", T3([(24.1, 20.7, 3), (47.4, 43.2, 3), (74.4, 72.0, 3)]))
add("A:B4 B:G1", "atr", "ft", "V1", "base", T3([(34.7, 20.7, 3), (56.7, 43.2, 3), (77.8, 72.0, 3)]))
add("A:B3 B:G2 C:B2", "atr", "fr", "S1", "base", T3([(16.2, 10.1, 3), (23.5, 13.9, 3), (33.7, 19.2, 3)]))
add("A:B3 B:G2 C:B2", "atr", "fr", "F1", "base", T3([(17.6, 10.1, 3), (25.9, 13.9, 3), (36.2, 19.2, 3)]))
add("A:B4 B:G2", "atr", "fr", "V1", "base", T3([(30.3, 10.1, 3), (43.1, 13.9, 3), (56.5, 19.2, 3)]))
add("B:G3", "sd", "ft", "S1", "base", T3([(82.8, 81.0, 2), (92.6, 91.4, 3), (97.1, 96.5, 3)]))
add("B:G3", "sd", "ft", "F1", "base", T3([(80.7, 81.0, 1), (91.8, 91.4, 2), (96.9, 96.5, 2)]))
add("B:G3", "sd", "ft", "V1", "base", T3([(80.9, 81.0, 1), (90.9, 91.4, 1), (97.3, 96.5, 3)]))
add("B:G4 C:N7", "sd", "fr", "S1", "base", T3([(78.3, 65.9, 3), (87.7, 75.7, 3), (92.8, 83.1, 3)]))
add("B:G4", "sd", "fr", "F1", "base", T3([(74.6, 65.9, 3), (85.7, 75.7, 3), (91.4, 83.1, 3)]))
add("B:G4", "sd", "fr", "V1", "base", T3([(74.1, 65.9, 3), (84.5, 75.7, 3), (90.4, 83.1, 3)]))
add("B:G5", "fair", "ft", "S1", "base", T3([(26.9, 24.9, 3), (32.6, 29.2, 3), (42.3, 39.6, 3)]))
add("B:G5", "fair", "ft", "F1", "base", T3([(28.2, 24.9, 3), (33.5, 29.2, 3), (43.3, 39.6, 3)]))
add("B:G5", "fair", "ft", "V1", "base", T3([(29.3, 24.9, 3), (33.4, 29.2, 3), (42.1, 39.6, 3)]))
add("B:G6 C:N7", "fair", "fr", "S1", "base", T3([(24.4, 18.0, 3), (26.8, 20.6, 3), (33.7, 26.6, 3)]))
add("B:G6", "fair", "fr", "F1", "base", T3([(24.5, 18.0, 3), (27.2, 20.6, 3), (34.4, 26.6, 3)]))
add("B:G6", "fair", "fr", "V1", "base", T3([(23.8, 18.0, 3), (26.3, 20.6, 3), (35.0, 26.6, 3)]))
add("B:G7", "det", "ft", "S1", "base", T3([(17.6, 15.7, 3), (22.8, 21.3, 3), (29.3, 28.5, 3)]))
add("B:G7", "det", "ft", "F1", "base", T3([(17.2, 15.7, 3), (22.7, 21.3, 3), (30.0, 28.5, 3)]))
# ---------------- pool vs pool (plain DINO)
add("B:D1", "atr", "ft", "V1", "S1", T3([(34.7, 23.3, 3), (56.7, 46.6, 3), (77.8, 73.5, 3)]))
add("B:D1", "atr", "ft", "V1", "F1", T3([(34.7, 24.1, 3), (56.7, 47.4, 3), (77.8, 74.4, 3)]))
add("B:D2", "atr", "fr", "V1", "S1", T3([(30.3, 16.2, 3), (43.1, 23.5, 3), (56.5, 33.7, 3)]))
add("B:D2", "atr", "fr", "V1", "F1", T3([(30.3, 17.6, 3), (43.1, 25.9, 3), (56.5, 36.2, 3)]))
add("B:D3", "atr", "ft", "F1", "S1", T3([(24.1, 23.3, 2), (47.4, 46.6, 2), (74.4, 73.5, 3)]))
add("B:D3 C:M6", "atr", "fr", "F1", "S1", T3([(17.6, 16.2, 3), (25.9, 23.5, 3), (36.2, 33.7, 3)]))
add("C:M6", "atr", "fr", "F2", "S2", T3([(19.8, 19.3, N), (28.9, 28.6, N), (39.5, 39.1, N)]))
add("B:D4", "sd", "fr", "S1", "F1", T3([(78.3, 74.6, 3), (87.7, 85.7, 3), (92.8, 91.4, 3)]))
add("B:D4", "sd", "fr", "S1", "V1", T3([(78.3, 74.1, 3), (87.7, 84.5, 3), (92.8, 90.4, 3)]))
add("B:D4", "sd", "ft", "S1", "F1", T3([(82.8, 80.7, 1), (92.6, 91.8, 3), (97.1, 96.9, 2)]))
add("B:D5", "fair", "ft", "F1", "V1", T3([(28.2, 29.3, 1), (33.5, 33.4, 1), (43.3, 42.1, 2)]))
add("B:D5", "fair", "fr", "F1", "V1", T3([(24.5, 23.8, 2), (27.2, 26.3, 1), (34.4, 35.0, 0)]))
add("B:D6", "det", "ft", "S1", "F1", T3([(17.6, 17.2, 3), (22.8, 22.7, 3), (29.3, 30.0, 0)]))
# ---------------- brightness vs random, ATR
add("A:R1 B:C1 C:R1", "atr", "fr", "S2", "S1", T3([(19.3, 16.2, 3), (28.6, 23.5, 3), (39.1, 33.7, 3)]),
    {1: [3.30, 3.15, 2.81], 3: [5.32, 4.73, 5.20], 10: [5.13, 5.78, 5.33]})
add("A:R2 B:C1 C:R2", "atr", "fr", "F2", "F1", T3([(19.8, 17.6, 3), (28.9, 25.9, 3), (39.5, 36.2, 3)]),
    {1: [2.01, 2.50, 2.14], 3: [2.24, 2.87, 3.85], 10: [3.36, 3.00, 3.76]})
add("A:R3 B:C2 C:R6", "atr", "ft", "S2", "S1", T3([(26.1, 23.3, 3), (48.7, 46.6, 3), (73.9, 73.5, 2)]),
    {1: [4.04, 1.78, 2.76], 3: [3.58, 1.43, 1.49], 10: [1.13, 0.15, -0.03]})
add("A:R4 B:C2 C:R6", "atr", "ft", "F2", "F1", T3([(25.9, 24.1, 3), (47.8, 47.4, 3), (73.9, 74.4, 0)]),
    {1: [1.53, 1.78, 2.20], 3: [0.66, 0.45, 0.09], 10: [-0.46, -0.62, -0.40]})
add("A:N1 B:C3 C:N1", "atr", "fr", "V2", "V1", T3([(30.7, 30.3, 2), (43.0, 43.1, 1), (56.3, 56.5, 1)]))
add("A:N2 B:C3 C:N2 P1", "atr", "ft", "V2", "V1", T3([(35.7, 34.7, 3), (56.5, 56.7, 1), (77.4, 77.8, 0)]), {1: [0.61, 0.84, 1.56]})
add("B:C7", "atr", "ft", "S2", "base", {1: (26.1, 20.7, 3), 3: (48.7, 43.2, 3)})
add("B:C7", "atr", "ft", "F2", "base", {1: (25.9, 20.7, 3), 3: (47.8, 43.2, 3)})
# ---------------- other finders, ATR
add("A:R8 B:C4 C:R3", "atr", "fr", "S4", "S1", T3([(19.9, 16.2, 3), (29.3, 23.5, 3), (39.6, 33.7, 3)]))
add("A:R8 B:C4 C:R3", "atr", "fr", "F4", "F1", T3([(19.4, 17.6, 3), (29.0, 25.9, 3), (39.6, 36.2, 3)]))
add("A:R9 B:C4 C:R4", "atr", "fr", "S2", "S4", T3([(19.3, 19.9, 0), (28.6, 29.3, 0), (39.1, 39.6, 0)]))
add("A:R9 B:C4 C:R4", "atr", "fr", "F2", "F4", T3([(19.8, 19.4, 2), (28.9, 29.0, 1), (39.5, 39.6, 2)]))
add("A:R10 B:C4 C:R5", "atr", "fr", "S3", "S1", T3([(16.5, 16.2, 2), (24.7, 23.5, 3), (34.5, 33.7, 3)]))
add("A:R10 B:C4 C:R5", "atr", "fr", "F3", "F1", T3([(18.7, 17.6, 3), (27.2, 25.9, 3), (37.7, 36.2, 3)]))
add("A:N3 B:C4 C:N3", "atr", "fr", "V3", "V1", T3([(29.7, 30.3, 0), (41.9, 43.1, 0), (54.7, 56.5, 0)]))
add("A:N3 B:C4 C:N3 P3", "atr", "ft", "V3", "V1", T3([(33.2, 34.7, 0), (56.1, 56.7, 0), (77.2, 77.8, 0)]))
add("A:P2 B:Q1 C:P2", "atr", "ft", "V4", "V1", {1: (35.7, 34.7, 3)})
add("C:N1", "atr", "fr", "V4", "V1", {10: (55.8, 56.5, 0)})
# ---------------- chip tests, placement
add("A:N4 B:C5 C:N4", "sd", "fr", "S2", "S1", T3([(78.1, 78.3, 1), (87.1, 87.7, 1), (92.3, 92.8, 0)]))
add("A:N4", "sd", "ft", "S2", "S1", T3([(83.3, 82.8, 2), (92.2, 92.6, 0), (97.1, 97.1, 2)]))
add("A:N5 C:N4", "fair", "fr", "S2", "S1", T3([(24.0, 24.4, 1), (26.6, 26.8, 2), (34.0, 33.7, 2)]))
add("A:N5", "fair", "ft", "S2", "S1", T3([(27.1, 26.9, 2), (32.7, 32.6, 2), (42.4, 42.3, 2)]))
add("A:N6 C:N5", "sd", "fr", "F2", "F1", {3: (84.0, 85.7, 0), 10: (90.2, 91.4, 0)})
add("A:N6 B:C5", "fair", "fr", "F2", "F1", {10: (32.5, 34.4, 0)})
add("B:C5 C:N5", "sd", "fr", "F4", "F1", {10: (90.0, 91.4, 0)})
# ---------------- detection
add("A:R7 B:C6 C:N8 P4", "det", "ft", "S2", "S1", T3([(18.1, 17.6, 3), (23.3, 22.8, 3), (30.3, 29.3, 3)]), {1: [0.06, 0.56, 0.59]})
add("A:R7 B:C6 C:N8", "det", "ft", "F2", "F1", T3([(17.3, 17.2, 1), (22.4, 22.7, 0), (30.2, 30.0, 3)]))

nbad = 0
print("id | setting | budget | stated | recomputed | verdict")
for ids, test, mode, A, B, st, diffs in C:
    for b, (sa, sb, sx) in st.items():
        ka, kb = (test, mode, A, b), (test, mode, B, b)
        am, bm, up, d = aud.cmp(S, ka, kb)
        ok = abs(am - sa) < 1e-9 and abs(bm - sb) < 1e-9 and (sx is None or sx == up)
        # page convention
        PA, PB = page(ka), page(kb)
        pam, pbm = r1(mean(PA)), r1(mean(PB)); pd = [x - y for x, y in zip(PA, PB)]; pup = sum(1 for x in pd if x > 0)
        okp = abs(pam - sa) < 1e-9 and abs(pbm - sb) < 1e-9 and (sx is None or sx == pup)
        dv = ""; okd = okdp = True
        if diffs and b in diffs:
            okd = all(abs(round(x, 2) - y) < 1e-9 for x, y in zip(d, diffs[b]))
            okdp = all(abs(round(x, 2) - y) < 1e-9 for x, y in zip(pd, diffs[b]))
            dv = f" diffs raw {[round(x, 2) for x in d]} page {[round(x, 2) for x in pd]} stated {diffs[b]}"
        raw = f"[raw means {mean(S[ka]):.3f} vs {mean(S[kb]):.3f}; page means {mean(PA):.4f} vs {mean(PB):.4f}]"
        if ok and okp and okd and okdp: v = "exact"
        elif okp and okdp: v = "rounding-only (page convention matches; unrounded raw differs in last digit)"
        elif ok and okd: v = "rounding-only (raw matches; page convention differs in last digit)"
        elif up == sx or sx is None:
            worst = max(abs(am - sa), abs(bm - sb), abs(pam - sa), abs(pbm - sb))
            v = "rounding-only (last digit)" if worst < 0.1001 and (okp or ok or True) and max(abs(mean(S[ka])-sa), abs(mean(S[kb])-sb)) < 0.0601 else "WRONG"
        else: v = "WRONG"
        if v == "WRONG":
            nbad += 1
        print(f"{ids} | {test} {mode} {A} vs {B} | {b}% | {sa} vs {sb} ({sx}/3) | raw {am:.1f} vs {bm:.1f} ({up}/3), page {pam:.1f} vs {pbm:.1f} ({pup}/3) {raw}{dv} | {v}")
print("comparisons checked:", sum(len(c[5]) for c in C), "wrong:", nbad)

# single scores (no-SSL references etc.)
print("\n-- no-SSL reference rows (B:B1, B:B2)")
for test, mode in (("atr", "ft"), ("sd", "ft"), ("fair", "ft"), ("det", "ft"), ("atr", "fr"), ("sd", "fr"), ("fair", "fr")):
    print(test, mode, " / ".join(f"{r1(mean(S[(test, mode, 'base', b)])):.1f}" for b in (1, 3, 10)))
print("\n-- B realization-2 table, all pools plain DINO")
for test, mode in (("atr", "ft"), ("atr", "fr"), ("sd", "ft"), ("sd", "fr"), ("fair", "ft"), ("fair", "fr"), ("det", "ft")):
    row = []
    for m in ("S1", "F1", "V1", "base"):
        if (test, mode, m, 1) in S:
            row.append(m + " " + " / ".join(f"{r1(mean(S[(test, mode, m, b)])):.1f}" for b in (1, 3, 10)))
        else:
            row.append(m + " not run")
    print(test, mode, " | ".join(row))
print("\n-- finder rows frozen ATR (B 6a, C 6.1)")
for m in ("S1", "S2", "S3", "S4", "F1", "F2", "F3", "F4", "V1", "V2", "V3", "V4"):
    print(m, " / ".join(f"{r1(mean(S[('atr', 'fr', m, b)])):.1f} [{mean(S[('atr', 'fr', m, b)]):.3f}]" for b in (1, 3, 10)),
          "| ft", " / ".join(f"{r1(mean(S[('atr', 'ft', m, b)])):.1f}" for b in (1, 3, 10)))
