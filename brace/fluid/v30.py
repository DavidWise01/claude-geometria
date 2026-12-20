# H047-H050 post-processing (S1-S3 in PREDICTIONS-v0+30.txt, written before the runs).
# Twelve core-2 events rerun to step 920 sampled every 10 steps (was 40). At closest approach (the two-ring sample with
# the smallest sub-cell gap, up to the outcome): the half-peak head start, the cut-free head start, and the REAR ring's
# share of the total circulation. The rear ring is the one that started behind (the sign of dZ at step 0).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import threads
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
def closest(d):
    th=threads(d['t'],d['dZ'],d['two']); end=th[0][1] if th else d['first_single']
    idx=[i for i,t in enumerate(d['t']) if t<=end and d['two'][i]]; i=min(idx,key=lambda j:(abs(d['dZc'][j]),-d['t'][j]))
    rear=0 if d['dZ'][0]<0 else 1        # dZ = z(ring 0) - z(ring 1): negative means ring 0 is behind
    c=d['circ'][i]; share=c[rear]/(c[0]+c[1])
    return {'kind':'pass' if th else 'merge','threads':th,'first_single':d['first_single'],'t':d['t'][i],'dZc':d['dZc'][i],
            'half':round(abs(d['dRc'][i]),3),'w2':round(abs(d['cuts']['w2']['dRc'][i]),3),'rear_share':round(share,4),'rear_share_t0':round(d['circ'][0][rear]/sum(d['circ'][0]),4)}
EVN=[('gap-7','h036-sub-gap-7'),('gap-8','h036-sub-gap-8'),('gap-9','h036-sub-gap-9'),('gap-9.5','h046-equal-gap-9.5'),('gap-10','h036-sub-gap-10'),('gap-12','h036-sub-gap-12'),('gap-14','h036-sub-gap-14'),
     ('re300-gap-9','h036-sub-re300-gap-9'),('re300-gap-10','h036-sub-re300-gap-10'),('unequal-gap-9','h037-unequal-gap-9'),('unequal-gap-10','h046-unequal-gap-10'),('unequal-gap-12','h037-unequal-gap-12')]
rows=[]; same_outcome=True
for k,old in EVN:
    d=J('h047-fine-'+k); r={'event':k}|closest(d); o=J(old); ot=threads(o['t'],o['dZ'],o['two'])
    r['coarse_kind']='pass' if ot else 'merge'; same_outcome&=(r['kind']==r['coarse_kind']); rows.append(r); print(r)
def sep(key):
    P=[r[key] for r in rows if r['kind']=='pass']; M=[r[key] for r in rows if r['kind']=='merge']
    return {'pass_min':min(P),'merge_max':max(M),'separates':min(P)>max(M),'pass_max':max(P),'merge_min':min(M)}
out={'rows':rows,'outcomes_unchanged':bool(same_outcome),'half':sep('half'),'w2':sep('w2'),'share':sep('rear_share')}
# share direction: a separating threshold may run either way (passes above or below merges)
Ps=[r['rear_share'] for r in rows if r['kind']=='pass']; Ms=[r['rear_share'] for r in rows if r['kind']=='merge']
out['share_separates_either_way']=min(Ps)>max(Ms) or max(Ps)<min(Ms)
out['S1']=out['half']['separates'] and abs(out['half']['merge_max']-4.675)<=0.2 and abs(out['half']['pass_min']-4.822)<=0.2
out['S2']=out['share_separates_either_way']
C=[]
for g in (9,10,11):
    d=J(f'h049-core25-gap-{g}'); th=threads(d['t'],d['dZ'],d['two']); C.append({'gap':g,'kind':'pass' if th else 'merge','threads':th,'first_single':d['first_single']})
out['core25']=C; out['S3']=C[0]['kind']=='merge' and any(c['kind']=='merge' for c in C[1:])
json.dump(out,open(os.path.join(EV,'h047-v30.json'),'w'))
print({k:v for k,v in out.items() if k!='rows'})
