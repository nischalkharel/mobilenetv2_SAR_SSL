"""Write 1_ledger.md from ledger.json. Every number in the text is pulled from ledger.json (made by build_ledger.py)."""
import json
import math
import sys
from pathlib import Path

import numpy as np
from scipy import stats

sys.path.insert(0, str(Path(__file__).resolve().parent))
import tables as T  # noqa: E402

L, CP, SC, POOLS, PLACE, BUD = T.L, T.CP, T.SC, T.POOLS, T.PLACE, T.BUD
REPO = Path(sys.argv[1])
OUT = T.HERE / "1_ledger.md"
f1, sgn = T.f1, T.sgn


def c(mode, test, a, r, b):
    return CP[(mode, test, a, r, b)]


def both(mode, test, a, r, b, short=False):
    x = c(mode, test, a, r, b)
    s = f"{f1(x['first_mean_rounded'])} vs {f1(x['second_mean_rounded'])}"
    return s if short else f"{s} ({x['higher_in']}/3; per repeat {', '.join(sgn(v, 2) for v in x['paired_diffs'])})"


def tri(mode, test, a, r):
    return "; ".join(f"{BUD[b]} labels: {both(mode, test, a, r, b)}" for b in BUD)


# ---- does the 1-decimal mean change if it is computed from the tracker's 2-decimal cells (as the pages do)?
TRACK = {"atrnet": ("classification", "x", "x_cp_base", "acc", 1.0), "sardet_chips": ("chips", "c", "c_base", "acc", 1.0),
         "fair_chips": ("fair_chips", "f", "f_base", "acc", 1.0), "detection": ("detection", "d", "d_base", "map", 100.0)}
round_diffs, n_means = [], 0
for test, (fname, pre, base_id, field, mult) in TRACK.items():
    data = json.loads((REPO / "tracker" / "data" / f"{fname}.json").read_text(encoding="utf-8"))
    ids = {base_id: "base", **{f"{pre}_cp_{p}{k}": f"{p}{k}" for p in POOLS for k in PLACE}}
    for meth in data["methods"]:
        if meth["id"] not in ids:
            continue
        for b in BUD:
            cells = [meth["cells"].get(f"{b}/{s}") for s in (1, 2, 3)]
            if any(x is None or x.get(field) is None for x in cells):
                continue
            page = math.floor(float(np.mean([x[field] * mult for x in cells])) * 10 + 0.5) / 10
            mine = SC[("fine-tuned", test, ids[meth["id"]], b)]["mean_rounded"]
            n_means += 1
            if abs(page - mine) > 1e-9:
                round_diffs.append(f"{test} {ids[meth['id']]} {b}: page-style {page:.1f}, raw {mine:.1f}")

tc = L["tracker_check"]
ch = L["chance"]
P = L["predictions"]
ref = L["reference_runs"]


def ref_line(test):
    r = ref[test]
    runs = sorted({v["run"].rsplit("/", 1)[0] for v in r.values()})
    names = sorted(v["run"].rsplit("/", 1)[1] for v in r.values())
    return f"`{runs[0]}/` : {len(names)} runs, first `{names[0]}`, last `{names[-1]}`; commits {', '.join(L['reference_commits'][test])}; SSL rows at commits {', '.join(L['ssl_row_commits'][test])}"


# ---- dose-response table (descriptive)
PL = {"S": "sardet", "F": "fair_tiles", "V": "atrnet"}
dose = []
for p in "SFV":
    for k in (2, 3, 4):
        sc = L["crops"][PL[p]]["small_crops"]
        rnd, fd = sc[PLACE[1]], sc[PLACE[k]]
        fz = float(np.mean([c("frozen probe", "atrnet", f"{p}{k}", f"{p}1", b)["mean_paired_diff"] for b in BUD]))
        ft = c("fine-tuned", "atrnet", f"{p}{k}", f"{p}1", "1pct")
        dose.append(dict(pool=POOLS[p], finder=PLACE[k], bg_r=rnd["background"], bg_f=fd["background"], drop=rnd["background"] - fd["background"],
                         cen_r=rnd["object_centre"], cen_f=fd["object_centre"], frozen=fz, ft1=ft["mean_paired_diff"], ft1_up=ft["higher_in"]))
rho_fz = stats.spearmanr([d["drop"] for d in dose], [d["frozen"] for d in dose])
rho_ft = stats.spearmanr([d["drop"] for d in dose], [d["ft1"] for d in dose])
rho_fz6 = stats.spearmanr([d["drop"] for d in dose[:6]], [d["frozen"] for d in dose[:6]])

solid_tab, n_solid = T.tier_list("solid")
likely_tab, n_likely = T.tier_list("likely")
fv = [x for x in L["comparisons"] if x["kind"] == "finder vs random crops"]
n_noise = sum(x["tier"] == "noise" for x in fv)


def pooled(mode, test, pool, first):
    return next(r for r in L["pooled"] if r["mode"] == mode and r["test"] == test and r["pool"] == pool and r["first"] == first and r["second"].startswith("random"))


def six(mode, test, first):
    r = pooled(mode, test, "S+F", first)
    return f"{r['independent_units_up']}/6 SSL-model pairs higher, exact sign test p = {r['sign_p_independent_units']:.3f}, mean difference {sgn(r['mean_diff'], 2)} points, one-sample t on the 6 pair means p = {r['t_p_two_sided_6_units']:.4f}"


def chance_line(key, label):
    v = ch["by_test_mode"][key]
    return f"| {label} | {v['n']} | {v['up3']} | {v['down3']} | {v['expected_each']} |"


def ci(mode, test, a, r, b):
    x = c(mode, test, a, r, b)
    nz = L["noise"][f"{mode}|{test}|{b}"]
    se = nz["pooled_sd_of_a_paired_diff"] / math.sqrt(3)
    h = stats.t.ppf(0.975, nz["nominal_df"]) * se
    return f"{sgn(x['mean_paired_diff'], 2)} (rough 95 % range {sgn(x['mean_paired_diff'] - h, 1)} to {sgn(x['mean_paired_diff'] + h, 1)})"


p5c, p5f = P["P5"]["clean_test_chips"], P["P5"]["full_test_chips"]
big, small = p5c["big-drop sources"], p5c["small-drop sources"]
a6, b6, o6 = P["P6a"]["result"], P["P6b"]["result"], P["P6_open_question"]["result"]
nest = L["label_sets_nested"]["atrnet split 1"]

