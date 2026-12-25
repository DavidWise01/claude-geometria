# Two coaxial rings with the C solver, analysed every `every` steps. Writes brace/evidence/<name>.json.
#   python3 rings_run.py NAME N R a Gamma d tau steps every
import sys, os, json, time, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import lbm, lbmc; from analyze import Analyzer, detect; from passes import threads, refuse_from, refused, crossings
name=sys.argv[1]; N=int(sys.argv[2]); R,A,G,D,TAU=map(float,sys.argv[3:8]); STEPS,EVERY=int(sys.argv[8]),int(sys.argv[9]); NU=(TAU-0.5)/3
G2=G*(float(sys.argv[10]) if len(sys.argv)>10 else 1.0)   # v0+27: rear ring circulation (optional ratio)
PI_EVERY=int(os.environ.get('PI_EVERY','4'))
WIN=[int(x) for x in os.environ['SAMPLE_WINDOW'].split(',')] if os.environ.get('SAMPLE_WINDOW') else None
SHARES=[float(x) for x in os.environ.get('SHARES','').split(',') if x]   # v0+36: the second ring at other basin shares
MAPT=set(int(x) for x in os.environ.get('MAP_TIMES','').split(',') if x); MAPS={}; SHR=[]   # v0+32: swirl maps kept at these steps   # v0+31: every step inside [lo,hi]   # v0+27: store Pi(k) every PI_EVERY samples (default 4, as before)
Z1=N*0.4+float(os.environ.get('Z_SHIFT','0')); XC=N/2+float(os.environ.get('XY_SHIFT','0')); XCX=XC+float(os.environ.get('X_SHIFT','0')); XCY=XC+float(os.environ.get('Y_SHIFT','0')); u0=lbm.velocity_from_vorticity(lbm.ring_vorticity(N,R,A,G,Z1,XCX,XCY)+lbm.ring_vorticity(N,R,A,G2,Z1-D,XCX,XCY)); an=Analyzer(N)
# v0+71: X_SHIFT / Y_SHIFT move the rings' axis in x or y alone (default 0). ANA_MULTI='ax,ay;ax,ay' adds analysers at other centres
# (same convention as ANA_SHIFT, per axis); they read the same vorticity field each step, so one run gives every centre.
# v0+72: an entry may be 'ax,ay', 'ax,ay,cic', 'auto' or 'auto,cic' (auto: centred each step on the rings' measured axis;
# cic: radius split between the two nearest bins instead of rounded)
def _spec(c):
    p=c.split(','); cic='cic' in p; p=[q for q in p if q!='cic']
    return ('auto',cic) if p==['auto'] else ((float(p[0]),float(p[1])),cic)
