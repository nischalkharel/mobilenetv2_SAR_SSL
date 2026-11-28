"""Plain-title copies of the figures the Story page shows, written to tracker/web/story/img/.

The study scripts print their own labels on the composite figures ("XA DINO on SARDet", "RegionDINO object-only",
"felz_grouped", "teacher cls", ...). The Story page uses full names only, so it shows copies of those figures with
the same pixels and plain titles. The originals, and the tracker pages that show them, are never touched.

    .venv\\Scripts\\python.exe tracker\\story_figures.py                       # rebuild every copy (about a minute)
    .venv\\Scripts\\python.exe tracker\\story_figures.py --only response_maps,scene_maps
    .venv\\Scripts\\python.exe tracker\\story_figures.py --list

How a copy is made (the `kind` of each entry in FIGURES):
  retitle  the original image is kept pixel for pixel and only its title text is repainted: the old title lines are
           whited out and the new ones rendered by matplotlib at the figure's own font size and dpi, so they match
           the untouched lines. Used where the generating script cannot run on the PC (the backbones of the response
           maps live on the CRC cluster, the training-time random views of the view previews cannot be replayed, the
           detection gallery was assembled by a one-off script).
  band     the key line of a PIL-drawn preview sheet (its top band) is repainted with plain names.
  script   the generating script is re-run with its --plain-names option into a scratch folder and the figure copied.
  copy     the original is copied unchanged (its pixels carry no internal name; only its path did).
The plain names are the ones the Story page uses in its text. The scripts that offer --plain-names carry the same
dictionaries (kept in step by hand): SARDet_to_ATR/response_maps.py, RegionSSL/scene_maps.py, RegionSSL/segment_lab.py,
RegionSSL/chip_lab.py, ViewScale/analyze.py, TeacherRegions/teacher_saliency.py (also used by GradientRegions).
"""
import argparse
import io
import shutil
import subprocess
import sys
import tempfile
from pathlib import Path

import matplotlib
import numpy as np
from PIL import Image, ImageDraw, ImageFont
from scipy import ndimage

matplotlib.use("Agg")
import matplotlib.pyplot as plt  # noqa: E402
from matplotlib.font_manager import FontProperties  # noqa: E402

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
OUT_DIR = HERE / "web" / "story" / "img"

# ---------------------------------------------------------------- the plain names -------------------------------------
# column titles of SARDet_to_ATR/response_maps.py (first title line; the "box N %" line is kept)
RESPONSE_MAP_LABELS = {
    "ImageNet start (no SSL)": "ImageNet start (no SSL)",
    "A1 DINO on ATRNet (in-domain, split 1)": "plain DINO on ATRNet-STAR chips",
    "XA DINO on SARDet": "plain DINO on SARDet-100K scenes",
    "XA LeJEPA on SARDet": "LeJEPA on SARDet-100K scenes",
    "XA SparK on SARDet": "SparK on SARDet-100K scenes",
    "RegionDINO scene+object": "whole-scene views + object windows",
    "RegionDINO scene+object, random windows": "scene + object windows, random places",
    "RegionDINO object-only": "object-window training",
    "RegionDINO object-only, random windows": "object-window training, random places",
    "XI DINO (suite recipe) on ATRNet": "chips: plain DINO, same engine",
    "XI RegionDINO scene+object on ATRNet": "chips: whole-chip views + object windows",
    "XI RegionDINO scene+object on ATRNet, random": "chips: whole-chip + object, random places",
    "XI RegionDINO object-only on ATRNet": "chips: object-window training",
    "XI RegionDINO object-only on ATRNet, random": "chips: object windows, random places",
}
RESPONSE_MAP_TITLE = ("Where each frozen network responds on ATRNet-STAR test chips (repetition 1, no fine-tuning); white box = "
                      "the vehicle annotation; 'box N %' = share of the response inside the box. The object-window networks and "
                      "their controls were trained on SARDet-100K scenes; 'chips:' columns on the ATRNet-STAR chips with the same engine.")
# column titles of RegionSSL/scene_maps.py
SCENE_MAP_LABELS = {
    "ImageNet start (no SSL)": "ImageNet start (no SSL)",
    "DINO on SARDet": "plain DINO on SARDet-100K",
    "LeJEPA on SARDet": "LeJEPA on SARDet-100K",
    "SparK on SARDet": "SparK on SARDet-100K",
    "RegionDINO scene+object": "whole-scene views + object windows",
    "RegionDINO scene+object, random windows": "scene + object windows, random places",
    "RegionDINO object-only": "object-window training",
    "RegionDINO object-only, random windows": "object-window training, random places",
}
SCENE_MAP_TITLE = ("Where each frozen network responds on SARDet-100K test scenes (repetition 1, no fine-tuning); white boxes = the "
                   "annotated objects; 'boxes N %' = share of the response inside them. Every network was trained on SARDet-100K scenes.")