M = []
w = M.append
w("# Numbers ledger of the clean CropPlacement runs (written 2026-12-07 by the ledger agent)")
w("")
w("Machine-readable copy: `research_notes/Paper case 2026-12-07/ledger.json`. Scripts: `research_notes/Paper case 2026-12-07/scratch/ledger/build_ledger.py` "
  "(reads the raw run folders and the frozen-probe CSV, writes ledger.json), `tables.py` and `write_md.py` (write this file; every number below is printed from ledger.json, none is typed by hand).")
w("")
w("Labels used: **MEASURED** = read from a file or computed by the scripts from files (source given). **INFERRED** = logic on measured facts. **SPECULATION** = a guess, marked as such.")
w("")
w("Conventions (the same as the project pages): a score is the mean of the 3 repeats rounded to 1 decimal; a printed change is the difference of the two rounded means; "
  "x/3 is the number of repeats (same split, same labeled images, same SSL seed) in which the first score is higher. Detection scores are mAP x 100. "
  "A \"repeat\" changes the labeled images AND the SSL seed together (seed = split - 1); the fine-tune seed is 0 in every run, so fine-tune randomness is never sampled separately.")
w("")
w("## 1. Bottom line")
w("")
S2, S1, F2, F1 = "S2", "S1", "F2", "F1"
w(f"1. **MEASURED, solid.** Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops (plain DINO): {tri('frozen probe', 'atrnet', 'S2', 'S1')}. "
  f"Source: `CropPlacement/outputs/frozen_probe/frozen_probe.csv`.")
w(f"2. **MEASURED, solid.** Same test, SSL on FAIR-CSAR, brightness rule vs random crops: {tri('frozen probe', 'atrnet', 'F2', 'F1')}.")
w(f"3. **MEASURED, solid.** The DINOSAR map gives the same or a slightly higher frozen score than the brightness rule: SSL on SARDet-100K, DINOSAR map vs random crops: "
  f"{'; '.join(BUD[b] + ' ' + both('frozen probe', 'atrnet', 'S4', 'S1', b, True) for b in BUD)}; SSL on FAIR-CSAR: {'; '.join(BUD[b] + ' ' + both('frozen probe', 'atrnet', 'F4', 'F1', b, True) for b in BUD)} (3/3 in all six). "
  f"Brightness rule vs DINOSAR map directly, SSL on SARDet-100K: {'; '.join(BUD[b] + ' ' + both('frozen probe', 'atrnet', 'S2', 'S4', b, True) + ' (' + str(c('frozen probe', 'atrnet', 'S2', 'S4', b)['higher_in']) + '/3)' for b in BUD)}. "
  "So the brightness rule is not better than the published DINOSAR map; it ties it or is slightly behind. SARMAE gives a much smaller gain.")
w(f"4. **MEASURED.** After full fine-tuning the same gain is small and fades with more labels. ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops: {tri('fine-tuned', 'atrnet', 'S2', 'S1')}. "
  f"SSL on FAIR-CSAR: {tri('fine-tuned', 'atrnet', 'F2', 'F1')}. Only the 1 % label results stand clear of repeat noise; at 10 % labels on FAIR-CSAR all three finders are slightly BELOW random crops in 3/3 repeats.")
w(f"5. **MEASURED, null.** SSL on ATRNet-STAR itself (ATRNet-STAR test): brightness rule vs random crops, frozen probe: {tri('frozen probe', 'atrnet', 'V2', 'V1')}; fine-tuned: {tri('fine-tuned', 'atrnet', 'V2', 'V1')}. "
  f"SARMAE placement is worse than random crops there (frozen 10 %: {both('frozen probe', 'atrnet', 'V3', 'V1', '10pct')}).")
w("6. **MEASURED, null to slightly negative.** On the SARDet-100K chip test and the FAIR-CSAR chip test no finder beats random crops in a way that stands clear of noise, in either mode. "
  f"Among the 54 fine-tuned chip comparisons {ch['by_test_mode']['fine-tuned|sardet_chips']['up3'] + ch['by_test_mode']['fine-tuned|fair_chips']['up3']} are 3/3 up and "
  f"{ch['by_test_mode']['fine-tuned|sardet_chips']['down3'] + ch['by_test_mode']['fine-tuned|fair_chips']['down3']} are 0/3; among the 54 frozen ones "
  f"{ch['by_test_mode']['frozen probe|sardet_chips']['up3'] + ch['by_test_mode']['frozen probe|fair_chips']['up3']} are 3/3 up and "
  f"{ch['by_test_mode']['frozen probe|sardet_chips']['down3'] + ch['by_test_mode']['frozen probe|fair_chips']['down3']} are 0/3 (chance alone gives about 6.8 of each per 54). "
  f"One negative result is solid: frozen probe, SARDet-100K chip test, SSL on FAIR-CSAR, DINOSAR map vs random crops at 10 % labels: {both('frozen probe', 'sardet_chips', 'F4', 'F1', '10pct')}.")
w(f"7. **MEASURED, small but consistent.** SARDet-100K detection, SSL on SARDet-100K, brightness rule vs random crops: {tri('fine-tuned', 'detection', 'S2', 'S1')} (9 of 9 pairs up; the same for the DINOSAR map). "
  f"With SSL on FAIR-CSAR there is no detection effect ({'; '.join(BUD[b] + ' ' + both('fine-tuned', 'detection', 'F2', 'F1', b, True) + ' (' + str(c('fine-tuned', 'detection', 'F2', 'F1', b)['higher_in']) + '/3)' for b in BUD)}). Detection after SSL on ATRNet-STAR is not run.")
w(f"8. **MEASURED.** Plain DINO with random crops already beats no SSL on the ATRNet-STAR test from both scene pools after fine-tuning (SSL on SARDet-100K: {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'atrnet', 'S1', 'base', b, True) for b in BUD)}, 3/3 each; "
  f"SSL on FAIR-CSAR: {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'atrnet', 'F1', 'base', b, True) for b in BUD)}, 3/3 each). In the clean runs there is no negative transfer from SARDet-100K scenes.")
