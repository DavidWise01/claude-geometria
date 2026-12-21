# v0+48. Sealed in PREDICTIONS-v0+48.txt before the runs.
# L1a/L1b/L3 on 128^3 gaps 16 and 19 (from t = 0, maps every 50 steps); L2 on 96^3 gap 17.5 (blind, the locked measure).
# Ring finding, region, rear choice and tracking end: v47.shapes, unchanged. The one ruler (H093): sigma_z / sigma_r
# over the half-peak region, stored by the solver in every row ('shape'), rear ring chosen as in H093 (dRc at tc/2).
import sys, os, json, hashlib
import numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v45_head, v47, evidence
H=hashlib.sha256(open(os.path.join(HERE,'v45_head.py'),'rb').read()).hexdigest()[:16]
assert H=='41ed918546175483', 'the ridge measure changed after it was sealed: '+H
TC={'16':947.27,'17.5':1135.6,'19':1378.3}
RUNS={'16':('h110-form-128-gap-32',32),'17.5':('h108-form-128-gap-35',35),'19':('h110-form-128-gap-38',38)}
def one(g):
    name,gc=RUNS[g]; ser,stop=v47.shapes(name,2.0,TC[g],gc); d=evidence.load(name); t=np.array(d['t'])/4.0; sh=d['shape']; dR=d['dRc']; Rc=np.array(d['Rc'],dtype=float)
    i=int(np.argmin(abs(t-TC[g]/2))); rear=0 if dR[i]<0 else 1
    end=stop if stop else max(q['t'] for q in ser)
    S=[q for q in ser if 100<=q['t']<end]; tt=np.array([q['t'] for q in S]); ln=np.array([q['rear']['len'] for q in S]); rr=np.array([q['rear']['r'] for q in S])
    a=float(np.polyfit(-rr,ln,1)[0]) if len(S)>3 else None
    sel=[k for k in range(len(t)) if 100<=t[k]<end and sh[k] and sh[k][rear][0]]
    sz=np.array([sh[k][rear][1] for k in sel]); R=Rc[sel,rear]; b=float(np.polyfit(-R,sz,1)[0])
    on=next((q['t'] for q in ser if q['rear_aspect']>2),None); A=None
    if on is not None:
        k=int(np.argmin(abs(t-on))); A=sh[k][rear][1]/sh[k][rear][0]
    # the one ruler's own onset: first stored row where sigma_z/sigma_r >= 2
    on1=next((float(t[k]) for k in range(len(t)) if t[k]<=TC[g] and sh[k] and sh[k][rear][0] and sh[k][rear][1]/sh[k][rear][0]>=2),None)
    return {'tracking_ends':stop,'fit_window':[100,end],'L1a_len_per_r':None if a is None else round(a,3),'L1b_dsz_dR':round(b,3),'onset80':on,'L3_h093_at_onset80':None if A is None else round(A,3),'onset_one_ruler':on1,
            'n_maps':len(S)}
if __name__=='__main__':
    res={'ridge_measure_sha256_prefix':H,'gaps':{}}
    for g in RUNS:
        if os.path.exists(os.path.join(EV,RUNS[g][0]+'.json')): res['gaps'][g]=one(g); print(g,res['gaps'][g])
    ok=lambda g:g in res['gaps']
    if ok('16') and ok('19'):
        G=res['gaps']
        res['L1a']={'lit':all(G[g]['L1a_len_per_r'] is not None and 1.5<=G[g]['L1a_len_per_r']<=2.5 for g in ('16','19'))}
        res['L1b']={'lit':all(0.78<=G[g]['L1b_dsz_dR']<=1.30 for g in ('16','19'))}
        res['L3']={'lit':all(G[g]['L3_h093_at_onset80'] is not None and 1.70<=G[g]['L3_h093_at_onset80']<=2.20 for g in ('16','19'))}
        print({k:res[k] for k in ('L1a','L1b','L3')})
    k='h111-blind-96-gap-26.25'
    if os.path.exists(os.path.join(EV,k+'.json')):
        r=v45_head.head(k,1.5); tx=v47.crossing(r['series']); err=(tx-1135.6)/1135.6*100 if tx else None
        res['L2']={'run':k,'crossing':tx,'err_pct':None if err is None else round(err,3),'lit':err is not None and abs(err)<=2}; print('L2',res['L2'])
    json.dump(res,open(os.path.join(EV,'h110-v48.json'),'w'))
