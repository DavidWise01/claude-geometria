// Were the "unfinished" 2D games really still evolving, or periodic with a period the <= 12 detector cannot see
// (a glider circling a 96-wide torus repeats every 4 * 96 = 384 steps)? Rerun each to step 6000 and look for a
// repeated state with period <= 1000 between steps 5000 and 6000.
const C=require('../tools/ca_core.js'),fs=require('fs');const games=JSON.parse(fs.readFileSync(process.argv[2]));const rm=C.caRulemap(C.CA_NAMES);const out=[];
function h(G){let a=0x811c9dc5,b=0x9e3779b9;for(let i=0;i<G.length;i++){a^=G[i];a=Math.imul(a,0x01000193)>>>0;b=Math.imul(b^G[i]^i,0x85ebca6b)>>>0;}return a+'.'+b;}
for(const g of games){let G=Int8Array.from(g.grid0,c=>+c);const seen=new Map();let period=null,at=null;
  for(let t=0;t<=6000;t++){if(t>=4000){const k=h(G);if(seen.has(k)){period=t-seen.get(k);at=t;break;}seen.set(k,t);}G=C.caStep(G,96,rm);}
  out.push({perm:g.perm,seed:g.seed,period,repeat_found_at:at});process.stdout.write(period?'p':'.');}
fs.writeFileSync('automata/long_period.json',JSON.stringify(out));const ps=out.map(o=>o.period).filter(Boolean);
const hist={};ps.forEach(p=>hist[p]=(hist[p]||0)+1);console.log('\nperiodic',ps.length,'of',out.length,'periods',JSON.stringify(hist));
