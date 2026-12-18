# Riemann zeta zeros up to height T, counted two independent ways (mpmath).
#  (a) ON the critical line: sign changes of the real Riemann-Siegel function Z(t).
#      Each sign change is a zero with real part exactly 1/2.
#  (b) IN the whole critical strip 0 < Re s < 1: mpmath.nzeros(T).
# If (a) == (b), every zero up to T lies on the line. That is a check up to T,
# not the hypothesis. A KNOWN-BAD point off the line must not be a zero.
import mpmath as mp
mp.mp.dps=30
T=100; step=mp.mpf('0.02')
n=0
def check(c,label):
    global n
    if not c: raise AssertionError(label)
    n+=1
t=mp.mpf(1); prev=mp.siegelz(t); on_line=0; seen=[]
while t<T:
    t+=step; cur=mp.siegelz(t)
    if prev*cur<0: on_line+=1; seen.append(mp.findroot(mp.siegelz,t-step/2))
    prev=cur
in_strip=int(mp.nzeros(T))
check(on_line==in_strip,'every zero up to T is on the line')
check(in_strip==29,'N(100) = 29')
for k,g in enumerate(seen,1):
    check(abs(mp.zeta(mp.mpf('0.5')+1j*g))<mp.mpf('1e-20'),'zeta vanishes at 1/2 + i gamma')
    check(abs(g-mp.zetazero(k).imag)<mp.mpf('1e-15'),'agrees with zetazero')
bad=abs(mp.zeta(mp.mpf('0.6')+1j*seen[0]))
check(bad>mp.mpf('0.01'),'KNOWN-BAD: 0.6 + i gamma_1 is not a zero')
print({'assertions':n,'T':T,'zeros_on_line':on_line,'zeros_in_strip':in_strip,'gamma_1':mp.nstr(seen[0],15),'off_line_abs':mp.nstr(bad,6)})
