# Reviewer C: validation accuracy after fine-tune epochs 1-3, brightness rule vs random crops, per repeat (raw history.csv)
import glob, csv
root='SARDet_to_ATR/outputs/finetune'
def hist(tag,model,b,s):
    mid={'1pct':'_labeled_set_1pct','3pct':'','10pct':'_labeled_set_10pct'}[b]
    sp='' if s==1 else f'_split{s}'
    g=glob.glob(f'{root}/*_{tag}_cp_{model}_*ssl_mobilenetv2{mid}{sp}_seed0'); assert len(g)==1,(g,model,b,s)
    return [100*float(x['val_acc']) for x in csv.DictReader(open(g[0]+'/history.csv'))]
for tag,P in (('XA','S'),('XF','F')):
    for b in ('1pct','3pct','10pct'):
        for ep in (1,2,3):
            a=[hist(tag,P+'2',b,s)[ep-1] for s in (1,2,3)]; r=[hist(tag,P+'1',b,s)[ep-1] for s in (1,2,3)]
            print(P,b,'epoch',ep,'brightness vs random val: %.1f vs %.1f (%d/3)'%(sum(a)/3,sum(r)/3,sum(x>y for x,y in zip(a,r))),[round(x-y,1) for x,y in zip(a,r)])
