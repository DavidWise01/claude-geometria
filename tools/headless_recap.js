// headless run for the recap ocho (rev23-1218): every seat, the router, the detector, the boards, three known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
['kun','gen','xun','qian','dui','li','kan'].forEach(s=>w['run_'+s]());
w.document.getElementById('zb').value='0.5';w.run_zhen();
(async()=>{const t0=Date.now();while(!/closest formula/.test(T('o-zhen'))&&Date.now()-t0<60000)await new Promise(r=>setTimeout(r,50));
  ok(/closest formula: strong/.test(T('o-zhen')),'ZHEN re-runs the SU(2) engine live at β=0.5 → strong coupling');
  w.run_kun();ok(/MATCH  LIT/.test(T('o-kun'))&&/never fell: yes/.test(T('o-kun')),'KUN: record sums to 26 lamps, never fell');
  ok(/HOLDS  LIT/.test(T('o-gen'))&&/3\.303±0\.172/.test(T('o-gen')),'GEN: invariants hold; r₀ windows recomputed live');
  ok(/still LOSES/.test(T('o-xun'))&&/21 tombstones/.test(T('o-xun')),'XUN: Coulomb null still loses; 21 tombstones listed');
  ok(/rows: 26/.test(T('o-dui')),'DUI: 26 lamp rows');
  ok(/AMBER never absorbs/.test(T('o-qian')),'QIAN: fences listed');
  ok(/26 beads/.test(T('o-li')),'LI: torus of 26 beads');
  ok(/calls/.test(T('o-kan')),'KAN: ledger + live timing');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  ok(/identical: YES/.test(T('o-dis')),'board ①: Creutz χ(3,3) ≡ V(3)−V(2), recomputed live');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"ns-kelvin"],"vacuum"','],"vacuum"')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: a lamp deleted from the record → KUN MISMATCH');
  const b2=load(html.replace('data-src="offline/ring_shape_64_t120.txt + quantum/t3_ring_shape.py guard"','data-src=""')).w.runDetector();ok(b2.look===1,'KNOWN-BAD: look-alike stripped of its source IS flagged');
  const b3=load(html.replace('data-void="gen" data-claim="plant-gen" data-src=""','data-void="gen" data-claim="plant-gen" data-src="trust me"')).w.runDetector();ok(b3.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
