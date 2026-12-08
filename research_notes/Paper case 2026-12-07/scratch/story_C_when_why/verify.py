"""Read-only re-check of every number used in story_C_when_why.md.
Run: python verify.py  (from anywhere; repo root is found from this file's location)."""
import csv, json, os, sys, glob
from collections import defaultdict
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
def p(*a): return os.path.join(ROOT, *a)
BUD = ['1pct', '3pct', '10pct']
FIND = {'1': 'random', '2': 'brightness', '3': 'SARMAE', '4': 'DINOSAR'}
POOLN = {'S': 'SARDet-100K', 'F': 'FAIR-CSAR', 'V': 'ATRNet-STAR'}
def r1(x): return round(x + 1e-9, 1)
def mean(v): return sum(v) / len(v)

# ---------- frozen probe ----------
rows = list(csv.DictReader(open(p('CropPlacement/outputs/frozen_probe/frozen_probe.csv'))))
print('frozen rows', len(rows))
print('distinct models', sorted(set(r['model'] for r in rows)))
print('distinct tests', sorted(set(r['test'] for r in rows)))
FZ = {}  # (test, model, budget, split) -> score in % (headline metric)
for r in rows:
    metric = 'test_accuracy' if r['test'] == 'atrnet' else 'test_mean_per_class_accuracy'
    FZ[(r['test'], r['model'], r['budget'], int(r['split']))] = 100 * float(r[metric])
def fz(test, model, b): return [round(FZ[(test, model, b, s)], 2) for s in (1, 2, 3)]

# ---------- fine-tuned (tracker) ----------
def load_tracker(name, key):
    d = json.load(open(p('tracker/data/%s.json' % name)))
    out = {}
    for m in d['methods']:
        out[m['id']] = {k: v.get(key) for k, v in m['cells'].items() if isinstance(v, dict)}
    return out
FT = {'atrnet': load_tracker('classification', 'acc'), 'sardet': load_tracker('chips', None), 'fair': load_tracker('fair_chips', None)}
# find chip metric keys
d = json.load(open(p('tracker/data/chips.json')))
m0 = [m for m in d['methods'] if m['id'] == 'c_cp_S1'][0]
print('chips cell keys', list(list(m0['cells'].values())[0].keys())[:14])
d = json.load(open(p('tracker/data/detection.json')))
m0 = [m for m in d['methods'] if m['id'] == 'd_cp_S1'][0]
print('det cell keys', list(list(m0['cells'].values())[0].keys())[:14])

def load_cells(name, key, scale=1.0):
    d = json.load(open(p('tracker/data/%s.json' % name)))
    out = {}
    for m in d['methods']:
        out[m['id']] = {k: (None if v.get(key) is None else scale * v[key]) for k, v in m['cells'].items() if isinstance(v, dict)}
    return out, d
FTA, DA = load_cells('classification', 'acc')
FTC, DC = load_cells('chips', 'acc')
FTF, DF = load_cells('fair_chips', 'acc')
FTD, DD = load_cells('detection', 'map', 100.0)
def ft(tab, mid, b):
    return [round(tab[mid]['%s/%d' % (b, s)], 2) for s in (1, 2, 3)]

def cmp(a, b):
    """a, b lists of 3 per-repeat scores -> 'ma vs mb (x/3; diffs)'"""
    ma, mb = r1(mean(a)), r1(mean(b))
    x = sum(1 for i in range(3) if a[i] > b[i])
    diffs = ', '.join('%+.2f' % (a[i] - b[i]) for i in range(3))
    return '%.1f vs %.1f (%d/3; %s)' % (ma, mb, x, diffs)

print('\n=== FROZEN PROBE, finder vs random crops ===')
for test in ['atrnet', 'sardet_chips', 'fair_chips']:
    for P in 'SFV':
        for k in '234':
            line = []
            for b in BUD:
                line.append(cmp(fz(test, 'cp_%s%s' % (P, k), b), fz(test, 'cp_%s1' % P, b)))
            print('%-12s SSL on %-11s %-10s vs random | ' % (test, POOLN[P], FIND[k]) + ' | '.join(line))
print('\nfrozen brightness vs DINOSAR, atrnet')
for P in 'SFV':
    print(POOLN[P], ' | '.join(cmp(fz('atrnet', 'cp_%s2' % P, b), fz('atrnet', 'cp_%s4' % P, b)) for b in BUD))
print('\nfrozen levels (means)')
for test in ['atrnet', 'sardet_chips', 'fair_chips']:
    for mdl in ['imagenet', 'cp_S1', 'cp_F1', 'cp_V1']:
        print(test, mdl, [r1(mean(fz(test, mdl, b))) for b in BUD])
