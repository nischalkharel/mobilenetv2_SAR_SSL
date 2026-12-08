import json, glob, os, re, csv, collections, statistics as st, math
# probes
Pb={}
for f in glob.glob('CropPlacement/outputs/probes/*/probe_results.json'):
    n=os.path.basename(os.path.dirname(f)); mm=re.match(r'([SFV]\d)_.*split(\d)',n)
    Pb[(mm.group(1),int(mm.group(2)))]=json.load(open(f))
print(sorted(Pb)[:30])
for P in 'SF':
    for k in '234':
        a=[100*Pb[(P+k,s)]['source_probe_acc'] for s in (1,2,3)]; r=[100*Pb[(P+'1',s)]['source_probe_acc'] for s in (1,2,3)]
        a2=[100*Pb[(P+k,s)]['class_presence_mean_ap'] for s in (1,2,3)]; r2=[100*Pb[(P+'1',s)]['class_presence_mean_ap'] for s in (1,2,3)]
        print(P+k,'source probe %.2f vs %.2f (%d/3)'%(sum(a)/3,sum(r)/3,sum(x>y for x,y in zip(a,r))),' class presence AP %.2f vs %.2f (%d/3)'%(sum(a2)/3,sum(r2)/3,sum(x>y for x,y in zip(a2,r2))))
# Spearman
def rank(v):
    o=sorted(range(len(v)),key=lambda i:v[i]); r=[0]*len(v); i=0
    while i<len(o):
        j=i
        while j+1<len(o) and v[o[j+1]]==v[o[i]]: j+=1
        for t in range(i,j+1): r[o[t]]=(i+j)/2+1
        i=j+1
    return r
def pear(a,b):
    ma,mb=sum(a)/len(a),sum(b)/len(b)
    return sum((x-ma)*(y-mb) for x,y in zip(a,b))/math.sqrt(sum((x-ma)**2 for x in a)*sum((y-mb)**2 for y in b))
def spear(a,b): return pear(rank(a),rank(b))
meas={}
for n,P in (('sardet','S'),('fair_tiles','F'),('atrnet','V')):
    d=json.load(open(f'CropPlacement/outputs/measure/{n}.json'))['summary']['all']['crops']
    for row,c in d.items():
        meas[row[:2]]=c['local']['share']
rows=list(csv.DictReader(open('CropPlacement/outputs/frozen_probe/frozen_probe.csv')))
T={(r['model'],r['budget'],int(r['split'])):100*float(r['test_accuracy']) for r in rows if r['test']=='atrnet'}
ft={tuple(k.split('|')):v['acc'] for k,v in json.load(open('research_notes/Paper case 2026-12-07/scratch/reviewer_C_when_why/ft_atr.json')).items()}
FT={(k[0],k[1],int(k[2])):v for k,v in ft.items()}
B=['1pct','3pct','10pct']
def mean(D,m,b): return sum(D[(m,b,s)] for s in (1,2,3))/3
for name,D in (('frozen',T),('fine-tuned',FT)):
    for b in B:
        drop=[];gain=[];obj=[];lab=[]
        for P in 'SFV':
            for k in '234':
                drop.append(meas[P+'1']['background']-meas[P+k]['background'])
                o=lambda s: s['object_centre']+s['object_whole']+s['object_part']
                obj.append(o(meas[P+k])-o(meas[P+'1']))
                gain.append(mean(D,f'cp_{P}{k}',b)-mean(D,f'cp_{P}1',b)); lab.append(P+k)
        print(name,b,'spearman bg-drop vs gain: 9 variants %.2f, 6 scene variants %.2f; any-object-rise vs gain %.2f'%(spear(drop,gain),spear(drop[:6],gain[:6]),spear(obj,gain)))
        if b=='10pct': print('   points',[(l,round(100*x,1),round(y,2)) for l,x,y in zip(lab,drop,gain)])
# M8 rank agreement among 24 scene-pool models after removing pool x split mean
for b in B:
    fr=[];fi=[]
    for P in 'SF':
        for s in (1,2,3):
            mf=sum(T[(f'cp_{P}{k}',b,s)] for k in '1234')/4; mi=sum(FT[(f'cp_{P}{k}',b,s)] for k in '1234')/4
            for k in '1234': fr.append(T[(f'cp_{P}{k}',b,s)]-mf); fi.append(FT[(f'cp_{P}{k}',b,s)]-mi)
    print('M8',b,'spearman %.2f pearson %.2f'%(spear(fr,fi),pear(fr,fi)))
# situations
s=json.load(open('CropPlacement/outputs/analysis/situations.json'))
print(type(s), list(s.keys())[:10] if isinstance(s,dict) else len(s))
def show(o,d=0,p=''):
    if d>3: return
    if isinstance(o,dict):
        for k,v in list(o.items())[:6]:
            print(' '*d*2+str(k)[:80], type(v).__name__, (str(v)[:150] if not isinstance(v,(dict,list)) else ''))
            show(v,d+1)
    elif isinstance(o,list) and o:
        print(' '*d*2+f'list[{len(o)}]'); show(o[0],d+1)
show(s)
