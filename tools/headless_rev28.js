// headless run for rev28-1218 (v0+15): every seat, live mark-and-return, live loop-finder, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['long games','persistence','census at peak','schemes']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.run_zhen();await wait(w,'o-zhen',/→/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: the fingerprint matches');
  ok(/δ: 2D 0 · 3D 0 · 4D -3/.test(T('o-qian'))&&/known-bad B\/S must score 1 → 1/.test(T('o-qian'))&&/cap still binds/.test(T('o-qian')),'QIAN: tuning, the persistence gate and the cap disclosed');
  ok(/HighLife's peak in the empty half at step \d+/.test(T('o-zhen'))&&/Life's cells \(null\)/.test(T('o-zhen'))&&/→ /.test(T('o-zhen')),'ZHEN: live mark-and-return with its null');
  ok(/96 ·[\s\S]*fraction 0, 17, 0 · count 0, 48, 1 · tuned 0, 17, 0/.test(T('o-xun'))&&/97 ·[\s\S]*0\.6% are Life[^\n]*89\.1% are empty/.test(T('o-xun'))&&/10\.3% of its peak cells; Life keeps 19\.7%/.test(T('o-xun')),'XUN: two tombstones and the retention gap, from the files');
  ok(/period 64 \(expect 4 × 16 = 64\) → FOUND  LIT/.test(T('o-gen'))&&/old window 12: misses it/.test(T('o-gen'))&&/blinker: period 2 → LIT/.test(T('o-gen'))&&/dies at step 1 → scores 1  LIT/.test(T('o-gen')),'GEN: loop-finder hears the glider, the old window misses it, B/S scores 1');
  ok(/ended 120\/120/.test(tabs['long games'])&&/known-bad B\/S  1/.test(tabs['persistence'])&&/HighLife's cells \{"HighLife":1539,"Life":90,"empty":13250\}/.test(tabs['census at peak'])&&/count\n  2D[\s\S]*3D sole 48/.test(tabs['schemes']),'DUI: all four tables');
  ok(/count 0\/48\/1/.test(T('o-li')),'LI: the scheme bars');
  ok(/TIMED NOW/.test(T('o-kan'))&&/WASTE/.test(T('o-kan')),'KAN: timed live; the lost run declared');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"Life":90,','"Life":91,')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one fate count altered → MISMATCH');
  const b2=load(html.replace('if(seen.has(k)&&t-seen.get(k)<=win)','if(seen.has(k)&&t-seen.get(k)<=Math.min(win,12))')).w;b2.run_gen();ok(/MISSED  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: a loop-finder with the old blind window → MISSED');
  const b3=load(html.replace('data-src="ZHEN live + automata/census2.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
