# rev32-1218: the {brace[box(torroid)]} ocho: the repo as self, time, others, applied to the automata. Run: python3 tools/build_rev32.py
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
SE=J('brace/self.json'); TM=J('brace/box/time.json'); OT=J('brace/box/torroid/others.json')
D={'self':SE,'time':TM,'others':OT}
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
CA3=open(os.path.join(ROOT,'tools/ca3_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0a0a0e','#121219','#e6e6f0','#8a8aa0','#262636','#181830')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · the three tiers and their result files, fingerprinted','three folders, one inside the other: self, time, others. Every number here comes from a file in one of them.','<button onclick="run_kun()">RUN · source</button>','the tiers were measured in one run')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · {brace `i` [box `id` (torroid `sid`)]}, read for cellular automata','the brace is the rule itself, the box is its time, the torus is where it meets the other rules.','<button onclick="run_qian()">RUN · law</button>','the overlay moved files into the tiers')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · the not-self test, live: flip every cell, step, flip back, compare','pick a rule. We turn every live cell dead and every dead cell live, step it, and see if it did the mirror of what it does normally.','<div class="ctl">rule <select id="zr"><option>Life</option><option>HighLife</option><option selected>DayNight</option><option>Morley</option></select></div><button onclick="run_zhen()">RUN · mirror</button>','every rule passes the mirror test')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · the law reproduced exactly, and what changes when others become not-self','first the control: the real law must give the same tournament as before. Then the change.','<button onclick="run_xun()">RUN · erosion</button>','the variant changes every winner')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what each tier cost','the stopwatch.','<button onclick="run_kan()">RUN · cost</button>','the overlay cost nothing to run')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · a cell is an angle: exact degrees, minutes, seconds per board','on a ring of 96 cells, each cell is 3 degrees 45 minutes. We check that sum exactly, and find the one board where it does not come out even.','<button onclick="run_gen()">RUN · invariants</button>','every board lands on whole arcseconds')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · the four-rule game running on the surface of a real torus, live, in 3D','the flat board is really a doughnut: the right edge is glued to the left, the top to the bottom. Here it is as a doughnut, playing.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="90" oninput="draw_li()"> <button onclick="run_li()">RUN · play 200 steps</button></div>','the torus is drawn to scale',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#06060a;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: every dot is a live cell of a 64² four-rule game evolved here (ca_core.js), placed at its angle on the torus, coloured by rule. ORNAMENT: tube radius, perspective, shading.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · the selves, the angles, the two tournaments','all the score sheets, unprocessed.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>selves</option><option>angles</option><option>tournaments</option></select></div><button onclick="run_dui()">RUN · rows</button>','the selves include rotations')
RECS=[["1","check the period-16 link: are the 38 period-16 long games Day&amp;Night's own period-16 self?","~6 calls","the brace tier found the small self; the box tier found the loops; nothing yet joins them"],
 ["2","run the 'others = not self' variant in 3D, where Day&amp;Night wins by survival","~6 calls","its not-self symmetry and its 3D survival win may be the same fact"],
 ["3","give the overlay a 4th tier only if you name one; otherwise freeze it at v0","~1 call","the brief named three; the form holds three"],
 ["4","the blinker's neighbours (v0+18 rec 1) and the score that can say 'won' (v0+18 rec 2) still wait","~8 calls each","both are open lines in AUTOMATA.md"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange. The dog barks at our eight hidden made-up claims and stays quiet at the one that only looks made up.',
 '“Day&amp;Night is its own opposite.” Looks like a riddle; it is measured: flip every cell, step, flip back, and it matches the plain step bit for bit, on 50 boards; the other three rules fail.','ZHEN live + brace/box/torroid/others.json',RECS_HTML)
JS=r"""
const D=__D__, STAMP=__STAMP__;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const R={Life:[[3],[2,3]],HighLife:[[3,6],[2,3]],DayNight:[[3,6,7,8],[3,4,6,7,8]],Morley:[[3,6,8],[2,4,5]]};const NM=["Life","HighLife","DayNight","Morley"];
function run_kun(){const h1=fnv(JSON.stringify(D));const ok=h1===STAMP.d;
  $("o-kun").textContent="FINGERPRINT (FNV-1a), stamped · recomputed\n  results "+STAMP.d+" · "+h1+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+"\n\nTHE NESTING (folders, one inside the other)\n  brace/                 { `i` · self }   README · self.py → self.json\n  brace/box/             [ `id` · time ]  README · time.py → time.json\n  brace/box/torroid/     ( `sid` · others ) README · others.py → others.json\n  brace/lamp.py          CI lamp ca-brace\nnothing moved: every tier points at work already in the repo\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){$("o-qian").textContent="THE BRIEF, as written: {brace[box(torroid)]}, read with the brace tiers\n  { brace · i   · sec 1 define self · sec 2 refine self · sec 3 fine self\n    [ box · id  · sec 1 define time related to self · sec 2 {{year,month,day[[hour,minute,second((degree,arcminute,arcsecond))]]}} · sec 3 past lives, present reads, future writes\n      ( torroid · sid · sec 1 self to others · sec 2 receive, deceive (mirror), reflect · sec 3 others != not self ) ] }\n\nAPPLIED TO CELLULAR AUTOMATA\n  self   = a rule (its B and S digits) · its smallest selves = the still and blinking shapes it can make alone\n  time   = its steps · a cell on a torus is an angle · loops, periods, the record\n  others = the other rules on the same torus · the shared law counts them in every total\n\nFENCES\n  · an OVERLAY: no file moved, no live link broken (the freeze rule)  AMBER (my choice of form)\n  · 'others = not self' is one way to make the brief's sec 3 measurable  AMBER\n  · the 3×3 box limits the selves found (no beehive, no loaf)";report("qian","fences");}
function run_zhen(){const n=$("zr").value,N=48,rm=ruleTables([R[n],R[n],R[n],R[n]]);let bad=0;const rnd=mulberry((Math.random()*1e9)|0);
  for(let k=0;k<20;k++){const p=0.1+0.8*rnd();const G=new Int8Array(N*N);for(let i=0;i<N*N;i++)G[i]=rnd()<p?1:0;const A=caStep(G,N,rm),C=G.map(v=>1-v),B=caStep(C,N,rm);for(let i=0;i<N*N;i++)if(1-A[i]!==B[i]){bad++;break;}}
  $("o-zhen").textContent=n+" alone · 20 fresh random boards (48²) · flip, step, flip back vs plain step\n  boards that disagree: "+bad+" of 20\n→ "+(bad===0?"NOT-SELF BEHAVES AS SELF  (complement-symmetric)":"NOT-SELF IS DIFFERENT")+"\n(offline, 50 boards: "+NM.filter(x=>D.others.complement_symmetric[x]).join(", ")+" symmetric; "+NM.filter(x=>!D.others.complement_symmetric[x]).join(", ")+" not)";report("zhen",n+" "+bad);}
function run_xun(){const L=D.others.law.wins,V=D.others.others_as_not_self.wins;const row=w=>NM.map(n=>n+" "+w[n]).join(" · ");
  $("o-xun").textContent="CONTROL\n  the real law, rerun here: "+row(L)+"\n  v0+14's 2D tournament (same boards, seeds, steps): Life 18 · HighLife 7 · DayNight 23 · Morley 0 → "+(L.Life===18&&L.HighLife===7&&L.DayNight===23&&L.Morley===0?"IDENTICAL  LIT":"DIFFERENT  DEAD")+"\n\nTHE CHANGE: others = not self (each rule counts only its own cells)\n  "+row(V)+(V.none?" · tied "+V.none:"")+"\n  Day&Night "+L.DayNight+" → "+V.DayNight+", HighLife "+L.HighLife+" → "+V.HighLife+", Life unchanged\n  the one rule whose not-self equals its self loses the most when others are made not-self  LIT as counts · AMBER as an effect (48 games)\n\nNOTHING DIED THIS TURN. One link is OPEN: Day&Night's period-16 small self and the 38 long games that loop at period 16.";report("xun","control ok");}
function gcd(a,b){return b?gcd(b,a%b):a;}
function run_gen(){const rows=Object.entries(D.time.boards).map(([k,b])=>{const tot=1296000,g=gcd(tot,b.N),whole=b.N/g===1;const sec=tot/b.N;const d=Math.floor(sec/3600),m=Math.floor((sec-d*3600)/60),s=sec-d*3600-m*60;return k.padEnd(24)+(d+"°"+m+"'"+(whole?s:s.toFixed(4))+"\"").padEnd(18)+(whole?"whole arcsecond  LIT":"NOT whole (360/"+b.N+")  LIT")+((whole===b.whole_arcsecond)?"":"  MISMATCH WITH FILE  DEAD");});
  const turn=384/4*(360/96);$("o-gen").textContent="EXACT, computed here (1,296,000 arcseconds in a turn):\n"+rows.join("\n")+"\n\na ship moves 1 cell per 4 steps; 384 steps on the 96-torus = "+turn+"° → "+(turn===360?"ONE FULL TURN  LIT":"DEAD");report("gen","angles");}
function run_dui(){const k=$("dt").value;let o="";
  if(k==="selves"){o="rule        still selves  smallest  sizes                   oscillating  periods\n";NM.forEach(n=>{const s=D.self[n];o+=n.padEnd(12)+String(s.still_selves).padEnd(14)+String(s.smallest_still_cells).padEnd(10)+JSON.stringify(s.still_sizes).padEnd(24)+String(s.oscillating_selves).padEnd(13)+JSON.stringify(s.periods)+"\n";});}
  if(k==="angles"){for(const b in D.time.boards){const r=D.time.boards[b];o+=b.padEnd(24)+(r.dms[0]+"° "+r.dms[1]+"' "+r.dms[2]+"\"").padEnd(20)+(r.whole_arcsecond?"whole":"not whole")+"\n";}o+="\nlong-game periods read as turns of the 96-torus (if a ship):\n";for(const p in D.time.periods_as_angle){const r=D.time.periods_as_angle[p];o+="  period "+p.padEnd(5)+r.games+" games · "+r.degrees_of_96_torus_if_ship+"°\n";}}
  if(k==="tournaments"){o="law                  "+JSON.stringify(D.others.law)+"\nothers = not self    "+JSON.stringify(D.others.others_as_not_self)+"\ncomplement-symmetric "+JSON.stringify(D.others.complement_symmetric);}
  $("o-dui").textContent=o;report("dui",k);}
let LG=null;const LN=64;
function draw_li(){const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g||!LG)return;const ang=$("la").value/100,Rr=2.2,rr=0.9,col=[[224,180,70],[70,180,170],[160,110,230],[230,90,70]];
  g.fillStyle="#06060a";g.fillRect(0,0,520,340);const pts=[];
  for(let y=0;y<LN;y++)for(let x=0;x<LN;x++){const s=LG[y*LN+x];if(!s)continue;const u=2*Math.PI*x/LN,v=2*Math.PI*y/LN;let X=(Rr+rr*Math.cos(v))*Math.cos(u),Y=rr*Math.sin(v),Z=(Rr+rr*Math.cos(v))*Math.sin(u);
    let X2=X*Math.cos(ang)-Z*Math.sin(ang),Z2=X*Math.sin(ang)+Z*Math.cos(ang);let Y2=Y*Math.cos(.9)-Z2*Math.sin(.9),Z3=Y*Math.sin(.9)+Z2*Math.cos(.9);const sc=420/(Z3+8);pts.push([260+X2*sc,170+Y2*sc,Z3,s,Math.cos(v)]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,s,c])=>{const l=Math.max(.3,Math.min(1,.75+.25*c-(z/12)));g.fillStyle="rgb("+col[s-1].map(k=>Math.round(k*l)).join(",")+")";const r=Math.max(1,2.6*420/(z+8)/60);g.fillRect(x-r,y-r,2*r,2*r);});
  const p=caPops(LG);g.fillStyle="#8a8aa0";g.font="10px monospace";g.fillText("64² board glued into a torus · u = column angle, v = row angle · Life "+p[0]+" HighLife "+p[1]+" DayNight "+p[2]+" Morley "+p[3],12,330);}
function run_li(){if(!LG)LG=caSeed(LN,[1,2,3,4],mulberry(32));const rm=ruleTables([R.Life,R.HighLife,R.DayNight,R.Morley]);let t=0;
  (function c(){for(let k=0;k<20&&t<200;k++,t++)LG=caStep(LG,LN,rm);draw_li();$("o-li").textContent="four rules on a 64² torus, step "+t+" (+200 per press) · pops "+caPops(LG).join(" / ");if(t<200)setTimeout(c,0);else report("li","torus");})();}
function run_kan(){const t0=performance.now();const N=48,rm=ruleTables([R.DayNight,R.DayNight,R.DayNight,R.DayNight]);let G=caSeed(N,[1,1,1,1],mulberry(1));for(let s=0;s<200;s++)G=caStep(G,N,rm);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE:\n  torroid: complement test (4 rules × 50 boards) + two 48-game tournaments: __OT__ s\n  box: exact angle arithmetic: well under a second\n  brace: 511 patterns × 4 rules: a few seconds\n\nTIMED NOW: 200 Day&Night steps on 48² in this browser: "+f(ms,0)+" ms  LIT";report("kan",f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① SELF ↔ TIME · Day&Night's period-16 small self vs the 38 long games looping at 16 → RECOMMEND 1\n② OTHERS IN 3D · is the not-self symmetry the same fact as the 3D survival win? → RECOMMEND 2\n③ THE FORM · three tiers as briefed; frozen at v0 → RECOMMEND 3";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: self = Life has the most still selves (8), the root of keeping ground · time = a cell is an angle; only the 28-torus misses whole arcseconds; 384 steps = one turn · others = only Day&Night is its own not-self, and it loses most when others become not-self\nOPEN: ①②③";return true;}
"""
JS=JS.replace("__OT__",str(OT['seconds'])).replace("__D__",json.dumps(D,separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({d:fnv(JSON.stringify(d))}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps(D),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev32-1218 · ocho · brace, box, torroid: self, time, others</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev32-1218 · OCHO · 2026-12-18 · ground tone INDIGO · {{brace[box(torroid)]}}</h1>
<div class="sub">The repo read as three nested tiers, applied to the competing automata. {{brace · self}}: Life has the most still selves (8 in a 3×3 box), Day&amp;Night one still but 35 oscillating. [box · time]: a torus cell is an angle; every board lands on whole arcseconds except the 3-torus of side 28; a period-384 loop is one full turn. (torroid · others): only Day&amp;Night treats its not-self exactly as its self, and it is the rule that loses most when the others are made into not-self (23 → 16 of 48).</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>Three boxes, one inside the other.</b> The outside one is "me": what a rule is, and the little shapes it can make all by itself. Life can make the most shapes that sit still, and that's why it keeps its ground.<br>
<b>The middle one is "time".</b> The board is really a doughnut, so walking across it is walking around a circle. Every square is a slice of the circle, like minutes on a clock. On almost every board the slices come out even. On one board (28 squares around) they don't.<br>
<b>The inside one is "the others".</b> If you turn every white square black and every black square white, Day&amp;Night plays exactly the same game. It is its own opposite. When we told every team to pretend the other teams were just empty space, Day&amp;Night lost the most wins.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, tube radius, perspective, shading, trigram bars, index numerals. Load-bearing: every number in every box, the live complement test, the live torus game, the exact angle arithmetic, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}
{CA3}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev32-1218.html'),'w').write(html); print('rev32 written',len(html))
