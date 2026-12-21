# H094-H095 post-processing (F1, F3). Basin detector only.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
src=open(os.path.join(HERE,'v39.py')).read().split("m.SMOOTH=0.0\nout={}")[0]; exec(compile(src,'v39','exec'))
out={'curve':{'13':622.98,'15':833.21},'thin':{'13':639.51,'15':856.87}}
out['blind']={'13':cross('h094-blind-160-gap-32.5',2.5),'15':cross('h094-blind-160-gap-37.5',2.5)}
out['curve_err']={g:round(out['curve'][g]/out['blind'][g]['interp']-1,4) for g in ('13','15')}
out['thin_err']={g:round(out['thin'][g]/out['blind'][g]['interp']-1,4) for g in ('13','15')}
out['F1a']=all(abs(v)<=0.015 for v in out['curve_err'].values()); out['F1b']=all(0.01<=v<=0.05 for v in out['thin_err'].values())
e=cross('h096-re200-96-gap-12.75-every',1.5); out['re200']=e; out['coarse']=272.47; out['re300_every']=266.99
out['diff']=round(e['interp']-272.47,2); out['shift']=round(e['interp']-266.99,2); out['model_shift']=1.81
out['F3']=abs(out['diff'])<=1 and 4.5<=out['shift']<=6.5
json.dump(out,open(os.path.join(EV,'h094-v42.json'),'w')); print(json.dumps(out,indent=0)[:1600])
