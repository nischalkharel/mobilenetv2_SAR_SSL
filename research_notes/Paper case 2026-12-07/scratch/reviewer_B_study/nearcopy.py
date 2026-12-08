# Reviewer B: re-score the CLEAN ATRNet-STAR fine-tunes on test chips without a near-copy in the official train folder.
# Reads only eval_test/predictions.csv of the clean runs and PaperChecks/outputs/atr_test_tiers.csv.
import csv, glob, os, re, sys, json
import numpy as np
ROOT=sys.argv[1]; os.chdir(ROOT)
tier={r['relative_path']:r['tier'] for r in csv.DictReader(open('PaperChecks/outputs/atr_test_tiers.csv'))}
B=['1pct','3pct','10pct']
runs={}
for d in sorted(glob.glob('SARDet_to_ATR/outputs/finetune/*')):
    name=os.path.basename(d)
    m=re.search(r'_(X[AFI])_cp_([SFV])([1-4])_',name)
    if m: key=(m.group(2),int(m.group(3)))
    elif '_XN_imagenet_' in name and name[:8]>='20261203': key=('N',0)
    else: continue
    cfg=json.load(open(os.path.join(d,'config.json'))); tc=cfg['data']['train_csv']
    b='10pct' if '10pct' in tc else ('1pct' if '1pct' in tc else '3pct')
    sm=re.search(r'_split([23])_',name); s=int(sm.group(1)) if sm else 1
    p=os.path.join(d,'eval_test/predictions.csv')
    if not os.path.exists(p): print('no predictions',name); continue
    acc={'all':[0,0],'near_copy':[0,0],'not_near':[0,0],'unseen':[0,0]}
    for r in csv.DictReader(open(p)):
        t=tier[r['relative_path']]; c=int(r['correct'])
        for k in ('all',t if t!='same_pose' else None,'not_near' if t!='near_copy' else None):
            if k: acc[k][0]+=c; acc[k][1]+=1
    assert key+(b,s) not in runs, name
    runs[key+(b,s)]={k:(100*v[0]/v[1], v[1]) for k,v in acc.items()}
print('runs',len(runs))
def g(P,k,b,t): return [runs[(P,k,b,s)][t][0] for s in (1,2,3)]
def cmp(a,b): return '%.1f vs %.1f (%d/3)'%(round(np.mean(a),1),round(np.mean(b),1),sum(x>y for x,y in zip(a,b)))
print('chip counts', {t:runs[('N',0,'1pct',1)][t][1] for t in ('all','near_copy','not_near','unseen')})
for t in ('all','near_copy','not_near','unseen'):
    print('\n== test chips:',t,'==')
    print(' no SSL', [round(np.mean(g('N',0,b,t)),1) for b in B])
    for P,n in (('S','SARDet'),('F','FAIR'),('V','ATRNet')):
        print(' SSL on',n,'random vs no SSL:',' ; '.join(cmp(g(P,1,b,t),g('N',0,b,t)) for b in B))
        print(' SSL on',n,'brightness vs random:',' ; '.join(cmp(g(P,2,b,t),g(P,1,b,t)) for b in B))
        print(' SSL on',n,'DINOSAR vs random:',' ; '.join(cmp(g(P,4,b,t),g(P,1,b,t)) for b in B))
    for P,n in (('S','SARDet'),('F','FAIR')):
        print(' own chips vs',n,'(random):',' ; '.join(cmp(g('V',1,b,t),g(P,1,b,t)) for b in B))
