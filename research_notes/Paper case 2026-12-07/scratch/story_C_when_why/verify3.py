"""Third read-only check: pooled 6-pair counts, gap closed, frozen-vs-fine-tuned rank agreement, n_train, validation-set frozen scores, sensitivity, rounding edges."""
import csv, json, os
ROOT = os.path.abspath(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', '..', '..', '..'))
def p(*a): return os.path.join(ROOT, *a)
def mean(v): return sum(v)/len(v)
BUD = ['1pct','3pct','10pct']
rows = list(csv.DictReader(open(p('CropPlacement/outputs/frozen_probe/frozen_probe.csv'))))
FZ = {}; VAL = {}; NTR = {}; L2 = {}
for r in rows:
    k = (r['test'], r['model'], r['budget'], int(r['split']))
    FZ[k] = 100*float(r['test_accuracy'] if r['test']=='atrnet' else r['test_mean_per_class_accuracy'])
    VAL[k] = 100*float(r['val_accuracy']); NTR[(r['test'], r['budget'])] = int(r['n_train']); L2[k] = r['chosen_l2']
print('n_train', {k: v for k, v in NTR.items()})
for b, n in [(b, NTR[('atrnet', b)]) for b in BUD]:
    import math
    print(b, 'n_train', n, 'updates in 30 epochs, batch 64: floor', 30*(n//64), 'ceil', 30*math.ceil(n/64))
d = json.load(open(p('tracker/data/classification.json')))
FT = {m['id']: {k: v['acc'] for k, v in m['cells'].items()} for m in d['methods'] if m['id'].startswith('x_cp_')}
def fz(m, b): return [FZ[('atrnet', m, b, s)] for s in (1,2,3)]
def ft(m, b): return [FT[m]['%s/%d' % (b, s)] for s in (1,2,3)]
print('raw means frozen SARMAE FAIR 1pct', mean(fz('cp_F3','1pct')), 'random', mean(fz('cp_F1','1pct')))
# pooled 6 SSL-model pairs (each pair's difference averaged over its 3 label amounts)
for k, nm in [('2','brightness'),('4','DINOSAR'),('3','SARMAE')]:
    for mode, get, pre in [('frozen', fz, 'cp_'), ('fine-tuned', ft, 'x_cp_')]:
        pm = []
        for P in 'SF':
            for s in range(3):
                pm.append(mean([get(pre+P+k, b)[s] - get(pre+P+'1', b)[s] for b in BUD]))
        print(nm, mode, 'pairs higher %d/6, mean %+.2f, min %+.2f, max %+.2f' % (sum(x>0 for x in pm), mean(pm), min(pm), max(pm)))
# gap closed
for P in 'SF':
    for k in '24':
        out = []
        for b in BUD:
            r, pl, ind = mean(fz('cp_%s1'%P, b)), mean(fz('cp_%s%s'%(P,k), b)), mean(fz('cp_V1', b))
            out.append('%.0f%%' % (100*(pl-r)/(ind-r)))
        print('gap closed', P, k, out)
# rank agreement frozen vs fine-tuned inside scene pools, after removing pool-and-repeat means (24 models)
def rank(v):
    o = sorted(range(len(v)), key=lambda i: v[i]); r = [0]*len(v); i = 0
    while i < len(o):
        j = i
        while j+1 < len(o) and v[o[j+1]] == v[o[i]]: j += 1
        for t in range(i, j+1): r[o[t]] = (i+j)/2.0+1
        i = j+1
    return r
def pearson(a, b):
    ma, mb = mean(a), mean(b)
    return sum((x-ma)*(y-mb) for x, y in zip(a, b)) / (sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))**0.5
for b in BUD:
    A, B = [], []
    for P in 'SF':
        for s in range(3):
            f = [fz('cp_%s%s'%(P,k), b)[s] for k in '1234']; t = [ft('x_cp_%s%s'%(P,k), b)[s] for k in '1234']
            A += [x-mean(f) for x in f]; B += [x-mean(t) for x in t]
    print(b, 'within scene pool rank agreement frozen vs fine-tuned (24 models): %.2f' % pearson(rank(A), rank(B)))
# validation-set frozen scores
for P in 'SF':
    print('val frozen', P, ' | '.join('%.1f vs %.1f (%d/3)' % (mean([VAL[('atrnet','cp_%s2'%P,b,s)] for s in (1,2,3)]), mean([VAL[('atrnet','cp_%s1'%P,b,s)] for s in (1,2,3)]), sum(VAL[('atrnet','cp_%s2'%P,b,s)] > VAL[('atrnet','cp_%s1'%P,b,s)] for s in (1,2,3))) for b in BUD))
# sensitivity of plain-background share (small crops)
for pool, fn in [('S','sardet'),('F','fair_tiles'),('V','atrnet')]:
    m = json.load(open(p('CropPlacement/outputs/measure/%s.json'%fn)))['summary']['all']['crops']
    for cfg, c in m.items():
        if cfg[1] in '12':
            print(cfg, {px: round(100*c['local']['sensitivity'][px]['background'], 1) for px in ('8','16','32')})
# frozen vs fine-tuned of the same model: any exception?
exc = 0
for mdl in ['S1','S2','S3','S4','F1','F2','F3','F4','V1','V2','V3','V4']:
    for b in BUD:
        for s in range(3):
            exc += fz('cp_'+mdl, b)[s] >= ft('x_cp_'+mdl, b)[s]
print('frozen >= fine-tuned exceptions on ATRNet-STAR (36 SSL models x 3 label amounts):', exc)
