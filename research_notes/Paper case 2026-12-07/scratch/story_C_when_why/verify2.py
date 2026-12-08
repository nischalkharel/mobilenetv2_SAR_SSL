"""Second read-only check: SSL feature probes, looks sign counts, offsets (from the why agent's cache), per-label-amount ratios."""
import json, os, glob, csv
from collections import defaultdict
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
def p(*a): return os.path.join(ROOT, *a)
def mean(v): return sum(v)/len(v)
pr = defaultdict(dict)
for d in glob.glob(p('CropPlacement/outputs/probes/*/probe_results.json')):
    name = os.path.basename(os.path.dirname(d)); key = name[:2]; split = int(name[-1])
    pr[key][split] = json.load(open(d))
for P in 'SF':
    for k in '1234':
        d = pr[P+k]; b = pr[P+'1']
        src = [100*d[s]['source_probe_acc'] for s in (1,2,3)]; bsrc = [100*b[s]['source_probe_acc'] for s in (1,2,3)]
        er = [d[s]['effective_rank'] for s in (1,2,3)]; ber = [b[s]['effective_rank'] for s in (1,2,3)]
        print(P+k, 'source probe %.1f (%d/3 above random)  effective rank %.0f (%d/3 above random)' % (mean(src), sum(x>y for x,y in zip(src,bsrc)), mean(er), sum(x>y for x,y in zip(er,ber))))
# looks: count model pairs where placed > random in mass_in_boxes
L = defaultdict(dict)
for r in csv.DictReader(open(p('CropPlacement/outputs/analysis/looks_per_model.csv'))):
    L[(r['test'], r['pool'], r['finder'])][int(r['split'])] = float(r['mass_in_boxes_pct'])
for k, nm in [('2','brightness'),('3','SARMAE'),('4','DINOSAR')]:
    up = tot = 0
    for t in ['atrnet','sardet','fair']:
        for P in 'SFV':
            for s in (1,2,3):
                tot += 1; up += L[(t,P,k)][s] > L[(t,P,'1')][s]
    print(nm, 'mass in boxes higher than random in', up, 'of', tot, 'model pairs (3 test sets x 3 pools x 3 repeats)')
# vehicle offsets from the why agent's cache
try:
    import numpy as np
    z = np.load(p('research_notes/Paper case 2026-12-07/scratch/why/atr_test_geom.npz'), allow_pickle=True)
    print('npz keys', list(z.keys()), {k: z[k].shape for k in z.keys()})
except Exception as e:
    print('npz', repr(e))
