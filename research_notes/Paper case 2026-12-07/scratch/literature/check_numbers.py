"""Read-only check of the headline numbers quoted in 4_literature.md.
Sources: CropPlacement/outputs/frozen_probe/frozen_probe.csv, tracker/data/classification.json"""
import csv, json, sys, collections
root = sys.argv[1]
rows = list(csv.DictReader(open(root + '/CropPlacement/outputs/frozen_probe/frozen_probe.csv')))
print('frozen crop_placement values:', sorted(set(r['crop_placement'] for r in rows)))
print('frozen ssl_images values:', sorted(set(r['ssl_images'] for r in rows)))
def fro(test, ssl, place, budget):
    return {int(r['split']): 100*float(r['test_accuracy']) for r in rows
            if r['test']==test and r['ssl_images']==ssl and r['crop_placement']==place and r['budget']==budget}
places = sorted(set(r['crop_placement'] for r in rows))
for ssl in sorted(set(r['ssl_images'] for r in rows)):
    if ssl.startswith('none'): continue
    for b in ['1pct','3pct','10pct']:
        base = fro('atrnet', ssl, [p for p in places if 'random' in p][0], b)
        line = f'FROZEN atrnet | SSL {ssl} | {b} | random {sum(base.values())/len(base):.1f}'
        for p in places:
            if 'random' in p or p=='-': continue
            v = fro('atrnet', ssl, p, b)
            if not v: continue
            wins = sum(v[s] > base[s] for s in v)
            line += f' | {p} {sum(v.values())/len(v):.1f} ({wins}/{len(v)})'
        print(line)
d = json.load(open(root + '/tracker/data/classification.json'))
m = {x['id']: x for x in d['methods']}
print('method keys:', list(d['methods'][0].keys()))
def cells(mid):
    x = m[mid]
    for k in ('cells','scores','results'):
        if k in x: return x[k]
    return None
ids = [i for i in m if 'cp_' in i]
print('cp ids:', ids)
c = cells(ids[0]); print('example cell:', list(c.items())[:2] if c else None)

print('--- fine-tuned, ATRNet-STAR test, overall accuracy (tracker/data/classification.json) ---')
def ft(mid, b):
    return {int(k.split('/')[1]): v['acc'] for k, v in m[mid]['cells'].items()
            if k.split('/')[0]==b and v.get('status')=='completed' and v.get('acc') is not None}
names = {'1':'random','2':'brightness','3':'SARMAE','4':'DINOSAR map'}
for b in ['1pct','3pct','10pct']:
    base = ft('x_cp_base', b)
    print(f'FT {b} ImageNet start (no SSL): {sum(base.values())/len(base):.1f} (n={len(base)})')
    for P in 'SFV':
        r = ft(f'x_cp_{P}1', b)
        line = f'FT {b} pool {P} | random {sum(r.values())/len(r):.1f} (n={len(r)})'
        for k in '234':
            v = ft(f'x_cp_{P}{k}', b)
            wins = sum(v[s] > r[s] for s in v if s in r)
            line += f' | {names[k]} {sum(v.values())/len(v):.1f} ({wins}/{len(v)})'
        print(line)
