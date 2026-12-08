import csv, collections
rows=list(csv.DictReader(open('CropPlacement/outputs/analysis/looks_per_model.csv')))
print(collections.Counter((r['test'],r['pool'],r['finder']) for r in rows).most_common(3), len(rows))
print(sorted(set((r['pool'],r['finder'],r['model']) for r in rows)))
D={(r['test'],r['pool'],r['finder'],r['split']):r for r in rows}
tests=sorted(set(r['test'] for r in rows)); pools=[p for p in sorted(set(r['pool'] for r in rows)) if p!='-']
finders=sorted(set(r['finder'] for r in rows if r['pool']!='-'))
print(tests,pools,finders)
rand=[f for f in finders if f in('1','random')][0]
for col in ['mass_in_boxes_pct','peak_in_box_pct','object_vs_empty_pct','object_vs_bright_empty_pct']:
    print('==',col)
    for f in finders:
        if f==rand: continue
        tot=win=0
        for t in tests:
            for p in pools:
                a=[float(D[(t,p,f,s)][col]) for s in '123']; r=[float(D[(t,p,rand,s)][col]) for s in '123']
                w=sum(x>y for x,y in zip(a,r)); tot+=3; win+=w
                if f in('2',) : print(f'   test {t} pool {p} finder {f}: {sum(a)/3:.2f} vs {sum(r)/3:.2f} ({w}/3)')
        print('  finder',f,'wins',win,'of',tot)
for t in tests:
    r=[x for x in rows if x['test']==t and x['pool']=='-']
    print(t,'imagenet',[(x['mass_in_boxes_pct'],x['box_area_pct'],x['peak_in_box_pct']) for x in r])
