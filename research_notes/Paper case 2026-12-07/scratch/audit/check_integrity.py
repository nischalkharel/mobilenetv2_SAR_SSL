"""Integrity items quoted in the stories: fingerprints, counts, uncommitted flags, tests report, reference run dates, C8 with tracker values."""
import json, glob, os, re
import aud
from aud import mean, r1, ROOT, J
S, extra, FR = aud.load_raw(); TR = aud.tracker_scores()
# frozen backbone sha vs sha the fine-tunes loaded
ftsha = {}
for (k, s), e in extra.items():
    if k[1] == "ft" and k[2] != "base":
        ri = J(e["run"] + "/run_info.json")
        sha = ri.get("initialization", {}).get("sha256")
        if sha is None and "ssl_run" in json.dumps(ri):
            sha = None
        ftsha.setdefault((k[2], s), set()).add(sha)
print("distinct fingerprints loaded by the fine-tunes per SSL model+repeat (should be 1 each):", sorted({len(v) for v in ftsha.values()}), "models:", len(ftsha), "; None present:", any(None in v for v in ftsha.values()))
ok = bad = 0
for (k, s), e in extra.items():
    if k[1] == "fr":
        if k[2] == "base":
            ok += 1 if e["sha"] else 0; continue
        if e["sha"] in ftsha[(k[2], s)]: ok += 1
        else: bad += 1
print("frozen rows whose backbone fingerprint equals the one the fine-tunes of the same model/repeat loaded (ImageNet rows counted as present):", ok, "mismatch:", bad)
print("ImageNet fingerprints in frozen csv:", {e["sha"][:12] for (k, s), e in extra.items() if k[1] == "fr" and k[2] == "base"})
unc = {}
for (k, s), e in extra.items():
    if k[1] == "ft":
        ri = J(e["run"] + "/run_info.json"); g = ri.get("git", {})
        unc.setdefault(g.get("uncommitted_changes"), 0); unc[g.get("uncommitted_changes")] += 1
print("fine-tune run records, git.uncommitted_changes:", unc)
print("no-SSL reference run folders:", {k[0]: sorted({os.path.basename(e["run"])[:8] for (kk, s), e in extra.items() if kk[1] == "ft" and kk[2] == "base" and kk[0] == k[0]}) for (k, s) in extra if k[1] == "ft" and k[2] == "base"})
t = J(f"{ROOT}/CropPlacement/outputs/tests_report.json")
print("tests_report.json:", len(t), "entries; all pass:", all(v.get("pass") for v in t.values() if isinstance(v, dict) and "pass" in v), "; entries with pass field:", sum(1 for v in t.values() if isinstance(v, dict) and "pass" in v))
print("B:C8 fine-tuned shares with tracker (2-decimal) values:")
for p in "SF":
    row = []
    for b in (1, 3, 10):
        a2, a1, v1 = (mean(TR[("atr", "ft", m, b)]) for m in (p + "2", p + "1", "V1"))
        row.append(f"{100 * (a2 - a1) / (v1 - a1):.2f}%")
    print("  ", p, row)
# count of verify-able fine-tunes
n_ssl_ft = sum(1 for (k, s) in extra if k[1] == "ft" and k[2] != "base")
print("fine-tunes of SSL models:", n_ssl_ft, "; by test:", {t_: sum(1 for (k, s) in extra if k[1] == "ft" and k[2] != "base" and k[0] == t_) for t_ in ("atr", "sd", "fair", "det")})
