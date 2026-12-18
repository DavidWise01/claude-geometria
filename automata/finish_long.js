// Finish the 2D long games that were still changing at step 5000: run to 50 000 steps or until the board repeats with
// period <= 12. Uses tools/ca_core.js, which replays the Python engine bit for bit (61/61 checkpoints, v0+12).
// CONTROL: at step 5001 (the Python loop saves the state after its last check) each game's populations must equal the Python run's (automata/long_games.json).
const C=require('../tools/ca_core.js'),fs=require('fs');const games=JSON.parse(fs.readFileSync(process.argv[2]));const TMAX=+process.argv[3]||50000;
const rm=C.caRulemap(C.CA_NAMES);const out=[];const t0=Date.now();
function h(G){let a=0x811c9dc5,b=0x9e3779b9;for(let i=0;i<G.length;i++){a^=G[i];a=Math.imul(a,0x01000193)>>>0;b=Math.imul(b^G[i]^i,0x85ebca6b)>>>0;}return a+'.'+b;}
for(const g of games){let G=Int8Array.from(g.grid0,c=>+c);const seen=new Map();let end=null,period=null,at5000=null;
  for(let t=0;t<=TMAX;t++){if(t===5001)at5000=C.caPops(G); /* long_games.py steps once more after checking t=5000: its saved pops are state 5001 */ const k=h(G);if(seen.has(k)&&t-seen.get(k)<=12){end=t;period=t-seen.get(k);break;}seen.set(k,t);if(seen.size>40){for(const [kk,v] of seen)if(v<t-20)seen.delete(kk);}G=C.caStep(G,96,rm);}
  const pop=C.caPops(G);out.push({perm:g.perm,seed:g.seed,end_t:end,period,pop,alive:pop.map((v,i)=>v>0?C.CA_NAMES[i]:null).filter(x=>x),control_5000_matches_python:at5000?at5000.join()===g.pop_at_5000.join():null});
  process.stdout.write('.');}
fs.writeFileSync('automata/finish_long.json',JSON.stringify(out));
const fin=out.filter(r=>r.end_t!==null);console.log('\ngames',out.length,'finished',fin.length,'sole',out.filter(r=>r.alive.length===1).length,'control matches',out.filter(r=>r.control_5000_matches_python).length,'/',out.length,'max end',Math.max(...fin.map(r=>r.end_t)),'secs',(Date.now()-t0)/1000);
