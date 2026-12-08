import sys; sys.path.insert(0, str(__import__("pathlib").Path(__file__).parent))
from core import *
import glob, math
from scipy.stats import spearmanr
ft, md, n, prob = load_ft(); fz = load_frozen()
# (a) label equivalents, fine-tuned ATRNet, 1 % labels (log-linear interpolation between 1 % and 3 %)
def equiv(score, curve):  # curve: means at 1,3,10 %
    xs = [math.log(1), math.log(3), math.log(10)]
    for i in (0, 1):
        if curve[i] <= score <= curve[i + 1]:
            return math.exp(xs[i] + (score - curve[i]) / (curve[i + 1] - curve[i]) * (xs[i + 1] - xs[i]))
m = lambda k, b: mean(ft["atrnet"][k][b])
base = [m("base", b) for b in BUD]
for P in "SF":
    rnd = [m(P + "1", b) for b in BUD]; br = m(P + "2", "1pct")
    e_own = equiv(br, rnd); e_b_r = equiv(rnd[0], base); e_b_b = equiv(br, base)
    print(f"{P}: brightness at 1 % = random-crop curve at {e_own:.3f} % -> {652*(e_own-1):.0f} extra chips (of 652) | on no-SSL curve: random {e_b_r:.3f} %, brightness {e_b_b:.3f} % -> plain DINO {652*(e_b_r-1):.0f}, brightness on top {652*(e_b_b-e_b_r):.0f}")
# (b) frozen vs fine-tuned rank agreement with tracker 2-dp values
c = rj(ROOT / "tracker/data/classification.json"); MC = {x["id"]: x for x in c["methods"]}
for b in BUD:
    da, dc, dr = [], [], []
    for P in "SF":
        for s in range(3):
            trk = {f: MC[f"x_cp_{P}{f}"]["cells"][f"{b}/{s+1}"]["acc"] for f in "1234"}
            mf = mean([fz["atrnet"][P + f][b][s] for f in "1234"]); mt = mean(list(trk.values())); mr = mean([ft["atrnet"][P + f][b][s] for f in "1234"])
            for f in "1234":
                da.append(fz["atrnet"][P + f][b][s] - mf); dc.append(trk[f] - mt); dr.append(ft["atrnet"][P + f][b][s] - mr)
    print(f"rank agreement {b}: raw fine-tune values {spearmanr(da, dr)[0]:+.4f}; tracker 2-decimal values {spearmanr(da, dc)[0]:+.4f}")
# (c) SSL weights on the PC?
pth = [p for p in glob.glob(str(ROOT / "CropPlacement/outputs/ssl/*/*")) if p.endswith((".pth", ".pt", ".ckpt"))]
print("SSL run folders:", len(glob.glob(str(ROOT / "CropPlacement/outputs/ssl/*"))), "| weight files in them on the PC:", len(pth))
anyp = [p for p in glob.glob(str(ROOT / "CropPlacement/**/*.pth"), recursive=True)]
print("any .pth under CropPlacement:", len(anyp), anyp[:3])
# (d) configs of the 36 SSL runs
vals = set(); gh = {}
for d in sorted(glob.glob(str(ROOT / "CropPlacement/outputs/ssl/*"))):
    cfg = rj(Path(d) / "config.json"); ri = rj(Path(d) / "run_info.json")
    sol = cfg.get("views", {}).get("solarization_p"); od = cfg.get("dino", {}).get("out_dim")
    init = cfg.get("init") or cfg.get("model") or {}
    vals.add((sol, od, json.dumps(init)[:120], cfg.get("views", {}).get("resize_rule"), json.dumps(cfg.get("crops", {}).get("global_crops_scale")), json.dumps(cfg.get("crops", {}).get("local_crops_scale")), cfg["dino_views"]["local_crops_number"]))
    row = Path(d).name.split("_")[1]
    gh.setdefault(row, []).append((ri.get("cost") or {}).get("gpu_hours"))
for v in vals: print("config variant:", v)
for r in sorted(gh): print(r, "gpu_hours", gh[r], "sum", round(sum(x for x in gh[r] if x), 1))
print("all 36 SSL gpu-hours sum", round(sum(x for v in gh.values() for x in v if x), 1))
print(list(rj(Path(d) / "config.json").keys()))
# (f) fine-tune minutes
import statistics
mins = {b: [MC[f"x_cp_{P}{f}"]["cells"][f"{b}/{s}"]["train_minutes"] for P in "SF" for f in "1234" for s in SPL] for b in BUD}
print("ATRNet fine-tune minutes, 24 scene models, mean per budget:", {b: round(mean(v), 2) for b, v in mins.items()}, "| 24 runs at 10 %:", round(sum(mins["10pct"]) / 60, 2), "h | 72 runs all budgets:", round(sum(sum(v) for v in mins.values()) / 60, 2), "h")
dd = rj(ROOT / "tracker/data/detection.json"); MD = {x["id"]: x for x in dd["methods"]}
dm = [MD[f"d_cp_{P}{f}"]["cells"][f"{b}/{s}"]["train_minutes"] for P in "SF" for f in "1234" for b in BUD for s in SPL]
print("detection fine-tunes:", len(dm), "mean minutes", round(mean(dm), 1), "-> 36 runs =", round(36 * mean(dm) / 60, 1), "h; detection methods with SSL on ATRNet:", [k for k in MD if "cp_V" in k])
