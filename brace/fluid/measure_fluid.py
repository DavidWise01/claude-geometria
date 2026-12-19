# Measurements behind H011-H019 (the 3D fluid arc of the brace series). Each writes brace/evidence/hNNN-*.json.
import sys, os, json, time, numpy as np
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); EV=os.path.join(BR,'evidence'); sys.path.insert(0,HERE); import lbm
def save(name,obj): json.dump(obj,open(os.path.join(EV,name),'w')); print(name,json.dumps(obj)[:700],flush=True)
def iso4(W):
    """sum_i w_i e_ia e_ib e_ic e_id must equal (1/9)(d_ab d_cd + d_ac d_bd + d_ad d_bc) for every a,b,c,d"""
    for a in range(3):
        for b in range(3):
            for c in range(3):
                for d in range(3):
                    s=sum(W[i]*lbm.E[i][a]*lbm.E[i][b]*lbm.E[i][c]*lbm.E[i][d] for i in range(19)); t=F(1,9)*((a==b)*(c==d)+(a==c)*(b==d)+(a==d)*(b==c))
                    if s!=t: return False
    return True
def h011():
    W=[F(1,3)]+[F(1,18)]*6+[F(1,36)]*12
    m0=sum(W)==1; m1=all(sum(W[i]*lbm.E[i][a] for i in range(19))==0 for a in range(3))
    m2=all(sum(W[i]*lbm.E[i][a]*lbm.E[i][b] for i in range(19))==F(int(a==b),3) for a in range(3) for b in range(3))
    m4=iso4(W); Wbad=[F(1,3)]+[F(1,12)]*6+[F(1,72)]*12; bad_iso=iso4(Wbad); bad_sum=sum(Wbad)
    rng=np.random.default_rng(11); N=16; u=0.02*rng.standard_normal((3,N,N,N)); rho=1+0.01*rng.standard_normal((N,N,N)); f=lbm.init(u,rho)
    M0=f.sum(); P0=(lbm.E.T.astype(float)@f.reshape(19,-1)).sum(1)
    for _ in range(300): f=lbm.step(f,0.7)
    M1=f.sum(); P1=(lbm.E.T.astype(float)@f.reshape(19,-1)).sum(1)
    save('h011-lattice.json',{'sum_w':str(sum(W)),'moment0':m0,'moment1_zero':m1,'moment2_cs2_third':m2,'moment4_isotropic':m4,
        'bad_weights':{'w':['1/3','1/12','1/72'],'sum':str(bad_sum),'isotropic':bad_iso},
        'mass_rel_drift':abs(M1-M0)/M0,'momentum_abs_drift':float(np.abs(P1-P0).max()),'steps':300,'N':N})
def shear(tau,steps=400,L=64,diag=False,A=0.01):
    if diag:
        N=L; x,y=np.meshgrid(np.arange(N),np.arange(N),indexing='ij'); ph=2*np.pi*(x+y)/N; shape=(N,N,2); k2=2*(2*np.pi/N)**2
        u=np.zeros((3,)+shape); u[2]=A*np.sin(ph)[...,None]; basis=np.sin(ph)[...,None]
    else:
        shape=(2,2,L); z=np.arange(L); k2=(2*np.pi/L)**2; u=np.zeros((3,)+shape); u[0]=A*np.sin(2*np.pi*z/L)[None,None,:]; basis=np.sin(2*np.pi*z/L)[None,None,:]*np.ones(shape)
    f=lbm.init(u); amp=[]; comp=2 if diag else 0; blow=None
    with np.errstate(all='ignore'):
        for t in range(steps+1):
            if t%10==0:
                _,uu=lbm.moments(f); v=float((uu[comp]*basis).sum()/(basis*basis).sum())
                if not np.isfinite(v) or abs(v)>1:
                    blow=t; break
                amp.append(v)
            if t<steps: f=lbm.step(f,tau)
    a=np.array(amp); ts=np.arange(len(a))*10; ok=a>0
    rate=-np.polyfit(ts[ok][2:],np.log(a[ok][2:]),1)[0] if ok.sum()>4 else None
    return {'tau':tau,'nu_theory':(tau-0.5)/3,'nu_measured':None if rate is None else rate/k2,'amp_first':a[0],'amp_last':a[-1],'amp_max':float(np.abs(a).max()),'blew_up_at_step':blow,'amps':[round(v,7) for v in a[::4]]}
def h012():
    rows=[shear(t) for t in (0.55,0.6,0.8,1.0,1.5,2.0)]
    for r in rows: r['rel_err']=abs(r['nu_measured']-r['nu_theory'])/r['nu_theory']
    save('h012-viscosity.json',{'rows':rows,'max_rel_err':max(r['rel_err'] for r in rows)})
