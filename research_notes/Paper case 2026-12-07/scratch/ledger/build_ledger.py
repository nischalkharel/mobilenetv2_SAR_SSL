"""Independent numbers ledger of the clean CropPlacement runs (read-only on the repo).

    python build_ledger.py <repo root>

Step 1: rebuild every fine-tuned score from the RAW run folders (eval metrics files), never from tracker/data.
Step 2: compare with tracker/data/*.json.
Step 3: read the frozen-probe CSV.
Step 4: all comparisons, statistics, predictions.
Writes ledger.json next to the notes and prints nothing but a short summary; the markdown is made by write_md.py.
"""
import csv
import json
import math
import re
import sys
from collections import defaultdict
from pathlib import Path

import numpy as np
from scipy import stats

REPO = Path(sys.argv[1])
OUT = REPO / "research_notes" / "Paper case 2026-12-07"

BUDGETS = ["1pct", "3pct", "10pct"]
SPLITS = [1, 2, 3]
POOLS = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
PLACE = {1: "random crops (plain DINO)", 2: "brightness rule", 3: "SARMAE", 4: "DINOSAR map"}
TESTS = {
    "atrnet": "ATRNet-STAR test, 40 vehicle types, overall accuracy %",
    "sardet_chips": "SARDet-100K chip test (clean chips), mean per-class accuracy %",
    "fair_chips": "FAIR-CSAR chip test (clean chips), mean per-class accuracy %",
    "detection": "SARDet-100K detection, test mAP@[.5:.95] x 100",
}


def rj(p):
    return json.loads(Path(p).read_text(encoding="utf-8"))


def r1(v):
    """JavaScript Math.round(v * 10) / 10 (half goes up), as the report pages do."""
    return math.floor(v * 10 + 0.5) / 10


def rel(p):
    return Path(p).resolve().relative_to(REPO.resolve()).as_posix()


# ------------------------------------------------------------------ step 1: raw fine-tune runs
RAW = {}          # (test, model, budget, split) -> dict(score, run, ...);  model = "base" or "<P><k>"
DUPS = []
NOT_DONE = []


def put(test, model, budget, split, rec):
    key = (test, model, budget, split)
    if key in RAW:
        DUPS.append((key, RAW[key]["run"], rec["run"]))
        if rec["started"] <= RAW[key]["started"]:
            return
    RAW[key] = rec


ATR_RE = re.compile(r"^(?P<stamp>\d{8}-\d{6})_(?:(?:XA_cp_S|XF_cp_F|XI_cp_V)(?P<k>[1-4])_(?:sardetssl|fairssl|atrssl)|(?P<base>XN_imagenet))"
                    r"_mobilenetv2(?:_labeled_set_(?P<b>1pct|10pct))?(?:_split(?P<s>[23]))?_seed0$")
for folder in sorted((REPO / "SARDet_to_ATR" / "outputs" / "finetune").iterdir()):
    m = ATR_RE.match(folder.name)
    if not m:
        continue
    model = "base" if m["base"] else {"XA": "S", "XF": "F", "XI": "V"}[folder.name.split("_")[1]] + m["k"]
    budget, split = m["b"] or "3pct", int(m["s"] or 1)
    info = rj(folder / "run_info.json")
    mp = folder / "eval_test" / "metrics.json"
    if info.get("status") != "completed" or not mp.exists():
        NOT_DONE.append(rel(folder))
        continue
    met = rj(mp)
    man = rj(folder / "manifests.json")
    cfg = rj(folder / "config.json")
    put("atrnet", model, budget, split, dict(
        page=round(100 * met["overall_accuracy"], 2),
        score=100 * met["overall_accuracy"], second=100 * met["mean_per_class_accuracy"], second_name="mean per-class accuracy %",
        run=rel(folder), started=info.get("started"), best_epoch=info.get("best_epoch"), n_test=met.get("num_images"),
        gpu=(info.get("environment") or {}).get("gpu"), commit=(info.get("git") or {}).get("commit", "")[:7],
        torch=(info.get("environment") or {}).get("torch"),
        backbone=((info.get("initialization") or {}).get("file") or "imagenet"),
        backbone_sha=(info.get("initialization") or {}).get("sha256"),
        ssl_split=((info.get("initialization") or {}).get("ssl_record") or {}).get("split"),
        train_hash=man["train"]["used_content_hash"], val_hash=man["val"]["used_content_hash"], n_train=man["train"]["num_images"],
        test_hash=met.get("manifest_content_hash"),
        settings={"data": {k: v for k, v in cfg["data"].items()}, "train": {k: v for k, v in cfg["train"].items() if k != "_note"}},
    ))


