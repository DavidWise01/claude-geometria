# H097-H098 post-processing (G1, G3). Basin detector only.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
out={'curve':{'18':1197.19,'20':1476.14},'thin':{'18':1273.09,'20':1623.38}}
out['blind']={'18':cross('h097-blind-128-gap-36',2.0),'20':cross('h097-blind-128-gap-40',2.0)}
ok=lambda g:out['blind'][g]['out']=='cross'
out['curve_err']={g:(round(out['curve'][g]/out['blind'][g]['interp']-1,4) if ok(g) else None) for g in ('18','20')}
out['thin_err']={g:(round(out['thin'][g]/out['blind'][g]['interp']-1,4) if ok(g) else None) for g in ('18','20')}
out['G1a']=all(v is not None and abs(v)<=0.02 for v in out['curve_err'].values()); out['G1b']=all(v is not None and 0.01<=v<=0.05 for v in out['thin_err'].values())
E={'re200_10':cross('h099-re200-96-gap-15-every',1.5),'re200_12':cross('h099-re200-96-gap-18-every',1.5),'re300_12':cross('h099-re300-96-gap-18-every',1.5)}
out['every']=E; out['coarse']={'re200_10':369.80,'re200_12':526.18,'re300_12':519.82}
out['diff']={k:round(E[k]['interp']-out['coarse'][k],2) for k in E}
out['G3a']=abs(out['diff']['re200_10'])<=2; out['G3b']=abs(out['diff']['re200_12'])<=2; out['G3c']=abs(out['diff']['re300_12'])<=2
out['shift12']=round(E['re200_12']['interp']-E['re300_12']['interp'],2); out['G3d']=4<=out['shift12']<=9
out['shift85']=7.45; out['model_shift']={'8.5':1.81,'12':7.11}
json.dump(out,open(os.path.join(EV,'h097-v43.json'),'w')); print(json.dumps(out,indent=0)[:1800])
