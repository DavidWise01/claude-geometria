/* ===== competing automata on a torus: the same law as automata/engine.py, tested in Node before injection ===== */
const CA_RULES={Life:[[3],[2,3]],HighLife:[[3,6],[2,3]],DayNight:[[3,6,7,8],[3,4,6,7,8]],Morley:[[3,6,8],[2,4,5]]};
const CA_NAMES=["Life","HighLife","DayNight","Morley"];
function caStep(G,N,rm){ /* rm[k] = [B,S] as boolean tables of length 9, k=1..4 */
  const out=new Int8Array(N*N),c=new Int8Array(5);
  for(let y=0;y<N;y++){const ym=(y+N-1)%N,yp=(y+1)%N;for(let x=0;x<N;x++){const xm=(x+N-1)%N,xp=(x+1)%N;c[1]=c[2]=c[3]=c[4]=0;
    c[G[ym*N+xm]]++;c[G[ym*N+x]]++;c[G[ym*N+xp]]++;c[G[y*N+xm]]++;c[G[y*N+xp]]++;c[G[yp*N+xm]]++;c[G[yp*N+x]]++;c[G[yp*N+xp]]++;
    const tot=c[1]+c[2]+c[3]+c[4],s=G[y*N+x];
    if(s){out[y*N+x]=rm[s][1][tot]?s:0;}
    else if(tot){let best=0,arg=0,nb=0;for(let k=1;k<=4;k++){if(c[k]>best){best=c[k];arg=k;nb=1;}else if(c[k]===best)nb++;}
      out[y*N+x]=(nb===1&&rm[arg][0][tot])?arg:0;}}}
  return out;}
function caRulemap(names){const rm={};names.forEach((n,i)=>{const [B,S]=CA_RULES[n];const b=new Array(9).fill(false),s=new Array(9).fill(false);B.forEach(v=>b[v]=true);S.forEach(v=>s[v]=true);rm[i+1]=[b,s];});return rm;}
function caPops(G){const p=[0,0,0,0];for(let i=0;i<G.length;i++)if(G[i])p[G[i]-1]++;return p;}
function caSeed(N,perm,rnd,dens){dens=dens||[0.25,0.375,0.5];const G=new Int8Array(N*N),h=N>>1,w=Math.floor(h/3);const Q=[[0,0],[0,h],[h,0],[h,h]];
  Q.forEach(([y0,x0],q)=>{for(let s=0;s<3;s++)for(let y=0;y<h;y++)for(let x=0;x<w;x++)if(rnd()<dens[s])G[(y0+y)*N+x0+s*w+x]=perm[q];});return G;}
if(typeof module!=='undefined')module.exports={caStep,caRulemap,caPops,caSeed,CA_NAMES};
