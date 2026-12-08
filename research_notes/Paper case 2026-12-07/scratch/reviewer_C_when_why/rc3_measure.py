import json
P={'sardet':'S','fair_tiles':'F','atrnet':'V'}
out={}
for n in P:
    d=json.load(open(f'CropPlacement/outputs/measure/{n}.json'))
    s=d['summary']['all']
    print('=====',n,'pictures',s['pictures'],'without labeled object',s['pictures_without_labeled_object'], 'meta keys',list(d['meta'].keys()))
    for row,c in s['crops'].items():
        for typ in c:
            sh=c[typ]['share'] if 'share' in c[typ] else None
            if sh: print(f"  {row:26s} {typ:7s} "+' '.join(f"{k}={100*v:.1f}" for k,v in sh.items()), 'n',c[typ].get('crops'))
            else: print('  ',row,typ,str(c[typ])[:200])
        out[(n,row)]=c
    for f,sp in s['spots'].items():
        pc=sp['pictures_by_spot_count']; tot=sum(pc.values())
        print('  spots',f,{k:round(100*v/tot,1) for k,v in pc.items()},{k:(round(v,4) if isinstance(v,float) else v) for k,v in sp.items() if k!='pictures_by_spot_count'})
    print('  other summary keys',[k for k in d['summary'] if not k.startswith('source:')])
    for k in d:
        if k not in('meta','summary'): print('  top key',k,str(d[k])[:600])
