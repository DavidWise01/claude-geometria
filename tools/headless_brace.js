// headless run for the {brace[box(torroid)]} series, docs/h001..h010: each page must hold (fingerprint match, every
// identity as expected) and its planted bad value must break at least one claim.
const {JSDOM,VirtualConsole}=require(require('path').join(process.cwd(),'node_modules','jsdom')),fs=require('fs'),path=require('path');
let fails=0;const ok=(c,m)=>{console.log((c?'  PASS ':'  FAIL ')+m);if(!c)fails++;};
const files=fs.readdirSync('docs').filter(f=>/^h\d\d\d-.*\.html$/.test(f)).sort();ok(files.length===137,'one hundred and thirty-seven instruments (H001–H137): '+files.length);
for(const f of files){const vc=new VirtualConsole();const errs=[];vc.on('jsdomError',e=>{if(!/getContext|not implemented/i.test(e.message))errs.push(e.message)});
  const w=new JSDOM(fs.readFileSync(path.join('docs',f),'utf8'),{runScripts:'dangerously',pretendToBeVisual:true,virtualConsole:vc}).window;w.runAll();const out=w.document.getElementById('out').textContent;
  ok(errs.length===0,f+': no script errors '+(errs[0]||''));ok(/MATCH  LIT/.test(out)&&/(INSTRUMENT|RECKONING) HOLDS/.test(out),f+': holds');
  const eli=w.document.querySelector('.eli5');ok(eli&&eli.textContent.length>250,f+': the ELI5 is there and substantial');
  w.plantBad();ok(/CAUGHT  LIT/.test(w.document.getElementById('out').textContent),f+': the planted bad value is caught');}
const t=fs.readFileSync('docs/h001-define-self.html','utf8');const w2=new JSDOM(t.replace('"still_shapes_D4":13','"still_shapes_D4":14'),{runScripts:'dangerously',pretendToBeVisual:true}).window;w2.runAll();
ok(/MISMATCH  DEAD/.test(w2.document.getElementById('out').textContent),'KNOWN-BAD: an edited evidence value is caught by the fingerprint');
// v0+33 STANDING CONTROL: from H059 on, an identity that asserts a threshold (threshold, cutoff, switch, boundary or step)
// and expects to hold (a LIT stamp) must either cite a scale run the page names in data-scale-run (an evidence file that
// exists), or say AMBER in its own claim. H036-H054's thresholds died at the first scale-up (tombstone 122).
const TH=/threshold|cutoff|switch|boundary|step/i;
function scaleRule(html){const re=/\["((?:[^"\\]|\\.)*)",\s*"(?:[^"\\]|\\.)*",\s*true\]/g;let m,bad=[];
  const cite=(html.match(/data-scale-run="([^"]+)"/)||[])[1];const cited=cite&&cite.split(',').every(n=>fs.existsSync(path.join('brace','evidence',n.trim()+'.json')));
  while((m=re.exec(html))){if(TH.test(m[1])&&!/AMBER/.test(m[1])&&!cited)bad.push(m[1]);}return bad;}
for(const f of files.filter(f=>+f.slice(1,4)>=59)){const b=scaleRule(fs.readFileSync(path.join('docs',f),'utf8'));ok(b.length===0,f+': every LIT threshold cites a scale run or says AMBER '+(b[0]||''));}
ok(scaleRule('<script>const IDS=[["the switch lies between gaps 6 and 8", "E.x", true]]</script>').length===1,'KNOWN-BAD: a LIT threshold with no scale run is caught');
ok(scaleRule('<div data-scale-run="h055-scaled-gap-12.75"></div><script>[["the switch lies between gaps 6 and 8", "E.x", true]]</script>').length===0,'a threshold citing an existing scale run passes');
ok(scaleRule('<script>[["the switch lies between gaps 6 and 8 (AMBER: no scale run)", "E.x", true]]</script>').length===0,'a threshold that says AMBER passes');
ok(scaleRule('<div data-scale-run="no-such-run"></div><script>[["the cutoff is 4.7", "E.x", true]]</script>').length===1,'KNOWN-BAD: a cited scale run that does not exist is caught');
console.log(fails?`HEADLESS: ${fails} FAILED`:'HEADLESS: all checks pass');process.exit(fails?1:0);
