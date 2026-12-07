"""What did each finished SSL model learn to look at? Frozen models, held-out test pictures, no labels used by the models.

    python CropPlacement/analysis/looks.py                                   # CRC GPU: every finished model, 1000 pictures per test set
    python CropPlacement/analysis/looks.py --tests sardet,atrnet --pictures 40 --imagenet-only --out <folder>   # PC smoke

Models: the ImageNet start (no SSL) and every finished CropPlacement SSL model (SSL on SARDet-100K / FAIR-CSAR /
ATRNet-STAR; 1 random crops = plain DINO, 2 brightness rule, 3 SARMAE, 4 DINOSAR map; 3 repeats), found with
SARDet_to_ATR/find_backbone.py exactly as the fine-tunes found them.

Test pictures (held out from every SSL pool; the same pictures for every model, fixed with --seed):
  sardet   SARDet-100K official test scenes with at least one labeled box, at the 512-px frame (longer side 512)
  fair     FAIR-CSAR test tiles (512 px, one tile per slice) with at least one labeled box (CRC only)
  atrnet   ATRNet-STAR official test chips (128 px, fed at 224 like the fine-tunes), one vehicle box each

Measures per model and picture:
  Where it looks   response map = length of the last feature map's vector at each place (no labels involved),
                   enlarged to the picture. "mass in boxes" = share of the map inside the labeled boxes;
                   "box area" = share of the picture the boxes cover (what a map with no preference scores);
                   "peak in a box" = the strongest place of the map lies inside a box.
  Object vs empty  (sardet and fair only) from each picture three crops of the SAME size: one centered on a labeled
                   object (side = max(64, 1.5 x its longer side)), one empty patch at a random place (touches no box),
                   and the brightest of 50 random empty patches. Frozen features (average of the last feature map) ->
                   a linear classifier, 5-fold cross-validation by picture: accuracy at telling object from empty,
                   and object from empty-but-bright. 50 % = cannot tell them apart.
Writes looks_per_model.csv, looks_per_picture.csv and looks.md in --out (default CropPlacement/outputs/analysis).
"""
import argparse
import csv
import hashlib
import sys
from pathlib import Path

import numpy as np
import torch
import torch.nn.functional as F
from PIL import Image

HERE = Path(__file__).resolve().parent
CP = HERE.parent
REPO = CP.parent
for p in (REPO / "Experiments" / "mobileNetv2_DINO_P4", REPO / "SARDet_to_ATR", REPO / "RegionSSL", REPO / "SARDet"):
    sys.path.insert(0, str(p))
import analysis_data as ad  # noqa: E402  (read-only reuse: ATRNet test chips, model loading, normalization)
from data import load_image  # noqa: E402
from find_backbone import find  # noqa: E402
from rssl import pools  # noqa: E402

TESTS = {"sardet": "SARDet-100K test scenes", "fair": "FAIR-CSAR test tiles", "atrnet": "ATRNet-STAR test chips"}
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
FINDERS = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
MEAN = torch.tensor(ad.DATA_CFG["normalize_mean"]).view(1, 3, 1, 1)
STD = torch.tensor(ad.DATA_CFG["normalize_std"]).view(1, 3, 1, 1)


def read_csv(p):
    with open(p, newline="", encoding="utf-8") as f:
        return list(csv.DictReader(f))


# ---- test pictures: {"name", "image" (uint8 H x W), "boxes" (n x 4: x1 y1 x2 y2 in image pixels), "input" (model input side or None)}
def sardet_pictures(n, rng):
    pool = pools.get("sardet")
    rows = [r for r in read_csv(REPO / "SARDet" / "data" / "image_metadata.csv") if r["official_split"] == "test"]
    out = []
    for i in rng.permutation(len(rows)):
        r = dict(rows[i], width=int(rows[i]["width"]), height=int(rows[i]["height"]))
        b = pool.gt_boxes(r)
        if len(b):
            out.append({"name": r["file_name"], "image": np.asarray(pool.load(r)), "boxes": b, "input": None})
        if len(out) == n:
            break
    return out