# column headers of the detection gallery (SARDet/compare/outputs/<run>/detection_samples_1pct_split1.png)
DETECTION_HEADERS = {
    "ground truth": "annotated boxes (the truth)",
    "no SSL: predictions": "ImageNet start (no SSL): predictions",
    "DINO: predictions": "plain DINO: predictions",
    "RegionDINO object-only: predictions": "object-window training: predictions",
    "random windows: predictions": "random-place control: predictions",
    "DINO: backbone response": "plain DINO: hot spots",
    "RegionDINO: backbone response": "object-window training: hot spots",
}
# key line of the PIL preview sheets (TeacherRegions/teacher_saliency.py preview(), also used by GradientRegions)
PREVIEW_KEY = {
    "sarmae": "white = annotation boxes (used only to measure); red = brightness rule; blue = SARMAE attention map; "
              "yellow = SARMAE second attention map (dropped)",
    "dinosar": "white = annotation boxes (used only to measure); red = brightness rule; blue = DINOSAR content-map finder",
}

# ---------------------------------------------------------------- the figures -----------------------------------------
# name -> how to make tracker/web/story/img/<out>; `src` paths are relative to the repository root
FIGURES = {
    "views_plain_dino": dict(kind="retitle", src="Experiments/mobileNetv2_DINO/outputs/ssl/20261028-170414_A1_dino_ssl_mobilenetv2_split2_seed0/view_preview.png",
                             out="views_plain_dino.png", dpi=130, suptitle=(8, "DINO views used in training (each panel shown at the same display size; pixel sizes in the titles)",
                             "Plain DINO: the ten views used in training (each panel shown at the same display size; pixel sizes in the titles)")),
    "views_lejepa": dict(kind="retitle", src="Experiments/mobileNetv2_LeJEPA/outputs/view_check/view_preview.png", out="views_lejepa.png", dpi=130,
                         suptitle=(8, "LeJEPA views used in training (each panel shown at the same display size; pixel sizes in the titles)",
                                   "LeJEPA: the eight views used in training (each panel shown at the same display size; pixel sizes in the titles)")),
    "views_spark": dict(kind="retitle", src="Experiments/mobileNetv2_SparK/outputs/view_check/view_preview.png", out="views_spark.png", dpi=130,
                        suptitle=(8, "SparK view and mask used in training (hidden patches shown black)",
                                  "SparK: the view and the mask used in training (hidden patches shown black)")),
    "response_maps": dict(kind="retitle", src="SARDet_to_ATR/outputs/compare/response_maps_split1.png", out="response_maps_atrnet_chips.jpg", dpi=200,
                          web_width=2600, columns=(6.5, RESPONSE_MAP_LABELS), first_column_kept=True, suptitle_shift=6,
                          suptitle=(9, "Frozen backbone response maps on ATRNet-STAR test chips (split 1 backbones, no fine-tuning); white box = vehicle annotation",
                                    RESPONSE_MAP_TITLE)),
    "scene_maps": dict(kind="retitle", src="RegionSSL/outputs/scene_maps/scene_maps_split1.png", out="response_maps_sardet_scenes.jpg", dpi=170,
                       web_width=2400, columns=(6.5, SCENE_MAP_LABELS), first_column_kept=True, suptitle_shift=4,
                       suptitle=(8.5, "Frozen backbones on SARDet-100K test scenes, split 1, no fine-tuning; white boxes = annotations", SCENE_MAP_TITLE)),
    "detection_samples": dict(kind="retitle", src="SARDet/compare/outputs/20261120-103659/detection_samples_1pct_split1.png", out="detection_samples_1pct.jpg",
                              dpi=100, web_width=2200, headers=DETECTION_HEADERS),
    "finder_boxes_sarmae_sardet": dict(kind="band", src="TeacherRegions/outputs/check_300/preview_zoom2_top5.png", out="finder_boxes_sarmae_sardet.png", key=PREVIEW_KEY["sarmae"]),
    "finder_boxes_sarmae_fair": dict(kind="band", src="TeacherRegions/outputs/regions_cls_fair_tiles/regions_fair_tiles_preview.png", out="finder_boxes_sarmae_fair.png", key=PREVIEW_KEY["sarmae"]),
    "finder_boxes_dinosar_sardet": dict(kind="band", src="GradientRegions/outputs/regions_sardet/regions_preview.png", out="finder_boxes_dinosar_sardet.png", key=PREVIEW_KEY["dinosar"]),
    "finder_boxes_dinosar_fair": dict(kind="band", src="GradientRegions/outputs/regions_fair_tiles/regions_fair_tiles_preview.png", out="finder_boxes_dinosar_fair.png", key=PREVIEW_KEY["dinosar"]),
    "window_size_curve": dict(kind="script", script="ViewScale/analyze.py", args=["--plain-names", "--out", "{out}"], out="window_size_curve.png",
                              original="ViewScale/outputs/analysis/curve.png"),
    "brightness_rule_scenes": dict(kind="script", script="RegionSSL/segment_lab.py", args=["--methods", "felz_grouped", "--plain-names", "--out", "{scratch}"],
                                   scratch_file="felz_grouped.png", out="brightness_rule_sardet_scenes.png", original="RegionSSL/outputs/segment_lab/felz_grouped.png"),
    "brightness_rule_chips": dict(kind="script", script="RegionSSL/chip_lab.py", args=["--sizes", "128", "--plain-names", "--out", "{scratch}"],
                                  scratch_file="chips_128.png", out="brightness_rule_atrnet_chips.png", original="RegionSSL/outputs/chip_lab/chips_128.png"),
    # two pictures whose pixels carry no internal name beyond a file stem: copied (the box-zoom strip) or retitled (the
    # SparK reconstruction sheet prints its file name as the first title line) so that the page serves no /file/ path
    "brightness_rule_box_zoom": dict(kind="copy", src="RegionSSL/outputs/box_zoom/felz_grouped_SADD-SAR-AIRcraft.png", out="brightness_rule_box_zoom.png"),
    "spark_reconstruction": dict(kind="retitle", src="Experiments/mobileNetv2_SparK/outputs/ssl/20261027-153237_A3_spark_ssl_mobilenetv2_seed0/charts/reconstruction_epoch100.png",
                                 out="spark_reconstruction.png", dpi=110, suptitle=(6, "reconstruction_epoch100", "SparK after 100 training rounds: what the network fills in")),
}


