# Reviewer C: when did the detection runs finish, compared with the prediction commit (2026-12-04 11:07:36, read-only git log)
import json
d=json.load(open('tracker/data/detection.json'))
fin=[]
for m in d['methods']:
    if m['id'].startswith('d_cp_'):
        for k,c in m['cells'].items(): fin.append((c['finished'],m['id'],k))
fin.sort(); print('first',fin[0],'last',fin[-1])
print(sum(f[0]<'2026-12-04T11:07:36' for f in fin),'of',len(fin),'detection runs finished before the prediction commit')
print('runs that decide P4:',[f for f in fin if f[1] in('d_cp_S1','d_cp_S2') and f[2].startswith('1pct')])
# first commit that holds detection outputs: git log -- CropPlacement/outputs/finetune  -> 93a45e7a 2026-12-07 11:07:38
