"""Close-up pictures for the plain summary page (tracker/web/plain.html).

Each output is cut from the composite figures in tracker/web/story/img/ (made by story_figures.py) and
re-labeled in large plain words, so the page shows exactly the panels it talks about.
Run:  python tracker/plain_figures.py      (writes tracker/web/plain/img/*.jpg)
"""
from pathlib import Path
from PIL import Image, ImageDraw, ImageFont

HERE = Path(__file__).resolve().parent
SRC = HERE / "web" / "story" / "img"
OUT = HERE / "web" / "plain" / "img"
BG, FG, FG2 = (18, 20, 24), (232, 234, 240), (174, 180, 194)


def font(size, bold=False):
    """A readable system font: Segoe UI / Arial on Windows, DejaVu on Linux (CRC); PIL default as last resort."""
    names = ["segoeuib.ttf", "arialbd.ttf", "DejaVuSans-Bold.ttf"] if bold else ["segoeui.ttf", "arial.ttf", "DejaVuSans.ttf"]
    for n in names:
        try:
            return ImageFont.truetype(n, size)
        except OSError:
            pass
    return ImageFont.load_default(size)


def wrap(draw, text, f, width):
    """Split text into lines that fit in `width` pixels."""
    lines, cur = [], ""
    for w in text.split():
        t = (cur + " " + w).strip()
        if draw.textlength(t, font=f) <= width or not cur:
            cur = t
        else:
            lines.append(cur)
            cur = w
    return lines + ([cur] if cur else [])


# ---- panel grids of the composite figures (original pixel coordinates, read off the figures) ----
def atr_map(row, col):      # response_maps_atrnet_chips.jpg: 6 rows x 15 columns of about 159-px panels
    x0, y0 = round(1.3 * (10 + 132.9 * col)) + 2, round(1.3 * (41 + 140.4 * row)) + 2
    return ("response_maps_atrnet_chips.jpg", (x0, y0, x0 + 155, y0 + 155))


def scene_map(row, col):    # response_maps_sardet_scenes.jpg: 6 rows x 9 columns of about 227-px panels
    x0, y0 = round(1.2 * (23 + 220.5 * col)) + 2, round(1.2 * (66 + 224.2 * row)) + 2
    return ("response_maps_sardet_scenes.jpg", (x0, y0, x0 + 223, y0 + 223))


def det(row, col):          # detection_samples_1pct.jpg: first 7 rows x 7 columns of about 257-px panels
    x0, y0 = round(1.29 * (25 + 242.6 * col)) + 2, round(1.29 * (50 + 218.0 * row)) + 2
    return ("detection_samples_1pct.jpg", (x0, y0, x0 + 252, y0 + 252))