# ---------------------------------------------------------------- picture analysis ------------------------------------
def ink(a: np.ndarray, white: int = 250) -> np.ndarray:
    """True where a pixel is not (near) white: text, frames and picture content."""
    return (a[..., :3] < white).any(axis=2)


def panels(mask: np.ndarray, k: int = 21, min_area: int = 5000) -> list:
    """Bounding boxes (y0, y1, x0, x1) of the picture panels: the ink that survives a k x k opening (text does not).

    Holes are filled first: a white annotation box or a bright speckle inside a panel must not cut it in two.
    """
    opened = ndimage.binary_opening(ndimage.binary_fill_holes(mask), structure=np.ones((k, k), bool))
    lab, _ = ndimage.label(opened)
    out = []
    for sl in ndimage.find_objects(lab):
        y0, y1, x0, x1 = sl[0].start, sl[0].stop - 1, sl[1].start, sl[1].stop - 1
        if (y1 - y0 + 1) * (x1 - x0 + 1) >= min_area:
            out.append((y0, y1, x0, x1))
    return out


def grid(boxes: list) -> list:
    """Panels grouped into rows (same top within 15 px), each row sorted left to right."""
    rows = []
    for b in sorted(boxes):
        for r in rows:
            if abs(r[0][0] - b[0]) < 15:
                r.append(b)
                break
        else:
            rows.append([b])
    return [sorted(r, key=lambda b: b[2]) for r in rows]


def runs(flags: np.ndarray, offset: int = 0) -> list:
    """(start, end) of every run of True values."""
    out, i, n = [], 0, len(flags)
    while i < n:
        if flags[i]:
            j = i
            while j < n and flags[j]:
                j += 1
            out.append((offset + i, offset + j - 1))
            i = j
        else:
            i += 1
    return out


def cell_bounds(row: list, ci: int, width: int) -> tuple:
    """Horizontal extent of column ci's cell: halfway to the neighbouring panels."""
    b = row[ci]
    x0 = (row[ci - 1][3] + b[2]) // 2 if ci > 0 else 0
    x1 = (b[3] + row[ci + 1][2]) // 2 if ci + 1 < len(row) else width
    return x0, x1


