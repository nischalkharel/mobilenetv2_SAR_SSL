# Reviewer B: fine-tuned ATRNet-STAR test scores rebuilt from raw run folders, compared with tracker json.
import json, glob, os, sys, re
import numpy as np
ROOT = sys.argv[1]
B = ['1pct','3pct','10pct']
def cmp(a,b): return '%.1f vs %.1f (%d/3)' % (round(np.mean(a),1), round(np.mean(b),1), sum(x>y for x,y in zip(a,b)))
raw = {}
dups = 0
for d in sorted(glob.glob(os.path.join(ROOT,'SARDet_to_ATR/outputs/finetune/*_cp_*'))):
    name = os.path.basename(d)
    m = re.search(r'_(X[AFI])_cp_([SFV])([1-4])_', name)
    if not m: print('skip', name); continue
    cfg = json.load(open(os.path.join(d,'config.json')))
    tc = cfg['data']['train_csv']
    b = '1pct' if '1pct' in tc and '10pct' not in tc else ('10pct' if '10pct' in tc else '3pct')
    sm = re.search(r'_split([23])_', name); s = int(sm.group(1)) if sm else 1
    ri = json.load(open(os.path.join(d,'run_info.json')))
    assert ri['status']=='completed', name
    assert ri['initialization']['ssl_record']['split']==s, (name, ri['initialization']['ssl_record']['split'])
    met = json.load(open(os.path.join(d,'eval_test/metrics.json')))
    key = (m.group(2), int(m.group(3)), b, s)
    if key in raw: dups += 1
    raw[key] = 100*met['overall_accuracy']
print('raw runs', len(raw), 'dups', dups, 'train csvs seen:', )
T = json.load(open(os.path.join(ROOT,'tracker/data/classification.json')))
meth = {m['id']: m for m in T['methods']}
def tr(mid,b): return [meth[mid]['cells']['%s/%d'%(b,s)]['acc'] for s in (1,2,3)]
mx = 0
for (P,k,b,s),v in raw.items():
    t = meth['x_cp_%s%d'%(P,k)]['cells']['%s/%d'%(b,s)]['acc']
    mx = max(mx, abs(t-v))
print('max |tracker - raw| over', len(raw), 'ATRNet fine-tunes: %.4f'%mx)
base = {b: tr('x_cp_base',b) for b in B}
print('no SSL ref runs:', [meth['x_cp_base']['cells']['%s/%d'%(b,s)]['run'] for b in B for s in (1,2,3)][:3])
print('no SSL fine-tuned:', [round(np.mean(base[b]),1) for b in B], 'per split', {b:[round(x,2) for x in base[b]] for b in B})
def rv(P,k,b): return [raw[(P,k,b,s)] for s in (1,2,3)]
names = {1:'random',2:'brightness',3:'SARMAE',4:'DINOSAR'}; pn={'S':'SARDet','F':'FAIR','V':'ATRNet'}
for P in 'SFV':
    print(pn[P],'random vs no SSL:', ' ; '.join(cmp(rv(P,1,b), base[b]) for b in B))
    for k in (2,3,4):
        print(pn[P],names[k],'vs random:', ' ; '.join(cmp(rv(P,k,b), rv(P,1,b)) for b in B), '| per-split diffs 1pct', [round(x-y,2) for x,y in zip(rv(P,k,'1pct'), rv(P,1,'1pct'))])
for P in 'SF':
    print('ATRNet pool vs',pn[P],'pool, random:', ' ; '.join(cmp(rv('V',1,b), rv(P,1,b)) for b in B))
print('FAIR vs SARDet pool random:', ' ; '.join(cmp(rv('F',1,b), rv('S',1,b)) for b in B))
for P in 'SF':
    print(pn[P],'brightness vs no SSL:', ' ; '.join(cmp(rv(P,2,b), base[b]) for b in B))
# share of gap recovered (unrounded)
for P in 'SF':
    print(pn[P],'share of gap to own-chip recovered by brightness (fine-tuned):', [round(100*(np.mean(rv(P,2,b))-np.mean(rv(P,1,b)))/(np.mean(rv('V',1,b))-np.mean(rv(P,1,b)))) for b in B])
# paired diffs & noise
print('\npaired per-split differences brightness - random, fine-tuned:')
for P in 'SFV':
    for b in B:
        d = np.array(rv(P,2,b))-np.array(rv(P,1,b))
        print(' ',pn[P],b,[round(x,2) for x in d],'mean %.2f sd %.2f t=%.2f'%(d.mean(), d.std(ddof=1), d.mean()/(d.std(ddof=1)/np.sqrt(3))))
# learning curves
print('\nLearning curves val acc, SARDet pool random vs brightness')
for b,tag in (('10pct','labeled_set_10pct'),('1pct','labeled_set_1pct')):
    cur = {}
    for k in (1,2):
        arr=[]
        for d in sorted(glob.glob(os.path.join(ROOT,'SARDet_to_ATR/outputs/finetune/*XA_cp_S%d_*%s*'%(k,tag)))):
            import csv
            arr.append([100*float(r['val_acc']) for r in csv.DictReader(open(os.path.join(d,'history.csv')))])
        assert len(arr)==3, len(arr)
        cur[k]=np.array(arr).mean(0)
    print(b,'epoch1 %.1f vs %.1f; epoch12 %.1f vs %.1f; epoch30 %.1f vs %.1f'%(cur[1][0],cur[2][0],cur[1][11],cur[2][11],cur[1][29],cur[2][29]))
    dd = cur[2]-cur[1]
    print(b,'mean lead ep1-5 %.1f, 6-15 %.1f, 16-30 %.1f'%(dd[:5].mean(), dd[5:15].mean(), dd[15:].mean()))
    print(b,'max of val curve (best epoch mean) random %.1f brightness %.1f'%(np.max(cur[1]),np.max(cur[2])))
