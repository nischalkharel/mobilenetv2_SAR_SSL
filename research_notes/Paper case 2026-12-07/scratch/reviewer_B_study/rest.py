import json, csv, glob, os, sys, re
import numpy as np
ROOT = sys.argv[1]; os.chdir(ROOT)
B = ['1pct','3pct','10pct']
def cmp(a,b): return '%.1f vs %.1f (%d/3)' % (round(np.mean(a),1), round(np.mean(b),1), sum(x>y for x,y in zip(a,b)))
# ---- measure
print('== plain background share, small (local) and large (global) crops ==')
for p in ['sardet','fair_tiles','atrnet']:
    d=json.load(open('CropPlacement/outputs/measure/%s.json'%p)); s=d['summary']['all']
    print(p,'pictures',s['pictures'],'without labeled object',s['pictures_without_labeled_object'])
    for k,v in s['crops'].items():
        sh=v['local']['share']
        print('   %-24s local bg %.1f  global bg %.1f | local obj centre %.1f whole %.1f part %.1f bright-noobj %.1f | bg sens 8/32: %.1f/%.1f'%(k,100*sh['background'],100*v['global']['share']['background'],100*sh['object_centre'],100*sh['object_whole'],100*sh['object_part'],100*sh['bright_no_object'],100*v['local']['sensitivity']['8']['background'],100*v['local']['sensitivity']['32']['background']))
    for f,v in s['spots'].items():
        print('   spots',f,'on labeled obj %.1f%%, objects with spot %.1f%%, pictures w/ 0 spots %s'%(100*v['spots_on_labeled_object'],100*v['labeled_objects_with_a_spot'],v['pictures_by_spot_count'].get('0')))
# ---- looks
print('\n== looks_per_model ==')
rows=list(csv.DictReader(open('CropPlacement/outputs/analysis/looks_per_model.csv')))
def lk(test,pool,finder,col): return [float(r[col]) for r in rows if r['test']==test and r['pool']==pool and r['finder']==finder]
pools_seen=sorted({(r['pool'],r['finder']) for r in rows}); print(pools_seen[:14])
for pool in sorted({r['pool'] for r in rows}):
    if pool=='-': continue
    fs=sorted({r['finder'] for r in rows if r['pool']==pool})
    rnd='1'; br='2'
    for col in ('mass_in_boxes_pct','peak_in_box_pct','box_area_pct'):
        a=lk('atrnet',pool,rnd,col); b=lk('atrnet',pool,br,col)
        print(' atrnet',pool,col,'random %.2f vs brightness %.2f (brightness higher %d/3)'%(np.mean(a),np.mean(b),sum(y>x for x,y in zip(a,b))))
print(' imagenet atrnet:', [(r['mass_in_boxes_pct'],r['peak_in_box_pct'],r['box_area_pct']) for r in rows if r['test']=='atrnet' and r['pool']=='-'])
# ---- tracker
def load(f,pre,key='acc',scale=1.0):
    T=json.load(open('tracker/data/%s.json'%f)); M={m['id']:m for m in T['methods']}
    out={}
    for mid,m in M.items():
        if mid.startswith(pre+'_cp_') or mid in (pre+'_base',):
            for ck,c in m['cells'].items():
                b,s=ck.split('/'); 
                if c.get('status')=='completed' and c.get(key) is not None: out[(mid,b,int(s))]=scale*c[key]
    return out,M
at,_=load('classification','x'); ch,chM=load('chips','c'); fa,faM=load('fair_chips','f'); de,deM=load('detection','d','map',100.0)
print('\ncounts fine-tuned: atr',len(at),'chips',len(ch),'fair',len(fa),'det',len(de), 'total', len(at)+len(ch)+len(fa)+len(de))
def g(D,mid,b): return [D[(mid,b,s)] for s in (1,2,3)]
pn={'S':'SARDet','F':'FAIR','V':'ATRNet'}; nm={1:'random',2:'brightness',3:'SARMAE',4:'DINOSAR'}
for D,pre,base,label,ps in ((ch,'c','c_base','SARDet chip test','SFV'),(fa,'f','f_base','FAIR chip test','SFV'),(de,'d','d_base','detection','SF')):
    print('\n==',label,'fine-tuned ==  no SSL',[round(np.mean(g(D,base,b)),1) for b in B])
    for P in ps:
        print(' ',pn[P],'random vs no SSL:',' ; '.join(cmp(g(D,'%s_cp_%s1'%(pre,P),b),g(D,base,b)) for b in B))
        for k in (2,3,4):
            print(' ',pn[P],nm[k],'vs random:',' ; '.join(cmp(g(D,'%s_cp_%s%d'%(pre,P,k),b),g(D,'%s_cp_%s1'%(pre,P),b)) for b in B))
