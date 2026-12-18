const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  const d=new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc});return {w:d.window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
ok(errs.length===0,'page scripts load with no errors '+(errs[0]||''));
ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before any seat has run');
['kun','gen','xun','qian','dui','li','kan'].forEach(s=>w['run_'+s]());
w.document.getElementById('zb').value='1.0';w.run_zhen();
setTimeout(()=>{
  ok(/sweep 60 \/ 60/.test(T('o-zhen'))&&/closest formula: strong/.test(T('o-zhen')),'ZHEN ran 60 sweeps live at β=1 and landed on strong coupling');
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN recomputed the data hash: MATCH');
  ok(/HOLDS  LIT/.test(T('o-gen'))&&/INVARIANT  LIT/.test(T('o-gen')),'GEN: r₀ holds across windows; gauge transform invariant');
  ok(/null LOSES/.test(T('o-xun'))&&/77\.19/.test(T('o-xun')),'XUN: Coulomb-only null loses (χ² 77.19)');
  ok(/√σ = 463 ± 38 MeV/.test(T('o-qian'))&&/r₀\/a = 3\.303 ± 0\.172/.test(T('o-qian')),'QIAN: r₀/a 3.303±0.172, √σ 463±38 MeV — same as Python');
  ok(/Lüscher check: B = 0\.272/.test(T('o-qian')),'QIAN: Lüscher B 0.272 recomputed');
  ok(/20 bin means/.test(T('o-dui')),'DUI shows the rows');
  ok(/core 0\.758/.test(T('o-li'))&&/a = 12\.82/.test(T('o-li')),'LI reports the filament comparison');
  ok(/ms/.test(T('o-kan')),'KAN timed live');
  w.runAll56(); ok(/= 56/.test(T('o-cc'))&&/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed through the centre');
  ok(/attacks landing on a void: 56/.test(T('o-cc')),'every attack lands on the target plant (8 targets × 7 attackers)');
  ok(/apart by 3\.3σ/.test(T('o-dis')),'disagreement board: Creutz vs fit, 3.3σ, kept');
  const d=w.runDetector(); ok(d.scanned===9&&d.hit===8&&d.fp===0&&d.look===0,'detector: 9 claims scanned, 8/8 plants hit, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 seats ran');
  w.run_kun(); const nk=+T('o-kun').match(/through the centre\): (\d+)/)[1]; ok(nk>=8,'KUN feedback board received '+nk+' routed reports');
  // KNOWN-BAD 1: the look-alike loses its source -> detector must flag it
  const b1=load(html.replace('data-src="declared convention, stated in QIAN, swept by its slider"','data-src=""')).w.runDetector();
  ok(b1.look===1,'KNOWN-BAD 1: look-alike with its source stripped IS flagged');
  // KNOWN-BAD 2: one plant silently given a source -> must count 7/8, a fault
  const b2=load(html.replace('data-void="xun" data-claim="plant-xun" data-src=""','data-void="xun" data-claim="plant-xun" data-src="trust me"')).w.runDetector();
  ok(b2.hit===7,'KNOWN-BAD 2: a plant laundered with a fake source drops the count to 7/8');
  // KNOWN-BAD 3: tampered rows -> KUN hash must mismatch
  const b3=load(html.replace(/const BINS=\[\[\[0\.(\d)/,(m,d)=>'const BINS=[[[0.'+((+d+1)%10))).w;b3.run_kun();
  ok(/MISMATCH  DEAD/.test(b3.document.getElementById('o-kun').textContent),'KNOWN-BAD 3: one tampered digit in the rows → hash MISMATCH');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);
},3000);
