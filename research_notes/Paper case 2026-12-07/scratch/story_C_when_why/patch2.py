import io, os, sys
f = os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', 'story_C_when_why.md')
s = io.open(f, encoding='utf-8').read()
def rep(a, b):
    global s
    n = s.count(a)
    if n != 1:
        print('PROBLEM: %d matches for: %s' % (n, a[:80])); sys.exit(1)
    s = s.replace(a, b)
rep("64.7 % re-run from `scratch/why/atr_test_geom.npz`; accuracies from `3_why.md` H3, script `scratch/why/t8_offset.py` (note, not re-run) |",
    "ATRNet-STAR test `.xml` boxes cached in `scratch/why/atr_test_geom.npz`; `SARDet_to_ATR/outputs/finetune/*cp_*/eval_test/predictions.csv` (re-run with the why agent's `scratch/why/t8_offset.py`) |")
rep("`3_why.md` H2, from `CropPlacement/outputs/analysis/situations.json` (note, not re-run) |",
    "`CropPlacement/outputs/analysis/situations.json` (re-run, `verify4.py`) |")
rep("`2_where_it_helps.md` short answer 5, from `situations.json` (note, not re-run) |",
    "`CropPlacement/outputs/analysis/situations.json`, 26 condition groups without the vehicle types (re-run, `verify4.py`) |")
rep("`1_ledger.md` section 6 (note, not re-run) |",
    "`CropPlacement/outputs/analysis/situations.json`, group \"Crop waste of the source (note 3, P5)\" (re-run, `verify4.py`); same verdict in `1_ledger.md` section 6 |")
rep("1 / 3 / 10 % labels. The 18.7 is the unrounded mean 18.75 on a rounding edge |",
    "1 / 3 / 10 % labels. The 18.7 is the unrounded mean 18.75 on a rounding edge (18.8 if each repeat is rounded first) |")
rep("- Not checked by me: the per-situation numbers (M14, M15, P5), the pooled noise estimate (R8), all literature numbers (L1 to L5).",
    "- Not checked by me: the pooled noise estimate (R8), the line-fit figures in M5, the count of 432 matching fine-tune scores (I1), the older-run number (H1), the fine-tune minutes (C1), and all literature numbers (L1 to L6).")
rep("were recomputed from the raw files with `scratch/story_C_when_why/verify.py`, `verify2.py`, `verify3.py` (outputs `verify_out.txt`, `verify3_out.txt`).",
    "were recomputed from the raw files with `scratch/story_C_when_why/verify.py`, `verify2.py`, `verify3.py`, `verify4.py` (outputs `verify_out.txt`, `verify3_out.txt`); `check_numbers.py` confirms that every number in sections 0 to 14 also appears in the claims table.")
rep("If the archive is object chips with around a tenth empty crops, content-aware crops are not worth the effort.",
    "If the archive is object chips with few empty crops (12.3 % in our chip set), content-aware crops are not worth the effort.")
io.open(f, 'w', encoding='utf-8', newline='\n').write(s)
print('patched')