def strip(name, panels, h=300, gap=14, label_px=20, note=None):
    """Lay panels side by side at height h, each with its label above, and an optional note below."""
    tiles = []
    for (src, box, label, *own_h) in panels:     # a panel may carry its own height (true relative scale)
        ph = own_h[0] if own_h else h
        im = Image.open(SRC / src).convert("RGB").crop(box)
        im = im.resize((round(im.width * ph / im.height), ph), Image.LANCZOS)
        tiles.append((im, label))
    cols = [max(t.width, 200) for t, _ in tiles]      # a narrow picture still gets room for its label
    W = sum(cols) + gap * (len(tiles) + 1)
    tmp = ImageDraw.Draw(Image.new("RGB", (10, 10)))
    fl, fn = font(label_px, True), font(label_px - 2)
    lab = [wrap(tmp, l, fl, c) for c, (t, l) in zip(cols, tiles)]
    lab_h = max(len(l) for l in lab) * (label_px + 6) + 8
    nt = wrap(tmp, note, fn, W - 2 * gap) if note else []
    top = gap
    H = top + lab_h + h + gap + (len(nt) * (label_px + 4) + 6 if nt else 0)
    img = Image.new("RGB", (W, H), BG)
    d = ImageDraw.Draw(img)
    x = gap
    for (t, _), ls, c in zip(tiles, lab, cols):
        for i, line in enumerate(ls):
            y = top + lab_h - 8 - (len(ls) - i) * (label_px + 6)
            d.text((x + (c - d.textlength(line, font=fl)) / 2, y), line, font=fl, fill=FG)
        img.paste(t, (x + (c - t.width) // 2, top + lab_h + h - t.height))     # centered, bottom-aligned
        x += c + gap
    for i, line in enumerate(nt):
        d.text((gap, top + lab_h + h + 10 + i * (label_px + 4)), line, font=fn, fill=FG2)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / name, quality=90)
    print(name, img.size)


def L(src_box, label, height=None):
    return (*src_box, label) + ((height,) if height else ())


CHIP = "Radar chip (white box = the vehicle)"
NOSSL = "No SSL (ImageNet start)"
DINO_ATR = "DINO, practiced on ATRNet-STAR chips"
DINO_SD = "DINO, practiced on SARDet-100K scenes"
OW_SD = "Object windows, practiced on SARDet-100K scenes"
MAPNOTE = "Red = where the network responds most strongly, before it has seen any label (repetition 1)."

def fair_chip_cutting(name="q9b_fair_chips.jpg"):
    """How the FAIR-CSAR chip test is made: every annotated object is cut out of its 1 m slice as one square chip
    (side = max(64, 1.5 x the box's longer side), resized to 128 x 128), the rule in FAIR_chips/make_chips.py.
    Drawn on one airport slice that is in the PC sample (FAIR_CSAR_ROOT; test chips are cut the same way)."""
    import sys
    sys.path.insert(0, str(HERE.parent / "FAIR_chips"))
    import fair_paths as fp, fair_annotations as fa
    split, slice_name = "trainval", "GF3_KRN_SL_019362_E43.1_N11.5_20200414_L1A_HH_L10000000001_06656_11187"
    a = Image.open(fp.png_path(split, slice_name)).convert("L")
    obs = sorted(fa.objects(split, slice_name), key=lambda o: o["cx"])
    rx0, ry0, rx1, ry1 = 60, 640, 1024, 950                       # the part of the slice that holds the objects
    region = a.crop((rx0, ry0, rx1, ry1)).convert("RGB")
    d = ImageDraw.Draw(region)
    chips, f_num = [], font(18, True)
    for i, o in enumerate(obs, 1):
        side = max(64, 1.5 * o["long"])
        x0, y0 = o["cx"] - side / 2, o["cy"] - side / 2
        win = a.crop((round(x0), round(y0), round(x0 + side), round(y0 + side))).resize((128, 128), Image.BILINEAR)
        chips.append((i, o["class_name"].replace("_", " "), win.convert("RGB")))
        bx, by = x0 - rx0, y0 - ry0
        d.rectangle((bx, by, bx + side, by + side), outline=(255, 214, 0), width=2)
        d.text((bx + 3, by - 22 if by > 24 else by + side + 2), str(i), font=f_num, fill=(255, 214, 0))
    gap, cw = 14, 150
    W = max(region.width + 2 * gap, len(chips) * (cw + gap) + gap)
    fl, fn = font(19, True), font(17)
    H = gap + 30 + region.height + 24 + 30 + cw + 44 + 30
    img = Image.new("RGB", (W, H), BG)
    D = ImageDraw.Draw(img)
    D.text((gap, gap), "1. One FAIR-CSAR picture (1 m per pixel); yellow squares = the cut for each annotated object", font=fl, fill=FG)
    img.paste(region, (gap, gap + 30))
    y = gap + 30 + region.height + 24
    D.text((gap, y), "2. Each cut becomes one 128 x 128 chip; the network must name its class (22 classes)", font=fl, fill=FG)
    y += 34
    for k, (i, cls, c) in enumerate(chips):
        x = gap + k * (cw + gap)
        img.paste(c.resize((cw, cw), Image.BILINEAR), (x, y))
        D.text((x + 3, y + 2), str(i), font=f_num, fill=(255, 214, 0))
        D.text((x + (cw - D.textlength(cls, font=fn)) / 2, y + cw + 6), cls, font=fn, fill=FG)
    D.text((gap, y + cw + 34), "The test chips are cut the same way from the 26 test scenes, which no training step ever sees.", font=fn, fill=FG2)
    OUT.mkdir(parents=True, exist_ok=True)
    img.save(OUT / name, quality=90)
    print(name, img.size)


def plain_page_figures():
    """Close-ups for the Short version page (tracker/web/plain.html)."""
    # step 1: practice on the chips, the network looks at the vehicle
    strip("q1_chip_looks.jpg", [L(atr_map(1, 0), CHIP), L(atr_map(1, 1), NOSSL), L(atr_map(1, 2), DINO_ATR),
                                L(atr_map(4, 0), CHIP), L(atr_map(4, 1), NOSSL), L(atr_map(4, 2), DINO_ATR)], note=MAPNOTE)
    # step 2: one chip next to one scene, same pixel scale
    strip("q2_chip_vs_scene.jpg", [L(("chip_vs_scene.jpg", (22, 434, 282, 694)), "ATRNet-STAR chip: one vehicle fills it", 105),
                                   L(("chip_vs_scene.jpg", (304, 52, 1328, 1076)), "SARDet-100K scene at the same pixel size: the yellow boxes are its 6 aircraft")],
          h=420, note="Both drawn at the same pixel scale. The chip is 128 px (about 19 m across); the scene is 512 px (about 500 m). Most of a scene is ground or water.")
    # step 3: practice on scenes, the network looks away from the vehicle
    strip("q3_scene_looks_away.jpg", [L(atr_map(1, 0), CHIP), L(atr_map(1, 2), DINO_ATR), L(atr_map(1, 3), DINO_SD),
                                      L(atr_map(4, 0), CHIP), L(atr_map(4, 2), DINO_ATR), L(atr_map(4, 3), DINO_SD)], note=MAPNOTE)
    # step 3b: SparK keeps looking at the ships in a scene
    strip("q3_spark_scene.jpg", [L(scene_map(4, 0), "Harbor scene (white boxes = ships)"), L(scene_map(4, 2), "DINO, practiced on SARDet-100K"),
                                 L(scene_map(4, 4), "SparK, practiced on SARDet-100K")],
          note="Red = strongest response. DINO lights up the picture's border; SparK lights up the ships.")
    # step 4: the windows, and where the fixed network looks
    strip("q4_windows.jpg", [L(("windows_vs_regions.jpg", (16, 48, 528, 560)), "Plain DINO: windows at random spots"),
                             L(("windows_vs_regions.jpg", (544, 48, 1056, 560)), "Our fix: windows on bright blobs (found with no labels)")], h=380,
          note="One SARDet-100K airport scene. Orange / blue = the random views; green = the bright blobs the rule finds.")
    strip("q4_fix_looks.jpg", [L(atr_map(1, 0), CHIP), L(atr_map(1, 3), DINO_SD), L(atr_map(1, 8), OW_SD),
                               L(atr_map(4, 0), CHIP), L(atr_map(4, 3), DINO_SD), L(atr_map(4, 8), OW_SD)], note=MAPNOTE)
    # step 5: keeping the whole-scene views
    strip("q5_keep_scene_views.jpg", [L(atr_map(1, 0), CHIP), L(atr_map(1, 3), "Plain DINO (whole-scene views)"),
                                      L(atr_map(1, 6), "Whole-scene views + object windows"), L(atr_map(1, 8), "Object windows only")], note=MAPNOTE)
    # step 8: detection, object windows and random windows find the same boxes
    strip("q8_detection.jpg", [L(det(2, 0), "Truth (green)"), L(det(2, 1), "No SSL: predictions (red)"),
                               L(det(2, 3), "Object windows: predictions"), L(det(2, 4), "Random windows: predictions")],
          note="Ships at sea, SARDet-100K detection test, detectors fine-tuned with 1 % of the labels.")
    # step 10: the two archives
    strip("q10_archives.jpg", [L(("sardet_scenes.jpg", (16, 54, 416, 454)), "SARDet-100K: ship at sea"),
                               L(("sardet_scenes.jpg", (432, 554, 832, 954)), "SARDet-100K: near-empty sea"),
                               L(("sardet_scenes.jpg", (848, 54, 1248, 454)), "SARDet-100K: airport"),
                               L(("fair_tiles.jpg", (16, 52, 336, 372)), "FAIR-CSAR: airport"),
                               L(("fair_tiles.jpg", (352, 52, 672, 372)), "FAIR-CSAR: port")], h=260,
          note="SARDet-100K mixes nine collections (0.1 to 25 m per pixel, many near-empty sea scenes); FAIR-CSAR is one satellite at 1 m, almost all structure.")
    # step 11: the two smart finders on one noisy sea tile
    strip("q11_finders.jpg", [L(("finder_boxes_sarmae_sardet.png", (0, 413, 384, 796)), "Red = brightness rule; blue / yellow = SARMAE"),
                              L(("finder_boxes_dinosar_sardet.png", (0, 413, 384, 796)), "Red = brightness rule; blue = DINOSAR map")], h=380,
          note="White = the true ship (drawn only to measure; no finder sees it). The rule also fires on sea speckle; the smart finders mostly do not.")


# ---- the paper milestones page (tracker/web/paper.html) ----
def single(name, src, box, size=220):
    """One square close-up, no label (the page labels it)."""
    im = Image.open(SRC / src).convert("RGB").crop(box).resize((size, size), Image.LANCZOS)
    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / name, quality=90)
    print(name, im.size)


