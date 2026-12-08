# Reviewer C: fine-tuned ATRNet-STAR scores straight from raw run folders (eval_test/metrics.json, history.csv)
import json, glob, os, re, csv, collections, statistics as st
root='SARDet_to_ATR/outputs/finetune'
R={}  # (model,budget,split)->dict
for d in sorted(glob.glob(root+'/*')):
    n=os.path.basename(d)
    mm=re.search(r'_(XA|XF|XI)_cp_([SFV]\d)_',n)
    if mm: model='cp_'+mm.group(2)
    elif re.search(r'^2026120[3-9].*_XN_imagenet_',n): model='base'
    else: continue
    b='1pct' if 'labeled_set_1pct' in n else '10pct' if 'labeled_set_10pct' in n else '3pct'
    s=int(re.search(r'split(\d)',n).group(1)) if 'split' in n else 1
    mj=os.path.join(d,'eval_test','metrics.json')
    if not os.path.exists(mj): print('NO METRICS',n); continue
    met=json.load(open(mj)); cfg=json.load(open(os.path.join(d,'config.json')))
    h=list(csv.DictReader(open(os.path.join(d,'history.csv'))))
    k=(model,b,s)
    if k in R: print('DUPLICATE',k,n,R[k]['name'])
    R[k]=dict(acc=100*met['overall_accuracy'],mpc=100*met['mean_per_class_accuracy'],best=met['checkpoint_epoch'],val=[100*float(x['val_acc']) for x in h],tr=[100*float(x['train_acc']) for x in h],name=n,cfg=cfg)
print('runs found',len(R), collections.Counter(k[0] for k in R))
B=['1pct','3pct','10pct']
def m(a,b,key='acc'): return sum(R[(a,b,s)][key] for s in (1,2,3))/3
def cmp(a,r,key='acc'):
    o=[]
    for b in B:
        d=[R[(a,b,s)][key]-R[(r,b,s)][key] for s in (1,2,3)]
        o.append(f"{m(a,b,key):.2f} vs {m(r,b,key):.2f} ({sum(x>0 for x in d)}/3; {' '.join(f'{x:+.2f}' for x in d)})")
    return ' | '.join(o)
nm={1:'random',2:'brightness',3:'SARMAE',4:'DINOSAR'}
for P in 'SFV':
    print(f'pool {P} random vs no SSL:',cmp(f'cp_{P}1','base'))
    for k in (2,3,4): print(f'pool {P} {nm[k]} vs random:',cmp(f'cp_{P}{k}',f'cp_{P}1'))
    print(f'pool {P} brightness vs DINOSAR:',cmp(f'cp_{P}2',f'cp_{P}4'))
print('--- mean per class, S2 vs S1:',cmp('cp_S2','cp_S1','mpc'))
# best epoch and final train acc
for mdl in ['base','cp_S1','cp_S2','cp_F1','cp_F2']:
    for b in B:
        print(mdl,b,'best epochs',[R[(mdl,b,s)]['best'] for s in (1,2,3)],'final train acc',[round(R[(mdl,b,s)]['tr'][-1],1) for s in (1,2,3)],'epochs',[len(R[(mdl,b,s)]['val']) for s in (1,2,3)])
# val curves
def curve(mdl,b): return [sum(R[(mdl,b,s)]['val'][e] for s in (1,2,3))/3 for e in range(30)]
for P in 'SF':
    for b in B:
        a=curve(f'cp_{P}2',b); r=curve(f'cp_{P}1',b)
        lead=[x-y for x,y in zip(a,r)]
        print(f'val curve pool {P} {b}: ep1 {a[0]:.1f} vs {r[0]:.1f}; ep12 {a[11]:.1f} vs {r[11]:.1f}; ep30 {a[29]:.1f} vs {r[29]:.1f}; lead 1-5 {sum(lead[:5])/5:+.2f}, 6-15 {sum(lead[5:15])/10:+.2f}, 16-30 {sum(lead[15:])/15:+.2f}')
# last 5 epochs slope of val at 1pct (is it still rising?)
for mdl in ['cp_S1','cp_S2']:
    c=curve(mdl,'1pct'); print(mdl,'1pct val at ep 10,15,20,25,30:',[round(c[i],1) for i in (9,14,19,24,29)])
    c=curve(mdl,'10pct'); print(mdl,'10pct val at ep 10,15,20,25,30:',[round(c[i],1) for i in (9,14,19,24,29)])
c=R[('cp_S2','1pct',1)]['cfg']; print(json.dumps(c,indent=0)[:1500])
# 6 pairs fine-tuned
for P in 'SF':
    for s in (1,2,3):
        a=sum(R[(f'cp_{P}2',b,s)]['acc'] for b in B)/3; r=sum(R[(f'cp_{P}1',b,s)]['acc'] for b in B)/3
        print('pair',P,s,f'{a:.2f} vs {r:.2f}')
# dump for later
json.dump({'|'.join(map(str,k)):{'acc':v['acc'],'mpc':v['mpc']} for k,v in R.items()},open('research_notes/Paper case 2026-12-07/scratch/reviewer_C_when_why/ft_atr.json','w'))