MULTI=[_spec(c) for c in os.environ.get('ANA_MULTI','').split(';') if c]
# v0+74: every run carries the centred analyser with fractional bins (reading.centred() reads it); added last if not listed
if ('auto',True) not in MULTI: MULTI.append(('auto',True))
ANS=[Analyzer(N,ax=(None if c=='auto' else c[0]),ay=(None if c=='auto' else c[1]),rings_only=True,auto=(c=='auto'),cic=k) for c,k in MULTI]
# v0+69: XY_SHIFT moves both rings' axis in x and y by a fraction of a cell (default 0: the axis at N/2, every earlier run unchanged)
# v0+56: Z_SHIFT moves both rings together by a fraction of a cell (default 0: every earlier run unchanged); the gap is untouched
rows=[]; prev=None; t0=time.time()
for t,u in lbmc.run(u0,TAU,STEPS,1 if WIN else EVERY):
    if WIN and not (t%EVERY==0 or WIN[0]<=t<=WIN[1]): continue
    o=an(u); pk=o['rings']; pc=o['rings_c']; pcs=o['rings_cuts']; cc=o['circ']; shp=o['shape']; shw=o['shape_w2']
    if prev is not None:
        dd=lambda p,q:(p[0]-q[0])**2+((p[1]-q[1]+N/2)%N-N/2)**2
        if dd(pk[0],prev[0])+dd(pk[1],prev[1])>dd(pk[0],prev[1])+dd(pk[1],prev[0]): pk=[pk[1],pk[0]]; pc=[pc[1],pc[0]]; pcs={k:[v[1],v[0]] for k,v in pcs.items()}; cc=[cc[1],cc[0]]; shp=[shp[1],shp[0]]; shw=[shw[1],shw[0]]
    mrows=[]
    for e_ in ANS:   # v0+71: each extra centre's rings, ordered to match the main analyser's (nearest pairing)
        q=e_(None,w=an.last_w); qk=q['rings']; qc=q['rings_c']; qw=q['rings_cuts']['w2']; qs=q['shape']; qsw=q['shape_w2']
        d_=lambda p,r:(p[0]-r[0])**2+((p[1]-r[1]+N/2)%N-N/2)**2
        if d_(qk[0],pk[0])+d_(qk[1],pk[1])>d_(qk[0],pk[1])+d_(qk[1],pk[0]): qc=[qc[1],qc[0]]; qw=[qw[1],qw[0]]; qs=[qs[1],qs[0]]; qsw=[qsw[1],qsw[0]]
        mrows.append({'rc':qc,'w2':qw,'shape':qs,'shape_w2':qsw})
    prev=pk; rows.append({'t':t,'rc':pc,'rcs':pcs,'circ':cc,'shape':shp,'shape_w2':shw,'E':o['E'],'Omega':o['Omega'],'umax':o['umax'],'rings':pk,'shell':o['shell'][:N//3].round(10).tolist(),'T':o['T'][:N//3].round(12).tolist(),'closure':o['closure'],'Pi':o['Pi'][:N//3].round(12).tolist(),'multi':mrows})
    if SHARES: SHR.append({str(x):[[float(v) for v in p] for p in detect(o['M'],'basin',x)] for x in SHARES})
    if t in MAPT: MAPS[str(t)]=o['M'][:N//2+1].round(5).tolist()
    if t%(EVERY*20)==0 and not (WIN and WIN[0]<=t<=WIN[1] and t%EVERY): print(name,t,round(o['E'],4),[[round(x,2) for x in p] for p in pk],round(time.time()-t0),flush=True)
ts=np.array([r['t'] for r in rows]); st=np.array([[r['rings'][0][2],r['rings'][1][2]] for r in rows]); two=(st.min(1)>0.25*np.maximum(st.max(1),1e-12))  # weaker peak at least a quarter of the stronger (order-free)
za=np.unwrap(np.array([r['rings'][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); zb=np.unwrap(np.array([r['rings'][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi)
zca=np.unwrap(np.array([r['rc'][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); zcb=np.unwrap(np.array([r['rc'][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); dZc=zca-zcb; dRc=np.array([r['rc'][0][0]-r['rc'][1][0] for r in rows])
CUTS={}
for k in ('0.3','0.7','w2'):
    a_=np.unwrap(np.array([r['rcs'][k][0][1] for r in rows])*2*np.pi/N)*N/(2*np.pi); b_=np.unwrap(np.array([r['rcs'][k][1][1] for r in rows])*2*np.pi/N)*N/(2*np.pi)
    CUTS[k]={'dZc':(a_-b_),'dRc':np.array([r['rcs'][k][0][0]-r['rcs'][k][1][0] for r in rows])}
ra=np.array([r['rings'][0][0] for r in rows]); rb=np.array([r['rings'][1][0] for r in rows]); dZ=za-zb; dR=ra-rb
STOP=refuse_from(two.tolist()); CUTS={k:{q:refused(np.round(v,3).tolist(),STOP) for q,v in c.items()} for k,c in CUTS.items()}; RF=lambda a:refused(np.round(a,3).tolist(),STOP)   # v0+31: no position after a sustained loss
th=threads(ts.tolist(),RF(dZ),two.tolist()); xc=crossings(ts.tolist(),RF(dZc),two.tolist()); passes=len(xc)   # v0+32: centres must cross  # v0+25: counted through exact zeros (tombstone 108)
E=np.array([r['E'] for r in rows]); Om=np.array([r['Omega'] for r in rows]); dE=np.gradient(E,ts); ratio=(-dE/(NU*Om))[2:-2]
Tsum=[r['closure'] for r in rows[1:]]
out={'name':name,'N':N,'R':R,'a':A,'Gamma':G,'d0':D,'tau':TAU,'nu':NU,'Re':G/NU,'steps':STEPS,'every':EVERY,'umax':float(max(r['umax'] for r in rows)),
  'G2':G2,'refused_from':int(ts[STOP]) if STOP<len(ts) else None,'t':ts.tolist(),'dZ':RF(dZ),'dZc':RF(dZc),'dRc':RF(dRc),'Rc':[[round(float(r['rc'][0][0]),3),round(float(r['rc'][1][0]),3)] for r in rows],'front':__import__('ringorder').front_index(ts.tolist(),[[float(r['rc'][0][0]),float(r['rc'][1][0])] for r in rows],(xc[0][1] if xc else None)),'cuts':CUTS,'circ':[[round(x,5) for x in r['circ']] for r in rows],'dR':RF(dR),'two':two.tolist(),'strengths':st.round(5).tolist(),'two_fraction':float(two.mean()),'passes':passes,'crossings':xc,'threads_wholecell':th,'threads':th,'shape':refused([r['shape'] for r in rows],STOP),'shape_w2':refused([r['shape_w2'] for r in rows],STOP),'Rc_w2':[[round(float(r['rcs']['w2'][0][0]),3),round(float(r['rcs']['w2'][1][0]),3)] for r in rows],'maps':MAPS,'shares':SHR,'detector':an.detector,
  'first_single':next((int(t) for t,v in zip(ts,two) if not v),None),'balance_ratio_mean':float(ratio.mean()),'balance_ratio_min':float(ratio.min()),'balance_ratio_max':float(ratio.max()),
  'transfer_closure_max':float(max(Tsum)),'transfer_closure_median':float(np.median(Tsum)),'Pi_max':[float(max(r['Pi'])) for r in rows],'shell':[r['shell'] for r in rows][::PI_EVERY],'T':[r['T'] for r in rows][::PI_EVERY],'Pi':[r['Pi'] for r in rows][::PI_EVERY],'shell_t':ts[::PI_EVERY].tolist(),
  'energy':E.round(8).tolist(),'seconds':round(time.time()-t0,1)}
if MULTI:   # v0+71: every extra centre's radii and core shapes, under the same keys as the main analyser with _c<i>
    out['centres']=[(['auto'] if c=='auto' else list(c))+(['cic'] if k else []) for c,k in MULTI]
    for i_,e_ in enumerate(ANS):
        if e_.auto: out[f'axis_c{i_}']=[[round(a,4),round(b,4)] for a,b in e_.axis_log]
    for i_ in range(len(MULTI)):
        out[f'Rc_c{i_}']=[[round(float(r['multi'][i_]['rc'][j][0]),3) for j in (0,1)] for r in rows]
        out[f'Rc_w2_c{i_}']=[[round(float(r['multi'][i_]['w2'][j][0]),3) for j in (0,1)] for r in rows]
        out[f'shape_c{i_}']=refused([r['multi'][i_]['shape'] for r in rows],STOP); out[f'shape_w2_c{i_}']=refused([r['multi'][i_]['shape_w2'] for r in rows],STOP)
# v0+70: a run records any non-default option it ran under, so the drawer can tell a shifted run from a plain one (runs before v0+70 carry none)
opts={k:os.environ[k] for k in ('Z_SHIFT','XY_SHIFT','X_SHIFT','Y_SHIFT','ANA_SHIFT','ANA_MULTI','NYQ0') if os.environ.get(k,'0') not in ('','0')}
if opts: out['options']=opts
json.dump(out,open(os.path.join(EV,name+'.json'),'w')); print({k:v for k,v in out.items() if k in ('name','Re','umax','passes','two_fraction','first_single','balance_ratio_mean','transfer_closure_max','seconds')},flush=True)
