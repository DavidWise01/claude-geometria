// headless run for rev25-1218 (v0+12, competing automata): every seat, the live game, the replay, four known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const wait=async(w,id,re)=>{const t0=Date.now();while(!re.test(w.document.getElementById(id).textContent)&&Date.now()-t0<120000)await new Promise(r=>setTimeout(r,50));};
(async()=>{const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
  ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
  ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
  ['kun','qian','gen','dui','li','kan'].forEach(s=>w['run_'+s]()); w.run_zhen(); w.run_xun();
  await wait(w,'o-zhen',/winner:/); await wait(w,'o-xun',/labels won/); w.run_kun();
  ok(/MATCH  LIT/.test(T('o-kun')),'KUN: both fingerprints match');
  ok(/24 arrangements; distinct up to the torus's symmetry: 3/.test(T('o-qian')),'QIAN: 4·3·2·1 = 24 arrangements, 3 distinct pairings');
  ok(/step 600\/600/.test(T('o-zhen'))&&/winner:/.test(T('o-zhen')),'ZHEN: a full 600-step game played live');
  ok(/FAIR  LIT/.test(T('o-xun'))&&/χ² = 3\.10/.test(T('o-xun'))&&/z = 5\.8σ/.test(T('o-xun'))&&/no label takes half  LIT/.test(T('o-xun')),'XUN: null fair (χ² 3.10), Life>HighLife 5.8σ, live mini-null fair');
  ok((T('o-gen').match(/commutes  LIT/g)||[]).length===4&&/mismatches at 61 checkpoints: 0 → IDENTICAL/.test(T('o-gen')),'GEN: 4 bitwise symmetries + Python replay identical');
  ok(/TOTAL\s+2\s+291\s+166\s+21\s+0/.test(T('o-dui')),'DUI: totals 2 / 291 / 166 / 21 / 0');
  ok(/torus 96×96/.test(T('o-li')),'LI: the board drawn as a torus');
  ok(/TIMED NOW/.test(T('o-kan')),'KAN: a game timed live');
  w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
  const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
  ok(w.verdict()===true&&/null χ² 3\.10/.test(T('o-cc')),'verdict given once all 8 ran; its χ² is computed, not typed');
  const b1=load(html.replace(/const TAB=\[\["1234",(\d+),/,(m,a)=>'const TAB=[["1234",'+(+a+1)+',')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one tournament cell altered → fingerprint MISMATCH');
  const b2=load(html.replace(/"traj":\[\[(\d+),/,(m,a)=>'"traj":[['+(+a+1)+',')).w;b2.run_gen();ok(/DIFFERENT  DEAD/.test(b2.document.getElementById('o-gen').textContent),'KNOWN-BAD: one replay count altered → replay DIFFERENT');
  const b3=load(html.replace('data-src="GEN invariants + XUN null + automata/crosscheck.json"','data-src=""')).w.runDetector();ok(b3.look===1,'KNOWN-BAD: look-alike stripped IS flagged');
  const b4=load(html.replace('data-void="gen" data-claim="plant-gen" data-src=""','data-void="gen" data-claim="plant-gen" data-src="trust me"')).w.runDetector();ok(b4.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
  console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);})();
