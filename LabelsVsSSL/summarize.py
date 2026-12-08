"""Table and chart of the study: frozen ATRNet-STAR accuracy against the share of labeled source pictures, with SSL on
the same pictures and the ImageNet start as flat reference lines.

    python LabelsVsSSL/summarize.py                      # main result: reads outputs/frozen_atrnet/frozen_atrnet.csv
    python LabelsVsSSL/summarize.py --checkpoint best    # side check: outputs/frozen_atrnet_best -> outputs/summary_best
    python LabelsVsSSL/summarize.py --csv <file> --out <folder>

Reads only the csv written by frozen_atrnet.py and the run records (for training time). Writes outputs/summary/:
  curve.csv                      one row per source, label form, share and ATRNet-STAR label amount (mean, lowest, highest
                                 over the repeats, repeats above SSL, repeats above no SSL)
  curve.md                       the same as tables, with a key and the catch-up points
  labels_vs_ssl_<source>.png     the chart, one panel per ATRNet-STAR label amount
Rules fixed before any result (README.md): a labeled point is compared with plain-DINO SSL on the same source, repeat by
repeat (repeat k with repeat k). "Labels catch up at share s" = the smallest share whose mean is at least the SSL mean;
"in every repeat" = the smallest share where all repeats are above their SSL partner. Both need all three repeats of
the labeled point and of SSL; a share with fewer repeats is shown but never counts. Because a first crossing among
twelve shares can be luck, the table also gives the share from which the mean stays at or above SSL at every larger share.
"""
import argparse
import csv
import json
import sys
from collections import defaultdict
from pathlib import Path

sys.path.insert(0, str(Path(__file__).resolve().parent))
import study  # noqa: E402

LABELS = ("1pct", "3pct", "10pct")
SSL_LINE = "SSL, random crops (plain DINO)"
FORM_OF = {"labels: chips": "chips", "labels: boxes": "boxes"}
FORM_TEXT = {"chips": "labeled chips (classification)", "boxes": "labeled boxes (detector)"}


def mean(v):
    return sum(v) / len(v) if v else None


def pct(v):
    return "" if v is None else f"{100 * v:.1f}"


def count_mean(rows_by_repeat, field):
    """Mean over the repeats of a count such as labeled pictures (the lists of the repeats differ a little in size)."""
    v = [int(r[field]) for r in rows_by_repeat.values() if r[field] not in ("", None, "None")]
    return round(sum(v) / len(v)) if v else ""


def run_minutes(source, form, share):
    out = []
    for k in study.REPEATS:
        run = study.find_run(source, form, share, k)
        if run:
            m = json.loads((run / "run_info.json").read_text(encoding="utf-8")).get("train_minutes")
            if m is not None:
                out.append(m)
    return mean(out)


