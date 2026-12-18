/* Nonlinear Gross-Pitaevskii phase step, in place:  psi <- psi * exp(-i (|psi|^2 - 1) dt).
   The only hot loop of the T^3 run that is not an FFT. Built by t3_ring_shape.py with -O2 -ffp-contract=off (no fused multiply-add, so CI rounds like here). */
#include <math.h>
void gp_nl(double *p, long n, double dt){
  for(long i=0;i<n;i++){
    double re=p[2*i], im=p[2*i+1];
    double ph=-(re*re+im*im-1.0)*dt, c=cos(ph), s=sin(ph);
    p[2*i]=re*c-im*s; p[2*i+1]=re*s+im*c;
  }
}