print('frozen random vs imagenet atrnet')
for P in 'SFV':
    print(POOLN[P], ' | '.join(cmp(fz('atrnet', 'cp_%s1' % P, b), fz('atrnet', 'imagenet', b)) for b in BUD))

print('\n=== FINE-TUNED, finder vs random crops ===')
for name, tab, pre, base in [('atrnet', FTA, 'x_cp_', 'x_cp_base'), ('sardet_chips', FTC, 'c_cp_', 'c_base'), ('fair_chips', FTF, 'f_cp_', 'f_base'), ('detection', FTD, 'd_cp_', 'd_base')]:
    for P in 'SFV':
        if pre + P + '1' not in tab: print(name, POOLN[P], 'not in tracker'); continue
        for k in '234':
            try:
                print('%-12s SSL on %-11s %-10s vs random | ' % (name, POOLN[P], FIND[k]) + ' | '.join(cmp(ft(tab, pre + P + k, b), ft(tab, pre + P + '1', b)) for b in BUD))
            except Exception as e:
                print(name, POOLN[P], FIND[k], 'missing', repr(e))
        try:
            print('%-12s SSL on %-11s random vs no SSL    | ' % (name, POOLN[P]) + ' | '.join(cmp(ft(tab, pre + P + '1', b), ft(tab, base, b)) for b in BUD))
        except Exception as e:
            print(name, POOLN[P], 'random vs base missing', repr(e))
    print(name, 'no SSL', [r1(mean(ft(tab, base, b))) for b in BUD])

# ---------- crop contents ----------
print('\n=== CROP CONTENTS (measure) ===')
MEAS = {}
for pool, fn in [('S', 'sardet'), ('F', 'fair_tiles'), ('V', 'atrnet')]:
    m = json.load(open(p('CropPlacement/outputs/measure/%s.json' % fn)))
    al = m['summary']['all']
    print(POOLN[pool], 'pictures', al['pictures'], 'without labeled object', al['pictures_without_labeled_object'], 'seed', m['meta']['seed'], 'epoch', m['meta']['epoch'])
    for cfg, c in al['crops'].items():
        k = cfg[1]
        loc = c['local']['share']; glo = c['global']['share']
        MEAS[(pool, k)] = loc
        print('  %-22s local: centre %.1f whole %.1f part %.1f bright_no_obj %.1f background %.1f | global background %.1f' % (cfg, 100*loc['object_centre'], 100*loc['object_whole'], 100*loc['object_part'], 100*loc['bright_no_object'], 100*loc['background'], 100*glo['background']))
    for f, s in al['spots'].items():
        cnt = s['pictures_by_spot_count']; n = sum(cnt.values())
        print('  spots %-10s >=1 spot %.1f%%  exactly1 %.1f%%  five %.1f%%  mean %.2f  on labeled object %.1f%%  objects with a spot %.1f%%' % (f, 100*(n-cnt.get('0',0))/n, 100*cnt.get('1',0)/n, 100*cnt.get('5',0)/n, s['spots']/n, 100*s['spots_on_labeled_object'], 100*s['labeled_objects_with_a_spot']))

# ---------- dose vs gain ----------
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v)
    i = 0
    while i < len(o):
        j = i
        while j+1 < len(o) and v[o[j+1]] == v[o[i]]: j += 1
        for t in range(i, j+1): r[o[t]] = (i+j)/2.0 + 1
        i = j+1
    return r
