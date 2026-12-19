/* D3Q19 lattice Boltzmann (BGK) on an N^3 torus: the same rule as brace/fluid/lbm.py, in C for speed.
   stdin : int32 N, int32 steps, int32 every, float64 tau, then u0 as float64[3][N][N][N] (index (x*N+y)*N+z)
   stdout: every `every` steps (and at step 0), u as float32[3][N][N][N]
   One step: collide f <- f - (f - feq)/tau, then stream f(x + e_q) <- f(x) (periodic).             */
#include <stdio.h>
#include <stdlib.h>
#include <string.h>
static const int E[19][3]={{0,0,0},{1,0,0},{-1,0,0},{0,1,0},{0,-1,0},{0,0,1},{0,0,-1},
 {1,1,0},{1,-1,0},{-1,1,0},{-1,-1,0},{1,0,1},{1,0,-1},{-1,0,1},{-1,0,-1},{0,1,1},{0,1,-1},{0,-1,1},{0,-1,-1}};
static const double W[19]={1./3,1./18,1./18,1./18,1./18,1./18,1./18,1./36,1./36,1./36,1./36,1./36,1./36,1./36,1./36,1./36,1./36,1./36,1./36};
int main(void){
  int N,steps,every; double tau;
  if(fread(&N,4,1,stdin)!=1||fread(&steps,4,1,stdin)!=1||fread(&every,4,1,stdin)!=1||fread(&tau,8,1,stdin)!=1) return 1;
  size_t M=(size_t)N*N*N; double *u0=malloc(3*M*8); if(fread(u0,8,3*M,stdin)!=3*M) return 2;
  double *f=malloc(19*M*8),*g=malloc(19*M*8); float *out=malloc(3*M*4);
  for(size_t i=0;i<M;i++){double ux=u0[i],uy=u0[M+i],uz=u0[2*M+i],uu=ux*ux+uy*uy+uz*uz;
    for(int q=0;q<19;q++){double eu=E[q][0]*ux+E[q][1]*uy+E[q][2]*uz; f[q*M+i]=W[q]*(1+3*eu+4.5*eu*eu-1.5*uu);}}
  double om=1.0/tau;
  for(int t=0;t<=steps;t++){
    if(t%every==0){
      #pragma omp parallel for
      for(size_t i=0;i<M;i++){double r=0,jx=0,jy=0,jz=0;for(int q=0;q<19;q++){double v=f[q*M+i];r+=v;jx+=E[q][0]*v;jy+=E[q][1]*v;jz+=E[q][2]*v;}
        out[i]=(float)(jx/r);out[M+i]=(float)(jy/r);out[2*M+i]=(float)(jz/r);}
      fwrite(out,4,3*M,stdout); fflush(stdout);
    }
    if(t==steps) break;
    #pragma omp parallel for collapse(2)
    for(int x=0;x<N;x++)for(int y=0;y<N;y++)for(int z=0;z<N;z++){
      size_t i=((size_t)x*N+y)*N+z; double r=0,jx=0,jy=0,jz=0,fl[19];
      for(int q=0;q<19;q++){double v=f[q*M+i];fl[q]=v;r+=v;jx+=E[q][0]*v;jy+=E[q][1]*v;jz+=E[q][2]*v;}
      double ux=jx/r,uy=jy/r,uz=jz/r,uu=ux*ux+uy*uy+uz*uz;
      for(int q=0;q<19;q++){double eu=E[q][0]*ux+E[q][1]*uy+E[q][2]*uz,fe=W[q]*r*(1+3*eu+4.5*eu*eu-1.5*uu);
        int X=(x+E[q][0]+N)%N,Y=(y+E[q][1]+N)%N,Z=(z+E[q][2]+N)%N; g[(size_t)q*M+((size_t)X*N+Y)*N+Z]=fl[q]-om*(fl[q]-fe);}
    }
    double *tmp=f;f=g;g=tmp;
  }
  return 0;
}
