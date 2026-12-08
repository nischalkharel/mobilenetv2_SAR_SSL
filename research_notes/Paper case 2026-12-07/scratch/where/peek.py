import json,sys
def show(o,d=0,maxd=4,pre=''):
    if d>maxd: return
    if isinstance(o,dict):
        ks=list(o.keys())
        for k in ks[:12]:
            v=o[k]
            t=type(v).__name__
            s=''
            if isinstance(v,(int,float,str)) or v is None: s=repr(v)[:80]
            elif isinstance(v,list): s='len %d: %s'%(len(v),repr(v[:3])[:100])
            print('  '*d+str(k)+' ('+t+') '+s)
            show(v,d+1,maxd)
        if len(ks)>12: print('  '*d+'... %d keys: %s'%(len(ks),ks[12:40]))
    elif isinstance(o,list) and o and isinstance(o[0],dict):
        show(o[0],d+1,maxd)
show(json.load(open(sys.argv[1])),maxd=int(sys.argv[2]) if len(sys.argv)>2 else 4)