def chip_runs(test, root, tag):
    rx = re.compile(r"^(?P<stamp>\d{8}-\d{6})_" + tag + r"_(?:cp_(?P<p>[SFV])(?P<k>[1-4])|(?P<base>imagenet))_mobilenetv2_(?P<b>\d+pct)_split(?P<s>[123])_seed0$")
    for folder in sorted(root.iterdir()):
        m = rx.match(folder.name)
        if not m:
            continue
        model = "base" if m["base"] else m["p"] + m["k"]
        info = rj(folder / "run_info.json")
        pc, pt = folder / "eval_test_clean" / "metrics.json", folder / "eval_test" / "metrics.json"
        if info.get("status") != "completed" or not pc.exists() or not pt.exists():
            NOT_DONE.append(rel(folder))
            continue
        mc, mt = rj(pc), rj(pt)
        man = rj(folder / "manifests.json")
        cfg = rj(folder / "config.json")
        init = info.get("initialization") or {}
        put(test, model, m["b"], int(m["s"]), dict(
            page=round(100 * mc["mean_per_class_accuracy"], 2),
            score=100 * mc["mean_per_class_accuracy"], second=100 * mc["overall_accuracy"], second_name="overall accuracy % (clean chips)",
            full_test_mean_class=100 * mt["mean_per_class_accuracy"],
            run=rel(folder), started=info.get("started"), best_epoch=info.get("best_epoch"), n_test=mc.get("num_chips"),
            gpu=(info.get("environment") or {}).get("gpu"), commit=(info.get("git") or {}).get("commit", "")[:7],
            torch=(info.get("environment") or {}).get("torch"),
            backbone=init.get("file") or "imagenet", backbone_sha=init.get("sha256"),
            ssl_split=(init.get("ssl_record") or {}).get("split", init.get("split")),
            train_hash=man["train"]["used_content_hash"], val_hash=man["select"]["used_content_hash"], n_train=man["train"]["chips"],
            test_hash=mc.get("chips_content_hash"),
            per_source={k: v for k, v in (mc.get("per_source_accuracy") or {}).items()},
            per_source_n=mc.get("per_source_count"),
            per_source_full={k: v for k, v in (mt.get("per_source_accuracy") or {}).items()},
            per_source_n_full=mt.get("per_source_count"),
            settings={"data": {k: v for k, v in cfg["data"].items()}, "train": cfg["train"], "chip_rule": cfg.get("chip_rule")},
        ))


chip_runs("sardet_chips", REPO / "SARDet_chips" / "outputs" / "finetune", "S1")
chip_runs("fair_chips", REPO / "FAIR_chips" / "outputs" / "finetune", "F1")


def det_runs(root, rx):
    for folder in sorted(root.iterdir()):
        m = rx.match(folder.name)
        if not m:
            continue
        gd = m.groupdict()
        model = "base" if gd.get("p") is None else gd["p"] + gd["k"]
        info = rj(folder / "run_info.json")
        mp = folder / "eval_best_test" / "metrics.json"
        if info.get("status") != "completed" or not mp.exists() or info.get("protocol_deviation"):
            NOT_DONE.append(rel(folder))
            continue
        met = rj(mp)
        cfg = rj(folder / "config.json")
        bb = info.get("backbone") or {}
        fm = (info.get("final_metrics") or {}).get("best_test") or {}
        put("detection", model, m["b"], int(m["s"]), dict(
            page=100 * round(met["map"], 4),
            score=100 * met["map"], second=100 * met["map50"], second_name="mAP50 x 100",
            map_small=100 * met["map_small"], map_medium=100 * met["map_medium"], map_large=100 * met["map_large"],
            run_info_best_test_map=100 * fm["map"] if "map" in fm else None,
            run=rel(folder), started=info.get("started"), best_epoch=info.get("best_epoch"),
            gpu=(info.get("environment") or {}).get("gpu"), commit=(info.get("git") or {}).get("commit", "")[:7],
            torch=(info.get("environment") or {}).get("torch"),
            backbone=bb.get("file") or "imagenet", backbone_sha=bb.get("file_sha256") or bb.get("sha256"), ssl_split=bb.get("split"),
            train_hash=json.dumps((info.get("audit") or {}).get("manifest_sha256"), sort_keys=True), val_hash=None,
            n_train=info.get("n_train_images"), test_hash=None,
            settings={"shared": {k: v for k, v in cfg["shared_finetune_config"].items() if not k.startswith("_")},
                      "epochs": cfg.get("epochs"), "lr": cfg.get("lr"), "seed": cfg.get("seed"),
                      "head_fingerprint": info.get("head_fingerprint_sha256"), "parameters": info.get("parameters"),
                      "precision": info.get("precision")},
        ))


det_runs(REPO / "CropPlacement" / "outputs" / "finetune",
         re.compile(r"^\d{8}-\d{6}_(?P<p>[SFV])(?P<k>[1-4])_[a-z_]+_mobilenetv2_(?P<b>\d+pct)_split(?P<s>[123])_seed0$"))
det_runs(REPO / "SARDet" / "baseline_SARDet" / "outputs" / "finetune",
         re.compile(r"^\d{8}-\d{6}_baseline_imagenet_(?P<b>\d+pct)_split(?P<s>[123])_seed0$"))