def main():
    ap = argparse.ArgumentParser(description=__doc__, formatter_class=argparse.RawDescriptionHelpFormatter)
    ap.add_argument("--checkpoint", choices=list(study.CHECKPOINT_FILES), default=study.MAIN_CHECKPOINT,
                    help="which labeled-training backbone was scored (picks the default --csv and --out)")
    ap.add_argument("--csv", type=Path)
    ap.add_argument("--out", type=Path)
    a = ap.parse_args()
    a.csv = a.csv or study.frozen_dir(a.checkpoint) / "frozen_atrnet.csv"
    a.out = a.out or study.summary_dir(a.checkpoint)
    if not a.csv.exists():
        raise SystemExit(f"{a.csv} not found (run LabelsVsSSL/frozen_atrnet.py first)")
    with open(a.csv, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    a.out.mkdir(parents=True, exist_ok=True)
    acc = defaultdict(dict)                                   # (kind, source, training, share, labels) -> {repeat: accuracy}
    extra = defaultdict(dict)                                 # same key -> {repeat: csv row}
    for r in rows:
        key = (r["kind"], r["source"], r["training"], int(r["share_pct"]) if r["share_pct"] else 0, r["atrnet_labels"])
        acc[key][int(r["repeat"])] = float(r["test_accuracy"])
        extra[key][int(r["repeat"])] = r
    n_rep = len(study.REPEATS)

    table, lines = [], ["# Labels versus SSL on the same pictures: frozen ATRNet-STAR accuracy", "",
                        "Key. Backbone: MobileNetV2 from the ImageNet start, then ONE of: nothing (no SSL); SSL with the published DINO crop "
                        "recipe and random crops on every picture of the source dataset, no labels; labeled training on a share of the same "
                        "pictures (object chips with class labels, or whole pictures with boxes). Test: the backbone is frozen, a "
                        "logistic-regression classifier is trained on 1 %, 3 % or 10 % of the ATRNet-STAR labels and scored on the "
                        "ATRNet-STAR test set. Numbers are test accuracy in %, the mean over the repeats; in brackets, in how many "
                        "repeats the labeled backbone is above its SSL partner (repeat k with repeat k). Labeled pictures and objects "
                        "are the mean over the repeats.", "",
                        f"Labeled-training backbone scored here: `{a.csv.parent.name}` "
                        "(frozen_atrnet = after the last epoch, the main result; frozen_atrnet_best = the epoch picked on the source's "
                        "selection set; _quarter / _half = after 1/4 and 1/2 of the epochs, 100 % runs only).", ""]
    for skey, sname in study.SOURCES.items():
        no_ssl_k = {b: acc.get(("none", "-", "no SSL (ImageNet start)", 0, b), {}) for b in LABELS}
        no_ssl = {b: mean(list(no_ssl_k[b].values())) for b in LABELS}
        ssl = {b: acc.get(("ssl", sname, SSL_LINE, 0, b), {}) for b in LABELS}
        forms = [fm for fm in study.FORMS if any(k[0] == "labeled" and k[1] == sname and FORM_OF[k[2]] == fm for k in acc)]
        if not forms and not any(ssl.values()):
            continue
        lines += [f"## Source: {sname}", "",
                  "| training on the source | labeled pictures | labeled objects | GPU minutes | " + " | ".join(f"ATRNet-STAR {b[:-3]} % labels" for b in LABELS) + " |",
                  "|---|---|---|---|" + "---|" * len(LABELS),
                  "| none (ImageNet start) | 0 | 0 | 0 | " + " | ".join(pct(no_ssl[b]) for b in LABELS) + " |",
                  "| SSL, plain DINO, every picture, no labels | 0 | 0 | see README | "
                  + " | ".join(f"{pct(mean(list(ssl[b].values())))} ({len(ssl[b])} repeats)" if ssl[b] else "not scored" for b in LABELS) + " |"]
        catch = []
        for fm in forms:
            first_mean, first_all, stays = {b: None for b in LABELS}, {b: None for b in LABELS}, {b: None for b in LABELS}
            for share in study.SHARES:
                cells, any_row, pics, objs = [], False, "", ""
                for b in LABELS:
                    key = ("labeled", sname, f"labels: {fm}", share, b)
                    d = acc.get(key, {})
                    if not d:
                        cells.append("")
                        continue
                    any_row = True
                    pics, objs = count_mean(extra[key], "labeled_pictures"), count_mean(extra[key], "labeled_objects")
                    wins = sum(1 for k, v in d.items() if k in ssl[b] and v > ssl[b][k])
                    pairs = sum(1 for k in d if k in ssl[b])
                    wins0 = sum(1 for k, v in d.items() if k in no_ssl_k[b] and v > no_ssl_k[b][k])
                    m, s_mean = mean(list(d.values())), mean(list(ssl[b].values()))
                    cells.append(f"{pct(m)} ({wins}/{pairs})" if pairs else f"{pct(m)} ({len(d)} repeats)")
                    if len(d) == n_rep and len(ssl[b]) == n_rep:          # only complete, matched sets count for the rules
                        if m >= s_mean:
                            first_mean[b] = first_mean[b] or share
                            stays[b] = stays[b] or share
                        else:
                            stays[b] = None
                        if wins == n_rep:
                            first_all[b] = first_all[b] or share
                    table.append({"source": sname, "form": fm, "share_pct": share, "labeled_pictures": pics, "labeled_objects": objs,
                                  "atrnet_labels": b, "repeats": len(d), "mean_accuracy": round(m, 5), "lowest": round(min(d.values()), 5),
                                  "highest": round(max(d.values()), 5), "ssl_mean_accuracy": "" if s_mean is None else round(s_mean, 5),
                                  "no_ssl_accuracy": "" if no_ssl[b] is None else round(no_ssl[b], 5), "repeats_above_ssl": wins, "repeats_paired": pairs,
                                  "repeats_above_no_ssl": wins0})
                if any_row:
                    mins = run_minutes(skey, fm, share)
                    lines.append(f"| {FORM_TEXT[fm]}, {share} % of the pictures | {pics} | {objs} | {'' if mins is None else round(mins)} | " + " | ".join(cells) + " |")
            for b in LABELS:
                if len(ssl[b]) != n_rep:
                    catch.append(f"- {FORM_TEXT[fm]}, ATRNet-STAR {b[:-3]} % labels: SSL is not scored in all {n_rep} repeats, so there is no catch-up point.")
                    continue
                at = lambda v: "no tested share" if v is None else f"{v} % of the pictures"    # noqa: E731
                catch.append(f"- {FORM_TEXT[fm]}, ATRNet-STAR {b[:-3]} % labels: mean first reaches the SSL mean at {at(first_mean[b])}; "
                             f"stays at or above it from {at(stays[b])} upward; above SSL in every repeat first at {at(first_all[b])}.")
        lines += ["", f"Where labels catch up with SSL (only shares run in all {n_rep} repeats count):", *catch, ""]
        try:
            chart(a.out / f"labels_vs_ssl_{skey}.png", sname, [t for t in table if t["source"] == sname], no_ssl, ssl)
            lines += [f"Chart: `labels_vs_ssl_{skey}.png`.", ""]
        except Exception as e:                                # the tables do not depend on the chart
            lines += [f"Chart not drawn: {e}", ""]
    with open(a.out / "curve.csv", "w", newline="", encoding="utf-8") as f:
        cols = ["source", "form", "share_pct", "labeled_pictures", "labeled_objects", "atrnet_labels", "repeats", "mean_accuracy", "lowest",
                "highest", "ssl_mean_accuracy", "no_ssl_accuracy", "repeats_above_ssl", "repeats_paired", "repeats_above_no_ssl"]
        w = csv.DictWriter(f, fieldnames=cols)
        w.writeheader()
        w.writerows(table)
    (a.out / "curve.md").write_text("\n".join(lines), encoding="utf-8")
    print(f"wrote {a.out / 'curve.md'} and curve.csv ({len(table)} rows)")


def chart(path, sname, table, no_ssl, ssl):
    import matplotlib
    matplotlib.use("Agg")
    import matplotlib.pyplot as plt
    colors = {"chips": "#0072B2", "boxes": "#D55E00", "ssl": "#009E73", "none": "#6B6B6B"}
    fig, axes = plt.subplots(1, len(LABELS), figsize=(15, 4.6), sharey=False)
    for ax, b in zip(axes, LABELS):
        for fm in study.FORMS:
            pts = sorted((int(t["labeled_pictures"]), t) for t in table if t["form"] == fm and t["atrnet_labels"] == b and t["labeled_pictures"] not in ("", None))
            if not pts:
                continue
            x = [p for p, _ in pts]
            ax.fill_between(x, [100 * t["lowest"] for _, t in pts], [100 * t["highest"] for _, t in pts], color=colors[fm], alpha=0.15, linewidth=0)
            ax.plot(x, [100 * t["mean_accuracy"] for _, t in pts], marker="o", markersize=5, linewidth=2, color=colors[fm], label=FORM_TEXT[fm])
        if ssl[b]:
            v = [100 * x for x in ssl[b].values()]
            ax.axhspan(min(v), max(v), color=colors["ssl"], alpha=0.15, linewidth=0)
            ax.axhline(sum(v) / len(v), color=colors["ssl"], linewidth=2, label="SSL (plain DINO), every picture, no labels")
        if no_ssl[b] is not None:
            ax.axhline(100 * no_ssl[b], color=colors["none"], linewidth=1.5, linestyle="--", label="no SSL (ImageNet start)")
        ax.set_xscale("log")
        ax.set_title(f"head trained on {b[:-3]} % of ATRNet-STAR labels", fontsize=11)
        ax.set_xlabel(f"labeled {sname} pictures (log scale)")
        ax.set_ylabel("ATRNet-STAR test accuracy, frozen backbone (%)")
        ax.grid(True, which="major", color="#DDDDDD", linewidth=0.6)
        for side in ("top", "right"):
            ax.spines[side].set_visible(False)
    handles, labels = axes[0].get_legend_handles_labels()
    fig.legend(handles, labels, loc="lower center", ncol=4, frameon=False, fontsize=10)
    fig.suptitle(f"Labeled training on {sname} against SSL on the same pictures (MobileNetV2; bands = lowest to highest repeat)", fontsize=12)
    fig.tight_layout(rect=(0, 0.07, 1, 0.95))
    fig.savefig(path, dpi=150)
    plt.close(fig)


if __name__ == "__main__":
    main()
