"""Paired statistics for every comparison on the tracker, from the per-chip predictions already saved.

No training. For each test (ATRNet-STAR classification, SARDet-100K chips, FAIR-CSAR chips, and the
ATRNet-STAR test restricted to chips with no near-copy in training) and each pair "method vs the row it is
measured against" (the tracker's ref, and also vs no SSL), it reports:

  gain        mean over the three repetitions of (method - reference), in points
  95 % CI     paired bootstrap over test chips: the same resampled chips score both methods, chips are
              resampled within each class (so the mean per-class metric keeps its class counts), and the
              repetition-mean gain is recomputed 1,000 times. It measures test-set luck only: the trained
              networks are held fixed, so it does not cover retraining noise.
  reps        the gain in each repetition (different labeled draw; one SSL run per repetition)
  sign test   over all budgets and repetitions (usually 9 paired fine-tunes): how many the method wins,
              with the exact two-sided sign-test p-value. This is the part that covers retraining noise.

Verdict: "clear" when the CI excludes 0 and the method wins every repetition at that budget;
"mixed" when the CI excludes 0 but the repetitions disagree; "noise" when the CI includes 0.

Run:  python PaperChecks/paired_stats.py            (after clean_atr_test.py, for the near-copy-free test)
Out:  PaperChecks/outputs/paired_stats.json and paired_stats.md
"""
import csv
import json
import math
from pathlib import Path

import numpy as np

REPO = Path(__file__).resolve().parents[1]
OUT = REPO / "PaperChecks" / "outputs"
B = 1000
SEED = 0

# test name -> (tracker data file, prediction folder, chip key column, metric, label)
TESTS = {
    "atr": ("classification", "eval_test", "relative_path", "overall", "ATRNet-STAR, all test chips"),
    "atr_clean": ("classification", "eval_test", "relative_path", "overall",
                  "ATRNet-STAR, test chips with no near-copy in training"),
    "sardet_chips": ("chips", "eval_test_clean", "idx", "per_class", "SARDet-100K chips"),
    "fair_chips": ("fair_chips", "eval_test_clean", "idx", "per_class", "FAIR-CSAR chips"),
}


def read_predictions(path, key):
    with open(path, newline="", encoding="utf-8") as f:
        rows = list(csv.DictReader(f))
    true_col = "true" if "true" in rows[0] else "true_class"
    return {r[key]: (r[true_col], int(r["correct"])) for r in rows}


def sign_test_p(wins, n):
    """Exact two-sided sign test (ties count as half a win, rounded down)."""
    k = min(wins, n - wins)
    return min(1.0, 2 * sum(math.comb(n, i) for i in range(k + 1)) / 2 ** n)


