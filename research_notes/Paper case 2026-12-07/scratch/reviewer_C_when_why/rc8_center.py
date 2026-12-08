# Reviewer C: independent check of the center-prior numbers (M10, M13) from the ATRNet-STAR test .xml boxes and raw predictions.csv
import csv, re, glob, os, statistics as st
from pathlib import Path
base=Path("C:/Users/nisch/Documents/SHREC/2026_2027/ATRNet-STAR/Ground_Range/Amplitude_8bit")
soc=[d/"SOC_40classes" for d in base.iterdir() if (d/"SOC_40classes").exists()][0]
root='SARDet_to_ATR/outputs/finetune'
def run(model,split):
    pat=f'{root}/*_XA_cp_{model}_sardetssl_mobilenetv2_labeled_set_1pct'+('_seed0' if split==1 else f'_split{split}_seed0')
    g=glob.glob(pat); assert len(g)==1,(pat,g); return g[0]
def preds(model,split):
    return {r['relative_path']:int(r['correct']) for r in csv.DictReader(open(run(model,split)+'/eval_test/predictions.csv',encoding='utf-8'))}
P={(m,s):preds(m,s) for m in('S1','S2') for s in (1,2,3)}
names=sorted(P[('S1',1)])
cc={};area={}
for n in names:
    x=(soc/n).with_suffix('.xml').read_text(encoding='utf-8',errors='replace')
    b={k:int(re.search(rf"<{k}>(-?\d+)</{k}>",x).group(1)) for k in('xmin','ymin','xmax','ymax')}
    x1,y1,x2,y2=max(b['xmin'],0),max(b['ymin'],0),min(b['xmax']+1,128),min(b['ymax']+1,128)
    cc[n]=(x1<=64<=x2 and y1<=64<=y2); area[n]=(x2-x1)*(y2-y1)/128**2
print('chips',len(names),'box covers center %.1f %%'%(100*sum(cc.values())/len(names)),'median box area %.1f %%'%(100*st.median(area.values())))
for lab,sel in (('covers center',True),('does not cover',False)):
    ns=[n for n in names if cc[n]==sel]
    a=[100*sum(P[('S2',s)][n] for n in ns)/len(ns) for s in (1,2,3)]; r=[100*sum(P[('S1',s)][n] for n in ns)/len(ns) for s in (1,2,3)]
    print(lab,len(ns),'brightness %.1f vs random %.1f (%d/3)'%(sum(a)/3,sum(r)/3,sum(x>y for x,y in zip(a,r))))
