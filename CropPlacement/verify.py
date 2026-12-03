"""One command that checks every clean run is comparable and traceable. Reads run records only; trains nothing.

    python CropPlacement/verify.py            -> CropPlacement/outputs/verify/report.md + report.json (and the page reads the json)

Rows: S1-S4 (SSL on SARDet-100K), F1-F4 (FAIR-CSAR), V1-V4 (ATRNet-STAR); 1 = random crops (plain DINO), 2 = brightness
rule, 3 = SARMAE, 4 = DINOSAR map; 3 repeats each. Tests: ATRNet-STAR, SARDet-100K chips, FAIR-CSAR chips, SARDet-100K
detection; 1 / 3 / 10 % labels.

SSL checks    finished with every planned step; the settings equal the pool's row 1 except the crop positions; every pool
              uses the same settings except pool and number of epochs; step counts of the pools within 2 %; the pictures of a
              pool and repeat are the same files for all 4 rows; the spot file is the measured one (sha256); the same
              ImageNet start; loss finite and lower at the end; not collapsed (the teacher's average output still uses many
              outputs: marginal entropy > 1 nat); same GPU type.
Fine-tune     the model loaded is exactly the file the SSL run exported (sha256); the training, validation and test images
checks        equal the no-SSL run's of the same test, label amount and repeat; the training settings equal the no-SSL run's;
              the saved epoch was picked on validation only; scored on the test set; only one finished run per place; same GPU type.
Any failed check is listed by name. "not run yet" is counted separately and is not a failure.
"""
import csv
import hashlib
import json
import math
import re
from collections import defaultdict
from pathlib import Path

HERE = Path(__file__).resolve().parent
REPO = HERE.parent
OUT = HERE / "outputs" / "verify"
POOLS = {"S": "sardet", "F": "fair_tiles", "V": "atrnet"}
POOL_NAME = {"S": "SARDet-100K", "F": "FAIR-CSAR", "V": "ATRNet-STAR"}
NAMES = {f"{r}{k}": f"{f}_{p}" for r, p in POOLS.items() for k, f in ((1, "dino"), (2, "brightness"), (3, "sarmae"), (4, "dinosar"))}
BUDGETS = ("1pct", "3pct", "10pct")
SPLITS = (1, 2, 3)
checks = defaultdict(lambda: {"pass": 0, "fail": []})


def js(p):
    try:
        return json.loads(Path(p).read_text(encoding="utf-8"))
    except (OSError, ValueError):
        return None


def check(name, ok, where):
    if ok:
        checks[name]["pass"] += 1
    else:
        checks[name]["fail"].append(where)


def flat(d, prefix="", skip=()):
    out = {}
    for k, v in (d or {}).items():
        if k.startswith("_") or (prefix + k) in skip:
            continue
        out.update(flat(v, prefix + k + ".", skip) if isinstance(v, dict) else {prefix + k: json.dumps(v, sort_keys=True)})
    return out


def differing(a, b):
    return sorted(k for k in set(a) | set(b) if a.get(k) != b.get(k))


# ---- SSL -----------------------------------------------------------------------------------------------------------
def ssl_runs():
    runs, dup = {}, []
    for row, name in NAMES.items():
        for s in SPLITS:
            done = []
            for d in sorted((HERE / "outputs" / "ssl").glob(f"*_{row}_{name}_ssl_mobilenetv2_split{s}_seed{s - 1}")):
                info = js(d / "run_info.json")
                if info and info.get("status") == "completed":
                    done.append((d, info))
            if len(done) > 1:
                dup.append(f"{row} repeat {s}: {len(done)} finished runs")
            if done:
                runs[row, s] = done[-1]
    return runs, dup


