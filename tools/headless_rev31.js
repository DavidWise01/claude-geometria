// headless run for rev31-1218 (v0+18): every seat, live mark-and-return, live loop-finder, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['B3/S234 end states','Day&Night extinction','blinker bands']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.run_zhen();await wait(w,'o-zhen',/→/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: the fingerprint matches');
  ok(/QUESTION A[\s\S]*QUESTION B[\s\S]*7×7 is my choice/.test(T('o-qian')),'QIAN: both questions and their fences');
  ok(/64² soup, seed 0/.test(T('o-zhen'))&&/→ /.test(T('o-zhen'))&&/extinct in 6/.test(T('o-zhen')),'ZHEN: the live soup runs to an end');
  ok(/100 ·[\s\S]*extinct in 6 of 8 games \(steps 518, 651, 525, 1032, 841, 922\)/.test(T('o-xun'))&&/101 ·[\s\S]*22\.3%, against its 25\.0% and Life's 39\.9%/.test(T('o-xun'))&&/crowd 3–5: Life 41\.2% \(56 of 136\), HighLife 0 of 23, p 2\.4e-5/.test(T('o-xun'))&&/crowd 0 → Life 54\.5% \(77\), HighLife 57\.9% \(38\), p 0\.842/.test(T('o-xun')),'XUN: two tombstones, the frozen walls, the band result, all from the files');
  ok(/2 found  LIT/.test(T('o-gen'))&&/\[0,2\] → LIT/.test(T('o-gen'))&&/block is still[^\n]*YES  LIT/.test(T('o-gen')),'GEN: blinker finder, crowd count, the still block');
  ok(/frozen 2074/.test(tabs['B3/S234 end states'])&&/extinct at 518/.test(tabs['Day&Night extinction'])&&/3–5 +136 \/ 56/.test(tabs['blinker bands']),'DUI: all three tables');
  ok(/survival by crowd band: Life 54\.5%/.test(T('o-li')),'LI: the band bars');
  ok(/TIMED NOW/.test(T('o-kan'))&&/WASTE/.test(T('o-kan')),'KAN: timed live; the second pass declared');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"dn_extinct_games":6','"dn_extinct_games":7')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one count altered → MISMATCH');
  const b2=load(html.replace('if(ys.size===1||xs.size===1)out.push(cs);','out.push(cs);')).w;b2.run_gen();ok(/3 found  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: a finder that accepts any 3 cells counts the L → DEAD');
  const b3=load(html.replace('data-src="immortal_dn + automata/immortal_dn.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
