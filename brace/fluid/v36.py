# H071, H072 post-processing (Z1-Z3 in PREDICTIONS-v0+36.txt). Basin detector, no window.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from passes import crossings
import evidence
def pen(d):
    s0=-1 if d['dZ'][0]<0 else 1; idx=[i for i in range(len(d['t'])) if d['two'][i] and d['dZc'][i] is not None]
    cr=crossings(d['t'],d['dZc'],d['two']); i=min(idx,key=lambda k:abs(d['dZc'][k]))
    return {'penetration':round(max(-s0*d['dZc'][i] for i in idx),3),'closest':round(abs(d['dZc'][i]),3),'crossings':cr,'first_single':d['first_single'],'t_cross':cr[0][0] if cr else None}
out={}; R=[]
for g,g96 in ((6,9),(7,10.5),(8,12)):
    a=pen(evidence.load('h071-basin-64-gap-%g'%g)); b=pen(evidence.load('h071-basin-96-gap-%g'%g96))
    R.append({'gap':g,'64':a,'96':b|{'pen_unscaled':round(b['penetration']/1.5,3),'closest_unscaled':round(b['closest']/1.5,3)},'out64':'cross' if a['crossings'] else 'merge','out96':'cross' if b['crossings'] else 'merge'})
for k in ('8.5','10'):
    a=pen(evidence.load('h068-basin-64-gap-'+k)); R.append({'gap':float(k),'64':a,'out64':'cross' if a['crossings'] else 'merge','from':'H068'})
out['gaps']=R
out['Z1']=R[0]['out64']=='merge' and R[2]['out64']=='cross'
out['Z2']=all(r['out64']==r['out96'] for r in R if 'out96' in r)
# Z3: second-ring peak at three basin shares
tot=agree=0; diff=[]
for n in ['h071-basin-64-gap-%g'%g for g in (6,7,8)]+['h071-basin-96-gap-%g'%g for g in (9,10.5,12)]:
    d=evidence.load(n)
    for i,sh in enumerate(d['shares']):
        seen=[sh[k][1][2]>0.25*sh[k][0][2] for k in ('0.02','0.05','0.1')]
        if not any(seen): continue
        tot+=1; same=all(sh[k][1][:2]==sh['0.05'][1][:2] for k in ('0.02','0.1')) and all(seen)
        agree+=same
        if not same: diff.append([n,d['t'][i],{k:sh[k][1] for k in sh}])
out['shares']={'samples':tot,'agree':agree,'frac':round(agree/tot,4) if tot else None,'differ':diff[:8],'n_differ':len(diff)}
out['Z3']=tot>0 and agree/tot>=0.99
# crossing time at gap 10 (64^3 units) on four grids, on the 64^3 time scale (t / L^2); and at gap 8 on two
CT={}
for g,n,L in (('64','h068-basin-64-gap-10',1),('96','h068-basin-96-gap-15',1.5),('128','h068-basin-128-gap-20',2),('160','h069-basin-160-gap-25',2.5)):
    cr=crossings(evidence.load(n)['t'],evidence.load(n)['dZc'],evidence.load(n)['two']); CT[g]=[round(cr[0][0]/L**2,2),round(cr[0][1]/L**2,2)]
out['cross_time_gap10']=CT
out['cross_time_gap8']={'64':[250,260],'96':[round(540/2.25,2),round(560/2.25,2)]}
mid=[sum(v)/2 for v in CT.values()]; out['cross_time_steps']=[round(b-a,2) for a,b in zip(mid,mid[1:])]
out['cross_time_converging']=all(abs(b)<abs(a) for a,b in zip(out['cross_time_steps'],out['cross_time_steps'][1:]))
json.dump(out,open(os.path.join(EV,'h071-v36.json'),'w'))
for r in R: print(r)
print({k:v for k,v in out.items() if k not in ('gaps',)})
