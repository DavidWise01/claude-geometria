// headless run for rev26-1218 (v0+13): every seat, live duels, bitwise B0, 3D replay, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['mutants','third party','long games','3-torus','lineages']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.document.getElementById('zm').value='B13/S23';w.run_zhen();await wait(w,'o-zhen',/→/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: both fingerprints match');
  ok(/FITNESS = most cells/.test(T('o-qian'))&&/declared AFTER/.test(T('o-qian')),'QIAN: the fitness choice and the post-hoc rule set are disclosed');
  ok(/placement 6\/6/.test(T('o-zhen'))&&/MUTANT takes the board/.test(T('o-zhen')),'ZHEN: live open-space duel, B13/S23 takes the board');
  ok(/H1[\s\S]*DEAD \(tombstone 91\)/.test(T('o-xun'))&&/H2[\s\S]*DEAD \(tombstone 92\)/.test(T('o-xun'))&&/80 : 39/.test(T('o-xun'))&&/SURVIVES  LIT/.test(T('o-xun')),'XUN: two explanations dead, open space survives (80:39)');
  ok(/IDENTICAL  LIT \(B0 is inert\)/.test(T('o-gen'))&&/shift by half commutes[^\n]*YES/.test(T('o-gen'))&&/16 checkpoints: 0 → IDENTICAL/.test(T('o-gen')),'GEN: B0 bitwise inert, shift commutes, 3D replay identical');
  ok(/B1 +B13\/S23\s+0 : 60/.test(tabs['mutants'])&&/EMPTY\s+80 : 39/.test(tabs['third party'])&&/sole survivors: 1/.test(tabs['long games'])&&/"D":240/.test(tabs['3-torus'])&&/lineage 2/.test(tabs['lineages']),'DUI: all five tables');
  ok(/3-torus 24³, set 2, step 0/.test(T('o-li')),'LI: the 3-torus game');
  ok(/TIMED NOW/.test(T('o-kan')),'KAN: 3D steps timed live');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"EMPTY":{"tie_life_high":[1,80,39]','"EMPTY":{"tie_life_high":[1,81,39]')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one result cell altered → MISMATCH');
  const b2=load(html.replace(/"traj":\[\[(\d+),/,(m,a)=>'"traj":[['+(+a+1)+',')).w;b2.run_gen();ok(/DIFFERENT  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: one 3D replay count altered → DIFFERENT');
  const b3=load(html.replace('data-src="ZHEN duels + automata/mutants.json + QIAN fence"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