# ------------------------------------------------------------------ settings equal to the no-SSL reference?
SETTINGS_CHECK = []
for (test, model, budget, split), rec in sorted(RAW.items()):
    if model == "base":
        continue
    base = RAW.get((test, "base", budget, split))
    if base is None:
        SETTINGS_CHECK.append(dict(test=test, model=model, budget=budget, split=split, problem="no reference run"))
        continue
    prob = []
    if json.dumps(rec["settings"], sort_keys=True) != json.dumps(base["settings"], sort_keys=True):
        prob.append("fine-tune settings differ")
    if rec["train_hash"] != base["train_hash"]:
        prob.append("training images hash differs")
    if rec.get("val_hash") != base.get("val_hash"):
        prob.append("validation images hash differs")
    if rec.get("test_hash") != base.get("test_hash"):
        prob.append("test images hash differs")
    if rec["n_train"] != base["n_train"]:
        prob.append("number of training images differs")
    if rec["gpu"] != base["gpu"]:
        prob.append(f"GPU differs ({rec['gpu']} vs {base['gpu']})")
    if rec["torch"] != base["torch"]:
        prob.append("torch version differs")
    if rec.get("ssl_split") not in (None, split):
        prob.append(f"SSL model of repeat {rec.get('ssl_split')} used for split {split}")
    if prob:
        SETTINGS_CHECK.append(dict(test=test, model=model, budget=budget, split=split, problem="; ".join(prob), run=rec["run"]))

REFERENCE_RUNS = {t: {f"{b}/{s}": dict(run=RAW[(t, "base", b, s)]["run"], commit=RAW[(t, "base", b, s)]["commit"], started=RAW[(t, "base", b, s)]["started"],
                                       settings=RAW[(t, "base", b, s)]["settings"] if (b, s) == ("1pct", 1) else "same keys, see 1pct/1")
                      for b in BUDGETS for s in SPLITS if (t, "base", b, s) in RAW} for t in TESTS}
SSL_COMMITS = {t: sorted({r["commit"] for (tt, m, _, _), r in RAW.items() if tt == t and m != "base"}) for t in TESTS}
BASE_COMMITS = {t: sorted({r["commit"] for (tt, m, _, _), r in RAW.items() if tt == t and m == "base"}) for t in TESTS}

# does every fine-tune of one SSL model load the same backbone file across tests / label amounts?
BACKBONES = defaultdict(set)
for (test, model, budget, split), rec in RAW.items():
    if model != "base":
        BACKBONES[(model, split)].add(rec.get("backbone_sha") or Path(str(rec["backbone"])).parent.name)
BACKBONE_PROBLEMS = {f"{m}/split{s}": sorted(v) for (m, s), v in BACKBONES.items() if len(v) != 1}

# ------------------------------------------------------------------ step 2: tracker comparison
TRACK = {"atrnet": ("classification", "x", "x_cp_base", "acc", 1.0), "sardet_chips": ("chips", "c", "c_base", "acc", 1.0),
         "fair_chips": ("fair_chips", "f", "f_base", "acc", 1.0), "detection": ("detection", "d", "d_base", "map", 100.0)}
MISMATCH, TRACK_MISSING, RAW_MISSING, RUN_DIFF = [], [], [], []
TRACKED = {}
n_compared = 0
for test, (fname, pre, base_id, field, mult) in TRACK.items():
    data = rj(REPO / "tracker" / "data" / f"{fname}.json")
    ids = {base_id: "base"}
    ids.update({f"{pre}_cp_{p}{k}": f"{p}{k}" for p in POOLS for k in PLACE})
    for meth in data["methods"]:
        if meth["id"] not in ids:
            continue
        model = ids[meth["id"]]
        for cell_key, cell in meth["cells"].items():
            b, s = cell_key.split("/")
            v = cell.get(field)
            if v is None:
                continue
            v *= mult
            TRACKED[(test, model, b, int(s))] = v
            raw = RAW.get((test, model, b, int(s)))
            if raw is None:
                RAW_MISSING.append(dict(test=test, model=model, cell=cell_key, tracker=v, tracker_run=cell.get("run")))
                continue
            n_compared += 1
            if abs(raw["score"] - v) > 0.05:
                MISMATCH.append(dict(test=test, model=model, cell=cell_key, raw=raw["score"], tracker=v, raw_run=raw["run"], tracker_run=cell.get("run")))
            if cell.get("run") and Path(cell["run"]).name != Path(raw["run"]).name:
                RUN_DIFF.append(dict(test=test, model=model, cell=cell_key, raw_run=raw["run"], tracker_run=cell.get("run")))
for key in RAW:
    if key not in TRACKED:
        TRACK_MISSING.append(dict(zip(("test", "model", "budget", "split"), key)))
MAX_ABS_DIFF = max((abs(RAW[k]["score"] - v) for k, v in TRACKED.items() if k in RAW), default=None)

