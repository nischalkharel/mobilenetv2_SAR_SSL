"""(a) dose-response: change in crop content (9 points = 3 pools x 3 finders) vs gain on the ATRNet-STAR test."""
import sys, json, itertools; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from common import *
from scipy.stats import spearmanr, pearsonr, kendalltau
MF = {"S": "sardet", "F": "fair_tiles", "V": "atrnet"}
RID = {"S": ["S1_dino_sardet", "S2_brightness_sardet", "S3_sarmae_sardet", "S4_dinosar_sardet"],
       "F": ["F1_dino_fair_tiles", "F2_brightness_fair_tiles", "F3_sarmae_fair_tiles", "F4_dinosar_fair_tiles"],
       "V": ["V1_dino_atrnet", "V2_brightness_atrnet", "V3_sarmae_atrnet", "V4_dinosar_atrnet"]}
M = {p: json.load(open(ROOT / f"CropPlacement/outputs/measure/{MF[p]}.json", encoding="utf-8")) for p in MF}
def share(p, k, kind="local", group="all", sens=None):
    c = M[p]["summary"][group]["crops"][RID[p][k - 1]][kind]
    return c["share"] if sens is None else c["sensitivity"][str(sens)]
print("kinds available:", list(M["S"]["summary"]["all"]["crops"]["S1_dino_sardet"].keys()))
pts = []
print("\n### Crop content, small (local) crops, per pool and finder (percent of crops)\n")
print("| SSL pool | Crops placed by | object in center | at least half an object, off-center | less than half | bright, no labeled object | plain background | center + at least half | no labeled object (bright + plain) |")
print("|---|---|---|---|---|---|---|---|---|")
for p in "SFV":
    for k in (1, 2, 3, 4):
        s = share(p, k)
        v = [100 * s[c] for c in ("object_centre", "object_whole", "object_part", "bright_no_object", "background")]
        print(f"| {POOL[p]} | {FIND[k]} | " + " | ".join(f"{x:.1f}" for x in v) + f" | {v[0]+v[1]:.1f} | {v[3]+v[4]:.1f} |")
print("\n### Dose table: 9 points\n")
hdr = "| SSL pool | Finder | plain background, random -> finder (drop) | center + at least half, random -> finder (rise) |"
for mode in ("frozen", "fine-tuned"):
    for b in BUD: hdr += f" {mode} {BUDN[b]}: finder vs random (x/3) |"
print(hdr); print("|" + "---|" * (4 + 6))
for p in "SFV":
    for k in (2, 3, 4):
        s0, s1 = share(p, 1), share(p, k)
        drop = 100 * (s0["background"] - s1["background"])
        rise = 100 * ((s1["object_centre"] + s1["object_whole"]) - (s0["object_centre"] + s0["object_whole"]))
        cen = 100 * (s1["object_centre"] - s0["object_centre"])
        noobj = 100 * ((s0["background"] + s0["bright_no_object"]) - (s1["background"] + s1["bright_no_object"]))
        sa0, sa1 = share(p, 1, "all"), share(p, k, "all")
        drop_all = 100 * (sa0["background"] - sa1["background"])
        rel = drop / (100 * s0["background"]) * 100
        row = {"pool": p, "k": k, "drop": drop, "rise": rise, "center_rise": cen, "noobj_drop": noobj, "drop_all": drop_all, "rel_drop": rel,
               "left": 100 * s1["background"]}
        line = f"| {POOL[p]} | {FIND[k]} | {100*s0['background']:.1f} -> {100*s1['background']:.1f} ({drop:.1f}) | {100*(s0['object_centre']+s0['object_whole']):.1f} -> {100*(s1['object_centre']+s1['object_whole']):.1f} ({rise:+.1f}) |"
        for mode in ("frozen", "fine-tuned"):
            for b in BUD:
                c = cmp3(fz_cp("atrnet", p, k, b), fz_cp("atrnet", p, 1, b)) if mode == "frozen" else cmp3(ft_cp("atrnet", p, k, b), ft_cp("atrnet", p, 1, b))
                row[(mode, b)] = c["raw"]; row[(mode, b, "rel")] = 100 * c["raw"] / mean(fz_cp("atrnet", p, 1, b) if mode == "frozen" else ft_cp("atrnet", p, 1, b))
                line += f" {c['a']:.1f} vs {c['r']:.1f} ({c['up']}/3) |"
        pts.append(row); print(line)
def rho(xs, ys):
    r, pv = spearmanr(xs, ys); return r, pv
print("\n### Rank agreement (Spearman) between the crop measure and the gain (raw mean difference), 9 points; and 6 points (two scene pools only)\n")
print("| Crop measure | Gain | Spearman, 9 points (p) | Spearman, 6 scene-pool points (p) | Pearson, 9 points |")
print("|---|---|---|---|---|")
for meas, nm in (("drop", "drop in plain-background small crops"), ("rise", "rise in 'center + at least half' small crops"), ("center_rise", "rise in 'object in center' small crops"),
                 ("noobj_drop", "drop in 'no labeled object' small crops"), ("drop_all", "drop in plain background, all 10 crops"), ("rel_drop", "relative drop in plain background (percent of random's share)")):
    for mode in ("frozen", "fine-tuned"):
        for b in BUD:
            x9 = [r[meas] for r in pts]; y9 = [r[(mode, b)] for r in pts]
            x6 = [r[meas] for r in pts if r["pool"] in "SF"]; y6 = [r[(mode, b)] for r in pts if r["pool"] in "SF"]
            a, pa = rho(x9, y9); c, pc = rho(x6, y6); pr = pearsonr(x9, y9)[0]
            print(f"| {nm} | {mode}, {BUDN[b]} labels | {a:+.2f} ({pa:.3f}) | {c:+.2f} ({pc:.3f}) | {pr:+.2f} |")
print("\n### Within each pool: order of the 3 finders by crop measure vs by gain\n")
print("| SSL pool | by drop in plain background | by rise in center + half | " + " | ".join(f"by gain, {m} {BUDN[b]}" for m in ("frozen", "fine-tuned") for b in BUD) + " |")
print("|" + "---|" * 9)
sh = {2: "brightness", 3: "SARMAE", 4: "DINOSAR"}
for p in "SFV":
    rs = [r for r in pts if r["pool"] == p]
    o = lambda key: " > ".join(f"{sh[r['k']]} ({r[key]:+.1f})" for r in sorted(rs, key=lambda r: -r[key]))
    print(f"| {POOL[p]} | {o('drop')} | {o('rise')} | " + " | ".join(o((m, b)) for m in ("frozen", "fine-tuned") for b in BUD) + " |")
# sensitivity of the plain-background share to the bright-cluster size
print("\n### Sensitivity: plain-background share of small crops when 'bright cluster' needs 8 / 16 / 32 connected pixels\n")
print("| SSL pool | Finder | 8 px | 16 px (used) | 32 px |"); print("|---|---|---|---|---|")
for p in "SFV":
    for k in (1, 2, 3, 4):
        print(f"| {POOL[p]} | {FIND[k]} | " + " | ".join(f"{100*share(p,k,'local','all',s)['background']:.1f}" for s in (8, 16, 32)) + " |")
json.dump([{(k if isinstance(k, str) else "|".join(map(str, k))): v for k, v in r.items()} for r in pts], open(__import__("pathlib").Path(__file__).parent / "dose_points.json", "w"), indent=1)