print('\nown vs other pools (random):')
print(' SARDet chips ft: S vs F',' ; '.join(cmp(g(ch,'c_cp_S1',b),g(ch,'c_cp_F1',b)) for b in B),'| S vs V',' ; '.join(cmp(g(ch,'c_cp_S1',b),g(ch,'c_cp_V1',b)) for b in B))
print(' FAIR chips ft: F vs V',' ; '.join(cmp(g(fa,'f_cp_F1',b),g(fa,'f_cp_V1',b)) for b in B),'| F vs S',' ; '.join(cmp(g(fa,'f_cp_F1',b),g(fa,'f_cp_S1',b)) for b in B))
print(' detection: S vs F',' ; '.join(cmp(g(de,'d_cp_S1',b),g(de,'d_cp_F1',b)) for b in B))
# base run dates
for M,base in ((chM,'c_base'),(faM,'f_base'),(deM,'d_base')):
    print(base,'runs:',sorted({c['run'].split('/')[-1][:8] for c in M[base]['cells'].values()}), 'commits', sorted({c.get('commit') for c in M[base]['cells'].values()}))
# ---- tallies
fz={}
for r in csv.DictReader(open('CropPlacement/outputs/frozen_probe/frozen_probe.csv')):
    metric='test_accuracy' if r['test']=='atrnet' else 'test_mean_per_class_accuracy'
    fz[(r['test'],r['ssl_images'],r['crop_placement'],r['budget'],int(r['split']))]=100*float(r[metric])
PF={'S':'SARDet-100K','F':'FAIR-CSAR','V':'ATRNet-STAR'}; KF={1:'random crops (plain DINO)',2:'brightness rule',3:'SARMAE',4:'DINOSAR map'}
def fzg(test,P,k,b):
    if P is None: return [fz[(test,'none (ImageNet start)','-',b,s)] for s in (1,2,3)]
    return [fz[(test,PF[P],KF[k],b,s)] for s in (1,2,3)]
def tally(pairs):
    c={0:0,1:0,2:0,3:0}
    for a,b in pairs: c[sum(x>y for x,y in zip(a,b))]+=1
    return c
ftD={'atrnet':(at,'x','x_cp_base'),'sardet_chips':(ch,'c','c_base'),'fair_chips':(fa,'f','f_base')}
def ftg(test,P,k,b):
    D,pre,base=ftD[test]
    return g(D,base,b) if P is None else g(D,'%s_cp_%s%d'%(pre,P,k),b)
print('\nG8 tally DINO vs no SSL frozen:',tally([(fzg(t,P,1,b),fzg(t,None,0,b)) for t in ftD for P in 'SFV' for b in B]))
ftpairs=[(ftg(t,P,1,b),ftg(t,None,0,b)) for t in ftD for P in 'SFV' for b in B]+[(g(de,'d_cp_%s1'%P,b),g(de,'d_base',b)) for P in 'SF' for b in B]
print('G8 tally DINO vs no SSL fine-tuned (33):',tally(ftpairs))
print('C5 chip tests finder vs random, fine-tuned (54):',tally([(ftg(t,P,k,b),ftg(t,P,1,b)) for t in ('sardet_chips','fair_chips') for P in 'SFV' for k in (2,3,4) for b in B]))
print('C5 chip tests finder vs random, frozen (54):',tally([(fzg(t,P,k,b),fzg(t,P,1,b)) for t in ('sardet_chips','fair_chips') for P in 'SFV' for k in (2,3,4) for b in B]))
print('ATRNet test finder vs random from scene pools frozen (18):',tally([(fzg('atrnet',P,k,b),fzg('atrnet',P,1,b)) for P in 'SF' for k in (2,3,4) for b in B]),' fine-tuned (18):',tally([(ftg('atrnet',P,k,b),ftg('atrnet',P,1,b)) for P in 'SF' for k in (2,3,4) for b in B]))
# ---- E1
n=0;tot=0
for t in ftD:
    for P in [None]+list('SFV'):
        for k in ([0] if P is None else (1,2,3,4)):
            for b in B:
                for a,f in zip(ftg(t,P,k,b),fzg(t,P,k,b)): tot+=1; n+= a>f