def h013():
    a=shear(0.5,steps=400); b=shear(0.45,steps=400)
    save('h013-negative.json',{'tau_0.5':{'amp_first':a['amp_first'],'amp_last':a['amp_last']},'tau_0.45':{'amp_first':b['amp_first'],'amp_max_before':b['amp_max'],'blew_up_at_step':b['blew_up_at_step'],'nu_theory':b['nu_theory']},
        'tau_1':{'amp_last':shear(1.0,steps=400)['amp_last']}})
def tg(N=32,U=0.02,tau=0.8,steps=400):
    x=np.arange(N)*2*np.pi/N; X,Y,Z=np.meshgrid(x,x,x,indexing='ij'); u=np.stack([U*np.sin(X)*np.cos(Y)*np.cos(Z),-U*np.cos(X)*np.sin(Y)*np.cos(Z),0*X])
    f=lbm.init(u); KE=[]
    for t in range(steps+1):
        if t%10==0: _,uu=lbm.moments(f); KE.append(float(0.5*(uu*uu).sum()))
        if t<steps: f=lbm.step(f,tau)
    return np.array(KE),f
def points(f,frac=0.45,maxn=1400):
    _,u=lbm.moments(f); w=lbm.vorticity(u); m=np.sqrt((w*w).sum(0)); idx=np.argwhere(m>frac*m.max()); vals=m[m>frac*m.max()]
    if len(idx)>maxn: sel=np.random.default_rng(0).choice(len(idx),maxn,replace=False); idx,vals=idx[sel],vals[sel]
    return {'N':m.shape[0],'p':[[int(a),int(b),int(c),round(float(v/m.max()),3)] for (a,b,c),v in zip(idx,vals)]}
def h014():
    KE,f=tg(); ts=np.arange(len(KE))*10; nu=(0.8-0.5)/3; k=2*np.pi/32
    rate=-np.polyfit(ts[:6],np.log(KE[:6]),1)[0]; theory=2*nu*3*k*k
    save('h014-taylor-green.json',{'N':32,'U':0.02,'tau':0.8,'nu':nu,'energy_decay_rate_measured':rate,'energy_decay_rate_theory':theory,'rel_err':abs(rate-theory)/theory,'KE':[round(v,8) for v in KE[::2]],'monotone':bool(np.all(np.diff(KE)<=0)),'points':points(f,0.5)})
def h015():
    a=shear(0.8); d=shear(0.8,diag=True)
    save('h015-isotropy.json',{'axis':{'nu':a['nu_measured']},'diagonal':{'nu':d['nu_measured']},'nu_theory':a['nu_theory'],'axis_vs_diagonal_rel':abs(a['nu_measured']-d['nu_measured'])/a['nu_theory']})
def h016():
    KE,_=tg(steps=300); b=shear(0.45,steps=300)
    save('h016-arrow.json',{'tg_energy_monotone_decreasing':bool(np.all(np.diff(KE)<=0)),'tg_KE_first_last':[KE[0],KE[-1]],'knownbad_tau0.45':{'amp_first':b['amp_first'],'amp_max':b['amp_max'],'blew_up_at_step':b['blew_up_at_step']},'knownbad_grows':bool(b['amp_max']>b['amp_first'])})
def track(f,z_guess,win=7):
    _,u=lbm.moments(f); w=lbm.vorticity(u); m=np.sqrt((w*w).sum(0)); N=m.shape[2]; z=np.arange(N); dz=((z-z_guess+N/2)%N)-N/2; mask=np.abs(dz)<=win
    mz=m[:,:,mask]; zz=dz[mask]; s=mz.sum(); zc=z_guess+(mz.sum((0,1))*zz).sum()/s
    x=np.arange(N)-N/2+0.5; X,Y=np.meshgrid(x,x,indexing='ij'); r=np.sqrt(X*X+Y*Y); R=(mz*r[...,None]).sum()/s
    return zc%N,R
def run_rings(rings,N=48,tau=0.53,steps=480,every=20,win=7):
    w=sum(lbm.ring_vorticity(N,R,a,G,z0) for (R,a,G,z0) in rings); u=lbm.velocity_from_vorticity(w); f=lbm.init(u)
    tracks=[[] for _ in rings]; guesses=[r[3] for r in rings]; P0=(lbm.E.T.astype(float)@f.reshape(19,-1)).sum(1); umax=float(np.abs(u).max())
    for t in range(steps+1):
        if t%every==0:
            for i in range(len(rings)):
                zc,R=track(f,guesses[i],win); guesses[i]=zc; tracks[i].append([t,float(zc),float(R)])
        if t<steps: f=lbm.step(f,tau)
    P1=(lbm.E.T.astype(float)@f.reshape(19,-1)).sum(1)
    return tracks,f,umax,float(np.abs(P1-P0).max())