# ---------------------------------------------------------------- text rendering --------------------------------------
def metrics(text: str, pt: float, dpi: int) -> tuple:
    """(width, height, descent) of `text` in pixels, as matplotlib lays it out at this size and dpi."""
    fig = plt.figure(figsize=(1, 1), dpi=dpi)
    w, h, d = fig.canvas.get_renderer().get_text_width_height_descent(text, FontProperties(size=pt), ismath=False)
    plt.close(fig)
    return float(w), float(h), float(d)


def sprite(text: str, pt: float, dpi: int, color: str = "black") -> tuple:
    """The text rendered by matplotlib on a transparent background: (RGBA image, baseline row from the top)."""
    w, h, d = metrics(text, pt, dpi)
    W, H = int(np.ceil(w)) + 6, int(np.ceil(h)) + 6
    base = 3 + (h - d)
    fig = plt.figure(figsize=(W / dpi, H / dpi), dpi=dpi)
    fig.patch.set_alpha(0)
    fig.text(3 / W, 1 - base / H, text, fontproperties=FontProperties(size=pt), color=color, va="baseline", ha="left")
    buf = io.BytesIO()
    fig.savefig(buf, format="png", dpi=dpi, transparent=True)
    plt.close(fig)
    buf.seek(0)
    return Image.open(buf).convert("RGBA"), int(round(base))


def paste_text(im: Image.Image, text: str, pt: float, dpi: int, x: float, baseline: int, align: str = "center") -> None:
    """Draw `text` so that its baseline sits on row `baseline`, centred on x (or starting at x)."""
    sp, base = sprite(text, pt, dpi)
    left = int(round(x - sp.width / 2)) if align == "center" else int(round(x)) - 3
    im.alpha_composite(sp, (max(0, left), max(0, baseline - base)))


def white_out(im: Image.Image, y0: int, y1: int, x0: int, x1: int) -> None:
    ImageDraw.Draw(im).rectangle([x0, y0, x1, y1], fill=(255, 255, 255, 255))


# ---------------------------------------------------------------- the three makers ------------------------------------
def retitle(spec: dict, src: Path, out: Path) -> None:
    """Repaint the suptitle and/or the first title line of every panel column, keeping every other pixel."""
    original = Image.open(src)
    mode = original.mode
    im = original.convert("RGBA")
    a = np.asarray(im)
    H, W = a.shape[:2]
    mask = ink(a)
    rows = grid(panels(mask))
    row0 = rows[0]
    if any(len(r) != len(row0) for r in rows):
        raise SystemExit(f"{src}: uneven panel grid {[len(r) for r in rows]}")
    print(f"    {len(rows)} rows x {len(row0)} panels found")
    dpi = spec["dpi"]
    # reference cell for measuring the title lines: the right-most column (the suptitle never reaches it)
    last = len(row0) - 1
    rx0, rx1 = cell_bounds(row0, last, W)
    lines_above = runs(mask[: row0[0][0], rx0:rx1].any(axis=1))

    if "suptitle" in spec:
        pt, old, new = spec["suptitle"]
        # the suptitle's own rows: the first run of ink above the panels, measured over the whole width (the column
        # titles below it are a later run; where a title line touches the suptitle, stop above the first title line)
        top_limit = lines_above[0][0] - 1 if lines_above and "columns" in spec else row0[0][0] - 1
        sup_rows = runs(mask[:top_limit].any(axis=1))
        if not sup_rows:
            raise SystemExit(f"{src}: no suptitle found above row {top_limit}")
        y0, y1 = sup_rows[0]
        xs = np.nonzero(mask[y0:y1 + 1].any(axis=0))[0]
        white_out(im, y0, y1, int(xs.min()), int(xs.max()))
        _, h, d = metrics(old, pt, dpi)
        baseline = int(round(y0 + (h - d))) - int(spec.get("suptitle_shift", 0))
        paste_text(im, new, pt, dpi, W / 2, baseline)

    if "columns" in spec:
        pt, labels = spec["columns"]
        first = 1 if spec.get("first_column_kept") else 0
        if len(row0) - first != len(labels):
            raise SystemExit(f"{src}: {len(row0) - first} title columns found, {len(labels)} labels given")
        old_labels = list(labels)
        for ri, row in enumerate(rows):
            band_top = rows[ri - 1][0][1] + 1 if ri else 0
            # the first title line of this row, measured in the right-most cell
            lines = runs(mask[band_top:row[0][0], rx0:rx1].any(axis=1), band_top)
            if len(lines) < 2:
                raise SystemExit(f"{src}: expected two title lines above row {ri}, found {lines}")
            ly0, ly1 = lines[0]
            # all titles of the row share these rows: white them out from the first replaced cell to the right edge
            white_out(im, ly0 - 1, ly1 + 1, cell_bounds(row, first, W)[0], W - 1)
            for ci in range(first, len(row)):
                old = old_labels[ci - first]
                _, h, d = metrics(old, pt, dpi)
                baseline = int(round(ly0 + (h - d)))
                b = row[ci]
                paste_text(im, labels[old], pt, dpi, (b[2] + b[3]) / 2, baseline)

    if "headers" in spec:
        headers = spec["headers"]
        if len(row0) != len(headers):
            raise SystemExit(f"{src}: {len(row0)} columns found, {len(headers)} headers given")
        hy0, hy1 = lines_above[0]
        em = (hy1 - hy0 + 1) / 0.97          # DejaVu Sans: ascender 0.76 em + descender 0.21 em
        pt = em * 72 / dpi
        white_out(im, hy0 - 1, hy1 + 1, 0, W - 1)
        for ci, (old, new) in enumerate(headers.items()):
            cx0, cx1 = cell_bounds(row0, ci, W)
            xs = np.nonzero(mask[hy0:hy1 + 1, cx0:cx1].any(axis=0))[0]
            _, h, d = metrics(old, pt, dpi)
            paste_text(im, new, pt, dpi, cx0 + int(xs.min()), int(round(hy0 + (h - d))), align="left")

    save(im.convert(mode), spec, out)


