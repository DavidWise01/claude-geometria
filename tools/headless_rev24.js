// headless run for rev24-1218 (v0+11): every seat recomputes from embedded data; three known-bads
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs');
function load(html){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  return {w:new JSDOM(html,{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window,errs};}
const html=fs.readFileSync(process.argv[2],'utf8');let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const {w,errs}=load(html);const T=id=>w.document.getElementById(id).textContent;
ok(errs.length===0,'page loads with no script errors '+(errs[0]||''));
ok(w.verdict()===false&&/REFUSED/.test(T('o-cc')),'verdict REFUSED before the seats run');
['kun','gen','zhen','xun','qian','li','kan'].forEach(s=>w['run_'+s]());
w.run_dui(); const nv=T('o-dui'); w.document.getElementById('dt').value='lattices'; w.run_dui(); const lat=T('o-dui');
w.run_kun();
ok(/ALL MATCH  LIT/.test(T('o-kun')),'KUN: three fingerprints match');
ok(/HOLDS  LIT/.test(T('o-gen'))&&/1\.1942 ± 0\.0073/.test(T('o-gen'))&&/1\.1881/.test(T('o-gen')),'GEN: r₀√σ recomputed live (1.1942, …, 1.1881), holds');
ok(/AGREES  LIT/.test(T('o-zhen')),'ZHEN: live Biot–Savart ring speed agrees with the formula');
ok(/old curve DEAD/.test(T('o-xun'))&&/0\.1250/.test(T('o-xun'))&&/gap shrinks: YES/.test(T('o-xun')),'XUN: old curve 1/8 low, gap shrinks with height (6000 zeros live)');
ok(/1\.1782/.test(T('o-qian'))&&/1\.1864 ± 0\.0055 → \+0\.70%/.test(T('o-qian')),'QIAN: continuum recomputed live 1.1864 ± 0.0055, +0.70% from the string 1.1782');
ok(/0\.2880/.test(nv)&&/0\.3965/.test(nv)&&/0\.5567/.test(nv),'DUI: number variance table reproduces 0.2880 / 0.3965 / exact 0.5567');
ok(/1\.1917 ± 0\.0061/.test(lat),'DUI: lattice table');
ok(/period 51/.test(T('o-li')),'LI: Biot–Savart ring');
ok(/TIMED NOW/.test(T('o-kan')),'KAN: live timing');
w.runAll56();ok(/distinct ordered pairs: 56 → PASS/.test(T('o-cc')),'56 ordered edges routed');
const d=w.runDetector();ok(d.hit===8&&d.fp===0&&d.look===0&&d.scanned===9,'detector 8/8, 0 false positives, look-alike quiet');
ok(w.verdict()===true,'verdict given once all 8 ran');
const b1=load(html.replace('[10000.065344,','[10000.065345,')).w;b1.run_kun();ok(/MISMATCH  DEAD/.test(b1.document.getElementById('o-kun').textContent),'KNOWN-BAD: one zero altered in the 6th decimal → fingerprint MISMATCH');
const b2=load(html.replace('data-src="QIAN fence list, offline/continuum.py header"','data-src=""')).w.runDetector();ok(b2.look===1,'KNOWN-BAD: look-alike stripped of its source IS flagged');
const b3=load(html.replace('data-void="xun" data-claim="plant-xun" data-src=""','data-void="xun" data-claim="plant-xun" data-src="trust me"')).w.runDetector();ok(b3.hit===7,'KNOWN-BAD: a laundered plant drops the count to 7/8');
console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);
