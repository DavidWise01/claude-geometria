# v0+47. Two checks sealed in PREDICTIONS-v0+47.txt before the runs.
# K2 (blind, finer grid): the LOCKED ridge measure (v45_head.py, hash checked below) on 160^3 gap 17.5; its middle's
#    crossing (sign change, linear between maps) within 1% of 128^3's 1135.6.
# K1 (the ridge forming): 128^3 gap 17.5 from t = 0, maps every 50 steps. Each ring is found in the map itself, not by
#    the detector: the two highest columns of max_r |swirl| at least half a gap apart, tracked map to map by nearest z;
#    the rear ring is the one with the smaller radius at half the crossing time (as in H093). Its region is the connected
#    run of cells with |swirl| >= 80% of that ring's own maximum, inside its half of the axis. Aspect = cells along z over
#    cells across r. First map where the rear aspect exceeds 2, and the front's largest aspect before t = 400.
import sys, os, json, hashlib
import numpy as np
from scipy.ndimage import label
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import v45_head
H=hashlib.sha256(open(os.path.join(HERE,'v45_head.py'),'rb').read()).hexdigest()[:16]
assert H=='41ed918546175483', 'the ridge measure changed after it was sealed: '+H
def crossing(series):
    s=[o for o in series if 'mid' in o]
    for a,b in zip(s,s[1:]):
        if a['mid']<0<=b['mid']: return round(a['t']+(b['t']-a['t'])*(-a['mid'])/(b['mid']-a['mid']),2)
    return None
def zdist(a,b,N): d=(a-b)%N; return min(d,N-d)
def shapes(name,L,tc,gap_cells):
    d=json.load(open(os.path.join(EV,name+'.json'))); N=d['N']; ts=sorted(d['maps'],key=int); rows=[]; prev=None
    for t in ts:
        A=np.abs(np.array(d['maps'][t])); col=A.max(0); za=int(col.argmax())
        far=np.array([zdist(z,za,N)>=gap_cells/2 for z in range(N)]); zb=int(np.where(far,col,-1).argmax())
        if col[zb]<0.2*col[za]: rows.append({'t':int(t)/L**2,'one':True}); continue
        pk=[za,zb]
        if prev is not None and zdist(pk[0],prev[0],N)+zdist(pk[1],prev[1],N)>zdist(pk[0],prev[1],N)+zdist(pk[1],prev[0],N): pk=pk[::-1]
        prev=pk; out=[]
        for k in (0,1):
            z0=pk[k]; other=pk[1-k]; half=np.array([zdist(z,z0,N)<zdist(z,other,N) for z in range(N)])
            B=np.where(half[None,:],A,0); B=np.roll(B,N//2-z0,axis=1); m=B.max(); r0,c0=np.unravel_index(B.argmax(),B.shape)
            lab,_=label(B>=0.8*m); reg=lab==lab[r0,c0]; rr,zz=np.nonzero(reg)
            out.append({'r':int(r0),'z':int(z0),'max':round(float(m),5),'len':int(zz.max()-zz.min()+1),'wid':int(rr.max()-rr.min()+1)})
        rows.append({'t':round(int(t)/L**2,2),'rings':out})
    two=[r for r in rows if 'rings' in r]; mid=min(two,key=lambda r:abs(r['t']-tc/2)); rear=0 if mid['rings'][0]['r']<mid['rings'][1]['r'] else 1
    ser=[{'t':r['t'],'rear_aspect':round(r['rings'][rear]['len']/r['rings'][rear]['wid'],3),'front_aspect':round(r['rings'][1-rear]['len']/r['rings'][1-rear]['wid'],3),
          'rear':r['rings'][rear],'front':r['rings'][1-rear]} for r in two]
    # tracking ends at the first map where either ring jumps (z by > 6 cells or r by > 3) from the map before: once the
    # rings are closer than half a gap the finder's second peak is no longer the other ring
    for i in range(1,len(ser)):
        a,b=ser[i-1],ser[i]
        if any(abs(b[k]['r']-a[k]['r'])>3 or zdist(b[k]['z'],a[k]['z'],N)>6 for k in ('rear','front')): return ser[:i],ser[i]['t']
    return ser,None
if __name__=='__main__':
    res={'ridge_measure_sha256_prefix':H}
    k2='h109-blind-160-gap-43.75'
    if os.path.exists(os.path.join(EV,k2+'.json')):
        r=v45_head.head(k2,2.5); tx=crossing(r['series']); err=(tx-1135.6)/1135.6*100
        res['K2']={'run':k2,'crossing':tx,'sealed':1135.6,'err_pct':round(err,3),'lit':abs(err)<=1,'series':r['series']}
        print('K2',tx,round(err,3),'LIT' if abs(err)<=1 else 'DEAD')
    k1='h108-form-128-gap-35'
    if os.path.exists(os.path.join(EV,k1+'.json')):
        ser,stop=shapes(k1,2.0,1135.6,35); on=next((s['t'] for s in ser if s['rear_aspect']>2),None); fmax=max(s['front_aspect'] for s in ser if s['t']<400)
        r=v45_head.head(k1,2.0); tx=crossing(r['series'])
        tt=np.array([q['t'] for q in ser]); ln=np.array([q['rear']['len'] for q in ser]); wd=np.array([q['rear']['wid'] for q in ser]); rr=np.array([q['rear']['r'] for q in ser]); sel=tt>=100
        fit=np.polyfit(tt[sel],ln[sel],1); fitR=np.polyfit(tt[sel],rr[sel],1)
        res['K1_fit']={'len_cells_per_100':round(float(fit[0]*100),3),'len_at_100':round(float(np.polyval(fit,100)),2),'width_mean':round(float(wd[sel].mean()),2),'rear_r_cells_per_100':round(float(fitR[0]*100),3),'tracking_ends':stop}
        print('K1 fit',res['K1_fit'])
        res['K1']={'run':k1,'tracking_ends':stop,'rear_aspect_over_2_at':on,'front_aspect_max_before_400':fmax,'lit':on is not None and on<400 and fmax<=2,'ridge_crossing':tx,'series':ser}
        print('K1 rear aspect first > 2 at t =',on,'| front max before 400:',fmax,'| ridge crossing of this rerun:',tx)
        for s in ser[::4]: print('  ',s['t'],s['rear_aspect'],s['front_aspect'],s['rear']['len'],s['rear']['wid'],s['rear']['r'],s['front']['r'])
    json.dump(res,open(os.path.join(EV,'h108-v47.json'),'w'))
