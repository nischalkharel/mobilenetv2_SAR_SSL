import json
s=json.load(open('CropPlacement/outputs/analysis/situations.json'))
print('skipped',s['meta']['skipped_groups'],'missing',s['meta']['missing'])
def cmp(g,P,a,r,b):
    try:
        A=[g[P][a][b][x] for x in '123']; R=[g[P][r][b][x] for x in '123']
    except KeyError as e: return 'missing '+str(e)
    return f"{sum(A)/3:.2f} vs {sum(R)/3:.2f} ({sum(x>y for x,y in zip(A,R))}/3; {' '.join(f'{x-y:+.2f}' for x,y in zip(A,R))})"
t=s['tests']['SARDet-100K']['situations']
for k,g in t['Crop waste of the source (note 3, P5)'].items():
    for b in ['1pct','3pct','10pct']:
        print('P5',k[:12],b,'S pool brightness vs random:',cmp(g,'S','2','1',b),'| DINOSAR:',cmp(g,'S','4','1',b))
a=s['tests']['ATRNet-STAR']['situations']
print(list(a.keys()))
for grp in a:
    if 'size' in grp.lower():
        for k,g in a[grp].items():
            print('M14',grp,k,'S:',cmp(g,'S','2','1','1pct'),'| F:',cmp(g,'F','2','1','1pct'))
# M15 count groups
skip=[g for g in a if 'type' in g.lower() or 'class' in g.lower() or g.startswith('All')]
print('excluded groups',skip)
for P in 'SF':
    for b in ['1pct','3pct','10pct']:
        n=w3=w0=0; bad=[]
        for grp in a:
            if grp in skip: continue
            for k,g in a[grp].items():
                try:
                    A=[g[P]['2'][b][x] for x in '123']; R=[g[P]['1'][b][x] for x in '123']
                except KeyError: continue
                w=sum(x>y for x,y in zip(A,R)); n+=1; w3+=w==3; w0+=w==0
                if w<3 and b=='1pct': bad.append((grp,k,w))
        print('M15 pool',P,b,'groups',n,'3/3:',w3,'0/3:',w0,bad if b=='1pct' else '')
print({grp:len(v) for grp,v in a.items()})
# chips tracker: missing cells?
for f,pre in (('chips','c_cp_'),('fair_chips','f_cp_'),('classification','x_cp_'),('detection','d_cp_')):
    d=json.load(open(f'tracker/data/{f}.json')); n=0; miss=[]
    for m in d['methods']:
        if m['id'].startswith(pre) or m['id'] in('c_base','f_base','d_base','x_cp_base'):
            for b in ['1pct','3pct','10pct']:
                for sp in (1,2,3):
                    c=m['cells'].get(f'{b}/{sp}')
                    if c is None or c.get('status')!='completed': miss.append((m['id'],b,sp))
                    else: n+=1
    print(f,'completed cells',n,'missing',miss)
