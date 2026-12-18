/* ===== the same shared law on a 3-torus (26 neighbours): tested in Node against automata/torus3d.py ===== */
function ca3Step(G,N,rm){const out=new Int8Array(N*N*N),c=new Int8Array(5);const I=(x,y,z)=>((x+N)%N*N+(y+N)%N)*N+(z+N)%N;
  for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let z=0;z<N;z++){c[1]=c[2]=c[3]=c[4]=0;
    for(let a=-1;a<=1;a++)for(let b=-1;b<=1;b++)for(let d=-1;d<=1;d++){if(a||b||d)c[G[I(x+a,y+b,z+d)]]++;}
    const tot=c[1]+c[2]+c[3]+c[4],i=(x*N+y)*N+z,s=G[i];
    if(s){out[i]=rm[s][1][tot]?s:0;}else if(tot){let best=0,arg=0,nb=0;for(let k=1;k<=4;k++){if(c[k]>best){best=c[k];arg=k;nb=1;}else if(c[k]===best)nb++;}out[i]=(nb===1&&rm[arg][0][tot])?arg:0;}}
  return out;}
function ruleTables(list){const rm={};list.forEach((r,i)=>{const b=new Array(27).fill(false),s=new Array(27).fill(false);r[0].forEach(v=>b[v]=true);r[1].forEach(v=>s[v]=true);rm[i+1]=[b,s];});return rm;}
if(typeof module!=='undefined')module.exports={ca3Step,ruleTables};
