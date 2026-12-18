# SU(2) lattice gauge theory on the 4-torus T^4 (periodic L^4 lattice), numpy.
# Wilson action S = sum over plaquettes of (1 - Re tr U_p / 2).
# Checks: links are in SU(2); a random local gauge transformation
#   U_mu(x) -> g(x) U_mu(x) g(x+mu)^dagger
# leaves S unchanged; the plaquette count is 6 L^4. KNOWN-BAD: dropping the
# dagger must change S. This is the exact symmetry, not the mass gap.
import numpy as np
L=3; D=4; rng=np.random.default_rng(1843)
I2=np.eye(2); s=[np.array([[0,1],[1,0]]),np.array([[0,-1j],[1j,0]]),np.array([[1,0],[0,-1]])]
def su2():
    q=rng.normal(size=4); q/=np.linalg.norm(q)
    return q[0]*I2+1j*(q[1]*s[0]+q[2]*s[1]+q[3]*s[2])
sites=[(a,b,c,d) for a in range(L) for b in range(L) for c in range(L) for d in range(L)]
def sh(x,mu): y=list(x); y[mu]=(y[mu]+1)%L; return tuple(y)
U={(x,mu):su2() for x in sites for mu in range(D)}
n=0
def check(c,label):
    global n
    if not c: raise AssertionError(label)
    n+=1
for M in U.values(): check(np.allclose(M@M.conj().T,I2) and abs(np.linalg.det(M)-1)<1e-12,'link in SU(2)')
def action(U):
    S=0.0; cnt=0
    for x in sites:
        for mu in range(D):
            for nu in range(mu+1,D):
                P=U[(x,mu)]@U[(sh(x,mu),nu)]@U[(sh(x,nu),mu)].conj().T@U[(x,nu)].conj().T
                S+=1-np.trace(P).real/2; cnt+=1
    return S,cnt
S0,cnt=action(U)
check(cnt==6*L**4,'plaquettes = 6 L^4')
g={x:su2() for x in sites}
Ug={(x,mu):g[x]@U[(x,mu)]@g[sh(x,mu)].conj().T for x in sites for mu in range(D)}
S1,_=action(Ug); check(abs(S1-S0)<1e-10,'gauge invariance')
Ub={(x,mu):g[x]@U[(x,mu)]@g[sh(x,mu)] for x in sites for mu in range(D)}
S2,_=action(Ub); check(abs(S2-S0)>1e-3,'KNOWN-BAD: no dagger must change S')
print({'assertions':n,'L':L,'plaquettes':cnt,'S':round(float(S0),9),'gauge_delta_below':'1e-10','known_bad_delta':round(float(abs(S2-S0)),6)})
