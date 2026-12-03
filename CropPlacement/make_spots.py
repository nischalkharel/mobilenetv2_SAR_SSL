"""Make one spot file: finder map -> at most 5 spots per picture (spots.py), for every picture of a pool. No labels read.

    python CropPlacement/make_spots.py --finder brightness --pool sardet                # CPU, about 10 minutes on 16 processes
    python CropPlacement/make_spots.py --finder dinosar --pool sardet
    python CropPlacement/make_spots.py --finder sarmae --pool sardet --device cuda      # GPU (one process)
    python CropPlacement/make_spots.py --finder brightness --pool sardet --limit 300    # quick look -> *_limit300.npz
Output: CropPlacement/outputs/spots/<finder>_<pool>[_limitN].npz + _summary.json (folder: $CROPPLACEMENT_SPOTS_DIR).
FAIR-CSAR pictures live on CRC only: run the fair_tiles files there (crc/spots.sbatch).
"""
import argparse
import os
import pickle
import sys
import time
from multiprocessing import Pool
from pathlib import Path

import numpy as np
from PIL import Image

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
sys.path.insert(0, str(HERE))
import spots as S  # noqa: E402
from pictures import get_pool, load_original, spot_rows  # noqa: E402

SPOTS_DIR = Path(os.environ.get("CROPPLACEMENT_SPOTS_DIR", HERE / "outputs" / "spots"))
FINDERS = ("brightness", "dinosar", "sarmae")


def spot_path(finder, pool_name, limit=0):
    return SPOTS_DIR / f"{finder}_{pool_name}{f'_limit{limit}' if limit else ''}.npz"


# ---- the three maps, each at the picture's original size ----------------------------------------------------------
def brightness_map(gray: Image.Image) -> np.ndarray:
    return np.asarray(gray, dtype=np.float32)


def dinosar_map(gray: Image.Image) -> np.ndarray:
    sys.path.insert(0, str(REPO / "GradientRegions"))
    from content_map import content_map
    return content_map(gray).astype(np.float32)


class SarmaeMap:
    """SARMAE CLS attention (TeacherRegions/teacher_saliency.py, zoom 2) on the 512-px frame, resized to the original.

    Edge fix (2026-12-01): SARMAE's CLS attention is higher on the border patches of every window it sees (about 1.1-1.3x
    the window average at the edge rows, 0.95x inside; 2,560 windows of 40 pictures). Inside a picture each place is seen
    at many window positions and this averages out, but the picture's own edge strip is always at a window border, so the
    first full spot file had 32 % of its spots within 8 px of the edge (11 % expected by area; brightness 13 %, DINOSAR
    11 %). Fix: reflect-pad the frame by one window (EDGE_PAD = 112 frame px = one zoom-2 window) before tiling, so the
    picture's edge strip is seen at as many window positions as its inside, then cut the padding off and rescale to
    [0, 1]. Spots within 8 px of the edge on the same 300 pictures (10.6 % expected by area): no pad 32.2 %, half-window
    pad (56 px) 19.8 %, one-window pad (112 px) 15.5 %; brightness 13.4 %, DINOSAR map 13.7 % (some edge excess is real
    content cut by the picture border, and mirroring doubles it). Cost: about 2x the unpadded time (about twice the windows). The shared
    TeacherRegions code is unchanged."""
    EDGE_PAD = 112

    def __init__(self, device):
        sys.path.insert(0, str(REPO / "TeacherRegions"))
        import teacher_saliency as T
        self.T = T
        self.model, self.info = T.load_teacher(T.DEFAULT_CKPT, device)
        self.info = dict(self.info, zoom=2, map="cls", edge_pad_frame_px=self.EDGE_PAD, edge_pad_mode="reflect")
        self.device = device

    def __call__(self, gray: Image.Image, pool, row) -> np.ndarray:
        frame = pool.load_for_proposal(row)                       # the 512-px frame the teacher was run on before
        W, H = frame.size
        P = self.EDGE_PAD
        padded = Image.fromarray(np.pad(np.asarray(frame), ((P, P), (P, P)), mode="reflect"))
        m = self.T.saliency(self.model, padded, self.device, zoom=2)["cls"][P:P + H, P:P + W]
        m = (m - m.min()) / (m.max() - m.min()) if m.max() > m.min() else np.zeros_like(m)
        return np.asarray(Image.fromarray(m.astype(np.float32)).resize(gray.size, Image.BILINEAR), dtype=np.float32)


