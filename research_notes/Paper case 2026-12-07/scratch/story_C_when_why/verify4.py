"""Fourth read-only check: situation numbers used in the story (vehicle size, breadth over condition groups, P5)."""
import json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
d = json.load(open(os.path.join(ROOT, 'CropPlacement/outputs/analysis/situations.json')))
def mean(v): return sum(v)/len(v)
def r1(x): return round(x + 1e-9, 1)
def cmp(e, pool, k, b):
    a = [e[pool][k][b][s] for s in '123']; c = [e[pool]['1'][b][s] for s in '123']
    return r1(mean(a)), r1(mean(c)), sum(x > y for x, y in zip(a, c))
t = d['tests']['ATRNet-STAR']['situations']
for g, e in t['Vehicle size (share of the chip)'].items():
    print('ATRNet-STAR 1pct SSL on SARDet-100K brightness vs random |', g, '%.1f vs %.1f (%d/3)' % cmp(e, 'S', '2', '1pct'))
for pool in 'SF':
    n = up = zero = 0
    for fam, groups in t.items():
        if fam in ('All test pictures', 'Vehicle type'): continue
        for g, e in groups.items():
            try: a, c, x = cmp(e, pool, '2', '1pct')
            except Exception as ex: continue
            n += 1; up += (x == 3); zero += (x == 0)
    print('condition groups (no vehicle types), 1pct, pool', pool, ': 3/3 in', up, 'of', n, '; 0/3 in', zero)
c = d['tests']['SARDet-100K']['situations']
for g, e in c['Crop waste of the source (note 3, P5)'].items():
    print('SARDet-100K chip test 1pct SSL on SARDet-100K brightness vs random |', g, '%.1f vs %.1f (%d/3)' % cmp(e, 'S', '2', '1pct'))
