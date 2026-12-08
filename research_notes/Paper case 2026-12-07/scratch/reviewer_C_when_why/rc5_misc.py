import json, glob, os, re, csv, collections, statistics as st, math
# ---- SSL final loss
L={}
for d in sorted(glob.glob('CropPlacement/outputs/ssl/*')):
    n=os.path.basename(d); mm=re.search(r'_([SFV]\d)_.*split(\d)',n)
    h=list(csv.DictReader(open(d+'/history.csv')))
    ri=json.load(open(d+'/run_info.json'))
    L[(mm.group(1),int(mm.group(2)))]=dict(loss=float(h[-1]['loss']),ep=len(h),fb=float(h[-1]['fallback_rate']),wall=ri.get('wall_minutes'),status=ri.get('status'),cos=float(h[-1]['feature_cosine']),std=float(h[-1]['feature_std']))
print('ssl runs',len(L))
lower=tot=0
for P in 'SFV':
    for k in '1234':
        print(P+k,'final loss mean %.3f'%(sum(L[(P+k,s)]['loss'] for s in (1,2,3))/3),'epochs',[L[(P+k,s)]['ep'] for s in (1,2,3)],'fallback',round(L[(P+k,1)]['fb'],3),'feat cosine %.3f std %.4f'%(sum(L[(P+k,s)]['cos'] for s in (1,2,3))/3,sum(L[(P+k,s)]['std'] for s in (1,2,3))/3),'wall',[L[(P+k,s)]['wall'] for s in (1,2,3)])
        if k!='1':
            for s in (1,2,3): tot+=1; lower+=L[(P+k,s)]['loss']<L[(P+'1',s)]['loss']
print('placed loss lower in',lower,'of',tot)
# ---- detection from tracker
d=json.load(open('tracker/data/detection.json'))
M={m['id']:m for m in d['methods']}
B=['1pct','3pct','10pct']
def cell(id,b,s):
    c=M[id]['cells'].get(f'{b}/{s}'); 
    return None if c is None else c
c=cell('d_cp_S1','1pct',1); print('det cell keys',list(c.keys()))
key=[k for k in c if 'map' in k.lower()][0]; print('map key',key)
def cmpd(a,r):
    o=[]
    for b in B:
        A=[100*cell(a,b,s)[key] for s in (1,2,3)]; R=[100*cell(r,b,s)[key] for s in (1,2,3)]
        o.append(f"{sum(A)/3:.2f} vs {sum(R)/3:.2f} ({sum(x>y for x,y in zip(A,R))}/3; {' '.join(f'{x-y:+.2f}' for x,y in zip(A,R))})")
    return ' | '.join(o)
for P in 'SF':
    print('det pool',P,'random vs base:',cmpd(f'd_cp_{P}1','d_base') if 'd_base' in M else 'no base')
    for k,nm in ((2,'brightness'),(3,'SARMAE'),(4,'DINOSAR')):
        print('det pool',P,nm,'vs random:',cmpd(f'd_cp_{P}{k}',f'd_cp_{P}1'))
print('det V present?',[i for i in M if 'cp_V' in i])
# ---- probes (source dataset probe)
ps=glob.glob('CropPlacement/outputs/probes/*/probe_results.json')
print('probe files',len(ps)); 
if ps:
    j=json.load(open(ps[0])); print(os.path.dirname(ps[0]), json.dumps(j)[:800])