def pearson(a, b):
    ma, mb = mean(a), mean(b)
    num = sum((x-ma)*(y-mb) for x, y in zip(a, b)); den = (sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**0.5
    return num/den
def spearman(a, b): return pearson(rank(a), rank(b))
print('\n=== DOSE (drop in plain-background small crops) vs gain on ATRNet-STAR test ===')
pts = []
for P in 'SFV':
    for k in '234':
        drop = 100*(MEAS[(P,'1')]['background'] - MEAS[(P,k)]['background'])
        objrise = 100*((MEAS[(P,k)]['object_centre']+MEAS[(P,k)]['object_whole']) - (MEAS[(P,'1')]['object_centre']+MEAS[(P,'1')]['object_whole']))
        g = {b: mean([x-y for x, y in zip(fz('atrnet','cp_%s%s'%(P,k),b), fz('atrnet','cp_%s1'%P,b))]) for b in BUD}
        gft = {b: mean([x-y for x, y in zip(ft(FTA,'x_cp_%s%s'%(P,k),b), ft(FTA,'x_cp_%s1'%P,b))]) for b in BUD}
        pts.append((P, k, drop, objrise, g, gft))
        print('%-11s %-10s drop %.1f objrise %+.1f frozen gain %s  ft gain %s' % (POOLN[P], FIND[k], drop, objrise, ['%+.2f'%g[b] for b in BUD], ['%+.2f'%gft[b] for b in BUD]))
for b in BUD:
    print(b, 'Spearman drop vs frozen gain 9 pts %.2f; 6 scene pts %.2f; objrise vs frozen 9 pts %.2f; drop vs ft gain 9 pts %.2f' % (
        spearman([x[2] for x in pts], [x[4][b] for x in pts]),
        spearman([x[2] for x in pts if x[0] != 'V'], [x[4][b] for x in pts if x[0] != 'V']),
        spearman([x[3] for x in pts], [x[4][b] for x in pts]),
        spearman([x[2] for x in pts], [x[5][b] for x in pts])))

# ---------- looks ----------
print('\n=== LOOKS (where frozen models respond) ===')
L = defaultdict(dict)
for r in csv.DictReader(open(p('CropPlacement/outputs/analysis/looks_per_model.csv'))):
    L[(r['test'], r['pool'], r['finder'])][int(r['split'])] = r
for test in ['atrnet', 'sardet', 'fair']:
    r = L[(test, '-', '0')][0]
    print(test, 'ImageNet start: mass', r['mass_in_boxes_pct'], 'box area', r['box_area_pct'], 'peak', r['peak_in_box_pct'], 'obj_vs_empty', r['object_vs_empty_pct'])
    for P in 'SFV':
        for k in '1234':
            d = L.get((test, P, k))
            if not d: continue
            def col(c): return [float(d[s][c]) for s in (1,2,3)] if d[1][c] != '' else None
            mass, peak, oe, obe = col('mass_in_boxes_pct'), col('peak_in_box_pct'), col('object_vs_empty_pct'), col('object_vs_bright_empty_pct')
            base = L[(test, P, '1')]
            def bcol(c): return [float(base[s][c]) for s in (1,2,3)] if base[1][c] != '' else None
            def x3(a, b): return sum(1 for i in range(3) if a[i] > b[i]) if a and b else None
            print('  %-6s SSL on %-11s %-10s mass %.2f (%s/3 vs random)  peak %.1f (%s/3)  obj_vs_empty %s (%s/3) obj_vs_bright_empty %s' % (test, POOLN[P], FIND[k], mean(mass), x3(mass, bcol('mass_in_boxes_pct')), mean(peak), x3(peak, bcol('peak_in_box_pct')), ('%.2f' % mean(oe)) if oe else '-', x3(oe, bcol('object_vs_empty_pct')), ('%.2f' % mean(obe)) if obe else '-'))

# ---------- learning curves (validation, ATRNet-STAR fine-tune) ----------
print('\n=== FINE-TUNE VALIDATION CURVES, ATRNet-STAR, random vs brightness ===')
def curve(mid, b):
    cs = [DAc[mid]['%s/%d' % (b, s)] for s in (1,2,3)]
    return [100*mean([c[e] for c in cs]) for e in range(len(cs[0]))]
DAc = {m['id']: {k: v.get('val_curve') for k, v in m['cells'].items()} for m in DA['methods']}
for P in 'SF':
    for b in BUD:
        a, c = curve('x_cp_%s1' % P, b), curve('x_cp_%s2' % P, b)
        d = [y-x for x, y in zip(a, c)]
        print('SSL on %-11s %-5s epochs %d | ep1 %.1f vs %.1f | ep3 %.1f vs %.1f | ep5 %.1f vs %.1f | ep12 %.1f vs %.1f | ep20 %.1f vs %.1f | ep30 %.1f vs %.1f | lead ep1-5 %+.1f ep6-15 %+.1f ep16-30 %+.1f' % (
            POOLN[P], b, len(a), a[0], c[0], a[2], c[2], a[4], c[4], a[11], c[11], a[19], c[19], a[29], c[29], mean(d[:5]), mean(d[5:15]), mean(d[15:30])))

# ---------- SSL loss ----------
print('\n=== SSL final-epoch loss ===')
for d in sorted(glob.glob(p('CropPlacement/outputs/ssl/*/history.csv'))):
    rr = list(csv.DictReader(open(d)))
    if not rr: continue
    last = rr[-1]
    lk = [k for k in last if 'loss' in k.lower()]
    print(os.path.basename(os.path.dirname(d)), 'epochs', len(rr), {k: last[k] for k in lk})
