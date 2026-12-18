# rev29-1218: the v0+16 ocho, the fourth four follow-ups and the record. Run: python3 tools/build_rev29.py
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
P3=J('automata/persist3.json'); SO=J('automata/solo.json'); DN=J('automata/dn3d.json'); C3=J('automata/census3.json'); MT=J('automata/matching.json')
D={'p3':{k:P3[k] for k in ('cap','known_bad','life','mutants','gate','lineages')},'solo':SO['curves'],'dn':{k:DN[k] for k in ('rules_3d','DN-S-of-Life','DN-B-of-Life')},
   'base3':MT['fraction']['3'],'c3':{k:C3[k] for k in ('by_class','totals','control_matches_census2')}}
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
CA3=open(os.path.join(ROOT,'tools/ca3_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0c0a0d','#151218','#e9e3ee','#8f8699','#2b2533','#1c1424')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · four result files and the written record, fingerprinted','every number here comes from a file. This box checks the files were not changed.','<button onclick="run_kun()">RUN · source</button>','the record was written before the results')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the tie-break, the ablation, the decomposition','the referee did not change. We made the lasting test able to tell the best apart, and took Day&amp;Night\'s rule in half.','<button onclick="run_qian()">RUN · law</button>','the tie-break measures lasting and nothing else')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · any rule, surrounded by three Day&amp;Night quadrants, scored live','pick a rule. We surround it and count how long it lasts, and how much it still holds if it lasts to the end.','<div class="ctl">rule <select id="zm"></select></div><button onclick="run_zhen()">RUN · surround</button>','every rule was scored on one board')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · what died, what held, and how much of the gap is mix','what we guessed, what the cuts showed, and how much of HighLife\'s loss is just the kind of shapes it builds.','<button onclick="run_xun()">RUN · erosion</button>','Day&amp;Night wins 3D because it is strongest alone')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what each of the four cost','the stopwatch.','<button onclick="run_kan()">RUN · cost</button>','the evolution was cheap')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · B0 must score exactly what Life scores; B/S must score 1; the class split must add back up','three things that must come out exactly, or something is broken.','<button onclick="run_gen()">RUN · invariants</button>','the class totals were rounded')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · each rule alone: density over time in 2D, 3D, 4D, as ribbons in 3D','each rule playing alone, in three sizes of world. Height is how full the board is.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="60" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the curves are smoothed',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#08070a;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: every point is a measured density (automata/solo.json, every 10 steps). ORNAMENT: perspective, colour, floor lines.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · persistence ranks and lineages, solo curves, the ablation, retention by class','all the score sheets, unprocessed.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>persistence</option><option>solo</option><option>ablation</option><option>retention by class</option></select></div><button onclick="run_dui()">RUN · rows</button>','the lineages share seeds')
RECS=[["1","2D test of the 3D finding: give Day&Night Life's S on the 2-torus; if 'survival wins' is general it should fail there too","~6 calls","the mechanism was found in 3D only"],
 ["2","persistence without area: score extinction step only, but on a board where the cap is never reached (DN at higher density, cap 3000)","~10 calls","the tie-break let 'cells held' back in, and evolution flooded through survival digits"],
 ["3","why HighLife's oscillators keep worse (31.5% vs 44.9%): census which oscillators each rule makes","~10 calls","the per-class third of the gap sits mostly there"],
 ["4","close the thread: archive the automata as a tagged release with AUTOMATA.md as its notes, and move to the next brief","~4 calls","five tombstones and one record; the thread is at a natural end"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange. The dog barks at our eight hidden made-up claims and stays quiet at the one that only looks made up.',
 '“Day&amp;Night owns 3D by how it survives, not how it is born.” Looks like a slogan; it is a cut: with Life\'s survival set it wins 0 of 48, with Life\'s birth set 48 of 48.','dn3d ablation + automata/dn3d.json',RECS_HTML)
JS=r"""
const D=__D__, STAMP=__STAMP__;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const LIFE=[[3],[2,3]],DNr=[[3,6,7,8],[3,4,6,7,8]];const pc=x=>(100*x).toFixed(1)+"%";
function flip(n){const r=[LIFE[0].slice(),LIFE[1].slice()],i=n[0]==="B"?0:1,d=+n[1];const s=new Set(r[i]);s.has(d)?s.delete(d):s.add(d);r[i]=[...s].sort();return r;}
function crowded(rule,q,s){let G=caSeed(64,[0,1,2,3].map(k=>k===q?1:2),mulberry(4400+q*10+s));const rm=ruleTables([rule,DNr,DNr,DNr]);for(let t=1;t<=1000;t++){G=caStep(G,64,rm);if(!caPops(G)[0])return t;}return 1000+caPops(G)[0];}
function run_kun(){const h1=fnv(JSON.stringify(D));const ok=h1===STAMP.d;
  $("o-kun").textContent="FINGERPRINT (FNV-1a), stamped · recomputed\n  results "+STAMP.d+" · "+h1+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+"\n\nPROVENANCE\n  automata/persist3.py   crowded-board persistence with a tie-break at the cap; gate; evolution (rec 1)\n  automata/solo.py       each rule alone, density curves, d = 2, 3, 4 (rec 2)\n  automata/dn3d.py       Day&Night's birth and survival halves swapped out in 3D (rec 2)\n  automata/census3.py    retention by shape class at HighLife's peak (rec 3)\n  AUTOMATA.md            the record, v0+12 to v0+16 (rec 4)\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){const r=D.dn.rules_3d;$("o-qian").textContent="THE LAW (unchanged): survive on the TOTAL live neighbours by your own S; birth only to a strict plurality, if your B allows.\n\nPERSISTENCE v3: the candidate in one quadrant, Day&Night in three, 64², cap "+D.p3.cap+"\n  score per game = the step it dies out, or, alive at the cap, "+D.p3.cap+" + the cells it still holds\n  gate: B/S = "+D.p3.known_bad+" · tie at the top: "+D.p3.gate.top_tie_size+" rule · distinct scores "+D.p3.gate.distinct+" of 19\n\nTHE 3D CUT (fraction-matched rules)\n  Life     B"+r[1][0]+" S"+r[1][1]+"\n  Day&Night B"+r[3][0]+"\n           S"+r[3][1]+"\n\nFENCES\n  · the tie-break brings 'cells held' back in: at the top, persistence is part area again  AMBER\n  · solo curves use one soup seed per rule and density  AMBER\n  · the class split uses census2's classifier, which can call a shape 'active' when it is only too big for the 48² test board  AMBER";report("qian","fences");}
function run_zhen(){const n=$("zm").value,rule=n==="Life"?LIFE:n==="B/S"?[[],[]]:flip(n);const out=$("o-zhen");let i=0,tot=0,sc=[];
  (function g(){if(i<8){const v=crowded(rule,i>>1,i&1);sc.push(v);tot+=v;i++;out.textContent=n+" surrounded by three Day&Night quadrants, 64² · game "+i+"/8 · scores "+sc.join(", ");setTimeout(g,0);}
    else{const m=tot/8,off=n==="Life"?D.p3.life:n==="B/S"?D.p3.known_bad:D.p3.mutants[n];const ag=(m<D.p3.cap)===(off<D.p3.cap);out.textContent+="\n→ mean "+m+" here · the file says "+off+" (Python seeds; the browser draws its own boards, so the numbers differ)\n  both say it "+(off<D.p3.cap?"dies before the cap":"lasts to the cap")+"? "+(ag?"YES, AGREES  LIT":"NO, DISAGREES  DEAD")+"\n  (above "+D.p3.cap+" = lasted to the end; the excess is cells still held)";report("zhen",n+" "+m);}})();}
function run_xun(){const c=D.c3.by_class,L=c.Life,H=c.HighLife,tl=Object.values(L).reduce((a,v)=>a+v[0],0),rate=(o,k)=>o[k][1]/o[k][0];let cf=0;for(const k in L)cf+=L[k][0]/tl*rate(H,k);
  const so=(d,dn,n)=>D.solo[d+"D|"+dn+"|"+n].slice(-1)[0];
  let o="DIED THIS TURN\n\n98 · 'Day&Night wins 3D because it is the strongest rule there'\n  alone, at step 300: 3D Morley "+so(3,0.375,"Morley")+", Day&Night "+so(3,0.375,"DayNight")+" (and Day&Night dies from a 0.25 soup: "+so(3,0.25,"DayNight")+")\n  4D: Day&Night fills the board ("+so(4,0.375,"DayNight")+") yet Morley wins 4D 48 of 48. Solo strength names the wrong winner twice.  DEAD\n\nHELD\n";
  o+="  · 3D cut: Day&Night with Life's S wins "+D.dn["DN-S-of-Life"].wins.DayNight+" of 48 (Morley alone in "+D.dn["DN-S-of-Life"].sole_survivor+"); with Life's B it wins "+D.dn["DN-B-of-Life"].wins.DayNight+" of 48 → it owns 3D through SURVIVAL  LIT\n";
  o+="  · retention: Life "+pc(D.c3.totals.Life[1]/D.c3.totals.Life[0])+", HighLife "+pc(D.c3.totals.HighLife[1]/D.c3.totals.HighLife[0])+"; HighLife's own rates on Life's mix of shapes: "+pc(cf)+"\n    → "+Math.round(100*(cf-D.c3.totals.HighLife[1]/D.c3.totals.HighLife[0])/(D.c3.totals.Life[1]/D.c3.totals.Life[0]-D.c3.totals.HighLife[1]/D.c3.totals.HighLife[0]))+"% of the gap is the MIX of shapes it builds; the rest is worse keeping per class (oscillators "+pc(rate(H,"oscillator"))+" vs "+pc(rate(L,"oscillator"))+")  LIT\n";
  o+="  · persistence v3 ranks all 19 rules; evolution under it adds survival digits (all three end holding S0, S5, S6, S7) and births: "+D.p3.lineages.map(l=>l.final).join(", ")+"  LIT (what wins); AMBER (the score rewards holding cells)";
  $("o-xun").textContent=o;report("xun","1 dead");}
function run_gen(){const a=crowded(LIFE,0,0),b=crowded(flip("B0"),0,0),c=crowded([[],[]],1,1);const t=D.c3.totals;
  $("o-gen").textContent="EXACT, computed here:\n  Life vs its B0 mutant, same crowded board: "+a+" and "+b+" → "+(a===b?"IDENTICAL  LIT (B0 can never fire)":"DIFFERENT  DEAD")+"\n  the files agree: Life "+D.p3.life+", B0 "+D.p3.mutants.B0+" → "+(D.p3.life===D.p3.mutants.B0?"LIT":"DEAD")+"\n  KNOWN-BAD B/S on a crowded board: "+c+" → "+(c===1?"scores 1  LIT":"DEAD")+"\n  the class split adds back to v0+15's totals (Life "+t.Life.join(" of ").split(" of ").reverse().join(" of ")+", HighLife "+t.HighLife.slice().reverse().join(" of ")+"): "+(D.c3.control_matches_census2?"YES  LIT":"NO  DEAD");report("gen","B0 "+(a===b));}
function run_dui(){const k=$("dt").value;let o="";
  if(k==="persistence"){o="score (cap "+D.p3.cap+"; above it = cells held)\n  B/S          "+D.p3.known_bad+"\n  Life         "+D.p3.life+"\n";Object.entries(D.p3.mutants).sort((a,b)=>b[1]-a[1]).forEach(([n,v])=>o+="  flip "+n.padEnd(8)+v+"\n");D.p3.lineages.forEach((l,i)=>o+="lineage "+i+": "+l.chain.join(" → ")+"\n   "+l.fitness_first+" → "+l.fitness_last+"\n");}
  if(k==="solo"){o="density alone, every 50 steps (soup → 300)\n";for(const key in D.solo)o+=key.padEnd(22)+D.solo[key].filter((_,i)=>i%5===0).join("  ")+"\n";}
  if(k==="ablation"){o="3D, fraction-matched, 48 games each\n  base        "+JSON.stringify(D.base3.wins)+"\n  DN-S-of-Life "+JSON.stringify(D.dn["DN-S-of-Life"].wins)+" alive "+JSON.stringify(D.dn["DN-S-of-Life"].alive_hist)+"\n  DN-B-of-Life "+JSON.stringify(D.dn["DN-B-of-Life"].wins)+" alive "+JSON.stringify(D.dn["DN-B-of-Life"].alive_hist);}
  if(k==="retention by class"){o="class        Life: cells / kept           HighLife: cells / kept\n";["still","oscillator","ship","active","dies"].forEach(c=>{const l=D.c3.by_class.Life[c],h=D.c3.by_class.HighLife[c];o+=c.padEnd(13)+(l[0]+" / "+l[1]+" ("+pc(l[1]/l[0])+")").padEnd(29)+h[0]+" / "+h[1]+" ("+pc(h[1]/h[0])+")\n";});}
  $("o-dui").textContent=o;report("dui",k);}
function run_li(){const ang=$("la").value/100,names=["Life","HighLife","DayNight","Morley"],col=[[224,180,70],[70,180,170],[160,110,230],[230,90,70]];
  const txt="alone at step 300 (soup 0.375): "+[2,3,4].map(d=>d+"D "+names.map(n=>n[0]+" "+D.solo[d+"D|0.375|"+n].slice(-1)[0]).join(" ")).join(" · ");$("o-li").textContent=txt;report("li","ribbons");
  const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#08070a";g.fillRect(0,0,520,340);const P=(x,y,z)=>{x-=1.5;z-=1;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.45)-Z*Math.sin(.45);Z=-y*Math.sin(.45)+Z*Math.cos(.45);const s=300/(Z+7);return[260+X*s*1.1,230+Y*s*1.1,Z];};
  g.strokeStyle="rgba(143,134,153,.3)";[0,1,2].forEach(j=>{const a=P(0,0,j),b=P(3,0,j);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();});
  [2,3,4].forEach((d,j)=>names.forEach((n,i)=>{const c=D.solo[d+"D|0.375|"+n];g.strokeStyle="rgb("+col[i].join(",")+")";g.lineWidth=2;g.beginPath();c.forEach((v,t)=>{const q=P(t/(c.length-1)*3,v*2.2,j+i*0.12);t?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]);});g.stroke();}));
  g.lineWidth=1;g.font="10px monospace";[2,3,4].forEach((d,j)=>{const q=P(-.3,0,j);g.fillStyle="#8f8699";g.fillText(d+"D",q[0]-14,q[1]);});names.forEach((n,i)=>{g.fillStyle="rgb("+col[i].join(",")+")";g.fillText(n,12+i*80,20);});g.fillStyle="#8f8699";g.fillText("x = step 0→300 · height = density alone · one ribbon row per dimension",12,330);}
function run_kan(){const t0=performance.now();crowded(LIFE,0,0);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE (receipts):\n  solo curves, 20 runs across 2D/3D/4D: "+"__SOLO__"+" s\n  3D ablation, 2 × 48 games: "+"__DN__"+" s\n  retention by class, 120 games: "+"__C3__"+" s\n  persistence v3: gate + 3 lineages × 20 generations: "+"__P3__"+" s (the longest run this turn)\n  AUTOMATA.md: written once, from the files\n\nTIMED NOW: one crowded-board game (up to 1000 steps of 64²) in this browser: "+f(ms,0)+" ms  LIT";report("kan",f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① 2D vs 3D · survival wins 3D for Day&Night; is it the same in 2D? → RECOMMEND 1\n② PERSISTENCE · the tie-break let area back in; evolution flooded through survival digits → RECOMMEND 2\n③ OSCILLATORS · the per-class third of the retention gap sits mostly there → RECOMMEND 3";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: Day&Night owns 3D through survival, not birth, and not through solo strength · two-thirds of HighLife's retention gap is the mix of shapes it builds · persistence now ranks all 19 rules, and evolution under it floods through survival and birth digits alike\nOPEN: ①②③";return true;}
(function(){const s=$("zm");["Life","B/S"].concat(Object.keys(D.p3.mutants)).forEach(n=>{const o=document.createElement("option");o.value=n;o.textContent=n==="Life"||n==="B/S"?n:"Life, flip "+n;s.appendChild(o);});s.value="S2";})();
"""
JS=JS.replace("__SOLO__",str(SO['seconds'])).replace("__DN__",str(DN['seconds'])).replace("__C3__",str(C3['seconds'])).replace("__P3__",str(P3['seconds']))
JS=JS.replace("__D__",json.dumps(D,separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({d:fnv(JSON.stringify(d))}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps(D),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev29-1218 · ocho · survival owns 3D, the mix of shapes, a persistence that ranks</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev29-1218 · OCHO · v0+16 · 2026-12-18 · ground tone PLUM</h1>
<div class="sub">The fourth four follow-ups. (1) Persistence with a tie-break at the cap ranks all 19 rules; evolution under it adds survival digits, and births with them. (2) Day&amp;Night owns the 3-torus through its survival set, not its births and not by being strongest alone. (3) Two-thirds of HighLife's retention gap is the mix of shapes it builds. (4) The thread so far, written down once: AUTOMATA.md.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>Why Day&amp;Night wins the 3D world:</b> each rule has two halves: how new cells are born, and how old cells stay alive. We swapped out one half at a time. Take away Day&amp;Night's "stay alive" half and it loses every game. Take away its "be born" half and it still wins every game. So it wins by staying alive when things get crowded. It is NOT the strongest when it plays alone, that was our first guess and it was wrong.<br>
<b>Why HighLife's land empties:</b> mostly because of WHAT it builds. Life builds lots of things that sit still; HighLife builds lots of things that wobble and fall apart. If HighLife built the same mix as Life, it would keep most of the gap back.<br>
<b>Who lasts longest, now fixed:</b> when two rules both last the whole test, we now count how much land each still holds. That can tell all 19 rules apart. And when we let rules evolve to win it, they learn to "never die" (they add more ways to stay alive).</div>
<div class="ocho">
{S['kun']}
{S['qian']}
{S['zhen']}
{S['xun']}
{CC}
{S['kan']}
{S['gen']}
{S['li']}
{S['dui']}
</div>
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, ribbon perspective, floor lines, trigram bars, index numerals. Load-bearing: every number in every box, the live crowded-board score, the live B0 = Life test, the live B/S known-bad, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}
{CA3}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev29-1218.html'),'w').write(html); print('rev29 written',len(html))
