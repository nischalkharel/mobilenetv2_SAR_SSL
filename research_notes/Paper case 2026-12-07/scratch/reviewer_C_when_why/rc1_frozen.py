# Reviewer C: independent re-derivation of frozen-probe numbers from frozen_probe.csv
import csv, collections, itertools, statistics as st
rows=list(csv.DictReader(open('CropPlacement/outputs/frozen_probe/frozen_probe.csv')))
metric={'atrnet':'test_accuracy','sardet_chips':'test_mean_per_class_accuracy','fair_chips':'test_mean_per_class_accuracy'}
vmetric={'atrnet':'val_accuracy','sardet_chips':'val_mean_per_class_accuracy','fair_chips':'val_mean_per_class_accuracy'}
T={};V={};L2={}
for r in rows:
    k=(r['test'],r['model'],r['budget'],int(r['split']))
    T[k]=100*float(r[metric[r['test']]]); V[k]=100*float(r[vmetric[r['test']]]); L2[k]=r['chosen_l2']
B=['1pct','3pct','10pct']
def m(test,model,b,D=T): return sum(D[(test,model,b,s)] for s in (1,2,3))/3
def cmp(test,a,b_,D=T):
    out=[]
    for b in B:
        wins=sum(D[(test,a,b,s)]>D[(test,b_,b,s)] for s in (1,2,3))
        diffs=[D[(test,a,b,s)]-D[(test,b_,b,s)] for s in (1,2,3)]
        out.append(f"{m(test,a,b,D):.2f} vs {m(test,b_,b,D):.2f} ({wins}/3; diffs {' '.join(f'{d:+.2f}' for d in diffs)})")
    return ' | '.join(out)
names={1:'random',2:'brightness',3:'SARMAE',4:'DINOSAR'}
for test in ['atrnet','sardet_chips','fair_chips']:
    print('=== TEST',test)
    for P in 'SFV':
        print(f'  pool {P}: random vs imagenet: ',cmp(test,f'cp_{P}1','imagenet'))
        for k in (2,3,4):
            print(f'  pool {P}: {names[k]} vs random: ',cmp(test,f'cp_{P}{k}',f'cp_{P}1'))
        print(f'  pool {P}: brightness vs DINOSAR: ',cmp(test,f'cp_{P}2',f'cp_{P}4'))
print('=== validation (atrnet) S2 vs S1:',cmp('atrnet','cp_S2','cp_S1',V))
print('=== validation (atrnet) F2 vs F1:',cmp('atrnet','cp_F2','cp_F1',V))
# chip counts for brightness vs random
c33=c03=n=0
for test in ['sardet_chips','fair_chips']:
    for P in 'SFV':
        for b in B:
            w=sum(T[(test,f'cp_{P}2',b,s)]>T[(test,f'cp_{P}1',b,s)] for s in (1,2,3)); n+=1; c33+=w==3; c03+=w==0
print('chip comparisons brightness vs random:',n,'3/3:',c33,'0/3:',c03)
# same for all three finders
for k in (2,3,4):
    c=collections.Counter()
    for test in ['sardet_chips','fair_chips']:
        for P in 'SFV':
            for b in B:
                w=sum(T[(test,f'cp_{P}{k}',b,s)]>T[(test,f'cp_{P}1',b,s)] for s in (1,2,3)); c[w]+=1
    print(' chip wins histogram',names[k],dict(c))
# paired-diff SD, pooled, brightness vs random on atrnet in scene pools
import math
sds=[]
alld=[]
for P in 'SF':
    for b in B:
        d=[T[('atrnet',f'cp_{P}2',b,s)]-T[('atrnet',f'cp_{P}1',b,s)] for s in (1,2,3)]
        sds.append(st.variance(d)); alld+=d
print('pooled SD of paired diff (scene pools, atrnet, brightness-random):',math.sqrt(sum(sds)/len(sds)),'min diff',min(alld),'max',max(alld))
# per-model across-split SD of raw scores
for mdl in ['cp_S1','cp_S2','cp_F1','cp_F2','cp_V1','cp_V2']:
    print(mdl,[round(st.stdev([T[('atrnet',mdl,b,s)] for s in (1,2,3)]),2) for b in B])
# gap closed
for P in 'SF':
    a=m('atrnet',f'cp_{P}2','10pct');r=m('atrnet',f'cp_{P}1','10pct');v=m('atrnet','cp_V1','10pct')
    print('gap closed',P,(a-r)/(v-r))
# L2 chosen: does it differ between pairs?
print('L2 chosen atrnet S1:',[L2[('atrnet','cp_S1',b,s)] for b in B for s in (1,2,3)])
print('L2 chosen atrnet S2:',[L2[('atrnet','cp_S2',b,s)] for b in B for s in (1,2,3)])
print('L2 chosen atrnet F1:',[L2[('atrnet','cp_F1',b,s)] for b in B for s in (1,2,3)])
print('L2 chosen atrnet F2:',[L2[('atrnet','cp_F2',b,s)] for b in B for s in (1,2,3)])
# 6 pairs avg over budgets
for P in 'SF':
    for s in (1,2,3):
        a=sum(T[('atrnet',f'cp_{P}2',b,s)] for b in B)/3; r=sum(T[('atrnet',f'cp_{P}1',b,s)] for b in B)/3
        print('pair',P,s,f'{a:.2f} vs {r:.2f}')
# scene-pool comparisons: F vs S
print('F1 vs S1',cmp('atrnet','cp_F1','cp_S1')); print('F2 vs S2',cmp('atrnet','cp_F2','cp_S2'))
# V-pool models on chip tests and scene-pool models: placement vs random frozen means for all