def check_ssl(runs, dup):
    check("SSL: one finished run per place", not dup, "; ".join(dup)) if runs else None
    ref_by_pool = {}
    for (row, s), (d, info) in sorted(runs.items()):
        w = f"{row} repeat {s}"
        cost, cfg, man = info.get("cost", {}), info["config"], js(d / "manifests.json") or {}
        with open(d / "history.csv", newline="", encoding="utf-8") as f:
            h = list(csv.DictReader(f))
        check("SSL: every planned step was trained", cost.get("optimizer_steps") == info.get("total_steps") and len(h) == cfg["common"]["epochs"], w)
        loss = [float(x["loss"]) for x in h]
        check("SSL: loss finite and lower at the end", all(map(math.isfinite, loss)) and loss[-1] < loss[0], w)
        check("SSL: did not collapse", float(h[-1]["teacher_marginal_entropy"]) > 1 and float(h[-1]["feature_std"]) > 0.005, w)
        check("SSL: same ImageNet start everywhere", info["initialization"]["sha256"].startswith("1f19491f7357621f"), w)
        check("SSL: same GPU type", "A100" in str(info["environment"].get("gpu")), w)
        check("SSL: model file was saved with its fingerprint", bool((info.get("exported_backbone") or {}).get("file_sha256")), w)
        check("SSL: repeat number sets the random seed", cfg["common"]["seed"] == s - 1 and info["split"] == s, w)
        # settings
        ref = runs.get((row[0] + "1", s))
        if ref:
            diff = differing(flat(cfg), flat(ref[1]["config"]))
            check("SSL: settings equal plain DINO except the crop positions", set(diff) <= {"run_name", "crops.placement", "crops.spots_file"}, f"{w}: {diff}")
            m0 = js(ref[0] / "manifests.json") or {}
            check("SSL: same pictures for all 4 crop types", man.get("used_file_list_sha256") == m0.get("used_file_list_sha256") and bool(man.get("used_file_list_sha256")), w)
        ref_by_pool.setdefault(row[0], (w, info))
        # spot file
        f = cfg["crops"]["spots_file"]
        summ = js(HERE / "outputs" / "spots" / f.replace(".npz", "_summary.json")) if f else None
        spot = HERE / "outputs" / "spots" / f if f else None
        if f:
            real = hashlib.sha256(spot.read_bytes()).hexdigest() if spot.exists() else None
            check("SSL: trained with the measured spot file", summ and man["regions"]["sha256"] == summ["sha256"] == real, w)
        else:
            check("SSL: plain DINO used no spot file", man["regions"]["sha256"] is None, w)
    pools = sorted(ref_by_pool)
    for p in pools[1:]:
        diff = differing(flat(ref_by_pool[pools[0]][1]["config"]), flat(ref_by_pool[p][1]["config"]))
        check("SSL: datasets use the same settings except dataset and epochs", set(diff) <= {"run_name", "pool", "common.epochs", "_overrides.epochs", "common.seed", "crops.placement", "crops.spots_file"},
              f"{POOL_NAME[pools[0]]} vs {POOL_NAME[p]}: {diff}")
        a, b = (ref_by_pool[q][1]["total_steps"] for q in (pools[0], p))
        check("SSL: datasets train within 2 % of the same steps", abs(a - b) / max(a, b) <= 0.02, f"{POOL_NAME[pools[0]]} {a} vs {POOL_NAME[p]} {b}")


# ---- fine-tunes ------------------------------------------------------------------------------------------------------
def hashes(d, prefix=""):
    out = {}
    for k, v in (d or {}).items():
        if isinstance(v, dict):
            out.update(hashes(v, prefix + k + "."))
        elif "sha256" in k or "hash" in k:
            out[prefix + k] = v
    return out


def atr_run(stem, b, s):
    suf = {"1pct": "_labeled_set_1pct", "3pct": "", "10pct": "_labeled_set_10pct"}[b]
    return sorted((REPO / "SARDet_to_ATR" / "outputs" / "finetune").glob(f"*_{stem}{suf}{'' if s == 1 else f'_split{s}'}_seed0"))


TESTS = {
    "ATRNet-STAR": (lambda r, b, s: atr_run({"S": f"XA_cp_{r}_sardetssl", "F": f"XF_cp_{r}_fairssl", "V": f"XI_cp_{r}_atrssl"}[r[0]] + "_mobilenetv2", b, s),
                    lambda b, s: atr_run("XN_imagenet_mobilenetv2", b, s), "eval_test/metrics.json"),
    "SARDet-100K": (lambda r, b, s: sorted((REPO / "SARDet_chips/outputs/finetune").glob(f"*_S1_cp_{r}_mobilenetv2_{b}_split{s}_seed0")),
                    lambda b, s: sorted((REPO / "SARDet_chips/outputs/finetune").glob(f"*_S1_imagenet_mobilenetv2_{b}_split{s}_seed0")), "eval_test_clean/metrics.json"),
    "FAIR-CSAR": (lambda r, b, s: sorted((REPO / "FAIR_chips/outputs/finetune").glob(f"*_F1_cp_{r}_mobilenetv2_{b}_split{s}_seed0")),
                  lambda b, s: sorted((REPO / "FAIR_chips/outputs/finetune").glob(f"*_F1_imagenet_mobilenetv2_{b}_split{s}_seed0")), "eval_test_clean/metrics.json"),
    "SARDet-100K detection": (lambda r, b, s: sorted((HERE / "outputs/finetune").glob(f"*_{r}_{NAMES[r]}_mobilenetv2_{b}_split{s}_seed0")),
                              lambda b, s: sorted((REPO / "SARDet/baseline_SARDet/outputs/finetune").glob(f"*_baseline_imagenet_{b}_split{s}_seed0")), "eval_best_test/metrics.json"),
}
CFG_SKIP = {"run_name", "method", "init", "cross_dataset", "backbone_arg", "experiment_dir"}


