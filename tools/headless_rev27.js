// headless run for rev27-1218 (v0+14): every seat, live invasion, live period replay, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','xun','gen','li','kan'].forEach(s=>w['run_'+s]());
  const dt=w.document.getElementById('dt');const tabs={};for(const o of ['census','dimensions','evolution','periods']){dt.value=o;w.run_dui();tabs[o]=T('o-dui');}
  w.run_zhen();await wait(w,'o-zhen',/→/);w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: both fingerprints match');
  ok(/n=8:  Life B3 \/ S2,3   \(= Life exactly\)/.test(T('o-qian'))&&/n=26: Life B9,10,11 \/ S5,6,7,8,9,10,11/.test(T('o-qian'))&&/ceiling/.test(T('o-qian')),'QIAN: matched rules computed live; the ceiling disclosed');
  ok(/step +Life +HighLife/.test(T('o-zhen'))&&/ 600 /.test(T('o-zhen'))&&/→ at 600/.test(T('o-zhen')),'ZHEN: live invasion to step 600');
  ok(/93 ·[\s\S]*38 games period 16, 3 games period 384/.test(T('o-xun'))&&/94 ·[\s\S]*DEAD as an instrument/.test(T('o-xun'))&&/95 ·[\s\S]*ships are 31/.test(T('o-xun')),'XUN: three tombstones, numbers from the files');
  ok(/period 16; the file says 16\n  → IDENTICAL  LIT/.test(T('o-gen'))&&/unchanged → YES  LIT/.test(T('o-gen')),'GEN: period 16 found by replay; n = 8 matching is exact');
  ok(/oscillator +960 \/ 2906 +311 \/ 952/.test(tabs['census'])&&/3  28\^3[\s\S]*17 /.test(tabs['dimensions'])&&/PERSISTENCE/.test(tabs['evolution'])&&/control \(step 5001 equals Python\) 41\/41/.test(tabs['periods']),'DUI: all four tables');
  ok(/sole survivors 0, 17, 0/.test(T('o-li')),'LI: the dimension bars');
  ok(/TIMED NOW/.test(T('o-kan'))&&/WASTE/.test(T('o-kan')),'KAN: timed live; the wasted run declared');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true,'verdict given once all 8 ran');
  const b1=load(html.replace('"ship":31','"ship":32')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one census cell altered → MISMATCH');
  const b2=load(html.replace(/"period":16,"found_at"/,'"period":17,"found_at"')).w;b2.run_gen();ok(/DIFFERENT  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: the stored period altered → DIFFERENT');
  const b3=load(html.replace('data-src="GEN replay + automata/long_period.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="li" data-claim="plant-li" data-src=""','data-void="li" data-claim="plant-li" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
