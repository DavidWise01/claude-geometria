# H086: D1. The thick-core model against the 128^3 crossing curve, and which half (self-speed, mutual field) does what.
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE); import thick_model as T
EV=os.path.join(os.path.dirname(HERE),'evidence')
meas=json.load(open(os.path.join(EV,'h078-v38.json')))['curve128']; out={'meas':meas,'C_table':dict(zip(map(str,T.QS),[round(c,4) for c in T.C_table()]))}
for name,kw in (('thin',dict(thin_self=True,thin_mutual=True)),('thick_self',dict(thin_self=False,thin_mutual=True)),
                ('thick_mutual',dict(thin_self=True,thin_mutual=False)),('thick',dict())):
    P=T.ThickPair(**kw); out[name]={g:round(P.cross_time(float(g)),2) for g in meas}
    out[name+'_err']={g:round(out[name][g]/meas[g]-1,4) for g in meas}; print(name,out[name],out[name+'_err'],flush=True)
P=T.ThickPair(nu=1/300); out['thick_re300']={'12':round(P.cross_time(12.0),2),'8.5':round(P.cross_time(8.5),2)}
out['D1']=all(abs(out['thick_err'][g])<=0.015 for g in ('14','16'))
json.dump(out,open(os.path.join(EV,'h086-thick.json'),'w')); print('D1',out['D1'],out['thick_re300'])