def finished(cands, metric):
    ok = [d for d in cands if (js(d / "run_info.json") or {}).get("status") == "completed" and (d / metric).exists()]
    return ok


def settings(d):
    cfg = {k: v for k, v in (js(d / "config.json") or {}).items() if k not in CFG_SKIP}
    for part in ("data", "train"):                 # labels of the CSV files are compared by content (sha256), not by name
        if isinstance(cfg.get(part), dict):
            cfg[part] = {k: v for k, v in cfg[part].items() if not k.startswith("_")}
    return flat(cfg)


def data_print(d, test):
    if test == "SARDet-100K detection":            # this code stores copies of its lists, not their hashes
        out = {p.name: hashlib.sha256(p.read_bytes().replace(b"\r\n", b"\n")).hexdigest() for p in sorted((d / "manifests").glob("*"))} if (d / "manifests").exists() else {}
        info = js(d / "run_info.json") or {}
        out.update(n_train=info.get("n_train_images"), n_val=info.get("n_val_select"), head=info.get("head_fingerprint_sha256"))
        return out
    return hashes(js(d / "manifests.json"))


def check_finetunes(runs):
    table = {}
    for test, (find, base, metric) in TESTS.items():
        done = total = 0
        for row in NAMES:
            for s in SPLITS:
                for b in BUDGETS:
                    total += 1
                    w = f"{test}, {row}, {b} labels, repeat {s}"
                    ok = finished(find(row, b, s), metric)
                    if not ok:
                        continue
                    done += 1
                    d = ok[-1]
                    info = js(d / "run_info.json")
                    check("Test: one finished run per place", len(ok) == 1, w)
                    ini = info.get("initialization") or info.get("backbone") or {}
                    sha = ini.get("file_sha256") or ini.get("sha256")
                    ssl = runs.get((row, s))
                    check("Test: loaded exactly the SSL model it should", bool(ssl) and sha == (ssl[1].get("exported_backbone") or {}).get("file_sha256"), w)
                    check("Test: same GPU type", "A100" in str(info.get("environment", {}).get("gpu")), w)
                    sel = str(info.get("model_selection", "")) or ("val_select" if info.get("best_val_select_map") is not None else "")
                    check("Test: best epoch picked on validation only", any(x in sel for x in ("validation", "selection", "val_select")), w)
                    bl = finished(base(b, s), metric)
                    check("Test: a no-SSL run exists to compare with", bool(bl), w)
                    if bl:
                        a, z = data_print(d, test), data_print(bl[-1], test)
                        if test == "SARDet-100K detection":        # list copies are not always pushed from CRC: compare what both runs have
                            both = set(a) & set(z)
                            a, z = {k: a[k] for k in both}, {k: z[k] for k in both}
                        check("Test: same images as the no-SSL run", bool(a) and a == z, f"{w}: {differing(a, z)}")
                        diff = differing(settings(d), settings(bl[-1]))
                        check("Test: same training settings as the no-SSL run", not diff, f"{w}: {diff}")
        table[test] = {"done": done, "total": total}
    return table


def main():
    runs, dup = ssl_runs()
    check_ssl(runs, dup)
    ft = check_finetunes(runs)
    bad = {k: v["fail"] for k, v in checks.items() if v["fail"]}
    rep = {"written": __import__("time").strftime("%Y-%m-%dT%H:%M:%S"), "ssl_done": len(runs), "ssl_total": len(NAMES) * len(SPLITS), "finetunes": ft,
           "checks": {k: {"pass": v["pass"], "fail": len(v["fail"]), "failed": v["fail"][:40]} for k, v in checks.items()}}
    OUT.mkdir(parents=True, exist_ok=True)
    (OUT / "report.json").write_text(json.dumps(rep, indent=1), encoding="utf-8")
    L = [f"# Clean runs: are they comparable? ({rep['written']})", "", f"SSL runs finished: {rep['ssl_done']} of {rep['ssl_total']}", ""]
    L += [f"- {t}: {v['done']} of {v['total']} fine-tunes scored" for t, v in ft.items()]
    L += ["", "| check | passed | failed |", "|---|---|---|"] + [f"| {k} | {v['pass']} | {v['fail']} |" for k, v in sorted(rep["checks"].items())]
    for k, f in bad.items():
        L += ["", f"## FAILED: {k}", ""] + [f"- {x}" for x in f[:40]]
    (OUT / "report.md").write_text("\n".join(L) + "\n", encoding="utf-8")
    print("\n".join(L))
    raise SystemExit(1 if bad else 0)


if __name__ == "__main__":
    main()
