# Reviewer B: independent re-derivation of story_B numbers from raw files.
import csv, json, glob, os, sys, itertools, math
import numpy as np
ROOT = sys.argv[1]
B = ['1pct','3pct','10pct']
# ---------- frozen ----------
fz = {}
for r in csv.DictReader(open(os.path.join(ROOT,'CropPlacement/outputs/frozen_probe/frozen_probe.csv'))):
    metric = 'test_accuracy' if r['test']=='atrnet' else 'test_mean_per_class_accuracy'
    fz[(r['test'], r['ssl_images'], r['crop_placement'], int(r['split']), r['budget'])] = 100*float(r[metric])
tests = sorted({k[0] for k in fz}); pools = sorted({k[1] for k in fz}); places = sorted({k[2] for k in fz})
print('frozen tests', tests); print('pools', pools); print('places', places); print('n frozen', len(fz))
def fzv(test,pool,place,b): return [fz[(test,pool,place,s,b)] for s in (1,2,3)]
def cmp(a,b):
    return '%.1f vs %.1f (%d/3)' % (round(np.mean(a),1), round(np.mean(b),1), sum(x>y for x,y in zip(a,b)))
print('\n== FROZEN: placement vs random, every test/pool ==')
for t in tests:
    for p in pools:
        if p.startswith('none'): 
            print(t,'no SSL', [round(np.mean(fzv(t,p,'-',b)),1) for b in B]); continue
        rnd = [q for q in places if 'random' in q.lower()][0]
        for q in places:
            if q=='-' : continue
            if q==rnd:
                nos=[k for k in pools if k.startswith('none')][0]
                print(t,'|',p,'| random vs noSSL:', ' ; '.join(cmp(fzv(t,p,q,b), fzv(t,nos,'-',b)) for b in B)); continue
            print(t,'|',p,'|',q,'vs random:', ' ; '.join(cmp(fzv(t,p,q,b), fzv(t,p,rnd,b)) for b in B))
