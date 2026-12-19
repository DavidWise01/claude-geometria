// headless run for rev32-1218 (brace): every seat, live mark-and-return, live loop-finder, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['selves','angles','tournaments']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.run_zhen();w.run_li();await wait(w,'o-li',/step 200/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: the fingerprint matches');
  ok(/brace · i[\s\S]*box · id[\s\S]*torroid · sid/.test(T('o-qian'))&&/OVERLAY/.test(T('o-qian')),'QIAN: the three tiers and the overlay fence');
  ok(/DayNight alone[\s\S]*disagree: 0 of 20[\s\S]*complement-symmetric/.test(T('o-zhen')),'ZHEN: Day&Night passes the live mirror test');
  ok(/IDENTICAL  LIT/.test(T('o-xun'))&&/Day&Night 23 → 16, HighLife 7 → 13/.test(T('o-xun')),'XUN: control reproduced; the change from the file');
  ok(/3°45'0"[^\n]*whole arcsecond  LIT/.test(T('o-gen'))&&/12°51'25\.7143"[^\n]*NOT whole/.test(T('o-gen'))&&/ONE FULL TURN  LIT/.test(T('o-gen'))&&!/MISMATCH/.test(T('o-gen')),'GEN: exact angles; 28 not whole; 384 steps = 360°');
  ok(/Life +8 +4/.test(tabs['selves'])&&/not whole/.test(tabs['angles'])&&/"DayNight":true/.test(tabs['tournaments']),'DUI: all three tables');
  ok(/64² torus, step 200/.test(T('o-li')),'LI: the game ran on the torus');
  ok(/TIMED NOW/.test(T('o-kan')),'KAN: timed live');
  w.document.getElementById('zr').value='Life';w.run_zhen();ok(/NOT-SELF IS DIFFERENT/.test(T('o-zhen')),'KNOWN-BAD (live): Life fails the mirror test');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"still_selves":8','"still_selves":9')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one count altered → MISMATCH');
  const b2=load(html.replace('"whole_arcsecond":false','"whole_arcsecond":true')).w;b2.run_gen();ok(/MISMATCH WITH FILE  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: a file claiming 28 is whole → the live arithmetic disagrees');
  const b3=load(html.replace('data-src="ZHEN live + brace/box/torroid/others.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