# ---- workers ------------------------------------------------------------------------------------------------------
G = {}


def init(finder, pool_name):
    G["pool"] = get_pool(pool_name)
    G["rows"] = spot_rows(G["pool"])
    G["map"] = brightness_map if finder == "brightness" else dinosar_map


def work(i):
    pool, r = G["pool"], G["rows"][i]
    gray = load_original(pool, r)
    out, why = S.find_spots(G["map"](gray))
    return r["file_name"], out, why


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--finder", required=True, choices=FINDERS)
    ap.add_argument("--pool", required=True, choices=["sardet", "fair_tiles", "atrnet"])
    ap.add_argument("--limit", type=int, default=0)
    ap.add_argument("--workers", type=int, default=16)
    ap.add_argument("--device", default="cuda")
    ap.add_argument("--save-every", type=int, default=1000, help="sarmae only: save progress every N pictures; a rerun continues from there")
    a = ap.parse_args()
    pool = get_pool(a.pool)
    rows = spot_rows(pool)
    idx = list(range(a.limit or len(rows)))
    out_path = spot_path(a.finder, a.pool, a.limit)
    t0 = time.time()
    per, why_all = {}, {}
    extra = {"finder": a.finder, "pool": a.pool, "pool_dataset": pool.dataset, "limit": a.limit}
    if a.finder == "sarmae":
        f = SarmaeMap(a.device)
        extra["teacher"] = f.info
        # progress file: used again only when it was made with the same teacher, map settings, spot rule and pictures
        part = out_path.with_suffix(".partial.pkl")
        key = {"teacher": {k: v for k, v in f.info.items() if k != "file"}, "rule": S.RULE, "pool": a.pool, "names": [rows[i]["file_name"] for i in idx]}
        before = 0.0
        if part.exists():
            saved = pickle.loads(part.read_bytes())
            if saved["key"] != key:
                raise SystemExit(f"{part} was made with other settings; delete it to start over")
            per, why_all, before = saved["per"], saved["why_all"], saved["seconds"]
            print(f"continuing after {len(per):,} pictures", flush=True)
        for n, i in enumerate(idx, 1):
            r = rows[i]
            if r["file_name"] in per:
                continue
            gray = load_original(pool, r)
            per[r["file_name"]], why_all[r["file_name"]] = S.find_spots(f(gray, pool, r))
            if n % a.save_every == 0 and n < len(idx):
                tmp = part.with_suffix(".tmp")
                part.parent.mkdir(parents=True, exist_ok=True)
                tmp.write_bytes(pickle.dumps({"key": key, "per": per, "why_all": why_all, "seconds": before + time.time() - t0}))
                os.replace(tmp, part)
            if n % min(a.save_every, 1000) == 0 or n == len(idx):
                print(f"  {n:,}/{len(idx):,} pictures, {before + time.time() - t0:.0f} s", flush=True)
        t0 -= before
    else:
        with Pool(a.workers, initializer=init, initargs=(a.finder, a.pool)) as p:
            for n, (name, out, why) in enumerate(p.imap_unordered(work, idx, chunksize=64), 1):
                per[name], why_all[name] = out, why
                if n % 10000 == 0 or n == len(idx):
                    print(f"  {n:,}/{len(idx):,} pictures, {time.time() - t0:.0f} s", flush=True)
    tot = {k: int(sum(w[k] for w in why_all.values())) for k in next(iter(why_all.values()))}
    extra.update(candidates_and_drops=tot, seconds=round(time.time() - t0))
    s = S.save(out_path, per, extra)
    out_path.with_suffix(".partial.pkl").unlink(missing_ok=True)
    print(f"wrote {out_path}: {s['spots_total']:,} spots on {s['images']:,} pictures; by spot count {s['images_by_spot_count']}; "
          f"candidates and drops {tot}", flush=True)


if __name__ == "__main__":
    main()
