"""Compose 2_where_it_helps.md from the generated fragments (tables are inserted, never retyped)."""
from pathlib import Path

H = Path(__file__).parent
NL = chr(10)


def sec(fn, start):
    """Body of the section whose heading line starts with `start`, up to the next heading line."""
    out, on = [], False
    for line in (H / fn).read_text(encoding="utf-8").splitlines():
        if not on:
            if line.startswith(start):
                on = True
            continue
        if line.startswith("#"):
            break
        out.append(line)
    assert on, (fn, start)
    return NL.join(out).strip()


def whole(fn):
    return (H / fn).read_text(encoding="utf-8").strip()


def between(fn, a, b):
    t = (H / fn).read_text(encoding="utf-8")
    i = t.index(a) + len(a)
    j = t.index(b, i) if b else len(t)
    return t[i:j].strip()


P = "pairs.md"
T = {
    "fz_bright": sec(P, "#### brightness rule vs random crops (plain DINO), frozen probe"),
    "ft_bright": sec(P, "#### brightness rule vs random crops (plain DINO), fine-tuned"),
    "tally": sec(P, "#### Tally"),
    "reference": sec(P, "#### Reference"),
    "fz_sarmae": sec(P, "#### SARMAE vs random crops (plain DINO), frozen probe"),
    "fz_dinosar": sec(P, "#### DINOSAR map vs random crops (plain DINO), frozen probe"),
    "ft_sarmae": sec(P, "#### SARMAE vs random crops (plain DINO), fine-tuned"),
    "ft_dinosar": sec(P, "#### DINOSAR map vs random crops (plain DINO), fine-tuned"),
    "crop_content": sec("dose.md", "### Crop content"),
    "dose_table": sec("dose.md", "### Dose table"),
    "rank": sec("dose.md", "### Rank agreement"),
    "within": sec("dose.md", "### Within each pool"),
    "sens": sec("dose.md", "### Sensitivity"),
    "per_point": sec("extra.md", "### Gain per point"),
    "converge": sec("extra.md", "### Do the two scene pools converge"),
    "per_repeat": sec("extra.md", "### Per-repeat differences"),
    "sd_same": sec("extra.md", "### Spread of the 3 repeats"),
    "sd_pair": sec("extra.md", "### Spread of the paired differences"),
    "looks": sec("extra.md", "### Link to what the frozen models look at"),
    "spots": between("spots.md", "", "### SARDet-100K per source"),
    "spots_source": sec("spots.md", "### SARDet-100K per source").split(NL + NL + "looks_per_model")[0],
    "barcount": whole("barcount.md").split(NL + NL + "Total")[0],
    "atr_breadth": sec("situ_atr.md", "### Breadth over the condition groups"),
    "atr_range": sec("situ_atr.md", "### Range of the brightness-rule gain"),
    "atr_types_bright": between("situ_atr.md", "**brightness rule vs random crops**", "**DINOSAR map vs random crops**"),
    "atr_types_other": between("situ_atr.md", "**DINOSAR map vs random crops**", "### Vehicle types that pass the bar"),
    "atr_type_prop": sec("situ_atr.md", "### Is the per-type gain a property of the type?"),
    "atr_conc": sec("situ_atr.md", "### How concentrated is the 1 % gain?"),
    "atr_thirds": sec("situ_atr.md", "### Types grouped by mean box area"),
    "atr_cond": sec("situ_atr.md", "### Brightness rule vs random crops per condition group"),
    "atr_pertype": sec("situ_atr.md", "### Per-type table"),
    "persource": between("persource.md", "", "Spearman over the 9 sources"),
    "persource_rho": between("persource.md", "Spearman over the 9 sources, per-source drop vs per-source gain (SSL on SARDet-100K):", None),
    "altmetric": whole("altmetric.md"),
    "sub_sardet": between("situ_other.md", "**Full table, brightness rule vs random crops (SARDet-100K)**", "## FAIR-CSAR"),
    "sub_fair": between("situ_other.md", "**Full table, brightness rule vs random crops (FAIR-CSAR)**", "## SARDet-100K detection"),
    "sub_det": between("situ_other.md", "**Full table, brightness rule vs random crops (SARDet-100K detection)**", None),
}

doc = (H / "notes_template.md").read_text(encoding="utf-8")
for k, v in T.items():
    key = "{{" + k + "}}"
    assert key in doc, key
    doc = doc.replace(key, v)
assert "{{" not in doc, doc[doc.index("{{"):doc.index("{{") + 60]

out = H.parent.parent / "2_where_it_helps.md"
out.write_text(doc.rstrip() + NL, encoding="utf-8")
print(out, len(doc.splitlines()), "lines", len(doc), "chars")
print("em dashes:", doc.count(chr(0x2014)), "en dashes:", doc.count(chr(0x2013)))
for w in ("XA_", " S2 ", " arms", " cells", " rows", "colour", "behaviour", "centre", "favour", "analyse"):
    print(repr(w), doc.count(w))
