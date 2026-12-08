import json, csv, glob, os, re
B=['1pct','3pct','10pct']
# fine-tuned chip tests from RAW run folders
def load(root,tag):
    R={}
    for d in glob.glob(root+'/*'):
        n=os.path.basename(d); mm=re.search(rf'_{tag}_(cp_[SFV]\d|imagenet)_mobilenetv2_(\d+pct)_split(\d)_seed0$',n)
        if not mm: continue
        f=None
        for sub in ('eval_test_clean','eval_test'):
            p=os.path.join(d,sub,'metrics.json')
            if os.path.exists(p): f=p;break
        if f is None: continue
        m=json.load(open(f)); k=(mm.group(1),mm.group(2),int(mm.group(3)))
        if k in R and R[k]['name']>n: continue
        R[k]=dict(acc=100*m['overall_accuracy'],mpc=100*m['mean_per_class_accuracy'],name=n,sub=os.path.basename(os.path.dirname(f)))
    return R
def cmp(R,a,r,key):
    o=[]
    for b in B:
        try: d=[R[(a,b,s)][key]-R[(r,b,s)][key] for s in (1,2,3)]
        except KeyError as e: o.append('missing'); continue
        o.append(f"{sum(R[(a,b,s)][key] for s in (1,2,3))/3:.1f} vs {sum(R[(r,b,s)][key] for s in (1,2,3))/3:.1f} ({sum(x>0 for x in d)}/3)")
    return ' | '.join(o)
nm={2:'brightness',3:'SARMAE',4:'DINOSAR'}
for root,tag,lab in (('SARDet_chips/outputs/finetune','S1','SARDet-100K chip test'),('FAIR_chips/outputs/finetune','F1','FAIR-CSAR chip test')):
    R=load(root,tag); print('==',lab,'fine-tuned; runs',len(R), set(v['sub'] for v in R.values()))
    for P in 'SFV':
        for k in (2,4):
            print(f'  SSL pool {P} {nm[k]} vs random | mean per-class: {cmp(R,f"cp_{P}{k}",f"cp_{P}1","mpc")}  || overall: {cmp(R,f"cp_{P}{k}",f"cp_{P}1","acc")}')
# frozen overall accuracy on chip tests
rows=list(csv.DictReader(open('CropPlacement/outputs/frozen_probe/frozen_probe.csv')))
T={(r['test'],r['model'],r['budget'],int(r['split'])):100*float(r['test_accuracy']) for r in rows}
for test in ('sardet_chips','fair_chips'):
    for P in 'SF':
        o=[]
        for b in B:
            a=[T[(test,f'cp_{P}2',b,s)] for s in (1,2,3)]; r=[T[(test,f'cp_{P}1',b,s)] for s in (1,2,3)]
            o.append(f'{sum(a)/3:.1f} vs {sum(r)/3:.1f} ({sum(x>y for x,y in zip(a,r))}/3)')
        print('frozen OVERALL accuracy',test,'pool',P,'brightness vs random:',' | '.join(o))
# sign-test style pooling for the chip tests frozen (mean per class): pair = pool x split, averaged over budgets and both chip tests
M={(r['test'],r['model'],r['budget'],int(r['split'])):100*float(r['test_mean_per_class_accuracy']) for r in rows}
for k in (2,3,4):
    neg=0;ds=[]
    for P in 'SF':
        for s in (1,2,3):
            d=sum(M[(t,f'cp_{P}{k}',b,s)]-M[(t,f'cp_{P}1',b,s)] for t in ('sardet_chips','fair_chips') for b in B)/6
            ds.append(round(d,2)); neg+=d<0
    print('frozen chip tests, 6 independent SSL-model pairs (scene pools), mean diff over 2 chip tests x 3 budgets:',nm[k],ds,'negative in',neg,'of 6')