def fair_pictures(n, rng):
    pool = pools.get("fair_tiles")
    fp, _ = pool._fp()
    slices = [r["slice"] for r in read_csv(fp.SLICES_CSV) if r["split"] == "test"]
    out = []
    for i in rng.permutation(len(slices)):
        for t in rng.permutation(4):                      # one tile per slice: neighboring slices overlap by half
            row = {"slice": slices[i], "tile": int(t), "official_split": "test"}
            b = pool.gt_boxes(row)
            if len(b):
                out.append({"name": f"{slices[i]}#t{t}", "image": np.asarray(pool.load(row)), "boxes": b, "input": None})
                break
        if len(out) == n:
            break
    return out


def atrnet_pictures(n, rng):
    rows = ad.test_rows()
    out = []
    for i in np.sort(rng.choice(len(rows), min(n, len(rows)), replace=False)):
        r = rows[i]
        box = np.array([[r["xmin"], r["ymin"], r["xmax"] + 1, r["ymax"] + 1]], dtype=np.float32)
        out.append({"name": r["relative_path"], "image": np.asarray(load_image(r["relative_path"])), "boxes": box,
                    "input": ad.DATA_CFG["input_size"]})
    return out


def to_input(img_u8, side=None):
    """uint8 gray picture -> normalized (1, 3, H, W) tensor, as the fine-tunes feed pictures (gray copied to 3 channels)."""
    x = torch.from_numpy(np.array(img_u8, dtype=np.uint8)).float().div(255)[None, None]
    if side:
        x = F.interpolate(x, size=(side, side), mode="bilinear", align_corners=False, antialias=True)
    return (x.repeat(1, 3, 1, 1) - MEAN) / STD


def box_mask(shape, boxes):
    m = np.zeros(shape, dtype=bool)
    for x1, y1, x2, y2 in boxes:
        m[int(np.floor(y1)):int(np.ceil(y2)), int(np.floor(x1)):int(np.ceil(x2))] = True
    return m


# ---- object / empty crops (same size), made once and shared by every model ---------------------------------------------
def crops_for(pic, rng, tries=50):
    img, boxes = pic["image"], pic["boxes"]
    H, W = img.shape
    b = boxes[rng.integers(len(boxes))]
    side = int(min(max(64, 1.5 * max(b[2] - b[0], b[3] - b[1])), H, W))
    cx, cy = (b[0] + b[2]) / 2, (b[1] + b[3]) / 2
    x0, y0 = int(np.clip(cx - side / 2, 0, W - side)), int(np.clip(cy - side / 2, 0, H - side))
    obj = img[y0:y0 + side, x0:x0 + side]
    empties = []
    for _ in range(tries):
        ex, ey = int(rng.integers(0, W - side + 1)), int(rng.integers(0, H - side + 1))
        touches = any(x1 < ex + side and x2 > ex and y1 < ey + side and y2 > ey for x1, y1, x2, y2 in boxes)
        if not touches:
            empties.append(img[ey:ey + side, ex:ex + side])
    if not empties:
        return None
    bright = max(empties, key=lambda c: float(c.mean()))
    size = ad.DATA_CFG["input_size"]
    rs = lambda c: np.asarray(Image.fromarray(c).resize((size, size), Image.BILINEAR))
    return rs(obj), rs(empties[0]), rs(bright)


@torch.no_grad()
def features(model, crops, device, batch=128):
    out = []
    for i in range(0, len(crops), batch):
        x = torch.cat([to_input(c) for c in crops[i:i + batch]]).to(device)
        out.append(model.features(x).mean(dim=(2, 3)).double().cpu())
    return torch.cat(out)


def probe_accuracy(pos, neg, seed=0, folds=5, l2=1e-3):
    """Linear classifier (logistic regression) pos vs neg, 5 folds by picture; mean held-out accuracy in %."""
    n = len(pos)
    parts = np.array_split(np.random.default_rng(seed).permutation(n), folds)
    accs = []
    for k in range(folds):
        te = parts[k]
        tr = np.concatenate([parts[j] for j in range(folds) if j != k])
        X = torch.cat([pos[tr], neg[tr]])
        y = torch.cat([torch.ones(len(tr)), torch.zeros(len(tr))]).double()
        mu, sd = X.mean(0), X.std(0) + 1e-6
        X = (X - mu) / sd
        w = torch.zeros(X.shape[1] + 1, dtype=torch.double, requires_grad=True)
        opt = torch.optim.LBFGS([w], max_iter=200, line_search_fn="strong_wolfe")

        def loss_fn():
            opt.zero_grad()
            loss = F.binary_cross_entropy_with_logits(X @ w[:-1] + w[-1], y) + l2 * (w[:-1] ** 2).sum()
            loss.backward()
            return loss
        opt.step(loss_fn)
        with torch.no_grad():
            Xt = (torch.cat([pos[te], neg[te]]) - mu) / sd
            yt = torch.cat([torch.ones(len(te)), torch.zeros(len(te))]).double()
            accs.append(float(((Xt @ w[:-1] + w[-1] > 0).double() == yt).double().mean()))
    return 100 * float(np.mean(accs))