print('E1 fine-tuned > frozen:',n,'of',tot)
# ---- E3 spearman
def rank(x):
    x=np.asarray(x); o=np.argsort(x); r=np.empty(len(x)); r[o]=np.arange(len(x)); 
    # average ties
    for v in np.unique(x):
        m=x==v; r[m]=r[m].mean()
    return r
def spear(a,b): return np.corrcoef(rank(a),rank(b))[0,1]
models=[(None,0)]+[(P,k) for P in 'SFV' for k in (1,2,3,4)]
for t in ftD:
    print('E3',t,[round(spear([np.mean(ftg(t,P,k,b)) for P,k in models],[np.mean(fzg(t,P,k,b)) for P,k in models]),2) for b in B])
for b in B:
    a=[];f=[]
    for P in 'SF':
        for s in range(3):
            fa_=[ftg('atrnet',P,k,b)[s] for k in (1,2,3,4)]; fz_=[fzg('atrnet',P,k,b)[s] for k in (1,2,3,4)]
            a+=list(np.array(fa_)-np.mean(fa_)); f+=list(np.array(fz_)-np.mean(fz_))
    print('E3 within scene pools (24, pool-and-repeat mean removed)',b,round(spear(a,f),2))
# frozen share of gap
for P in 'SF':
    print('frozen share of gap recovered',pn[P],[round(100*(np.mean(fzg('atrnet',P,2,b))-np.mean(fzg('atrnet',P,1,b)))/(np.mean(fzg('atrnet','V',1,b))-np.mean(fzg('atrnet',P,1,b)))) for b in B])
# unrounded for the 46.5/46.6 edge
print('SARDet random 3pct fine-tuned ATR: tracker mean %.4f'%np.mean(g(at,'x_cp_S1','3pct')), g(at,'x_cp_S1','3pct'))
# ---- E5 label equivalents
base=[np.mean(g(at,'x_cp_base',b)) for b in B]; lx=np.log([1,3,10])
def equiv(y): return float(np.exp(np.interp(y,base,lx)))
for name,y in (('own chips 1%',np.mean(g(at,'x_cp_V1','1pct'))),('own chips 3%',np.mean(g(at,'x_cp_V1','3pct'))),('SARDet 1%',np.mean(g(at,'x_cp_S1','1pct'))),('FAIR 1%',np.mean(g(at,'x_cp_F1','1pct'))),('SARDet bright 1%',np.mean(g(at,'x_cp_S2','1pct'))),('FAIR bright 1%',np.mean(g(at,'x_cp_F2','1pct')))):
    print('E5',name,'%.1f -> no-SSL at %.2f %% labels'%(y,equiv(y)))
# ---- SSL cost
hrs=[];mem=[];steps={}
for d in sorted(glob.glob('CropPlacement/outputs/ssl/*')):
    p=os.path.join(d,'run_info.json')
    if not os.path.exists(p): print('no run_info',d); continue
    r=json.load(open(p)); c=r.get('cost',{})
    hrs.append(c.get('gpu_hours')); mem.append(c.get('peak_gpu_memory_gb', c.get('peak_gpu_mem_gb')))
    if len(hrs)==1: print('cost keys',c, [k for k in r.keys()])
print('SSL runs',len(hrs),'gpu hours min/max/sum',min(hrs),max(hrs),round(sum(hrs),1),'mem',sorted(set(mem)))
