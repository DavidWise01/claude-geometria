// headless run for rev30-1218 (v0+17): every seat, live mark-and-return, live loop-finder, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['cuts','persistence gates','oscillators']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.run_zhen();await wait(w,'o-zhen',/→/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: the fingerprint matches');
  ok(/quadrant at cap 1 → FAIL · mixed at cap 1 → FAIL/.test(T('o-qian'))&&/evolution was NOT run/.test(T('o-qian')),'QIAN: both arenas failed the gate; no evolution, as declared');
  ok(/step 300/.test(T('o-zhen'))&&/leader at 300/.test(T('o-zhen'))&&/Day&Night wins 23\)/.test(T('o-zhen')),'ZHEN: one live 2D game, base variant');
  ok(/2D: with Life's S 46\/48 \(base 23\), with Life's B 0\/48 → BIRTH/.test(T('o-xun'))&&/3D: with Life's S 0\/48, with Life's B 48\/48/.test(T('o-xun'))&&/B3\/S234/.test(T('o-xun')),'XUN: the flip, the blinker gap, the refused gate');
  ok(/IDENTICAL  LIT/.test(T('o-gen'))&&/returns after 2 steps: YES/.test(T('o-gen'))&&/add back[^\n]*YES  LIT/.test(T('o-gen')),'GEN: blinker identical under both rules; totals add back');
  ok(/Day&Night with Life's S +\{[^\n]*"DayNight":46/.test(tabs['cuts'])&&/flip S4  3000/.test(tabs['persistence gates'])&&/p2\|3c\|/.test(tabs['oscillators']),'DUI: all three tables');
  ok(/2D base 23 · Life's S 46 · Life's B 0  \|  3D base 48 · Life's S 0 · Life's B 48/.test(T('o-li')),'LI: the flip, as bars');
  ok(/TIMED NOW/.test(T('o-kan')),'KAN: timed live');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"DayNight":46','"DayNight":45')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one cut result altered → MISMATCH');
  const b2=load(html.replace('HIGH=[[3,6],[2,3]],DNr','HIGH=[[2,3,6],[2,3]],DNr')).w;b2.run_gen();ok(/DIFFERENT  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: a HighLife that births on 2 → the blinker differs');
  const b3=load(html.replace('data-src="2D and 3D cuts + automata/dn2d.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
