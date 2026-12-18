// headless run for rev29-1218 (v0+16): every seat, live mark-and-return, live loop-finder, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['persistence','solo','ablation','retention by class']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.run_zhen();await wait(w,'o-zhen',/→/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: the fingerprint matches');
  ok(/B\/S = 1 · tie at the top: 1 rule · distinct scores 18 of 19/.test(T('o-qian'))&&/part area again/.test(T('o-qian')),'QIAN: the gate and the area fence');
  ok(/S2 surrounded[\s\S]*the file says 258\.25[\s\S]*dies before the cap\? YES, AGREES  LIT/.test(T('o-zhen')),'ZHEN: S2 scored live on browser boards; agrees with the file that it dies before the cap');
  ok(/98 ·[\s\S]*DEAD/.test(T('o-xun'))&&/wins 0 of 48 \(Morley alone in 48\); with Life's B it wins 48 of 48/.test(T('o-xun'))&&/on Life's mix of shapes: 16\.6%/.test(T('o-xun'))&&/→ 67% of the gap is the MIX/.test(T('o-xun')),'XUN: tombstone 98, the survival cut, the 67% composition share');
  ok(/IDENTICAL  LIT \(B0 can never fire\)/.test(T('o-gen'))&&/scores 1  LIT/.test(T('o-gen'))&&/YES  LIT/.test(T('o-gen')),'GEN: B0 = Life live, B/S = 1 live, class split adds back');
  ok(/flip S4 +3076\.875/.test(tabs['persistence'])&&/3D\|0\.25\|DayNight/.test(tabs['solo'])&&/DN-S-of-Life/.test(tabs['ablation'])&&/oscillator +839 \/ 377/.test(tabs['retention by class']),'DUI: all four tables');
  ok(/alone at step 300/.test(T('o-li')),'LI: the solo ribbons');
  ok(/TIMED NOW/.test(T('o-kan')),'KAN: timed live');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"oscillator":[839,377]','"oscillator":[839,378]')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one class count altered → MISMATCH');
  const b2=load(html.replace('const s=new Set(r[i]);s.has(d)?s.delete(d):s.add(d);','const s=new Set(r[i]);s.has(d)?s.delete(d):s.add(d);if(n==="B0")s.add(4);')).w;b2.run_gen();ok(/DIFFERENT  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: a B0 mutant that is not inert → DIFFERENT');
  const b3=load(html.replace('data-src="dn3d ablation + automata/dn3d.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