def band(spec: dict, src: Path, out: Path) -> None:
    """Repaint the 24-px key band at the top of a preview sheet (black background, white default-font text)."""
    im = Image.open(src).convert("RGB")
    a = np.asarray(im)
    # the band: rows above the first tile (the tiles start where a row is no longer almost entirely black)
    first_tile = next(y for y in range(a.shape[0]) if (a[y] > 40).mean() > 0.2)
    ImageDraw.Draw(im).rectangle([0, 0, im.width - 1, first_tile - 1], fill="black")
    ImageDraw.Draw(im).text((4, 4), spec["key"], fill="white", font=ImageFont.load_default())
    save(im, spec, out)


def script(spec: dict, out: Path) -> None:
    """Run the generating script with --plain-names into a scratch folder and copy its figure."""
    scratch = Path(tempfile.mkdtemp(prefix="story_fig_"))
    args = [a.format(out=str(out), scratch=str(scratch)) for a in spec["args"]]
    cmd = [sys.executable, str(REPO / spec["script"])] + args
    print("   ", " ".join(cmd))
    subprocess.run(cmd, check=True, cwd=str(REPO), stdout=subprocess.DEVNULL)
    if "scratch_file" in spec:
        shutil.copyfile(scratch / spec["scratch_file"], out)
    shutil.rmtree(scratch, ignore_errors=True)


def save(im: Image.Image, spec: dict, out: Path) -> None:
    if out.suffix.lower() in (".jpg", ".jpeg"):
        w = spec["web_width"]
        im = im.convert("RGB").resize((w, round(im.height * w / im.width)), Image.LANCZOS)
        im.save(out, quality=82, optimize=True)        # the quality the original web copies were saved with
    else:
        im.save(out, optimize=True)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--only", default="", help="comma-separated figure names (default: all)")
    ap.add_argument("--list", action="store_true", help="print the figures and their sources")
    ap.add_argument("--out-dir", type=Path, default=OUT_DIR)
    a = ap.parse_args()
    if a.list:
        for name, spec in FIGURES.items():
            print(f"{name:28s} {spec['kind']:8s} {spec.get('src') or spec['script']:90s} -> {spec['out']}")
        return
    names = [n.strip() for n in a.only.split(",") if n.strip()] or list(FIGURES)
    a.out_dir.mkdir(parents=True, exist_ok=True)
    for name in names:
        spec = FIGURES[name]
        out = a.out_dir / spec["out"]
        print(f"{name} ({spec['kind']}) -> {out.relative_to(REPO) if out.is_relative_to(REPO) else out}")
        if spec["kind"] == "retitle":
            retitle(spec, REPO / spec["src"], out)
        elif spec["kind"] == "band":
            band(spec, REPO / spec["src"], out)
        elif spec["kind"] == "copy":
            shutil.copyfile(REPO / spec["src"], out)
        else:
            script(spec, out)
        print(f"    {out.stat().st_size / 1e6:.2f} MB, {Image.open(out).size[0]} x {Image.open(out).size[1]} px")


if __name__ == "__main__":
    main()
