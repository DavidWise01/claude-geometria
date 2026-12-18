# The cosmic microwave background as a photon gas, also counted by zeta.
#   energy  ~ integral x^3/(e^x - 1) = pi^4/15 = 6 zeta(4)
#   photons ~ integral x^2/(e^x - 1) = 2 zeta(3)
# T = 2.7255 K is a measured INPUT (AMBER); everything after it is computed.
# Then: the plate gap where the Casimir pull equals the background's radiation
# pressure, and the thermal length hbar c / (k T) that says when vacuum wins.
# KNOWN-BAD: using zeta(3) where zeta(4) belongs must give the wrong energy.
import mpmath as mp
mp.mp.dps=30
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
I3=mp.quad(lambda x:x**3/mp.expm1(x),[0,mp.inf]); I2=mp.quad(lambda x:x**2/mp.expm1(x),[0,mp.inf])
check(abs(I3-mp.pi**4/15)<mp.mpf('1e-25'),'int x^3/(e^x-1) = pi^4/15')
check(abs(I3-6*mp.zeta(4))<mp.mpf('1e-25'),'= 6 zeta(4)')
check(abs(I2-2*mp.zeta(3))<mp.mpf('1e-25'),'int x^2/(e^x-1) = 2 zeta(3)')
h=mp.mpf('6.62607015e-34'); c=mp.mpf(299792458); k=mp.mpf('1.380649e-23'); hbar=h/(2*mp.pi)
T=mp.mpf('2.7255')
kT=k*T
u=(kT)**4/(mp.pi**2*(hbar*c)**3)*I3            # J/m^3
nph=(kT)**3/(mp.pi**2*(hbar*c)**3)*I2          # photons/m^3
Prad=u/3
check(abs(u-mp.pi**2/15*(kT)**4/(hbar*c)**3)<u*mp.mpf('1e-25'),'u = (pi^2/15)(kT)^4/(hbar c)^3')
a_eq=(mp.pi**2*hbar*c/(240*Prad))**mp.mpf('0.25')
check(abs(mp.pi**2*hbar*c/(240*a_eq**4)-Prad)<Prad*mp.mpf('1e-20'),'Casimir = radiation pressure at a_eq')
lamT=hbar*c/kT
check(a_eq<lamT,'equal-pressure gap sits inside the thermal length')
bad=(kT)**4/(mp.pi**2*(hbar*c)**3)*2*mp.zeta(3)
check(abs(bad-u)>u*mp.mpf('0.1'),'KNOWN-BAD: zeta(3) in the energy is wrong')
print({'assertions':n_,'T_K_input':'2.7255','energy_density_J_m3':mp.nstr(u,8),'photons_per_cm3':mp.nstr(nph/1e6,6),
       'radiation_pressure_Pa':mp.nstr(Prad,6),'casimir_equals_radiation_at_gap_um':mp.nstr(a_eq*1e6,6),
       'thermal_length_mm':mp.nstr(lamT*1e3,6)})