def window_content_closeup(name="m_windows_ship.jpg"):
    """The windows training really cuts on one ship-at-sea scene, per finder and control, from
    RegionSSL/window_content.py (RegionSSL/outputs/window_content/); the figure's own two-line title is cut off."""
    src = HERE.parent / "RegionSSL" / "outputs" / "window_content" / "windows_0000042_HRSID.png"
    im = Image.open(src).convert("RGB")
    im = im.crop((0, 76, im.width, im.height))
    OUT.mkdir(parents=True, exist_ok=True)
    im.save(OUT / name, quality=90)
    print(name, im.size)


def milestone_figures():
    window_content_closeup()
    single("m_atr.jpg", "chip_vs_scene.jpg", (22, 434, 282, 694))
    single("m_sd.jpg", "sardet_scenes.jpg", (848, 54, 1248, 454))
    single("m_fair.jpg", "fair_tiles.jpg", (16, 52, 336, 372))
    strip("m_finders_airport.jpg", [L(("finder_boxes_sarmae_sardet.png", (0, 25, 384, 408)), "Red = brightness rule; blue / yellow = SARMAE"),
                                     L(("finder_boxes_dinosar_sardet.png", (0, 25, 384, 408)), "Red = brightness rule; blue = DINOSAR map")], h=380,
          note="An airport scene from SARDet-100K. White = annotated aircraft (drawn only to measure). Every box a finder outputs is drawn; training uses only some of them.")


if __name__ == "__main__":
    plain_page_figures()
    fair_chip_cutting()        # Short version, FAIR-CSAR same-dataset step: how objects become chips
    milestone_figures()        # Paper milestones page
