"""Read-only: clean CropPlacement scores from tracker/data/*.json.
Convention: score = mean of 3 repeats rounded to 1 decimal; x/3 = repeats (same split) where first > second."""
import json, sys
ROOT = "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/tracker/data/"
TESTS = [("classification","x","acc","x_cp_base",1.0,"ATRNet-STAR test (overall acc %)"),
         ("chips","c","acc","c_base",1.0,"SARDet-100K chip test (mean per-class %)"),
         ("fair_chips","f","acc","f_base",1.0,"FAIR-CSAR chip test (mean per-class %)"),
         ("detection","d","map","d_base",100.0,"SARDet-100K detection (mAP x100)")]
POOLS = {"S":"SSL on SARDet-100K","F":"SSL on FAIR-CSAR","V":"SSL on ATRNet-STAR"}
KINDS = {1:"random (plain DINO)",2:"brightness",3:"SARMAE",4:"DINOSAR map"}
BUD = ["1pct","3pct","10pct"]
def vals(m,b,key,scale):
    out=[]
    for s in (1,2,3):
        c=m["cells"].get(f"{b}/{s}")
        out.append(None if not c or c.get(key) is None else c[key]*scale)
    return out
def mean(v):
    return None if any(x is None for x in v) else round(sum(v)/3+1e-9,1)
def wins(a,b):
    if any(x is None for x in a+b): return None
    return sum(1 for x,y in zip(a,b) if x>y)
tally={}
for fn,pre,key,base,scale,title in TESTS:
    d=json.load(open(ROOT+fn+".json"))
    M={m["id"]:m for m in d["methods"]}
    print("\n==",title)
    for b in BUD:
        bv=vals(M[base],b,key,scale) if base in M else [None]*3
        print(f" {b}: no SSL {mean(bv)} {['%.2f'%x if x is not None else None for x in bv]}")
        for P in "SFV":
            r=M.get(f"{pre}_cp_{P}1")
            if not r: print(f"   {POOLS[P]}: no rows"); continue
            rv=vals(r,b,key,scale)
            print(f"   {POOLS[P]}: random {mean(rv)} vs no SSL {mean(bv)} ({wins(rv,bv)}/3)  per split {['%.2f'%x if x is not None else None for x in rv]}")
            tally.setdefault("dino_vs_none",[]).append((title,P,b,mean(rv),mean(bv),wins(rv,bv)))
            for k in (2,3,4):
                m=M.get(f"{pre}_cp_{P}{k}")
                if not m: continue
                v=vals(m,b,key,scale)
                print(f"       {KINDS[k]:12s} {mean(v)} vs random {mean(rv)} ({wins(v,rv)}/3); vs no SSL {mean(bv)} ({wins(v,bv)}/3)")
                tally.setdefault(KINDS[k],[]).append((title,P,b,mean(v),mean(rv),wins(v,rv)))
print("\n== tallies (only comparisons with all 3 repeats)")
for k,rows in tally.items():
    rows=[r for r in rows if r[5] is not None]
    print(k, "n=",len(rows), "3/3:",sum(r[5]==3 for r in rows),"2/3:",sum(r[5]==2 for r in rows),"1/3:",sum(r[5]==1 for r in rows),"0/3:",sum(r[5]==0 for r in rows))
