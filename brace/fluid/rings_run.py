# Two coaxial rings with the C solver, analysed every `every` steps. Writes brace/evidence/<name>.json.
#   python3 rings_run.py NAME N R a Gamma d tau steps every
import sys, os, json, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import lbm, lbmc; from analyze import Analyzer; from passes import threads
name=sys.argv[1]; N=int(sys.argv[2]); R,A,G,D,TAU=map(float,sys.argv[3:8]); STEPS,EVERY=int(sys.argv[8]),int(sys.argv[9]); NU=(TAU-0.5)/3
G2=G*(float(sys.argv[10]) if len(sys.argv)>10 else 1.0)   # v0+27: rear ring circulation (optional ratio)
PI_EVERY=int(os.environ.get('PI_EVERY','4'))   # v0+27: store Pi(k) every PI_EVERY samples (default 4, as before)
Z1=N*0.4; u0=lbm.velocity_from_vorticity(lbm.ring_vorticity(N,R,A,G,Z1)+lbm.ring_vorticity(N,R,A,G2,Z1-D)); an=Analyzer(N)
rows=[]; prev=None; t0=time.time()
for t,u in lbmc.run(u0,TAU,STEPS,EVERY):
    o=an(u); pk=o['rings']; pc=o['rings_c']; pcs=o['rings_cuts']; cc=o['circ']
    if prev is not None:
        dd=lambda p,q:(p[0]-q[0])**2+((p[1]-q[1]+N/2)%N-N/2)**2
        if dd(pk[0],prev[0])+dd(pk[1],prev[1])>dd(pk[0],prev[1])+dd(pk[1],prev[0]): pk=[pk[1],pk[0]]; pc=[pc[1],pc[0]]; pcs={k:[v[1],v[0]] for k,v in pcs.items()}; cc=[cc[1],cc[0]]
    prev=pk; rows.append({'t':t,'rc':pc,'rcs':pcs,'circ':cc,'E':o['E'],'Omega':o['Omega'],'umax':o['umax'],'rings':pk,'shell':o['shell'][:N//3].round(10).tolist(),'T':o['T'][:N//3].round(12).tolist(),'closure':o['closure'],'Pi':o['Pi'][:N//3].round(12).tolist()})
    if t%(EVERY*20)==0: print(name,t,round(o['E'],4),[[round(x,2) for x in p] for p in pk],round(time.time()-t0),flush=True)
ts=np.array([r['t'] for r in rows]); st=np.array([[r['rings'][0][2],r['rings'][1][2]] for r in rows]); two=(st.min(1)>0.25*np.maximum(st.max(1),1e-12))  # weaker peak at least a quarter of the stronger (order-free)
za=np.unwrap(np.array([r['rings'][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); zb=np.unwrap(np.array([r['rings'][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi)
zca=np.unwrap(np.array([r['rc'][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); zcb=np.unwrap(np.array([r['rc'][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); dZc=zca-zcb; dRc=np.array([r['rc'][0][0]-r['rc'][1][0] for r in rows])
CUTS={}
for k in ('0.3','0.7','w2'):
    a_=np.unwrap(np.array([r['rcs'][k][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); b_=np.unwrap(np.array([r['rcs'][k][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi)
    CUTS[k]={'dZc':(a_-b_).round(3).tolist(),'dRc':np.array([r['rcs'][k][0][0]-r['rcs'][k][1][0] for r in rows]).round(3).tolist()}
ra=np.array([r['rings'][0][0] for r in rows]); rb=np.array([r['rings'][1][0] for r in rows]); dZ=za-zb; dR=ra-rb
th=threads(ts.tolist(),dZ.round(3).tolist(),two.tolist()); passes=len(th)  # v0+25: counted through exact zeros (tombstone 108)
E=np.array([r['E'] for r in rows]); Om=np.array([r['Omega'] for r in rows]); dE=np.gradient(E,ts); ratio=(-dE/(NU*Om))[2:-2]
Tsum=[r['closure'] for r in rows[1:]]
out={'name':name,'N':N,'R':R,'a':A,'Gamma':G,'d0':D,'tau':TAU,'nu':NU,'Re':G/NU,'steps':STEPS,'every':EVERY,'umax':float(max(r['umax'] for r in rows)),
  'G2':G2,'t':ts.tolist(),'dZ':dZ.round(3).tolist(),'dZc':dZc.round(3).tolist(),'dRc':dRc.round(3).tolist(),'cuts':CUTS,'circ':[[round(x,5) for x in r['circ']] for r in rows],'dR':dR.round(3).tolist(),'two':two.tolist(),'strengths':st.round(5).tolist(),'two_fraction':float(two.mean()),'passes':passes,'threads':th,
  'first_single':next((int(t) for t,v in zip(ts,two) if not v),None),'balance_ratio_mean':float(ratio.mean()),'balance_ratio_min':float(ratio.min()),'balance_ratio_max':float(ratio.max()),
  'transfer_closure_max':float(max(Tsum)),'transfer_closure_median':float(np.median(Tsum)),'Pi_max':[float(max(r['Pi'])) for r in rows],'shell':[r['shell'] for r in rows][::PI_EVERY],'T':[r['T'] for r in rows][::PI_EVERY],'Pi':[r['Pi'] for r in rows][::PI_EVERY],'shell_t':ts[::PI_EVERY].tolist(),
  'energy':E.round(8).tolist(),'seconds':round(time.time()-t0,1)}
json.dump(out,open(os.path.join(EV,name+'.json'),'w')); print({k:v for k,v in out.items() if k in ('name','Re','umax','passes','two_fraction','first_single','balance_ratio_mean','transfer_closure_max','seconds')},flush=True)
