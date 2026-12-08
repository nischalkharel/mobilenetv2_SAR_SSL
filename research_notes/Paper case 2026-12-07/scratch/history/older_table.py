"""Read-only: every method row in tracker/data (older and clean), mean of 3 repeats per label amount."""
import json
ROOT = "C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/tracker/data/"
for fn,key,scale in [("classification","acc",1),("chips","acc",1),("fair_chips","acc",1),("detection","map",100)]:
    d=json.load(open(ROOT+fn+".json"))
    print("\n==",fn,"|",d["task"])
    for m in d["methods"]:
        out=[]
        for b in ["1pct","3pct","10pct"]:
            v=[m["cells"].get(f"{b}/{s}",{}).get(key) for s in (1,2,3)]
            n=sum(x is not None for x in v)
            if n==3: out.append("%.1f"%(round(sum(v)*scale/3+1e-9,1)))
            elif n==0: out.append("--")
            else: out.append("(%d/3 rep)"%n)
        starts=sorted(c.get("started","") for c in m["cells"].values() if c.get("started"))
        print(f"  {m['id']:22s} {'/'.join(out):22s} ssl={m.get('ssl')!s:10s} first_run={starts[0][:10] if starts else '-'} | {m['label'][:70]}")