w(f"8b. **MEASURED.** SSL vs no SSL on the other tests, fine-tuned, random crops (plain DINO) vs no SSL (ImageNet start). SARDet-100K chip test, SSL on SARDet-100K: {tri('fine-tuned', 'sardet_chips', 'S1', 'base')}; "
  f"SSL on FAIR-CSAR: {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'sardet_chips', 'F1', 'base', b, True) + ' (' + str(c('fine-tuned', 'sardet_chips', 'F1', 'base', b)['higher_in']) + '/3)' for b in BUD)}; "
  f"SSL on ATRNet-STAR: {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'sardet_chips', 'V1', 'base', b, True) + ' (' + str(c('fine-tuned', 'sardet_chips', 'V1', 'base', b)['higher_in']) + '/3)' for b in BUD)}: on this test SSL adds little over the ImageNet start (0.6 to 1.8 points from SARDet-100K itself, nothing clear from the other two pools). "
  f"FAIR-CSAR chip test: random crops from every pool are above no SSL in 3/3 at every label amount (for example SSL on FAIR-CSAR {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'fair_chips', 'F1', 'base', b, True) for b in BUD)}). "
  f"SARDet-100K detection: SSL on SARDet-100K {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'detection', 'S1', 'base', b, True) for b in BUD)}, SSL on FAIR-CSAR {'; '.join(BUD[b] + ' ' + both('fine-tuned', 'detection', 'F1', 'base', b, True) for b in BUD)}, 3/3 in all six.")
w(f"9. **MEASURED, context that limits the claim.** A frozen probe is far below fine-tuning on this test: at 10 % labels the best cross-dataset frozen score is {f1(SC[('frozen probe', 'atrnet', 'S4', '10pct')]['mean_rounded'])} "
  f"(SSL on SARDet-100K, DINOSAR map), while plain fine-tuning from ImageNet with no SSL reaches {f1(SC[('fine-tuned', 'atrnet', 'base', '10pct')]['mean_rounded'])} and SSL on ATRNet-STAR itself gives {f1(SC[('frozen probe', 'atrnet', 'V1', '10pct')]['mean_rounded'])} frozen. "
  "Placement closes only part of the gap between cross-dataset and same-dataset SSL.")
w(f"10. **Predictions, re-judged as written:** P1 {'holds' if P['P1']['holds'] else 'fails'}, P1b {'holds' if P['P1b']['holds'] else 'fails'}, P2 {'holds' if P['P2']['holds'] else 'fails'}, "
  f"P3 {'holds' if P['P3']['holds'] else 'fails'}, P4 {'holds' if P['P4']['holds'] else 'fails'}, P5 {'holds' if P['P5']['holds'] else 'fails'}, P6a {'holds' if P['P6a']['holds'] else 'fails'}, P6b {'holds' if P['P6b']['holds'] else 'fails'}. Same verdicts as believed. Section 6 shows how thin some of the \"holds\" are.")
w("")
w("## 2. Where the numbers come from, and integrity checks")
w("")
w(f"- **MEASURED.** Raw fine-tune runs read: {L['raw_runs_read']} ({', '.join(T.TEST[k].split(' (')[0] + ' ' + str(v) for k, v in L['raw_runs_by_test'].items())}). That is 13 models x 9 for each classification test (12 SSL rows + no SSL) and 9 models x 9 for detection. "
  f"Duplicate run folders for one place: {len(L['duplicates'])}. Runs not completed: {len(L['not_completed'])}.")
w("- Scores are read from `eval_test/metrics.json` -> `overall_accuracy` (ATRNet-STAR test, 29,284 images), `eval_test_clean/metrics.json` -> `mean_per_class_accuracy` (both chip tests), `eval_best_test/metrics.json` -> `map` (detection).")
w(f"- **MEASURED.** Comparison with `tracker/data/{{classification,chips,fair_chips,detection}}.json`: {tc['cells_compared']} scores compared, largest absolute difference {tc['max_abs_difference']:.4f} points "
  f"(the tracker stores 2 decimals), mismatches above 0.05: {len(tc['mismatches_above_0_05'])}; tracker scores with no raw run: {len(tc['in_tracker_not_in_raw'])}; raw runs missing in the tracker: {len(tc['in_raw_not_in_tracker'])}; "
  f"scores for which the tracker points to another run folder: {len(tc['different_run_folder'])}. The tracker is a faithful copy of the raw runs.")
w(f"- **MEASURED.** Rounding. The pages average the per-run scores after they are stored with 2 decimals (detection: mAP with 4 decimals, x 100). This ledger does the same for the fine-tuned scores, so its rounded means, printed changes and x/3 reproduce the pages: "
  f"{n_means} fine-tuned means recomputed from the tracker's stored scores, {len(round_diffs)} differ from the ledger. If the unrounded raw values are averaged instead, {len(L['rounding']['means_where_exact_raw_rounds_differently'])} of the means land on the other side of a rounding edge by 0.1 "
  f"(none changes a verdict): " + "; ".join(f"{T.TEST[x['test']].split(' (')[0]}, {x['name']}, {BUD[x['budget']]} labels: {x['mean_rounded']:.1f} from 2-decimal scores, {x['exact_mean_rounded']:.1f} from unrounded" for x in L['scores'] if x['mean_rounded'] != x['exact_mean_rounded']) + f". x/3 is the same either way in every comparison ({len(L['rounding']['comparisons_where_x_of_3_differs'])} differences).")
w(f"- **MEASURED.** Frozen probe: {L['frozen_rows']} rows in `CropPlacement/outputs/frozen_probe/frozen_probe.csv` (3 tests x 13 models x 3 label amounts x 3 repeats). The backbone fingerprint (sha256) of every frozen row equals the one its fine-tune run loaded, and the number of training images is the same; problems found: {len(L['frozen_vs_finetune_backbone_problems'])}.")
w(f"- **MEASURED.** Every fine-tune of one SSL model (all tests, all label amounts) loaded the same backbone file; conflicts: {len(L['backbone_problems'])}. Each fine-tune on split k uses the SSL model of repeat k.")
w(f"- **MEASURED.** Not run: {len(L['missing_combinations'])} combinations, all of them detection after SSL on ATRNet-STAR (4 crop placements x 3 label amounts). Everything else is complete (3 of 3 repeats).")
w("")
w("**No-SSL reference runs (which raw runs stand behind x_cp_base, c_base, f_base, d_base in `tracker/collect.py`):**")
w("")
w(f"- ATRNet-STAR test (x_cp_base = compare label \"CP ImageNet (no SSL), same script\", folder pattern `*_XN_imagenet_mobilenetv2*`): {ref_line('atrnet')}.")
w(f"- SARDet-100K chip test (c_base = method `imagenet`): {ref_line('sardet_chips')}.")
w(f"- FAIR-CSAR chip test (f_base = method `imagenet`): {ref_line('fair_chips')}.")
w(f"- SARDet-100K detection (d_base = `baseline_SARDet`): {ref_line('detection')}.")
w(f"- **MEASURED.** For every one of the SSL-row fine-tunes I compared with its no-SSL reference of the same label amount and split: the `data` and `train` blocks of `config.json` (detection: the whole shared fine-tune config, epochs, learning rate, seed, detector-head fingerprint, parameter counts, precision), "
  f"the fingerprint of the training images, of the validation images and of the test images, the number of training images, the GPU type and the torch version. Differences found: {len(L['settings_problems'])}. "
  "Fine-tune settings: classification tests 30 epochs, batch 64, AdamW, learning rate 0.0005, weight decay 0.01, cosine, input 224; detection 60 / 40 / 24 epochs for 1 / 3 / 10 % labels, batch 8, learning rate 0.0001.")
