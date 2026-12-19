// headless run for the {brace[box(torroid)]} series, docs/h001..h010: each page must hold (fingerprint match, every
// identity as expected) and its planted bad value must break at least one claim.
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs'),path=require('path');
let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const files=fs.readdirSync('docs').filter(f=>/^h0\d\d-.*\.html$/.test(f)).sort();ok(files.length===27,'twenty-seven instruments (H001–H027): '+files.length);
for(const f of files){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  const w=new JSDOM(fs.readFileSync(path.join('docs',f),'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window;w.runAll();const out=w.document.getElementById('out').textContent;
  ok(errs.length===0,f+': no script errors '+(errs[0]||''));ok(/MATCH  LIT/.test(out)&&/(INSTRUMENT|RECKONING) HOLDS/.test(out),f+': holds');
  const eli=w.document.querySelector('.eli5');ok(eli&&eli.textContent.length>250,f+': the ELI5 is there and substantial');
  w.plantBad();ok(/CAUGHT  LIT/.test(w.document.getElementById('out').textContent),f+': the planted bad value is caught');}
const t=fs.readFileSync('docs/h001-define-self.html','utf8');const w2=new JSDOM(t.replace('"still_shapes_D4":13','"still_shapes_D4":14'),{runScripts:'dangerously',pretendToBeVisual:true}).window;w2.runAll();
ok(/MISMATCH  DEAD/.test(w2.document.getElementById('out').textContent),'KNOWN-BAD: an edited evidence value is caught by the fingerprint');
console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);
