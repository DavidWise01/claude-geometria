# H093: E2. The oval-core model on the 128^3 curve, both variants, with the core widths at crossing.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import oval_model as o
EV=os.path.join(os.path.dirname(HERE),'evidence')
meas=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']; out={'meas':meas}
for v in ('r','mean'):
    out[v]={}; out[v+'_cores']={}
    for g in meas:
        tc,cores=o.run(float(g),v,trace=True); out[v][g]=tc; out[v+'_cores'][g]=cores
    out[v+'_err']={g:(None if out[v][g] is None else round(out[v][g]/meas[g]-1,4)) for g in meas}
    out['E2'+v]=all(out[v+'_err'][g] is not None and abs(out[v+'_err'][g])<=0.015 for g in ('14','16'))
    print(v,out[v],out[v+'_err'],out[v+'_cores']['16'],flush=True)
out['re300']={v:{'12':o.run(12.0,v,nu=1/300),'8.5':o.run(8.5,v,nu=1/300)} for v in ('r','mean')}
json.dump(out,open(os.path.join(EV,'h093-oval.json'),'w')); print('E2r',out['E2r'],'E2mean',out['E2mean'],out['re300'])