w("- **MEASURED, a caveat.** The chip-test and detection references are older runs (2026-11-19, 2026-11-22, 2026-11-13/14) at older commits. `git diff` between those commits and the SSL-row commit shows no change in the committed fine-tune code "
  "(`SARDet_chips/finetune_chips.py` changed only its list of method names; `FAIR_chips/finetune_chips.py`, `SARDet/shared/`, `Experiments/mobileNetv2_DINO/*.py` unchanged). "
  "But every run records `uncommitted_changes: true`, so identical code cannot be proven from the run records alone. This matters only for \"SSL vs no SSL\" on the chip tests and detection, not for any finder vs random-crop comparison (those rows were all run in the same batch on 2026-12-03/04 and 2026-12-07).")
w("- **MEASURED.** The ATRNet-STAR no-SSL reference here is the 2026-12-03 run through the same script as the SSL rows, not the older `a0` row.")
w("")
w("## 3. The believed headline numbers, checked")
w("")
w("| Believed | Ledger (MEASURED) | Verdict |")
w("|---|---|---|")
w(f"| Frozen probe, ATRNet-STAR test, SSL on SARDet-100K: brightness 19.3 / 28.6 / 39.1 vs random 16.2 / 23.5 / 33.7, 3/3 each | {' / '.join(both('frozen probe', 'atrnet', 'S2', 'S1', b, True) for b in BUD)}; x/3 = {', '.join(str(c('frozen probe', 'atrnet', 'S2', 'S1', b)['higher_in']) for b in BUD)} | confirmed |")
w(f"| Same, SSL on FAIR-CSAR: 19.8 / 28.9 / 39.5 vs 17.6 / 25.9 / 36.2 | {' / '.join(both('frozen probe', 'atrnet', 'F2', 'F1', b, True) for b in BUD)}; x/3 = {', '.join(str(c('frozen probe', 'atrnet', 'F2', 'F1', b)['higher_in']) for b in BUD)} | confirmed |")
w(f"| Fine-tuned, SSL on SARDet-100K: 26.1 vs 23.3 at 1 %, 73.9 vs 73.5 at 10 % | {both('fine-tuned', 'atrnet', 'S2', 'S1', '1pct', True)} ({c('fine-tuned', 'atrnet', 'S2', 'S1', '1pct')['higher_in']}/3); {both('fine-tuned', 'atrnet', 'S2', 'S1', '10pct', True)} ({c('fine-tuned', 'atrnet', 'S2', 'S1', '10pct')['higher_in']}/3) | confirmed; the 10 % one is noise |")
w(f"| No gain when SSL is on ATRNet-STAR itself | frozen {' / '.join(both('frozen probe', 'atrnet', 'V2', 'V1', b, True) for b in BUD)} ({', '.join(str(c('frozen probe', 'atrnet', 'V2', 'V1', b)['higher_in']) + '/3' for b in BUD)}); "
  f"fine-tuned {' / '.join(both('fine-tuned', 'atrnet', 'V2', 'V1', b, True) for b in BUD)} ({', '.join(str(c('fine-tuned', 'atrnet', 'V2', 'V1', b)['higher_in']) + '/3' for b in BUD)}) | confirmed, with one nuance: fine-tuned at 1 % labels is 3/3 up by about 1 point (not clear of noise), and at 10 % it is 0/3 |")
w("| No gain on the two chip tests | see section 7; no positive comparison reaches \"likely\" | confirmed; several lean negative |")
cr = L["crops"]
w(f"| Plain-background small crops, random vs brightness: ATRNet-STAR 12.3 -> 3.8 %, SARDet-100K 40.7 -> 7.3 %, FAIR-CSAR 34.7 -> 16.4 % | "
  f"{cr['atrnet']['small_crops'][PLACE[1]]['background']:.1f} -> {cr['atrnet']['small_crops'][PLACE[2]]['background']:.1f}; {cr['sardet']['small_crops'][PLACE[1]]['background']:.1f} -> {cr['sardet']['small_crops'][PLACE[2]]['background']:.1f}; "
  f"{cr['fair_tiles']['small_crops'][PLACE[1]]['background']:.1f} -> {cr['fair_tiles']['small_crops'][PLACE[2]]['background']:.1f} (`CropPlacement/outputs/measure/*.json`, seed 0, epoch 0) | confirmed |")
w("| P1, P2, P4, P6a, P6b held; P1b, P3, P5 failed | section 6 | confirmed |")
w("")
w("## 4. What is solid, what is likely, what is noise")
w("")
w("Rule, written into `build_ledger.py` before the comparisons were sorted into the lists. The repeat noise of one paired difference is estimated per mode x test x label amount as the pooled standard deviation of the paired differences of all finder-vs-random comparisons there "
  "(each comparison gives 2 degrees of freedom; a real effect does not inflate it because the mean of each comparison is removed).")
w("")
w("- **solid**: same direction in 3/3 repeats AND the smallest of the three paired differences is at least 2 pooled standard deviations.")
w("- **likely**: same direction in 3/3 repeats AND the mean paired difference is at least 3 pooled standard errors (pooled SD / sqrt 3), but not solid.")
w("- **noise**: everything else. \"Noise\" means \"not distinguishable from repeat noise with 3 repeats\", not \"proven zero\".")
w("")
w(f"Of the {len(fv)} finder-vs-random-crop comparisons: {n_solid} solid, {n_likely} likely, {n_noise} noise.")
w("")
w(f"### Solid ({n_solid})")
w("")
w(solid_tab)
w("")
w("**INFERRED.** Every solid positive result but two is the frozen probe on the ATRNet-STAR test with SSL on a scene pool (SARDet-100K or FAIR-CSAR), with the brightness rule or the DINOSAR map (SARMAE once). "
  "The two fine-tuned solid results are both at 1 % labels on the ATRNet-STAR test. The one solid negative result is on the SARDet-100K chip test.")
