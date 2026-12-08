"""Read-only: (1) SSL run cost from CropPlacement/outputs/ssl/*/run_info.json, (2) fine-tune minutes from tracker data,
(3) frozen-probe ATRNet x/3 from frozen_probe.csv."""
import json, glob, csv, os, collections
R="C:/Users/nisch/Documents/SHREC/2026_2027/mobilenetv2_SAR_SSL/"
print("== SSL run_info (CropPlacement/outputs/ssl)")
rows=collections.defaultdict(list)
keys_shown=False
for p in sorted(glob.glob(R+"CropPlacement/outputs/ssl/*/run_info.json")):
    d=json.load(open(p))
    if not keys_shown:
        print(" keys:",list(d.keys())); keys_shown=True
    name=os.path.basename(os.path.dirname(p))
    row=name.split("_",1)[1].rsplit("_split",1)[0]
    hrs=None
    for k in ("train_hours","hours","elapsed_hours","total_hours","gpu_hours","train_minutes","minutes","elapsed_minutes","total_minutes","train_seconds","seconds"):
        if k in d and isinstance(d[k],(int,float)):
            hrs=d[k]/(1 if "hour" in k else 60 if "minute" in k else 3600); break
    rows[row].append((hrs,d.get("status"),d.get("peak_gpu_gb") or d.get("peak_memory_gb") or d.get("gpu_peak_gb"),d.get("steps") or d.get("total_steps"),d.get("seed"),d.get("device") or d.get("gpu")))
for k,v in rows.items(): print(" ",k,v)
print("\n== fine-tune minutes (tracker data, clean rows), mean per label amount")
for fn,pre in [("classification","x_cp_"),("chips","c_cp_"),("fair_chips","f_cp_"),("detection","d_cp_")]:
    d=json.load(open(R+"tracker/data/"+fn+".json"))
    acc=collections.defaultdict(list)
    for m in d["methods"]:
        if not m["id"].startswith(pre): continue
        for ck,c in m["cells"].items():
            if c.get("train_minutes") is not None: acc[ck.split("/")[0]].append(c["train_minutes"])
    print(" ",fn,{b:(round(sum(v)/len(v),1),len(v)) for b,v in acc.items()})
print("\n== frozen probe, ATRNet-STAR test accuracy %, x/3 vs random crops")
rs=list(csv.DictReader(open(R+"CropPlacement/outputs/frozen_probe/frozen_probe.csv")))
print(" tests:",sorted(set(r["test"] for r in rs))," ssl_images:",sorted(set(r["ssl_images"] for r in rs))," placement:",sorted(set(r["crop_placement"] for r in rs)))
def get(test,ssl,pl,b,col):
    v=sorted([(int(r["split"]),float(r[col])*100) for r in rs if r["test"]==test and r["ssl_images"]==ssl and r["crop_placement"]==pl and r["budget"]==b])
    return [x[1] for x in v]
for test,col in [("atrnet","test_accuracy")]+[(t,"test_mean_per_class_accuracy") for t in sorted(set(r["test"] for r in rs)) if t!="atrnet"]:
    print(" --",test,col)
    ssls=[s for s in sorted(set(r["ssl_images"] for r in rs)) if not s.startswith("none")]
    pls=sorted(set(r["crop_placement"] for r in rs if r["crop_placement"]!="-"))
    rnd=[p for p in pls if "random" in p][0]
    for ssl in ssls:
        for b in ["1pct","3pct","10pct"]:
            base=get(test,ssl,rnd,b,col)
            none=[v for v in [get(test,s,"-",b,col) for s in set(r["ssl_images"] for r in rs) if s.startswith("none")] if v][0]
            line=f"   SSL on {ssl:12s} {b:5s} none {round(sum(none)/3,1)} | random {round(sum(base)/3,1)} ({sum(x>y for x,y in zip(base,none))}/3 vs none)"
            for p in pls:
                if p==rnd: continue
                v=get(test,ssl,p,b,col)
                line+=f" | {p} {round(sum(v)/3,1)} ({sum(x>y for x,y in zip(v,base))}/3)"
            print(line)