# ---- one model on one test set -------------------------------------------------------------------------------------------
@torch.no_grad()
def where_it_looks(model, pics, device):
    rows = []
    for p in pics:
        fmap = model.features(to_input(p["image"], p["input"]).to(device)).norm(dim=1)       # (1, h, w)
        m = F.interpolate(fmap[None].float(), size=p["image"].shape, mode="bilinear", align_corners=False)[0, 0].cpu().numpy()
        mask = box_mask(p["image"].shape, p["boxes"])
        total = m.sum()
        rows.append({"mass_in_boxes": float(m[mask].sum() / total) if total > 0 else float("nan"),
                     "box_area": float(mask.mean()), "peak_in_box": float(mask.flat[int(m.argmax())])})
    return rows


def model_list(pool_keys, splits, imagenet_only):
    out = [("ImageNet start (no SSL)", "-", 0, 0, None)]
    missing = []
    if imagenet_only:
        return out, missing
    for pool in pool_keys:
        for k in FINDERS:
            for s in splits:
                try:
                    out.append((f"SSL on {POOLS[pool]}, {FINDERS[k]}, repeat {s}", pool, k, s, find(f"cp_{pool}{k}", s)))
                except SystemExit:
                    missing.append(f"cp_{pool}{k} repeat {s}")
    return out, missing