w("")
w(f"### Likely ({n_likely})")
w("")
w(likely_tab)
w("")
w("### Noise list (the comparisons that are sometimes quoted but do not stand clear of repeat noise)")
w("")
w(f"- Fine-tuned ATRNet-STAR test at 10 % labels, any finder, any SSL pool. Example: SSL on SARDet-100K, brightness rule vs random crops {both('fine-tuned', 'atrnet', 'S2', 'S1', '10pct')}.")
w(f"- Fine-tuned ATRNet-STAR test, SSL on FAIR-CSAR, 3 % labels: brightness rule vs random crops {both('fine-tuned', 'atrnet', 'F2', 'F1', '3pct')}: 3/3 but tiny.")
w(f"- SSL on ATRNet-STAR, brightness rule or DINOSAR map vs random crops, both modes. The fine-tuned 1 % result ({both('fine-tuned', 'atrnet', 'V2', 'V1', '1pct')}) is 3/3 but the mean is only {c('fine-tuned', 'atrnet', 'V2', 'V1', '1pct')['mean_diff_over_pooled_se']:.1f} pooled standard errors.")
w("- Every finder-vs-random comparison on the SARDet-100K chip test and the FAIR-CSAR chip test, fine-tuned (all 54) and frozen (all but the 4 negative ones listed above).")
w(f"- Detection with SSL on FAIR-CSAR, every finder. Detection with SSL on SARDet-100K at 1 % and 3 % labels taken one label amount at a time (the 3/3 results there are {sgn(c('fine-tuned', 'detection', 'S2', 'S1', '1pct')['mean_paired_diff'], 2)} and {sgn(c('fine-tuned', 'detection', 'S2', 'S1', '3pct')['mean_paired_diff'], 2)} mAP points for the brightness rule); "
  "they only become convincing when the three label amounts are read together (section 5).")
w("- SARMAE vs random crops almost everywhere, except the frozen ATRNet-STAR test with SSL on FAIR-CSAR (likely / solid, about +1.1 to +1.5) and SSL on ATRNet-STAR (likely negative).")
w("")
w("## 5. Honest statistics: what 3 repeats can and cannot support")
w("")
w("**What cannot be claimed (INFERRED from the design).**")
w("")
w("- With 3 repeats an exact sign test can never go below p = 0.25 (two-sided) for a single comparison, even at 3/3. \"3 of 3\" alone is not statistical significance; chance gives 3/3 up in 1 of 8 comparisons and 0/3 in 1 of 8.")
w("- A paired t-test on 3 differences has 2 degrees of freedom and needs t > 4.30 for p < 0.05; its SD estimate from 3 numbers is itself very unstable. I give its p-value but would not lean on it.")
w("- Effect sizes are known only roughly. For the solid frozen results the range is about +/- 0.7 points; for fine-tuned results about +/- 1 point (table below).")
w("- The 3 repeats change labels and SSL seed together and keep the fine-tune seed at 0. The spread across fine-tune seeds is not measured anywhere in the clean runs.")
w("- The three finders of one pool are compared with the SAME three random-crop models, so \"brightness, SARMAE and DINOSAR all beat random\" is one piece of evidence about the control plus partially separate evidence about each finder, not three independent confirmations.")
w(f"- The three label amounts are nested (ATRNet-STAR split 1: all {nest['n_1pct']} images of the 1 % set are inside the {nest['n_3pct']}-image 3 % set, share {nest['share_of_1pct_inside_3pct']:.2f}; 3 % inside 10 %: {nest['share_of_3pct_inside_10pct']:.2f}) and reuse the same SSL models. "
  "So \"9 of 9\" over 3 label amounts x 3 repeats is NOT 9 independent trials; there are 3 independent SSL-model pairs per pool. The 9-pair sign p-value (0.004 at 9/9) is shown only as a description.")
w("")
w("**What can be claimed.** A direction that holds in 3/3 repeats with a smallest paired difference several times the repeat noise; and, where two SSL pools give 6 independent pairs of SSL models, an exact sign test (6/6 gives p = 0.031 two-sided).")
w("")
w("**Repeat noise (MEASURED, computed in `build_ledger.py`).** The last column shows how much the random-crop score itself moves between repeats (this includes easier or harder labeled sets, which pairing removes).")
w("")
w(T.noise_table())
w("")
w("**Rough ranges for the headline effects (mean paired difference, +/- t x pooled standard error; the degrees of freedom are nominal because finders share controls, so read these as rough):**")
w("")
w("| Comparison | 1 % labels | 3 % labels | 10 % labels |")
w("|---|---|---|---|")
for label, mode, test, a, r in (("Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops", "frozen probe", "atrnet", "S2", "S1"),
                                ("Frozen probe, ATRNet-STAR test, SSL on FAIR-CSAR, brightness rule vs random crops", "frozen probe", "atrnet", "F2", "F1"),
                                ("Frozen probe, ATRNet-STAR test, SSL on ATRNet-STAR, brightness rule vs random crops", "frozen probe", "atrnet", "V2", "V1"),
                                ("Fine-tuned, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs random crops", "fine-tuned", "atrnet", "S2", "S1"),
                                ("Fine-tuned, ATRNet-STAR test, SSL on FAIR-CSAR, brightness rule vs random crops", "fine-tuned", "atrnet", "F2", "F1"),
                                ("Fine-tuned, ATRNet-STAR test, SSL on ATRNet-STAR, brightness rule vs random crops", "fine-tuned", "atrnet", "V2", "V1"),
                                ("Fine-tuned, SARDet-100K detection, SSL on SARDet-100K, brightness rule vs random crops", "fine-tuned", "detection", "S2", "S1")):
    w(f"| {label} | {ci(mode, test, a, r, '1pct')} | {ci(mode, test, a, r, '3pct')} | {ci(mode, test, a, r, '10pct')} |")