def speed(tr,N=48,t0=60):
    t=np.array([r[0] for r in tr]); z=np.unwrap(np.array([r[1] for r in tr])*2*np.pi/N)*N/(2*np.pi); ok=t>=t0; return float(np.polyfit(t[ok],z[ok],1)[0])
def kelvin(G,R,a): return G/(4*np.pi*R)*(np.log(8*R/a)-0.558)
def kelvin_corrected(G,R,a,nu,L,t0,t1):
    """two effects the thin-ring formula omits, each from first principles: the Gaussian core spreads, a^2 -> a^2 + 4 nu t;
    and on a periodic box with zero mean flow the ring sits in a uniform backflow equal to its impulse over the volume, G pi R^2 / L^3"""
    ts=np.linspace(t0,t1,200); return float(np.mean([kelvin(G,R,np.sqrt(a*a+4*nu*t)) for t in ts])-G*np.pi*R*R/L**3)
def h017():
    R,a,G=9.0,2.5,1.0; tr,f,umax,dP=run_rings([(R,a,G,16)])
    U=speed(tr[0]); Rs=[r[2] for r in tr[0]]; Kc=kelvin_corrected(G,R,a,0.01,48,60,480)
    save('h017-ring.json',{'N':48,'R':R,'a':a,'Gamma':G,'tau':0.53,'nu':0.01,'Re':G/0.01,'u_max':umax,'mach':umax/np.sqrt(1/3),'speed_measured':U,'speed_kelvin_gaussian':kelvin(G,R,a),
        'rel_err':abs(U-kelvin(G,R,a))/kelvin(G,R,a),'speed_kelvin_corrected':Kc,'rel_err_corrected':abs(U-Kc)/Kc,'backflow':G*np.pi*R*R/48**3,'radius_first_last':[Rs[0],Rs[-1]],'momentum_drift':dP,'track':tr[0],'points':points(f)})
def h018():
    N=48; c=(N-1)/2; R,a,G=9.0,2.5,1.0; rings=[(R,a,G,c-11),(R,a,-G,c+11)]
    w=sum(lbm.ring_vorticity(N,R_,a_,G_,z0) for (R_,a_,G_,z0) in rings); u=lbm.velocity_from_vorticity(w); f=lbm.init(u); asym=[]; Rr=[]; P=[]; zg=c-11
    for t in range(481):
        if t%40==0:
            _,uu=lbm.moments(f); mir=np.stack([uu[0][:,:,::-1],uu[1][:,:,::-1],-uu[2][:,:,::-1]]); asym.append(float(np.abs(uu-mir).max()/np.abs(uu).max()))
            zc,Rc=track(f,zg); zg=zc; Rr.append([t,zc,Rc]); P.append(float(np.abs((lbm.E.T.astype(float)@f.reshape(19,-1)).sum(1)).max()))
        if t<480: f=lbm.step(f,0.53)
    save('h018-mirror.json',{'max_mirror_asymmetry':max(asym),'asymmetry':asym,'net_momentum_max':max(P),'front_ring_t_z_R':Rr,'points':points(f)})
def h019():
    R,a,G,d=9.0,2.5,1.0,14.0; z0=30.0; W=4
    alone,_,_,_=run_rings([(R,a,G,z0)],steps=300,win=W); co,_,_,_=run_rings([(R,a,G,z0),(R,a,G,z0-d)],steps=300,win=W); anti,f,_,_=run_rings([(R,a,G,z0),(R,a,-G,z0-d)],steps=300,win=W)
    out={'d':d,'window':W,'start_z_measured':{'alone':alone[0][0][1],'with_other':co[0][0][1],'with_not_self':anti[0][0][1]},'alone':{'speed':speed(alone[0]),'R_last':alone[0][-1][2],'track':alone[0]},'with_other':{'speed':speed(co[0]),'R_last':co[0][-1][2],'track':co[0]},'with_not_self':{'speed':speed(anti[0]),'R_last':anti[0][-1][2],'track':anti[0]},'points':points(f)}
    save('h019-others.json',out)
if __name__=='__main__':
    for t in (sys.argv[1:] or ['h011','h012','h013','h014','h015','h016','h017','h018','h019']):
        t0=time.time(); globals()[t](); print(t,'seconds',round(time.time()-t0,1),flush=True)