def summarize(per_model, tests, missing):
    L = ["# What the frozen SSL models look at", "",
         "Made by `CropPlacement/analysis/looks.py`. Frozen models, held-out test pictures, the same pictures for every model.",
         "Mass in boxes: share of the model's response inside the labeled boxes (higher = looks at objects more). Box area: what a model with no preference would score.",
         "Object vs empty / vs bright empty: how well a straight-line classifier on the frozen features tells an object crop from an empty crop of the same size (50 % = cannot tell).",
         "Each SSL cell: mean of the repeats, then (in how many repeats it beat random crops of the same SSL images).", ""]
    if missing:
        L += [f"Models not finished yet (left out): {', '.join(missing)}", ""]
    cols = [("mass_in_boxes_pct", "Mass in boxes (%)"), ("peak_in_box_pct", "Peak in a box (%)"),
            ("object_vs_empty_pct", "Object vs empty (%)"), ("object_vs_bright_empty_pct", "Object vs bright empty (%)")]
    for t in tests:
        rows = [r for r in per_model if r["test"] == t]
        if not rows:
            continue
        L += [f"## {TESTS[t]} ({rows[0]['pictures']} pictures, boxes cover {rows[0]['box_area_pct']} % on average)", "",
              "| SSL images | Crops placed by | " + " | ".join(c for _, c in cols) + " |", "|---|---|" + "---|" * len(cols)]
        base = [r for r in rows if r["pool"] == "-"]
        if base:
            L.append("| none (ImageNet start) | - | " + " | ".join(str(base[0].get(k, "")) for k, _ in cols) + " |")
        for pool, pname in POOLS.items():
            for k, fname in FINDERS.items():
                cell = [r for r in rows if r["pool"] == pool and r["finder"] == k]
                if not cell:
                    continue
                ref = {r["split"]: r for r in rows if r["pool"] == pool and r["finder"] == 1}
                parts = []
                for key, _ in cols:
                    vals = [r[key] for r in cell if r.get(key) not in ("", None)]
                    if not vals:
                        parts.append("")
                        continue
                    txt = f"{np.mean(vals):.1f}"
                    if k != 1:
                        both = [r for r in cell if r["split"] in ref and r.get(key) not in ("", None)]
                        txt += f" ({sum(r[key] > ref[r['split']][key] for r in both)}/{len(both)})"
                    parts.append(txt)
                L.append(f"| {pname} | {fname} | " + " | ".join(parts) + " |")
        L.append("")
    return "\n".join(L)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--tests", default="sardet,fair,atrnet")
    ap.add_argument("--pools", default="S,F,V")
    ap.add_argument("--splits", default="1,2,3")
    ap.add_argument("--pictures", type=int, default=1000)
    ap.add_argument("--seed", type=int, default=0)
    ap.add_argument("--device", default="cuda" if torch.cuda.is_available() else "cpu")
    ap.add_argument("--imagenet-only", action="store_true", help="smoke test: only the ImageNet start")
    ap.add_argument("--out", default=str(CP / "outputs" / "analysis"))
    a = ap.parse_args()
    tests = [t for t in a.tests.split(",") if t]
    out = Path(a.out)
    out.mkdir(parents=True, exist_ok=True)
    device = torch.device(a.device)
    models, missing = model_list(a.pools.split(","), [int(s) for s in a.splits.split(",")], a.imagenet_only)
    print(f"{len(models)} models; not finished: {missing or 'none'}", flush=True)
    for label, _, _, _, path in models:                      # record exactly which file each model came from (checked against the SSL run_info)
        if path is not None:
            print(f"  backbone: {label}: {path} sha256 {hashlib.sha256(Path(path).read_bytes()).hexdigest()}", flush=True)

    data = {}
    for t in tests:
        rng = np.random.default_rng(a.seed)
        pics = {"sardet": sardet_pictures, "fair": fair_pictures, "atrnet": atrnet_pictures}[t](a.pictures, rng)
        crops = [c for c in (crops_for(p, rng) for p in pics) if c is not None] if t != "atrnet" else []
        data[t] = (pics, crops)
        print(f"{TESTS[t]}: {len(pics)} pictures, {len(crops)} with object and empty crops", flush=True)

    per_model, per_pic = [], []
    for label, pool, k, s, path in models:
        model = ad.load_backbone_model(label, path).to(device).eval()
        for t, (pics, crops) in data.items():
            rows = where_it_looks(model, pics, device)
            rec = {"test": t, "model": label, "pool": pool, "finder": k, "split": s, "pictures": len(pics),
                   "mass_in_boxes_pct": round(100 * float(np.nanmean([r["mass_in_boxes"] for r in rows])), 2),
                   "box_area_pct": round(100 * float(np.mean([r["box_area"] for r in rows])), 2),
                   "peak_in_box_pct": round(100 * float(np.mean([r["peak_in_box"] for r in rows])), 1),
                   "object_vs_empty_pct": "", "object_vs_bright_empty_pct": "", "probe_pictures": len(crops)}
            if crops:
                fo, fe, fb = (features(model, [c[i] for c in crops], device) for i in range(3))
                rec["object_vs_empty_pct"] = round(probe_accuracy(fo, fe), 1)
                rec["object_vs_bright_empty_pct"] = round(probe_accuracy(fo, fb), 1)
            per_model.append(rec)
            per_pic += [{"test": t, "picture": p["name"], "model": label, "pool": pool, "finder": k, "split": s,
                         "mass_in_boxes": round(r["mass_in_boxes"], 4), "peak_in_box": int(r["peak_in_box"])} for p, r in zip(pics, rows)]
            print(f"  {label} | {t}: mass in boxes {rec['mass_in_boxes_pct']} %, object vs empty {rec['object_vs_empty_pct']}, "
                  f"vs bright empty {rec['object_vs_bright_empty_pct']}", flush=True)
        del model

    for name, rows in (("looks_per_model.csv", per_model), ("looks_per_picture.csv", per_pic)):
        with open(out / name, "w", newline="", encoding="utf-8") as f:
            w = csv.DictWriter(f, fieldnames=list(rows[0]))
            w.writeheader()
            w.writerows(rows)
    (out / "looks.md").write_text(summarize(per_model, tests, missing), encoding="utf-8")
    print(f"wrote {out}/looks_per_model.csv, looks_per_picture.csv, looks.md")


if __name__ == "__main__":
    main()