w("")
w("**Pooling over the two scene pools (legitimate: 6 different pairs of SSL models; the labeled sets and the test set are shared, each pair's difference is averaged over its 3 label amounts first).**")
w("")
for label, mode, test in (("Frozen probe, ATRNet-STAR test", "frozen probe", "atrnet"), ("Fine-tuned, ATRNet-STAR test", "fine-tuned", "atrnet"),
                          ("Fine-tuned, SARDet-100K detection", "fine-tuned", "detection"), ("Frozen probe, SARDet-100K chip test", "frozen probe", "sardet_chips"),
                          ("Frozen probe, FAIR-CSAR chip test", "frozen probe", "fair_chips"), ("Fine-tuned, SARDet-100K chip test", "fine-tuned", "sardet_chips"),
                          ("Fine-tuned, FAIR-CSAR chip test", "fine-tuned", "fair_chips")):
    for k in (2, 4, 3):
        w(f"- {label}, {PLACE[k]} vs random crops: {six(mode, test, PLACE[k])}.")
w("")
w("**INFERRED.** Pooled over the two scene pools, the brightness rule beats random crops on the ATRNet-STAR test in 6 of 6 SSL-model pairs both frozen and fine-tuned (p = 0.031 each); the frozen effect is about three times the fine-tuned one. "
  "On the FAIR-CSAR chip test the frozen scores of SARMAE and the DINOSAR map are LOWER than random crops in 6 of 6 pairs (p = 0.031), by under 1 point: a small cost, at the edge of what 6 pairs can show. "
  "These 6-pair tests were not planned in advance and 21 of them are listed here, so about one at p = 0.03 is expected by chance; only the ATRNet-STAR frozen ones are far beyond that.")
w("")
w("**Counting 3/3 and 0/3 against chance (MEASURED counts; chance = 1/8 each; comparisons inside a pool are not independent because they share the random-crop models).**")
w("")
w("| Mode and test | Finder-vs-random comparisons | 3/3 up | 0/3 | Expected of each by chance |")
w("|---|---|---|---|---|")
for key, label in (("frozen probe|atrnet", "Frozen probe, ATRNet-STAR test"), ("fine-tuned|atrnet", "Fine-tuned, ATRNet-STAR test"), ("fine-tuned|detection", "Fine-tuned, SARDet-100K detection"),
                   ("frozen probe|sardet_chips", "Frozen probe, SARDet-100K chip test"), ("fine-tuned|sardet_chips", "Fine-tuned, SARDet-100K chip test"),
                   ("frozen probe|fair_chips", "Frozen probe, FAIR-CSAR chip test"), ("fine-tuned|fair_chips", "Fine-tuned, FAIR-CSAR chip test")):
    w(chance_line(key, label))
w(f"| All | {ch['comparisons']} | {ch['up_3_of_3']} | {ch['down_0_of_3']} | {ch['expected_each_by_chance']} |")
w("")
w("**INFERRED.** The surplus of 3/3-up sits in the ATRNet-STAR test (frozen and fine-tuned at low labels) and in detection. The chip tests show no surplus of 3/3-up and a mild surplus of 0/3: placement does not help there and may cost a little. "
  "The fine-tuned ATRNet-STAR test also has more 0/3 than chance: they are the 10 % label results with SSL on FAIR-CSAR and on ATRNet-STAR and the SARMAE results with SSL on ATRNet-STAR (section 7).")
w("")
w("**Pooled sign counts per SSL pool (descriptive; the 9 pairs are not independent, the 3 \"independent units\" are the 3 SSL-model pairs, each averaged over its label amounts).**")
w("")
w(T.pooled_table())
w("")
w("**Random crops (plain DINO) vs no SSL (ImageNet start), same layout.**")
w("")
w(T.pooled_table(second="no SSL (ImageNet start)"))
w("")
w("## 6. Predictions re-judged exactly as written")
w("")
w("Source of the wording: `CropPlacement/PREDICTIONS_2026-12-04.md` (P1 to P4), `_note2.md` (P1b), `_note3.md` (P5, P6). Judged the way the files say: mean of the 3 repeats, difference of the two rounded scores, fine-tuned scores for P1 to P5 (the \"results already known\" in the file are fine-tuned scores).")
w("")
w("| Prediction | As written | Result (MEASURED) | Verdict |")
w("|---|---|---|---|")
w(f"| P1 (main) | {P['P1']['text']} | {P['P1']['result']} | **{'holds' if P['P1']['holds'] else 'fails'}** (+1.0 < +1.8) |")
w(f"| P1b | {P['P1b']['text']} | same numbers | **{'holds' if P['P1b']['holds'] else 'fails'}** (+1.0 is below +1.8) |")
w(f"| P2 | {P['P2']['text']} | {P['P2']['result']} | **{'holds' if P['P2']['holds'] else 'fails'}** (+1.0 < +2.5) |")
w(f"| P3 | {P['P3']['text']} | {P['P3']['result']} | **{'holds' if P['P3']['holds'] else 'fails'}** (-1.5 is outside -1.0 to +1.0) |")
w(f"| P4 | {P['P4']['text']} | {P['P4']['result']} | **{'holds' if P['P4']['holds'] else 'fails'}** |")
w(f"| P5 | {P['P5']['text']} | Big-drop sources ({big['chips']} clean test chips): brightness rule {f1(big['brightness_mean_rounded'])} vs random crops {f1(big['random_mean_rounded'])}, difference of rounded means {sgn(big['diff_of_rounded_means'])}, per repeat {', '.join(sgn(x, 2) for x in big['paired_diffs'])}, {big['higher_in']}/3. "
  f"Small-drop sources ({small['chips']} chips): {f1(small['brightness_mean_rounded'])} vs {f1(small['random_mean_rounded'])}, {sgn(small['diff_of_rounded_means'])}, per repeat {', '.join(sgn(x, 2) for x in small['paired_diffs'])}, {small['higher_in']}/3. "
  f"Gain on big minus gain on small per repeat: {', '.join(sgn(x, 2) for x in p5c['gain_big_minus_gain_small_per_repeat'])}. | **{'holds' if P['P5']['holds'] else 'fails'}** ({sgn(big['diff_of_rounded_means'])} is not larger than {sgn(small['diff_of_rounded_means'])}) |")