# ------------------------------------------------------------------ step 3: frozen probe
FROZEN = {}
with open(REPO / "CropPlacement" / "outputs" / "frozen_probe" / "frozen_probe.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        model = "base" if row["model"] == "imagenet" else row["model"].replace("cp_", "")
        prim = "test_accuracy" if row["test"] == "atrnet" else "test_mean_per_class_accuracy"
        sec = "test_mean_per_class_accuracy" if row["test"] == "atrnet" else "test_accuracy"
        key = (row["test"], model, row["budget"], int(row["split"]))
        assert key not in FROZEN, key
        FROZEN[key] = dict(score=100 * float(row[prim]), second=100 * float(row[sec]), chosen_l2=row["chosen_l2"], n_train=int(row["n_train"]),
                           n_test=int(row["n_test"]), backbone_sha=row["backbone_sha256"])

# frozen probe loads the same SSL model as the fine-tunes?
FROZEN_BACKBONE_PROBLEMS = []
for (test, model, budget, split), fr in FROZEN.items():
    if model == "base":
        continue
    ft = RAW.get((test, model, budget, split))
    if ft and ft.get("backbone_sha") and ft["backbone_sha"] != fr["backbone_sha"]:
        FROZEN_BACKBONE_PROBLEMS.append(f"{test} {model} {budget} split {split}")
    if ft and ft["n_train"] != fr["n_train"]:
        FROZEN_BACKBONE_PROBLEMS.append(f"n_train differs: {test} {model} {budget} split {split}: fine-tune {ft['n_train']} vs frozen {fr['n_train']}")

# ------------------------------------------------------------------ step 4: scores and comparisons
# Fine-tuned comparisons use the per-run score as the pages hold it (2 decimals; detection: mAP to 4 decimals x 100), so that
# rounded means, printed changes and x/3 reproduce the pages exactly. The unrounded raw values are kept in EXACT for a cross-check.
SCORES = {"fine-tuned": {k: v["page"] for k, v in RAW.items()}, "frozen probe": {k: v["score"] for k, v in FROZEN.items()}}
EXACT = {"fine-tuned": {k: v["score"] for k, v in RAW.items()}, "frozen probe": {k: v["score"] for k, v in FROZEN.items()}}


def mean3(v):
    return (v[0] + v[1] + v[2]) / 3      # same order of operations as the pages' mean()


def three(mode, test, model, budget):
    v = [SCORES[mode].get((test, model, budget, s)) for s in SPLITS]
    return None if any(x is None for x in v) else v


def name(model):
    return "no SSL (ImageNet start)" if model == "base" else f"SSL on {POOLS[model[0]]}, {PLACE[int(model[1])]}"


def sign_p(up, n):
    """exact two-sided sign test (binomial, p = 0.5); ties do not occur in unrounded scores"""
    return float(stats.binomtest(up, n, 0.5).pvalue) if n else None


def compare(mode, test, a, r, budget):
    A, R = three(mode, test, a, budget), three(mode, test, r, budget)
    if A is None or R is None:
        return None
    d = [x - y for x, y in zip(A, R)]
    am, rm = r1(mean3(A)), r1(mean3(R))
    Ae, Re = [EXACT[mode][(test, a, budget, s)] for s in SPLITS], [EXACT[mode][(test, r, budget, s)] for s in SPLITS]
    sd = float(np.std(d, ddof=1))
    t = float(np.mean(d) / (sd / math.sqrt(3))) if sd > 0 else None
    return dict(
        mode=mode, test=test, budget=budget, first=a, second=r, first_name=name(a), second_name=name(r),
        pool=(a[0] if a != "base" else None), placement=(PLACE[int(a[1])] if a != "base" else None),
        first_splits=[round(x, 3) for x in A], second_splits=[round(x, 3) for x in R],
        first_mean=round(float(np.mean(A)), 3), second_mean=round(float(np.mean(R)), 3),
        first_mean_rounded=am, second_mean_rounded=rm, diff_of_rounded_means=r1(am - rm),
        mean_paired_diff=round(float(np.mean(d)), 3), paired_diffs=[round(x, 3) for x in d],
        min_paired_diff=round(min(d), 3), max_paired_diff=round(max(d), 3),
        higher_in=sum(x > 0 for x in d), n=3,
        first_range=round(max(A) - min(A), 3), second_range=round(max(R) - min(R), 3),
        exact_first_mean_rounded=r1(mean3(Ae)), exact_second_mean_rounded=r1(mean3(Re)), exact_higher_in=sum(x > y for x, y in zip(Ae, Re)),
        sd_paired_diff=round(sd, 3), paired_t=None if t is None else round(t, 2),
        paired_t_p_two_sided=None if t is None else round(float(2 * stats.t.sf(abs(t), 2)), 4),
    )


MODES = {"fine-tuned": ["atrnet", "sardet_chips", "fair_chips", "detection"], "frozen probe": ["atrnet", "sardet_chips", "fair_chips"]}
COMPS = []       # finder vs random crops, random crops vs no SSL, finder vs no SSL, brightness vs other finders
for mode, tests in MODES.items():
    for test in tests:
        for pool in POOLS:
            for b in BUDGETS:
                for a, r, kind in ([(f"{pool}{k}", f"{pool}1", "finder vs random crops") for k in (2, 3, 4)]
                                   + [(f"{pool}1", "base", "random crops vs no SSL")]
                                   + [(f"{pool}{k}", "base", "finder vs no SSL") for k in (2, 3, 4)]
                                   + [(f"{pool}2", f"{pool}{k}", "brightness rule vs other finder") for k in (3, 4)]):
                    c = compare(mode, test, a, r, b)
                    if c:
                        c["kind"] = kind
                        COMPS.append(c)

# ---- repeat noise of a paired difference: pooled SD of the paired differences of the finder-vs-random comparisons, per mode x test x label amount
NOISE = {}
for mode, tests in MODES.items():
    for test in tests:
        for b in BUDGETS:
            cs = [c for c in COMPS if c["mode"] == mode and c["test"] == test and c["budget"] == b and c["kind"] == "finder vs random crops"]
            if cs:
                NOISE[f"{mode}|{test}|{b}"] = dict(pooled_sd_of_a_paired_diff=round(math.sqrt(float(np.mean([c["sd_paired_diff"] ** 2 for c in cs]))), 3),
                                                   comparisons=len(cs), nominal_df=2 * len(cs),
                                                   median_range_of_random_crop_scores=round(float(np.median([c["second_range"] for c in cs])), 3))
for c in COMPS:
    nz = NOISE.get(f"{c['mode']}|{c['test']}|{c['budget']}")
    c["noise_sd"] = nz["pooled_sd_of_a_paired_diff"] if nz else None
    if nz:
        nsd = nz["pooled_sd_of_a_paired_diff"]
        lo = min(abs(x) for x in c["paired_diffs"])
        same = c["higher_in"] in (0, 3)
        z = abs(c["mean_paired_diff"]) / (nsd / math.sqrt(3)) if nsd > 0 else float("inf")
        c["mean_diff_over_pooled_se"] = round(z, 2)
        c["smallest_abs_paired_diff"] = round(lo, 3)
        c["smallest_diff_exceeds_reference_range"] = bool(same and lo > c["second_range"])
        # tiers, fixed before looking at which comparisons land where:
        #   solid  = same sign in 3/3 and the smallest paired difference is at least 2 pooled SDs of a paired difference
        #   likely = same sign in 3/3 and the mean paired difference is at least 3 pooled standard errors
        #   noise  = everything else
        c["tier"] = "solid" if (same and lo >= 2 * nsd) else "likely" if (same and z >= 3) else "noise"

# ---- pooled sign counts
POOLED = []
for mode, tests in MODES.items():
    for test in tests:
        for kind_first, second_of in ([(k, lambda p: f"{p}1") for k in (2, 3, 4)] + [(1, lambda p: "base")]):
            per_pool = {}
            for pool in POOLS:
                cs = [compare(mode, test, f"{pool}{kind_first}", second_of(pool), b) for b in BUDGETS]
                if any(c is None for c in cs):
                    continue
                d = np.array([c["paired_diffs"] for c in cs])            # label amounts x repeats
                per_repeat = d.mean(axis=0)                                # one number per SSL model pair (independent unit)
                per_pool[pool] = per_repeat
                POOLED.append(dict(
                    mode=mode, test=test, pool=pool, first=PLACE[kind_first], second="random crops (plain DINO)" if kind_first != 1 else "no SSL (ImageNet start)",
                    scope="one SSL pool, 3 label amounts x 3 repeats = 9 pairs (NOT independent: the 3 label amounts reuse the same 3 pairs of SSL models)",
                    pairs_up=int((d > 0).sum()), pairs=int(d.size), sign_p_if_independent=round(sign_p(int((d > 0).sum()), int(d.size)), 4),
                    independent_units_up=int((per_repeat > 0).sum()), independent_units=3,
                    sign_p_independent_units=round(sign_p(int((per_repeat > 0).sum()), 3), 4),
                    mean_diff_per_repeat_over_label_amounts=[round(float(x), 3) for x in per_repeat],
                    mean_diff=round(float(d.mean()), 3), min_pair=round(float(d.min()), 3), max_pair=round(float(d.max()), 3)))
            scene = [p for p in ("S", "F") if p in per_pool]
            if len(scene) == 2:
                allu = np.concatenate([per_pool[p] for p in scene])
                POOLED.append(dict(
                    mode=mode, test=test, pool="S+F", first=PLACE[kind_first], second="random crops (plain DINO)" if kind_first != 1 else "no SSL (ImageNet start)",
                    scope="both scene pools, 6 pairs of SSL models (independent SSL runs; label splits and test set are shared, differences averaged over the 3 label amounts)",
                    independent_units_up=int((allu > 0).sum()), independent_units=6, sign_p_independent_units=round(sign_p(int((allu > 0).sum()), 6), 4),
                    mean_diff_per_repeat_over_label_amounts=[round(float(x), 3) for x in allu], mean_diff=round(float(allu.mean()), 3),
                    min_pair=round(float(allu.min()), 3), max_pair=round(float(allu.max()), 3),
                    t_p_two_sided_6_units=round(float(stats.ttest_1samp(allu, 0).pvalue), 5)))

# ---- how many 3/3 and 0/3 would chance alone give among the finder-vs-random comparisons?
fv = [c for c in COMPS if c["kind"] == "finder vs random crops"]
CHANCE = dict(comparisons=len(fv), up_3_of_3=sum(c["higher_in"] == 3 for c in fv), down_0_of_3=sum(c["higher_in"] == 0 for c in fv),
              expected_each_by_chance=round(len(fv) / 8, 1),
              by_test_mode={f"{m}|{t}": dict(n=len(x), up3=sum(c["higher_in"] == 3 for c in x), down3=sum(c["higher_in"] == 0 for c in x), expected_each=round(len(x) / 8, 1))
                            for m, ts in MODES.items() for t in ts for x in [[c for c in fv if c["mode"] == m and c["test"] == t]]})

# ------------------------------------------------------------------ are the label sets nested? (pooling across label amounts)
NESTED = {}
try:
    def ids(folder, fname):
        with open(REPO / folder / "manifests" / fname, newline="", encoding="utf-8") as f:
            return {r["relative_path"] for r in csv.DictReader(f)}
    r1p = RAW[("atrnet", "S1", "1pct", 1)]["run"]; r3p = RAW[("atrnet", "S1", "3pct", 1)]["run"]; r10 = RAW[("atrnet", "S1", "10pct", 1)]["run"]
    a, b, c = ids(r1p, "labeled_set_1pct.csv"), ids(r3p, "labeled_set.csv"), ids(r10, "labeled_set_10pct.csv")
    NESTED["atrnet split 1"] = dict(n_1pct=len(a), n_3pct=len(b), n_10pct=len(c), share_of_1pct_inside_3pct=round(len(a & b) / len(a), 4),
                                    share_of_3pct_inside_10pct=round(len(b & c) / len(b), 4))
except Exception as e:  # noqa: BLE001
    NESTED["error"] = repr(e)

# ------------------------------------------------------------------ predictions
PRED = {}


def say(c):
    return (f"{c['first_name']} {c['first_mean_rounded']:.1f} vs {c['second_name']} {c['second_mean_rounded']:.1f}; difference of the rounded means "
            f"{c['diff_of_rounded_means']:+.1f}; per repeat {', '.join(f'{x:+.2f}' for x in c['paired_diffs'])}; higher in {c['higher_in']}/3")


p1 = compare("fine-tuned", "atrnet", "V2", "V1", "1pct")
PRED["P1"] = dict(text="SSL on ATRNet-STAR, ATRNet-STAR test, 1 % labels (fine-tuned): brightness rule minus random crops smaller than +1.8 points.",
                  holds=bool(p1["diff_of_rounded_means"] < 1.8), result=say(p1), comparison=p1)
PRED["P1b"] = dict(text="Same setting: the gain falls between +1.8 and +2.8.", holds=bool(1.8 <= p1["diff_of_rounded_means"] <= 2.8), result=say(p1))
p2 = compare("fine-tuned", "atrnet", "V4", "V1", "1pct")
PRED["P2"] = dict(text="Same setting with the DINOSAR map: smaller than +2.5 points.", holds=bool(p2["diff_of_rounded_means"] < 2.5), result=say(p2), comparison=p2)
p3 = compare("fine-tuned", "atrnet", "V3", "V1", "1pct")
PRED["P3"] = dict(text="Same setting with SARMAE: between -1.0 and +1.0 points.", holds=bool(-1.0 <= p3["diff_of_rounded_means"] <= 1.0), result=say(p3), comparison=p3)
p4 = compare("fine-tuned", "detection", "S2", "S1", "1pct")
PRED["P4"] = dict(text="SARDet-100K detection, SSL on SARDet-100K, 1 % labels: brightness rule at least as high as random crops (difference 0 or more).",
                  holds=bool(p4["diff_of_rounded_means"] >= 0), result=say(p4), comparison=p4)
# the frozen-probe version of P1-P3 (NOT what the predictions were written for; extra information only)
PRED["P1_P2_P3_frozen_extra"] = {k: say(compare("frozen probe", "atrnet", m, "V1", "1pct")) for k, m in (("brightness rule", "V2"), ("DINOSAR map", "V4"), ("SARMAE", "V3"))}
# the "results already known" quoted in the predictions file
PRED["known_when_written"] = {f"{POOLS[p]} / {PLACE[k]}": say(compare("fine-tuned", "atrnet", f"{p}{k}", f"{p}1", "1pct")) for p in "SF" for k in (2, 3, 4)}

BIG, SMALL = ["HRSID", "Shipdataset", "MSAR", "SSDD"], ["SADD", "SAR-AIRcraft", "SIVED", "OGSOD"]


def group_acc(model, split, names, full=False, page=False):
    rec = RAW[("sardet_chips", model, "1pct", split)]
    acc, n = (rec["per_source_full"], rec["per_source_n_full"]) if full else (rec["per_source"], rec["per_source_n"])
    tot = sum(n[k] for k in names)
    if page:      # the page pools the per-source accuracies after rounding them to 1 decimal (tracker/collect.py)
        return sum(round(100 * acc[k], 1) * n[k] for k in names) / tot, tot
    return 100 * sum(acc[k] * n[k] for k in names) / tot, tot


def p5(full, page=False):
    out = {}
    for label, names in (("big-drop sources", BIG), ("small-drop sources", SMALL)):
        A = [group_acc("S2", s, names, full, page)[0] for s in SPLITS]
        R = [group_acc("S1", s, names, full, page)[0] for s in SPLITS]
        d = [x - y for x, y in zip(A, R)]
        am, rm = r1(mean3(A)), r1(mean3(R))
        out[label] = dict(sources=names, chips=group_acc("S2", 1, names, full)[1], brightness_splits=[round(x, 3) for x in A], random_splits=[round(x, 3) for x in R],
                          brightness_mean_rounded=am, random_mean_rounded=rm, diff_of_rounded_means=r1(am - rm), mean_paired_diff=round(float(np.mean(d)), 3),
                          paired_diffs=[round(x, 3) for x in d], higher_in=sum(x > 0 for x in d))
    out["holds"] = bool(out["big-drop sources"]["diff_of_rounded_means"] > out["small-drop sources"]["diff_of_rounded_means"])
    out["holds_on_unrounded_means"] = bool(out["big-drop sources"]["mean_paired_diff"] > out["small-drop sources"]["mean_paired_diff"])
    gap = [a - b for a, b in zip(out["big-drop sources"]["paired_diffs"], out["small-drop sources"]["paired_diffs"])]
    out["gain_big_minus_gain_small_per_repeat"] = [round(x, 3) for x in gap]
    return out


PRED["P5"] = dict(text="SARDet-100K chip test, SSL on SARDet-100K, 1 % labels (fine-tuned): the brightness-rule gain over random crops is larger on chips of the big-drop sources "
                       "(HRSID, Shipdataset, MSAR, SSDD pooled) than on chips of the small-drop sources (SADD, SAR-AIRcraft, SIVED, OGSOD pooled). Score = share of the group's chips classified right.",
                  clean_test_chips=p5(False), full_test_chips=p5(True), clean_test_chips_page_style=p5(False, True))
PRED["P5"]["holds"] = PRED["P5"]["clean_test_chips"]["holds"]

LOOKS = defaultdict(dict)
with open(REPO / "CropPlacement" / "outputs" / "analysis" / "looks_per_model.csv", newline="", encoding="utf-8") as f:
    for row in csv.DictReader(f):
        LOOKS[(row["test"], row["pool"], int(row["finder"]))][int(row["split"])] = row


def look(test, pool, k, col):
    return [float(LOOKS[(test, pool, k)][s][col]) for s in SPLITS]


def looks_cmp(test, pool, k, col):
    A, R = look(test, pool, k, col), look(test, pool, 1, col)
    return dict(first=A, second=R, first_mean=round(float(np.mean(A)), 3), second_mean=round(float(np.mean(R)), 3),
                first_mean_rounded=r1(float(np.mean(A))), second_mean_rounded=r1(float(np.mean(R))),
                paired_diffs=[round(a - r, 3) for a, r in zip(A, R)], higher_in=sum(a > r for a, r in zip(A, R)))


a6 = looks_cmp("sardet", "S", 2, "mass_in_boxes_pct")
PRED["P6a"] = dict(text="SSL on SARDet-100K, SARDet-100K test scenes, frozen models: the brightness-rule model puts a larger share of its response inside the labeled boxes than the random-crop model, in 3 of 3 repeats.",
                   holds=bool(a6["higher_in"] == 3), result=a6)
b6 = looks_cmp("sardet", "S", 2, "object_vs_empty_pct")
PRED["P6b"] = dict(text="Same models: telling a crop with an object from an empty crop from frozen features works at least as well for the brightness-rule model as for the random-crop model (mean of 3 repeats).",
                   holds=bool(b6["first_mean_rounded"] >= b6["second_mean_rounded"]), holds_on_unrounded_means=bool(b6["first_mean"] >= b6["second_mean"]), result=b6)
PRED["P6_open_question"] = dict(text="Object vs empty but BRIGHT patch (no prediction).", result=looks_cmp("sardet", "S", 2, "object_vs_bright_empty_pct"))
LOOKS_ALL = {f"{t}|{p}|{PLACE[k]}|{col}": looks_cmp(t, p, k, col) for t in ("sardet", "fair", "atrnet") for p in POOLS for k in (2, 3, 4)
             for col in (("mass_in_boxes_pct", "peak_in_box_pct") if t == "atrnet" else ("mass_in_boxes_pct", "peak_in_box_pct", "object_vs_empty_pct", "object_vs_bright_empty_pct"))}
LOOKS_REF = {f"{t}|{col}": float(LOOKS[(t, "-", 0)][0][col]) for t in ("sardet", "fair", "atrnet") for col in ("mass_in_boxes_pct", "box_area_pct", "peak_in_box_pct")}
LOOKS_RANDOM = {f"{t}|{p}|{col}": dict(splits=look(t, p, 1, col), mean=round(float(np.mean(look(t, p, 1, col))), 3)) for t in ("sardet", "fair", "atrnet") for p in POOLS
                for col in ("mass_in_boxes_pct", "peak_in_box_pct")}

# ------------------------------------------------------------------ what the training crops show (headline claim check)
CROPS = {}
for pool_file, rows in (("atrnet", ("V1_dino_atrnet", "V2_brightness_atrnet", "V3_sarmae_atrnet", "V4_dinosar_atrnet")),
                        ("sardet", ("S1_dino_sardet", "S2_brightness_sardet", "S3_sarmae_sardet", "S4_dinosar_sardet")),
                        ("fair_tiles", ("F1_dino_fair_tiles", "F2_brightness_fair_tiles", "F3_sarmae_fair_tiles", "F4_dinosar_fair_tiles"))):
    d = rj(REPO / "CropPlacement" / "outputs" / "measure" / f"{pool_file}.json")
    al = d["summary"]["all"]
    CROPS[pool_file] = dict(pictures=al["pictures"], pictures_without_labeled_object=al["pictures_without_labeled_object"],
                            small_crops={PLACE[i + 1]: {k: round(100 * v, 2) for k, v in al["crops"][r]["local"]["share"].items()} for i, r in enumerate(rows)},
                            large_crops={PLACE[i + 1]: {k: round(100 * v, 2) for k, v in al["crops"][r]["global"]["share"].items()} for i, r in enumerate(rows)})

# ------------------------------------------------------------------ all per-split scores, table form
TABLE = []
for mode, tests in MODES.items():
    for test in tests:
        for model in ["base"] + [f"{p}{k}" for p in POOLS for k in PLACE]:
            for b in BUDGETS:
                v = three(mode, test, model, b)
                if v is None:
                    continue
                src = [RAW[(test, model, b, s)]["run"] for s in SPLITS] if mode == "fine-tuned" else "CropPlacement/outputs/frozen_probe/frozen_probe.csv"
                TABLE.append(dict(mode=mode, test=test, model=model, name=name(model), budget=b, splits=[round(x, 3) for x in v], mean=round(float(np.mean(v)), 3),
                                  exact_splits=[round(EXACT[mode][(test, model, b, s)], 4) for s in SPLITS],
                                  mean_rounded=r1(mean3(v)), exact_mean_rounded=r1(mean3([EXACT[mode][(test, model, b, s)] for s in SPLITS])), min=round(min(v), 3), max=round(max(v), 3), range=round(max(v) - min(v), 3), source=src))

MISSING = [dict(mode=mode, test=test, model=f"{p}{k}", budget=b) for mode, tests in MODES.items() for test in tests for p in POOLS for k in PLACE for b in BUDGETS
           if three(mode, test, f"{p}{k}", b) is None]

ROUNDING = dict(
    means_where_exact_raw_rounds_differently=[f"{s['mode']} | {s['test']} | {s['name']} | {s['budget']}: per-run scores to 2 decimals give {s['mean_rounded']:.1f}, unrounded raw gives {s['exact_mean_rounded']:.1f}"
                                              for s in TABLE if s["mean_rounded"] != s["exact_mean_rounded"]],
    comparisons_where_x_of_3_differs=[f"{c['mode']} | {c['test']} | {c['first_name']} vs {c['second_name']} | {c['budget']}: {c['higher_in']}/3 with 2-decimal scores, {c['exact_higher_in']}/3 with unrounded"
                                      for c in COMPS if c["higher_in"] != c["exact_higher_in"]])

ledger = dict(
    made_by="research_notes/Paper case 2026-12-07/scratch/ledger/build_ledger.py",
    units=TESTS, conventions="score = mean of 3 repeats rounded to 1 decimal (half up, as the pages); printed change = difference of the two rounded means; x/3 = repeats (same split) in which the first score is higher",
    raw_runs_read=len(RAW), raw_runs_by_test={t: sum(1 for k in RAW if k[0] == t) for t in TESTS}, duplicates=[dict(key=list(k), kept_or_dropped=[a, b]) for k, a, b in DUPS],
    not_completed=NOT_DONE,
    tracker_check=dict(cells_compared=n_compared, max_abs_difference=MAX_ABS_DIFF, mismatches_above_0_05=MISMATCH, in_tracker_not_in_raw=RAW_MISSING,
                       in_raw_not_in_tracker=TRACK_MISSING, different_run_folder=RUN_DIFF),
    reference_runs=REFERENCE_RUNS, reference_commits=BASE_COMMITS, ssl_row_commits=SSL_COMMITS, settings_problems=SETTINGS_CHECK,
    backbone_problems=BACKBONE_PROBLEMS, frozen_vs_finetune_backbone_problems=FROZEN_BACKBONE_PROBLEMS,
    frozen_rows=len(FROZEN), missing_combinations=MISSING, label_sets_nested=NESTED,
    rounding=ROUNDING, scores=TABLE, comparisons=COMPS, noise=NOISE, pooled=POOLED, chance=CHANCE, predictions=PRED,
    looks=dict(reference=LOOKS_REF, random=LOOKS_RANDOM, finder_vs_random=LOOKS_ALL), crops=CROPS,
    raw_secondary={f"{t}|{m}|{b}|{s}": dict(run=r["run"], primary=round(r["score"], 4), secondary=round(r["second"], 4), secondary_name=r["second_name"], best_epoch=r["best_epoch"])
                   for (t, m, b, s), r in sorted(RAW.items())},
)
(OUT / "ledger.json").write_text(json.dumps(ledger, indent=1), encoding="utf-8")
print("raw runs", len(RAW), ledger["raw_runs_by_test"], "dups", len(DUPS), "not done", len(NOT_DONE))
print("tracker cells compared", n_compared, "max abs diff", MAX_ABS_DIFF, "mismatches", len(MISMATCH), "raw missing", len(RAW_MISSING), "tracker missing", len(TRACK_MISSING), "run diff", len(RUN_DIFF))
print("settings problems", len(SETTINGS_CHECK), "backbone problems", BACKBONE_PROBLEMS, "frozen backbone problems", len(FROZEN_BACKBONE_PROBLEMS))
print("frozen rows", len(FROZEN), "missing", len(MISSING), "comparisons", len(COMPS))
print("nested", NESTED)
print("commits base", BASE_COMMITS, "ssl", SSL_COMMITS)
