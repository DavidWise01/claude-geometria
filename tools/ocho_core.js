/* ===== core: numerics shared by the seats (tested in Node before injection) ===== */
function mulberry(a){return function(){a|=0;a=a+0x6D2B79F5|0;let t=Math.imul(a^a>>>15,1|a);t=t+Math.imul(t^t>>>7,61|t)^t;return((t^t>>>14)>>>0)/4294967296;};}
function besselI(n,x){let s=0,term=Math.pow(x/2,n);for(let k=1;k<=n;k++)term/=k;for(let k=0;k<60;k++){s+=term;term*=(x*x/4)/((k+1)*(k+1+n));}return s;}
function solve3(M,y){ /* least squares via normal equations, columns <=3 */
  const n=M[0].length,A=[],b=[];for(let i=0;i<n;i++){A.push([]);b.push(0);for(let j=0;j<n;j++){let s=0;for(let r=0;r<M.length;r++)s+=M[r][i]*M[r][j];A[i].push(s);}for(let r=0;r<M.length;r++)b[i]+=M[r][i]*y[r];}
  for(let i=0;i<n;i++){let p=i;for(let r=i+1;r<n;r++)if(Math.abs(A[r][i])>Math.abs(A[p][i]))p=r;[A[i],A[p]]=[A[p],A[i]];[b[i],b[p]]=[b[p],b[i]];for(let r=i+1;r<n;r++){const f=A[r][i]/A[i][i];for(let c=i;c<n;c++)A[r][c]-=f*A[i][c];b[r]-=f*b[i];}}
  const x=new Array(n).fill(0);for(let i=n-1;i>=0;i--){let s=b[i];for(let c=i+1;c<n;c++)s-=A[i][c]*x[c];x[i]=s/A[i][i];}return x;}
function meanBins(B,skip){const W=[[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]];let n=0;B.forEach((b,i)=>{if(i===skip)return;n++;for(let r=0;r<4;r++)for(let t=0;t<4;t++)W[r][t]+=b[r][t];});return W.map(r=>r.map(v=>v/n));}
function jack(B,f){const full=f(meanBins(B,-1));const js=B.map((_,i)=>f(meanBins(B,i)));const nb=B.length;
  const err=(Array.isArray(full)?full.map((_,k)=>{const m=js.reduce((s,v)=>s+v[k],0)/nb;return Math.sqrt((nb-1)*js.reduce((s,v)=>s+(v[k]-m)**2,0)/nb);})
    :(()=>{const m=js.reduce((s,v)=>s+v,0)/nb;return Math.sqrt((nb-1)*js.reduce((s,v)=>s+(v-m)**2,0)/nb);})());return [full,err];}
function Vrow(W,T){return [0,1,2,3].map(r=>Math.log(W[r][T-1]/W[r][T]));}
function cornell(W,T,Rs){Rs=Rs||[1,2,3,4];const v=Vrow(W,T);return solve3(Rs.map(r=>[1,r,-1/r]),Rs.map(r=>v[r-1]));}
function r0of(W,T,c){const p=cornell(W,T);return Math.sqrt(((c||1.65)-p[2])/p[1]);}
function wfit(cols,v,ev){const w=ev.map(e=>1/(e*e));const M=[0,1,2,3].map(i=>cols(i+1).map(x=>x*Math.sqrt(w[i])));const y=v.map((x,i)=>x*Math.sqrt(w[i]));const p=solve3(M,y);
  let chi=0;for(let i=0;i<4;i++){const m=cols(i+1).reduce((s,x,k)=>s+x*p[k],0);chi+=w[i]*(v[i]-m)**2;}return {p,chi,dof:4-p.length};}
/* SU(2) heat bath on a small 4-torus, quaternions, Kennedy-Pendleton */
function lattice(L,seed){const rnd=mulberry(seed);const N=L*L*L*L;const U=new Float64Array(4*N*4);
  for(let i=0;i<4*N;i++){let a=[0,0,0,0].map(()=>{let u=1-rnd(),v=rnd();return Math.sqrt(-2*Math.log(u))*Math.cos(2*Math.PI*v);});const n=Math.hypot(...a);for(let k=0;k<4;k++)U[4*i+k]=a[k]/n;}
  return {L,N,U,rnd};}
function idx(L,x){return ((x[0]*L+x[1])*L+x[2])*L+x[3];}
function qm(a,ao,b,bo,o,oo){const a0=a[ao],a1=a[ao+1],a2=a[ao+2],a3=a[ao+3],b0=b[bo],b1=b[bo+1],b2=b[bo+2],b3=b[bo+3];
  o[oo]=a0*b0-a1*b1-a2*b2-a3*b3;o[oo+1]=a0*b1+b0*a1-(a2*b3-a3*b2);o[oo+2]=a0*b2+b0*a2-(a3*b1-a1*b3);o[oo+3]=a0*b3+b0*a3-(a1*b2-a2*b1);}