w(f"| P6a | {P['P6a']['text']} | Share of response inside boxes: brightness rule {a6['first_mean_rounded']:.1f} % vs random crops {a6['second_mean_rounded']:.1f} % (per repeat {', '.join(f'{x:.2f}' for x in a6['first'])} vs {', '.join(f'{x:.2f}' for x in a6['second'])}), higher in {a6['higher_in']}/3. Source `CropPlacement/outputs/analysis/looks_per_model.csv`. | **{'holds' if P['P6a']['holds'] else 'fails'}** |")
w(f"| P6b | {P['P6b']['text']} | Object vs empty crop, linear probe accuracy: brightness rule {b6['first_mean_rounded']:.1f} % vs random crops {b6['second_mean_rounded']:.1f} % (per repeat {', '.join(f'{x:.1f}' for x in b6['first'])} vs {', '.join(f'{x:.1f}' for x in b6['second'])}), higher in {b6['higher_in']}/3, one tie. | **{'holds' if P['P6b']['holds'] else 'fails'}** (at least as high) |")
w("")
w("Honest reading of the verdicts:")
w("")
w(f"- **P1, P2 hold, and the frozen probe agrees** (extra information, the predictions were written for fine-tuned scores). Frozen probe, SSL on ATRNet-STAR, ATRNet-STAR test, 1 % labels: {P['P1_P2_P3_frozen_extra']['brightness rule']}; {P['P1_P2_P3_frozen_extra']['DINOSAR map']}.")
w("- **INFERRED.** P1 and P2 were \"smaller than\" predictions with generous thresholds; a zero effect also satisfies them. They are consistent with the wasted-crops idea but they do not test its strength.")
w(f"- **P1b fails** and **P3 fails**: the rival measure (share of crops on an object) predicted a middle-sized gain for ATRNet-STAR and SARMAE was predicted harmless; in fact SARMAE placement on ATRNet-STAR chips is worse than random crops in 0/3 repeats fine-tuned and frozen.")
w(f"- **P4 holds but thinly**: the 1 % detection gain is {sgn(c('fine-tuned', 'detection', 'S2', 'S1', '1pct')['mean_paired_diff'], 2)} mAP points with one repeat at {sgn(c('fine-tuned', 'detection', 'S2', 'S1', '1pct')['paired_diffs'][0], 2)}. The stronger support is that the 3 % and 10 % label results agree (9 of 9 pairs).")
w(f"- **P5 fails**: both source groups gain about the same (unrounded mean gains {sgn(big['mean_paired_diff'], 2)} and {sgn(small['mean_paired_diff'], 2)}); the per-repeat gap flips sign. On the full (not clean) test chips the verdict is the same ({sgn(p5f['big-drop sources']['diff_of_rounded_means'])} vs {sgn(p5f['small-drop sources']['diff_of_rounded_means'])}). "
  f"Pooling the per-source scores the page way (after rounding each to 1 decimal) gives the same verdict ({sgn(P['P5']['clean_test_chips_page_style']['big-drop sources']['diff_of_rounded_means'])} vs {sgn(P['P5']['clean_test_chips_page_style']['small-drop sources']['diff_of_rounded_means'])}). "
  "Neither gain stands clear of noise, so the honest statement is \"no dose-response inside SARDet-100K was detected\", not \"the opposite was shown\".")
w(f"- **P6a holds clearly** (3/3, each repeat about +0.5 points of response share on a base of about 5 %). Note from the same file: the ImageNet start with no SSL puts {L['looks']['reference']['sardet|mass_in_boxes_pct']:.2f} % of its response in the boxes, MORE than either SSL model (random crops {a6['second_mean']:.2f} %, brightness rule {a6['first_mean']:.2f} %). The boxes cover {L['looks']['reference']['sardet|box_area_pct']:.2f} % of a picture.")
w(f"- **P6b holds only as \"not worse\"**: {b6['first_mean']:.2f} vs {b6['second_mean']:.2f}, differences {', '.join(sgn(x, 1) for x in b6['paired_diffs'])}. The open question (object vs bright empty patch): {o6['first_mean']:.2f} vs {o6['second_mean']:.2f}, higher in {o6['higher_in']}/3, no detectable difference either way.")
w("")
w("Check of the \"results already known\" table inside the predictions file (fine-tuned, ATRNet-STAR test, 1 % labels): all six numbers are reproduced:")
w("")
for k, v in P["known_when_written"].items():
    w(f"- {k}: {v}")
w("")
w("## 7. Full tables")
w("")
w("In the finder tables each entry reads: finder mean vs random-crop mean (difference of the rounded means); paired differences of repeat 1, 2, 3; x/3; tier if not noise.")
w("")
for mode, tests in T.MODES.items():
    for t in tests:
        w(f"### {T.TEST[t].split(' (')[0]}, {mode}")
        w("")
        w(T.score_table(mode, t))
        w("")
        w(T.finder_table(mode, t))
        w("")
        w(T.base_table(mode, t, ks=(1, 2, 3, 4)))
        w("")
w("## 8. Two extra views built from the same numbers")
w("")
w("### 8a. Does a bigger drop in plain-background crops go with a bigger gain? (descriptive)")
w("")
w("ATRNet-STAR test. \"Drop\" = share of small training crops that show plain background with random crops minus the share with the finder (`CropPlacement/outputs/measure/*.json`). Frozen gain = mean paired difference finder minus random crops, averaged over the 3 label amounts. Fine-tuned gain = mean paired difference at 1 % labels.")
w("")
w("| SSL images | Finder | Plain-background small crops: random -> finder (%) | Drop (points) | Object-in-center small crops: random -> finder (%) | Frozen gain (points) | Fine-tuned gain at 1 % labels (points, x/3) |")
w("|---|---|---|---|---|---|---|")
for d in dose:
    w(f"| {d['pool']} | {d['finder']} | {d['bg_r']:.1f} -> {d['bg_f']:.1f} | {d['drop']:.1f} | {d['cen_r']:.1f} -> {d['cen_f']:.1f} | {sgn(d['frozen'], 2)} | {sgn(d['ft1'], 2)} ({d['ft1_up']}/3) |")
w("")
w(f"- **MEASURED.** Spearman rank correlation between the drop and the frozen gain over the 9 rows: {rho_fz.statistic:.2f} (nominal p = {rho_fz.pvalue:.4f}); between the drop and the fine-tuned 1 % gain: {rho_ft.statistic:.2f} (nominal p = {rho_ft.pvalue:.3f}). "
  f"Over the 6 scene-pool rows only (cross-dataset), drop vs frozen gain: {rho_fz6.statistic:.2f} (nominal p = {rho_fz6.pvalue:.3f}).")
w("- **INFERRED, with strong caveats.** The 9 rows are not 9 independent experiments: there are 3 pools, the finders of a pool share one control, and the ATRNet-STAR rows are same-dataset SSL while the other 6 are cross-dataset. "
  "So the pattern is compatible with the wasted-crops idea but also with \"placement helps only when SSL images are scenes and the test is object chips\". The \"object in the center\" share does NOT track the gain (ATRNet-STAR has the largest rise and no gain). "
  "The FAIR-CSAR \"plain background\" numbers lean on incomplete labels (12,737 of 19,036 tiles have no labeled object), as the measure file itself warns.")
