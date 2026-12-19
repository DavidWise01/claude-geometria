// H001 define self: every pattern inside a 4x4 box (65,535 non-empty) on a 14^2 torus, one rule alone, up to 30 steps:
// STILL (unchanged after 1 step) or OSCILLATOR (returns in place, period <= 30). Shapes counted two ways:
// up to translation, and up to translation + rotation + reflection (the 8 symmetries of the square).
// Self-check: restricting to patterns inside the 3x3 corner must reproduce brace/self.json exactly (translation counts).
const fs=require('fs'),path=require('path');const M=14;
const RULES={Life:[[3],[2,3]],HighLife:[[3,6],[2,3]],DayNight:[[3,6,7,8],[3,4,6,7,8]],Morley:[[3,6,8],[2,4,5]]};
function stepper(r){const B=new Uint8Array(9),S=new Uint8Array(9);r[0].forEach(v=>B[v]=1);r[1].forEach(v=>S[v]=1);
  return G=>{const o=new Uint8Array(M*M);for(let y=0;y<M;y++)for(let x=0;x<M;x++){let n=0;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){if(!dy&&!dx)continue;n+=G[((y+dy+M)%M)*M+(x+dx+M)%M];}
    const c=G[y*M+x];o[y*M+x]=c?S[n]:B[n];}return o;};}
function cells(G){const c=[];for(let i=0;i<M*M;i++)if(G[i])c.push([Math.floor(i/M),i%M]);return c;}
function norm(c){const y0=Math.min(...c.map(p=>p[0])),x0=Math.min(...c.map(p=>p[1]));return c.map(p=>[p[0]-y0,p[1]-x0]).sort((a,b)=>a[0]-b[0]||a[1]-b[1]).map(p=>p.join(',')).join(';');}
const D4=[p=>[p[0],p[1]],p=>[p[1],-p[0]],p=>[-p[0],-p[1]],p=>[-p[1],p[0]],p=>[p[0],-p[1]],p=>[-p[0],p[1]],p=>[p[1],p[0]],p=>[-p[1],-p[0]]];
function canonD4(c){return D4.map(f=>norm(c.map(f))).sort()[0];}
function eq(a,b){for(let i=0;i<a.length;i++)if(a[i]!==b[i])return false;return true;}
const out={};
for(const [name,r] of Object.entries(RULES)){const st=stepper(r);const still={},osc={},still3={},osc3={};
  for(let code=1;code<65536;code++){const G=new Uint8Array(M*M);let in3=true;for(let b=0;b<16;b++)if(code>>b&1){const y=b>>2,x=b&3;G[(5+y)*M+5+x]=1;if(y>2||x>2)in3=false;}
    let X=st(G);let per=0;if(eq(X,G))per=1;else for(let t=2;t<=30;t++){X=st(X);if(eq(X,G)){per=t;break;}}
    if(!per)continue;const c=cells(G),k=norm(c),kd=canonD4(c);
    if(per===1){still[k]=kd;if(in3)still3[k]=1;}else{osc[k]=[kd,per];if(in3)osc3[k]=per;}}
  const sizes=Object.keys(still).map(k=>k.split(';').length).sort((a,b)=>a-b);
  const stillD4=[...new Set(Object.values(still))],oscD4=[...new Set(Object.values(osc).map(v=>v[0]))];
  const periods=[...new Set(Object.values(osc).map(v=>v[1]))].sort((a,b)=>a-b);
  const byPeriod={};Object.values(osc).forEach(v=>byPeriod[v[1]]=(byPeriod[v[1]]||0)+1);
  out[name]={still_translation:Object.keys(still).length,still_shapes_D4:stillD4.length,smallest_still:sizes[0]||null,still_sizes_D4:stillD4.map(k=>k.split(';').length).sort((a,b)=>a-b),
    osc_translation:Object.keys(osc).length,osc_shapes_D4:oscD4.length,periods,osc_by_period_translation:byPeriod,
    check3x3:{still:Object.keys(still3).length,osc:Object.keys(osc3).length},still_D4_keys:stillD4.sort(),osc_D4_keys:oscD4.sort()};
  console.log(name,JSON.stringify(Object.fromEntries(Object.entries(out[name]).filter(([k])=>!k.endsWith('keys')))));}
const prev=JSON.parse(fs.readFileSync(path.join(__dirname,'..','self.json')));
const ok=Object.keys(RULES).every(n=>out[n].check3x3.still===prev[n].still_selves&&out[n].check3x3.osc===prev[n].oscillating_selves);
console.log('3x3 subset reproduces brace/self.json (Python):',ok);out.check_3x3_matches_python=ok;
fs.writeFileSync(path.join(__dirname,'..','evidence','h001-selves4.json'),JSON.stringify(out));
