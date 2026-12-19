# H032: how did the second ring of H028 disappear? Rerun H028 exactly (same seed field, same solver) to step 1,150 and,
# from step 900 on, measure each ring's CIRCULATION: the angle-averaged swirl vorticity w_theta(r,z) summed over the
# cells nearer to that ring's peak (periodic in z), positive cells only. Circulation is what a ring carries; a peak value
# is only its sharpness. Absorbed: the lost ring's circulation reappears in the survivor (the sum holds). Died out: it
# leaves the total. Written before running: absorbed (the survivor's peak did not drop when the other vanished).
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import lbm, lbmc; from analyze import Analyzer
N,R,A,G,D,TAU=128,16.,1.2,0.8,10.,0.505
Z1=N*0.4; u0=lbm.velocity_from_vorticity(lbm.ring_vorticity(N,R,A,G,Z1)+lbm.ring_vorticity(N,R,A,G,Z1-D)); an=Analyzer(N)
def swirl_map(u):
    k=an.K; uh=np.fft.fftn(u,axes=(1,2,3)); g=lambda i,j:np.real(np.fft.ifftn(1j*k[j]*uh[i]))
    w0=g(2,1)-g(1,2); w1=g(0,2)-g(2,0); wt=(-an.Y[...,None]*w0+an.X[...,None]*w1)/(an.RR[...,None]+1e-9)
    M=np.zeros((N//2+1,N))
    for z in range(N): M[:,z]=np.bincount(an.RB,weights=wt[:,:,z].ravel(),minlength=N//2+1)
    return M/np.maximum(an.RC,1)[:,None]
rows=[]; maps={}; t0=__import__('time').time()
for t,u in lbmc.run(u0,TAU,1150,25):
    if t==0: M=swirl_map(u); rows.append({'t':0,'total':float(M[M>0].sum())}); continue
    if t<900: continue
    o=an(u); pk=o['rings']; M=swirl_map(u); r=np.arange(N//2+1)[:,None]; z=np.arange(N)[None,:]
    d=[(r-p[0])**2+((z-p[1]+N/2)%N-N/2)**2 for p in pk]; near0=d[0]<=d[1]; pos=M>0
    c0=float(M[pos&near0].sum()); c1=float(M[pos&~near0].sum())
    rows.append({'t':int(t),'peaks':[[round(x,4) for x in p] for p in pk],'circ':[round(c0,5),round(c1,5)],'total':round(float(M[pos].sum()),5),'E':o['E']})
    if t in (950,1025,1100): maps[str(t)]=M[:40].round(5).tolist()
    print(rows[-1],round(__import__('time').time()-t0),flush=True)
json.dump({'N':N,'R':R,'a':A,'Gamma':G,'d0':D,'tau':TAU,'rows':rows,'maps':maps,'prediction':'absorbed'},open(os.path.join(EV,'h032-snapshots.json'),'w'))