def run_test(name, keep=None):
    data_file, folder, key, metric, label = TESTS[name]
    data = json.loads((REPO / "tracker" / "data" / f"{data_file}.json").read_text(encoding="utf-8"))
    preds = {}
    for m in data["methods"]:
        for cell_key, cell in m["cells"].items():
            preds[(m["id"], cell_key)] = read_predictions(REPO / cell["run"] / folder / "predictions.csv", key)
    chips = sorted(next(iter(preds.values())))
    if keep is not None:
        chips = [c for c in chips if c in keep]
    for k, p in preds.items():
        missing = [c for c in chips if c not in p]
        if missing:
            raise SystemExit(f"ERROR: {k} lacks {len(missing)} test chips, e.g. {missing[:2]}")
    first = next(iter(preds.values()))
    classes = sorted({first[c][0] for c in chips})
    cls = np.array([classes.index(first[c][0]) for c in chips])

    # Bootstrap weights: W[b, i] = how often chip i is drawn in resample b, drawn within each class.
    rng = np.random.default_rng(SEED)
    W = np.zeros((B, len(chips)), dtype=np.float32)
    members = [np.flatnonzero(cls == c) for c in range(len(classes))]
    for idx in members:
        W[:, idx] = rng.multinomial(len(idx), np.full(len(idx), 1 / len(idx)), size=B)

    def scores(p):
        correct = np.array([p[c][1] for c in chips], dtype=np.float32)
        if metric == "overall":
            return float(100 * correct.mean()), 100 * (W @ correct) / len(chips)
        point = np.mean([correct[idx].mean() for idx in members])
        boot = np.mean([(W[:, idx] @ correct[idx]) / len(idx) for idx in members], axis=0)
        return float(100 * point), 100 * boot

    score = {k: scores(p) for k, p in preds.items()}
    base_id = next(m["id"] for m in data["methods"] if m["family"] == "base")
    meta = {m["id"]: m for m in data["methods"]}
    comparisons = []
    for m in data["methods"]:
        refs = [r for r in dict.fromkeys([m.get("ref"), base_id]) if r and r != m["id"]]
        for ref in refs:
            per_budget, all_diffs = {}, []
            for b in data["budgets"]:
                splits = [s for s in data["splits"] if (m["id"], f"{b}/{s}") in score and (ref, f"{b}/{s}") in score]
                if not splits:
                    continue
                d_point = [score[(m["id"], f"{b}/{s}")][0] - score[(ref, f"{b}/{s}")][0] for s in splits]
                d_boot = np.mean([score[(m["id"], f"{b}/{s}")][1] - score[(ref, f"{b}/{s}")][1] for s in splits], axis=0)
                lo, hi = np.percentile(d_boot, [2.5, 97.5])
                mean = float(np.mean(d_point))
                same_sign = all(d > 0 for d in d_point) or all(d < 0 for d in d_point)
                verdict = "noise" if lo <= 0 <= hi else ("clear" if same_sign else "mixed")
                per_budget[b] = {"gain": round(mean, 2), "ci": [round(float(lo), 2), round(float(hi), 2)],
                                 "reps": [round(d, 2) for d in d_point], "verdict": verdict}
                all_diffs += d_point
            if not per_budget:
                continue
            wins = sum(d > 0 for d in all_diffs)
            comparisons.append({"method": m["id"], "label": m["label"], "ssl": m["ssl"], "ref": ref,
                                "ref_label": meta[ref]["label"], "ref_is_base": ref == base_id,
                                "control": bool(m.get("control")), "budgets": per_budget,
                                "sign_test": {"wins": int(wins), "n": len(all_diffs),
                                              "p": round(sign_test_p(int(wins), len(all_diffs)), 4)}})
    return {"label": label, "metric": "overall accuracy" if metric == "overall" else "mean per-class accuracy",
            "chips": len(chips), "classes": len(classes), "smallest_class": int(min(len(i) for i in members)),
            "base": base_id, "comparisons": comparisons}


def markdown(results):
    lines = ["# Paired statistics (PaperChecks/paired_stats.py)", "",
             "Gain = method minus reference, mean of 3 repetitions, in points. CI = 95 % paired bootstrap over "
             "test chips (test-set luck only). Wins = repetitions x budgets the method beats the reference, "
             "with the exact two-sided sign-test p. Verdict at 1 % labels: clear / mixed / noise (see the script).", ""]
    for name, r in results.items():
        lines += [f"## {r['label']} ({r['metric']}, {r['chips']:,} chips, {r['classes']} classes, "
                  f"smallest class {r['smallest_class']})", "",
                  "| method | vs | 1 % gain [95 % CI] | reps | verdict | 3 % gain | 10 % gain | wins | p |",
                  "|---|---|---|---|---|---|---|---|---|"]
        for c in r["comparisons"]:
            b1 = c["budgets"].get("1pct")
            if not b1:
                continue
            g = lambda b: f"{c['budgets'][b]['gain']:+.1f} ({c['budgets'][b]['verdict']})" if b in c["budgets"] else "-"
            lines.append(f"| {c['label']} ({c['ssl']}) | {c['ref_label']} | {b1['gain']:+.1f} [{b1['ci'][0]:+.1f}, "
                         f"{b1['ci'][1]:+.1f}] | {', '.join(f'{x:+.1f}' for x in b1['reps'])} | {b1['verdict']} | "
                         f"{g('3pct')} | {g('10pct')} | {c['sign_test']['wins']}/{c['sign_test']['n']} | {c['sign_test']['p']} |")
        lines.append("")
    return "\n".join(lines)


def main():
    OUT.mkdir(parents=True, exist_ok=True)
    results = {}
    tiers = OUT / "atr_test_tiers.csv"
    for name in TESTS:
        keep = None
        if name == "atr_clean":
            if not tiers.exists():
                print("skip atr_clean: run clean_atr_test.py first")
                continue
            with open(tiers, newline="", encoding="utf-8") as f:
                keep = {r["relative_path"] for r in csv.DictReader(f) if r["tier"] != "near_copy"}
        print("test", name, "...")
        results[name] = run_test(name, keep)
    (OUT / "paired_stats.json").write_text(json.dumps(results, indent=1), encoding="utf-8")
    (OUT / "paired_stats.md").write_text(markdown(results), encoding="utf-8")
    print("wrote", OUT / "paired_stats.json", "and paired_stats.md")


if __name__ == "__main__":
    main()