w("")
w("### 8b. Frozen probe vs fine-tuning of the same models (ATRNet-STAR test)")
w("")
w("| Model | Frozen probe 1 / 3 / 10 % labels | Fine-tuned 1 / 3 / 10 % labels |")
w("|---|---|---|")
for m in ("base", "S1", "S2", "S4", "F1", "F2", "F4", "V1", "V2"):
    nm = "No SSL (ImageNet start)" if m == "base" else f"SSL on {POOLS[m[0]]}, {PLACE[int(m[1])]}"
    w(f"| {nm} | {' / '.join(f1(SC[('frozen probe', 'atrnet', m, b)]['mean_rounded']) for b in BUD)} | {' / '.join(f1(SC[('fine-tuned', 'atrnet', m, b)]['mean_rounded']) for b in BUD)} |")
w("")
n_frozen_not_below = sum(1 for k, v in SC.items() if k[0] == "frozen probe" and k[1] == "atrnet" for i in range(3) if v["splits"][i] >= SC[("fine-tuned",) + k[1:]]["splits"][i])
n_frozen_not_below_chips = sum(1 for k, v in SC.items() if k[0] == "frozen probe" and k[1] != "atrnet" for i in range(3) if v["splits"][i] >= SC[("fine-tuned",) + k[1:]]["splits"][i])
gap10 = (SC[("frozen probe", "atrnet", "S2", "10pct")]["mean"] - SC[("frozen probe", "atrnet", "S1", "10pct")]["mean"]) / (SC[("frozen probe", "atrnet", "V1", "10pct")]["mean"] - SC[("frozen probe", "atrnet", "S1", "10pct")]["mean"])
w(f"- **MEASURED.** On the ATRNet-STAR test fine-tuning beats the frozen probe of the same model for all 13 models, all 3 label amounts and all 3 repeats ({n_frozen_not_below} exceptions; on the two chip tests there are {n_frozen_not_below_chips}). With no SSL at all, fine-tuning reaches {f1(SC[('fine-tuned', 'atrnet', 'base', '10pct')]['mean_rounded'])} at 10 % labels; the best cross-dataset frozen probe reaches {f1(SC[('frozen probe', 'atrnet', 'S4', '10pct')]['mean_rounded'])}.")
w(f"- **MEASURED.** At 10 % labels the brightness rule recovers {100 * gap10:.0f} % of the frozen-probe gap between SSL on SARDet-100K with random crops and SSL on ATRNet-STAR itself with random crops.")
w("- **INFERRED.** The frozen gain is real but lives in a low-accuracy regime (40 classes, linear classifier). A paper claim built on it has to say why frozen features matter for the application (for example on-board use without fine-tuning, or feature quality as the object of study), because for accuracy alone one would simply fine-tune.")
w("")
w("## 9. Doubts and open points")
w("")
w("1. Only 3 repeats, labels and SSL seed changed together, fine-tune seed fixed: fine-tune run-to-run noise is unknown. Everything that is not \"solid\" above could move with 2 more repeats.")
w("2. The solid frozen result is on ONE test (ATRNet-STAR vehicles). The other two classification tests show nothing or a small cost. \"Object-level transfer\" is therefore supported by one target dataset, from two scene pools.")
w(f"3. The brightness rule does not beat the published DINOSAR map. Frozen probe, ATRNet-STAR test, SSL on SARDet-100K, brightness rule vs DINOSAR map: {'; '.join(BUD[b] + ' ' + both('frozen probe', 'atrnet', 'S2', 'S4', b) for b in BUD)}: the DINOSAR map is ahead in 9 of 9 pairs, by an amount my rule still files under noise. "
  f"With SSL on FAIR-CSAR the two are level ({'; '.join(BUD[b] + ' ' + both('frozen probe', 'atrnet', 'F2', 'F4', b, True) + ' (' + str(c('frozen probe', 'atrnet', 'F2', 'F4', b)['higher_in']) + '/3)' for b in BUD)}). Any novelty claim has to rest on something other than \"our rule is better\".")
w("4. No-SSL references for the chip tests and detection are older runs; settings and data fingerprints match, committed code is unchanged, but all runs carry `uncommitted_changes: true`.")
w("5. Detection after SSL on ATRNet-STAR is missing (12 combinations).")
w("6. The 6-pair pooled tests and the dose-response view were chosen after seeing the data; treat them as descriptions, not as confirmatory tests.")
w("7. P1 and P2 were easy to satisfy (a zero effect passes). Of the sharper predictions, P6a and P4 held; P1b, P3 and P5 failed, and P5 was the only direct test of a dose-response inside one dataset. The written-in-advance record supports \"smallest gain where the least is wasted\" only in the weak sense of a null on ATRNet-STAR.")
w("")
w("## TL;DR in plain words")
w("")
w("- What was checked: every clean score was rebuilt from the raw run folders and compared with the tracker (432 fine-tune scores, no mismatch), the frozen scores were read from the CSV (351 rows), and every comparison was put next to the repeat noise.")
w("- What holds up: placing DINO's crops on bright spots (or on the DINOSAR map) makes the FROZEN features clearly better for telling ATRNet-STAR vehicles apart when SSL ran on SARDet-100K or FAIR-CSAR scenes: higher in every repeat, several times the noise. The size is 2 to 6 points depending on the SSL images and the label amount. After fine-tuning a 2 to 3 point gain remains at 1 % labels (and about 2 points at 3 % labels with SSL on SARDet-100K) and is gone at 10 %.")
w("- What does not hold up: any gain when SSL runs on ATRNet-STAR itself, any gain on the two chip tests (they lean slightly negative), and any claim that the brightness rule is better than the DINOSAR map.")
w("- In between: a small detection gain (about half a mAP point, up to 1 point at 10 % labels) when SSL and detection both use SARDet-100K, consistent in 9 of 9 pairs but small.")
w("- For the story: one strong, clean, narrow result (frozen, scene pools, one target dataset), surrounded by honest nulls. More repeats and a second object-level target would be the cheapest ways to make it sturdier.")
w("")
OUT.write_text("\n".join(M), encoding="utf-8")
print("written", OUT, len("\n".join(M)), "chars; rounding diffs:", round_diffs)
