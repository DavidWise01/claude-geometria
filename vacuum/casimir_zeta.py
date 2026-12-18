# The vacuum computed by the Riemann zeta function (mpmath, 40 digits).
# A massless field between plates a apart has modes n*pi/a. Their summed
# zero-point energy diverges; the finite, physical part is a zeta value.
#   sum n   -> zeta(-1) = -1/12   (circle of circumference L: E = -pi hbar c / (6 L))
#   sum n^3 -> zeta(-3) =  1/120  (EM plates: E/A = -pi^2 hbar c / (720 a^3))
# Checked two independent ways: mpmath's zeta, and an exponential cutoff whose
# divergent piece is subtracted exactly, leaving the same number.
# KNOWN-BAD: the raw cutoff sum, with nothing subtracted, must not converge to it.
import mpmath as mp
mp.mp.dps=40
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
check(abs(mp.zeta(-1)+mp.mpf(1)/12)<mp.mpf('1e-35'),'zeta(-1) = -1/12')
check(abs(mp.zeta(-3)-mp.mpf(1)/120)<mp.mpf('1e-35'),'zeta(-3) = 1/120')
e=mp.mpf('1e-4'); q=mp.exp(-e)
S1=q/(1-q)**2                       # sum n e^{-e n}, closed form
S3=q*(1+4*q+q*q)/(1-q)**4           # sum n^3 e^{-e n}, closed form
f1=S1-1/e**2; f3=S3-6/e**4
check(abs(f1+mp.mpf(1)/12)<mp.mpf('1e-8'),'cutoff finite part of sum n = -1/12')
check(abs(f3-mp.mpf(1)/120)<mp.mpf('1e-8'),'cutoff finite part of sum n^3 = +1/120')
# brute-force the n^3 series once, to check the closed form itself
brute=mp.nsum(lambda k: k**3*mp.exp(-mp.mpf('0.05')*k),[1,mp.inf]); qq=mp.exp(-mp.mpf('0.05'))
check(abs(brute-qq*(1+4*qq+qq*qq)/(1-qq)**4)<mp.mpf('1e-25'),'closed form = brute sum')
check(S3>mp.mpf('1e15'),'KNOWN-BAD: raw sum n^3 diverges, is not 1/120')
# SI constants: h, c, k_B exact by definition of the SI
h=mp.mpf('6.62607015e-34'); c=mp.mpf(299792458); hbar=h/(2*mp.pi)
a=mp.mpf('1e-6')
E_A=-mp.pi**2*hbar*c/(720*a**3)
P=-mp.pi**2*hbar*c/(240*a**4)
check(abs(mp.diff(lambda s:-mp.pi**2*hbar*c/(720*s**3),a)-(-P))<abs(P)*mp.mpf('1e-20'),'P = -dE/da')
L=mp.mpf('1e-6'); E_circ=-mp.pi*hbar*c/(6*L)
check(P<0 and E_circ<0,'both attract / lower the energy')
print({'assertions':n_,'zeta(-1)':mp.nstr(mp.zeta(-1),12),'zeta(-3)':mp.nstr(mp.zeta(-3),12),
       'plates_1um_pressure_Pa':mp.nstr(P,8),'plates_1um_energy_per_area_J_m2':mp.nstr(E_A,8),
       'circle_1um_energy_J':mp.nstr(E_circ,8)})