function link(lat,x,mu,out,oo,dag){const L=lat.L,i=4*(idx(L,x)*4+mu);for(let k=0;k<4;k++)out[oo+k]=lat.U[i+k]*(dag&&k?-1:1);}
function sh(L,x,mu,s){const y=x.slice();y[mu]=(y[mu]+s+L)%L;return y;}
function staple(lat,x,mu,A){A.fill(0);const t=new Float64Array(16);const L=lat.L;
  for(let nu=0;nu<4;nu++){if(nu===mu)continue;
    link(lat,sh(L,x,mu,1),nu,t,0,0);link(lat,sh(L,x,nu,1),mu,t,4,1);qm(t,0,t,4,t,8);link(lat,x,nu,t,0,1);qm(t,8,t,0,t,12);for(let k=0;k<4;k++)A[k]+=t[12+k];
    const y=sh(L,x,nu,-1);link(lat,sh(L,y,mu,1),nu,t,0,1);link(lat,y,mu,t,4,1);qm(t,0,t,4,t,8);link(lat,y,nu,t,0,0);qm(t,8,t,0,t,12);for(let k=0;k<4;k++)A[k]+=t[12+k];}}
function sweep(lat,beta){const L=lat.L,A=new Float64Array(4),W=new Float64Array(4),V=new Float64Array(4),rnd=lat.rnd;
  for(let a=0;a<L;a++)for(let b=0;b<L;b++)for(let c=0;c<L;c++)for(let d=0;d<L;d++)for(let mu=0;mu<4;mu++){const x=[a,b,c,d];staple(lat,x,mu,A);const k=Math.hypot(A[0],A[1],A[2],A[3]);
    for(let q=0;q<4;q++)V[q]=A[q]/k*(q?-1:1);const al=beta*k;let l2;
    for(;;){const r1=1-rnd(),r2=rnd(),r3=1-rnd(),r4=rnd();l2=-(Math.log(r1)+Math.cos(2*Math.PI*r2)**2*Math.log(r3))/(2*al);if(r4*r4<=1-l2)break;}
    const w0=1-2*l2;let d1=0,d2=0,d3=0,n=0;do{d1=2*rnd()-1;d2=2*rnd()-1;d3=2*rnd()-1;n=d1*d1+d2*d2+d3*d3;}while(n>1||n<1e-12);const s=Math.sqrt(Math.max(0,1-w0*w0)/n);
    W[0]=w0;W[1]=d1*s;W[2]=d2*s;W[3]=d3*s;qm(W,0,V,0,lat.U,4*(idx(L,x)*4+mu));}}
function plaquette(lat){const L=lat.L,t=new Float64Array(16);let s=0,n=0;
  for(let a=0;a<L;a++)for(let b=0;b<L;b++)for(let c=0;c<L;c++)for(let d=0;d<L;d++){const x=[a,b,c,d];for(let mu=0;mu<4;mu++)for(let nu=mu+1;nu<4;nu++){
    link(lat,x,mu,t,0,0);link(lat,sh(L,x,mu,1),nu,t,4,0);qm(t,0,t,4,t,8);link(lat,sh(L,x,nu,1),mu,t,0,1);qm(t,8,t,0,t,12);link(lat,x,nu,t,0,1);qm(t,12,t,0,t,8);s+=t[8];n++;}}return s/n;}
function gaugeTransform(lat,seed){const L=lat.L,rnd=mulberry(seed),G=new Float64Array(4*lat.N),t=new Float64Array(8);
  for(let i=0;i<lat.N;i++){const a=[0,0,0,0].map(()=>2*rnd()-1);const n=Math.hypot(...a);for(let k=0;k<4;k++)G[4*i+k]=a[k]/n;}
  for(let a=0;a<L;a++)for(let b=0;b<L;b++)for(let c=0;c<L;c++)for(let d=0;d<L;d++)for(let mu=0;mu<4;mu++){const x=[a,b,c,d],i=idx(L,x),j=idx(L,sh(L,x,mu,1)),o=4*(i*4+mu);
    qm(G,4*i,lat.U,o,t,0);const gd=[G[4*j],-G[4*j+1],-G[4*j+2],-G[4*j+3]];qm(t,0,gd,0,lat.U,o);}}
if(typeof module!=='undefined')module.exports={besselI,solve3,meanBins,jack,Vrow,cornell,r0of,wfit,lattice,sweep,plaquette,gaugeTransform,mulberry};
