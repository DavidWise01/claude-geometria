# rev30-1218: the v0+17 ocho, the closing four. Run: python3 tools/build_rev30.py
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
P4=J('automata/persist4.json'); D2=J('automata/dn2d.json'); D3=J('automata/dn3d.json'); OS=J('automata/oscillators.json'); MT=J('automata/matching.json')
D={'p4':{'cap':P4['cap'],'gates':P4['gates'],'arena':P4.get('arena')},'cut':{'2':{'base':D2['base'],'S':D2['DN-S-of-Life']['wins'],'B':D2['DN-B-of-Life']['wins']},'3':{'base':MT['fraction']['3']['wins'],'S':D3['DN-S-of-Life']['wins'],'B':D3['DN-B-of-Life']['wins']}},
   'osc':{'by_period':OS['by_period'],'shapes':OS['shapes'],'totals':OS['totals'],'control':OS['control_matches_census3']}}
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
CA3=open(os.path.join(ROOT,'tools/ca3_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0a0c0a','#121611','#e4ebe1','#879382','#25301f','#152012')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · four result files, fingerprinted','every number here comes from a file. This box checks the files were not changed.','<button onclick="run_kun()">RUN · source</button>','the cut was run on three board sizes')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the flat-board cut, two declared persistence arenas, the oscillator census','the referee did not change. We repeated last turn\'s cut on the flat board, tried two harder survival tests, and looked closely at the shapes that blink.','<button onclick="run_qian()">RUN · law</button>','the second arena was added after the first failed')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · one 2D game live: Day&amp;Night as is, with Life\'s survival, or with Life\'s births','pick which half of Day&amp;Night to swap out, and watch one flat game play out.','<div class="ctl">variant <select id="zv"><option>base</option><option>S of Life</option><option>B of Life</option></select> seed <input id="zs" type="number" value="0" min="0" max="999" style="width:60px;background:#000;color:inherit;border:1px solid currentColor"></div><button onclick="run_zhen()">RUN · play</button>','one live game decides the question')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · what died, what held, and what the gate refused','what we expected, what the flat board said instead, and why a test was not run.','<button onclick="run_xun()">RUN · erosion</button>','survival wins in every dimension')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what each of the four cost','the stopwatch.','<button onclick="run_kan()">RUN · cost</button>','the release cost nothing')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · a blinker is the same thing under Life and HighLife; the oscillator totals must add back','the blinker blinks the same way for both teams. So if one team loses more of them, the blinker is not the reason.','<button onclick="run_gen()">RUN · invariants</button>','HighLife\'s blinkers are a different shape')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · Day&amp;Night\'s wins of 48 under each cut, 2D against 3D, as 3D bars','the same experiment in a flat world and a 3D world. The tall bars swap sides.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="70" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the bars are scaled per dimension',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#070906;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: bar heights = Day&amp;Night games won of 48 (automata/dn2d.json, dn3d.json, matching.json). ORNAMENT: perspective, shading, floor grid.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · the cuts, both persistence gates, every oscillator shape','all the score sheets, unprocessed.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>cuts</option><option>persistence gates</option><option>oscillators</option></select></div><button onclick="run_dui()">RUN · rows</button>','the oscillator table is a sample')
RECS=[["1","the next brief: the automata thread is tagged and closed; bring the next question","~0 calls","the record is frozen at automata-v1"],
 ["2","if you do reopen it: why B3/S234 cannot be killed by Day&amp;Night (its still lifes vs Day&amp;Night's survival band)","~8 calls","the one rule that broke the area-free gate in both arenas"],
 ["3","if you do reopen it: the blinker's neighbourhood: what sits within 3 cells of a blinker that dies, for each rule","~8 calls","same shape, different survival: the cause is next door"],
 ["4","geometria: decide the GX- prefix (still your call since v0+8)","~3 calls","the oldest open decision on the board"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange. The dog barks at our eight hidden made-up claims and stays quiet at the one that only looks made up.',
 '“The same experiment gives the opposite answer in 2D.” Looks like a contradiction; it is measured: Day&amp;Night with Life\'s survival wins 46 of 48 on the flat board and 0 of 48 on the 3-torus.','2D and 3D cuts + automata/dn2d.json',RECS_HTML)
JS=r"""
const D=__D__, STAMP=__STAMP__;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const LIFE=[[3],[2,3]],HIGH=[[3,6],[2,3]],DNr=[[3,6,7,8],[3,4,6,7,8]],MOR=[[3,6,8],[2,4,5]];const pc=x=>(100*x).toFixed(1)+"%";
function run_kun(){const h1=fnv(JSON.stringify(D));const ok=h1===STAMP.d;
  $("o-kun").textContent="FINGERPRINT (FNV-1a), stamped · recomputed\n  results "+STAMP.d+" · "+h1+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+"\n\nPROVENANCE\n  automata/dn2d.py         the v0+16 cut repeated on the 2-torus (rec 1)\n  automata/persist4.py     extinction-only persistence, cap 3000, two declared arenas (rec 2)\n  automata/oscillators.py  every oscillator at HighLife's peak: period, shape, kept (rec 3)\n  AUTOMATA.md              the record, closed at v0+17; release automata-v1 (rec 4)\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){const g=D.p4.gates;$("o-qian").textContent="THE LAW (unchanged).\n\nTHE FLAT CUT: 144², 48 games, 300 steps, exactly the v0+14 tournament; Day&Night's B or S replaced by Life's.\n\nPERSISTENCE v4: score = the step the rule dies out, NOTHING else; cap "+D.p4.cap+"\n  arenas, declared in order before running; the first to pass is used:\n    quadrant · candidate in one quadrant, Day&Night in three, all seeded at 0.6 / 0.7 / 0.8\n    mixed    · one soup: candidate p 0.1, Day&Night p 0.4, everywhere\n  gate: B/S = 1, nobody at the cap, ≥ 10 distinct scores\n  results: quadrant at cap "+g.quadrant.at_cap+" → "+(g.quadrant.pass?"PASS":"FAIL")+" · mixed at cap "+g.mixed.at_cap+" → "+(g.mixed.pass?"PASS":"FAIL")+"\n  → no arena passed, so the evolution was NOT run (as declared)\n\nOSCILLATORS: each 'oscillator' at HighLife's peak re-run alone for its period and canonical shape\n\nFENCES\n  · one board size per dimension, one tournament length  AMBER\n  · the 2D cut uses the same 48 seeds as v0+14  (the base row is v0+14's)";report("qian","fences");}
function run_zhen(){const v=$("zv").value,sd=parseInt($("zs").value)||0,N=96;const dn=v==="base"?DNr:v==="S of Life"?[DNr[0],LIFE[1]]:[LIFE[0],DNr[1]];const rm=ruleTables([LIFE,HIGH,dn,MOR]);
  let G=caSeed(N,[1,2,3,4],mulberry(5150+sd*7)),t=0;const out=$("o-zhen");const nm=["Life","HighLife","Day&Night","Morley"];
  (function c(){for(let k=0;k<50&&t<300;k++,t++)G=caStep(G,N,rm);const p=caPops(G);out.textContent="2D, 96², Day&Night "+v+" ("+"B"+dn[0].join("")+"/S"+dn[1].join("")+"), seed "+sd+" · step "+t+"\n  "+nm.map((n,i)=>n+" "+p[i]).join(" · ");
    if(t<300)return setTimeout(c,0);const m=Math.max(...p);out.textContent+="\n→ leader at 300: "+nm[p.indexOf(m)]+"\n(offline, 48 games on 144²: Day&Night wins "+D.cut[2][v==="base"?"base":v==="S of Life"?"S":"B"].DayNight+")";report("zhen",v+" "+p.join(":"));})();}
function run_xun(){const c=D.cut,o2=D.osc.shapes;const kept=(n,k)=>o2[n][k]?pc(o2[n][k][2]/o2[n][k][1]):"–";const bl=Object.keys(o2.Life).filter(k=>/\|3c\|/.test(k));
  let o="DIED THIS TURN\n\n99 · 'Day&Night wins by its survival set' as a general law\n  3D: with Life's S "+c[3].S.DayNight+"/48, with Life's B "+c[3].B.DayNight+"/48 → survival\n  2D: with Life's S "+c[2].S.DayNight+"/48 (base "+c[2].base.DayNight+"), with Life's B "+c[2].B.DayNight+"/48 → BIRTH\n  The same cut gives the opposite answer on the flat board.  DEAD as a general law; LIT per dimension\n\n";
  o+="HELD\n  · every oscillator at HighLife's peak has period 2; the top two shapes are the two blinkers (3 cells), for both rules\n  · the same blinker keeps: Life "+bl.map(k=>kept("Life",k)).join(", ")+" · HighLife "+bl.map(k=>kept("HighLife",k)).join(", ")+"\n    a blinker behaves identically under both rules (no cell ever sees 6 neighbours), so the gap is its NEIGHBOURHOOD, not the shape  LIT\n\n";
  o+="REFUSED BY ITS OWN GATE\n  · area-free persistence: in both arenas exactly one rule is never killed in 3000 steps: Life + S4 = B3/S234\n    everyone else ranks below the cap with 18 distinct scores; the gate demanded zero at the cap, so no evolution  AMBER (honest stop)\n    what it does show: B3/S234 is the most persistent one-digit neighbour of Life against Day&Night, in both arenas  LIT";
  $("o-xun").textContent=o;report("xun","1 dead");}
function iso(cells,rule,n){const N=16,G=new Int8Array(N*N);cells.forEach(([y,x])=>G[(y+6)*N+x+6]=1);let X=G;const rm=ruleTables([rule,rule,rule,rule]);for(let t=0;t<n;t++)X=caStep(X,N,rm);return X;}
function run_gen(){const b=[[0,0],[0,1],[0,2]];const a1=iso(b,LIFE,2),a2=iso(b,HIGH,2),m1=iso(b,LIFE,1),m2=iso(b,HIGH,1);const same=a1.every((v,i)=>v===a2[i])&&m1.every((v,i)=>v===m2[i]);const back=iso(b,LIFE,2).every((v,i)=>v===iso(b,LIFE,0)[i]);
  const t=D.osc.totals;$("o-gen").textContent="EXACT, computed here:\n  blinker under Life vs under HighLife, steps 1 and 2: "+(same?"IDENTICAL  LIT":"DIFFERENT  DEAD")+"\n  blinker returns after 2 steps: "+(back?"YES  LIT":"NO  DEAD")+"\n  oscillator totals add back to v0+16 (Life "+t.Life[0]+"/"+t.Life[1]+", HighLife "+t.HighLife[0]+"/"+t.HighLife[1]+"): "+(D.osc.control?"YES  LIT":"NO  DEAD");report("gen","blinker "+same);}
function run_dui(){const k=$("dt").value;let o="";
  if(k==="cuts"){["2","3"].forEach(d=>{o+=d+"D (48 games)\n";[["base","base"],["S","Day&Night with Life's S"],["B","Day&Night with Life's B"]].forEach(([x,l])=>o+="  "+l.padEnd(26)+JSON.stringify(D.cut[d][x])+"\n");});}
  if(k==="persistence gates"){for(const a in D.p4.gates){const g=D.p4.gates[a];o+=a+" · B/S "+g.known_bad+" · Life "+g.life+" · at cap "+g.at_cap+" · distinct "+g.distinct+" · "+(g.pass?"PASS":"FAIL")+"\n";Object.entries(g.mutants).sort((x,y)=>y[1]-x[1]).forEach(([n,v])=>o+="   flip "+n.padEnd(4)+v+"\n");}}
  if(k==="oscillators"){o="period|cells|shape   count  cells  kept\n";["Life","HighLife"].forEach(n=>{o+=n+"\n";Object.entries(D.osc.shapes[n]).sort((a,b)=>b[1][1]-a[1][1]).forEach(([s,v])=>o+="  "+s.padEnd(18)+String(v[0]).padEnd(7)+String(v[1]).padEnd(7)+v[2]+"\n");});}
  $("o-dui").textContent=o;report("dui",k);}
function run_li(){const ang=$("la").value/100,V=[["base","base"],["S","Life's S"],["B","Life's B"]],col=[[150,150,150],[90,200,140],[230,160,70]];
  const txt="Day&Night wins of 48: "+["2","3"].map(d=>d+"D "+V.map(([x,l])=>l+" "+D.cut[d][x].DayNight).join(" · ")).join("  |  ");$("o-li").textContent=txt;report("li","bars");
  const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#070906";g.fillRect(0,0,520,340);const P=(x,y,z)=>{x-=1;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=300/(Z+6);return[260+X*s*1.2,225+Y*s*1.2,Z];};
  g.strokeStyle="rgba(135,147,130,.3)";for(let i=0;i<=3;i++){let a=P(i-.5,0,-.5),b=P(i-.5,0,1.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}for(let j=0;j<=2;j++){let a=P(-.5,0,j-.5),b=P(2.5,0,j-.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}
  const B=[];V.forEach(([x],i)=>["2","3"].forEach((d,j)=>B.push([i,j,D.cut[d][x].DayNight/48*2.6,i])));B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
  B.forEach(([i,j,hg,c])=>{const w=.28,F=[[-w,-w],[w,-w],[w,w],[-w,w]];const bot=F.map(([a,b])=>P(i+a,0,j+b));if(hg<=0){g.fillStyle="rgba("+col[c].join(",")+",.35)";g.beginPath();bot.forEach((v,k)=>k?g.lineTo(v[0],v[1]):g.moveTo(v[0],v[1]));g.closePath();g.fill();return;}
    const top=F.map(([a,b])=>P(i+a,hg,j+b));[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.55,.75,.6,.8][k];g.fillStyle="rgb("+col[c].map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
    g.fillStyle="rgb("+col[c].join(",")+")";g.beginPath();top.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
  g.font="10px monospace";["2D","3D"].forEach((d,j)=>{const q=P(-1,0,j);g.fillStyle="#879382";g.fillText(d,q[0]-10,q[1]);});V.forEach(([x,l],i)=>{const q=P(i,0,1.9);g.fillStyle="rgb("+col[i].join(",")+")";g.fillText(l,q[0]-18,q[1]+10);});g.fillStyle="#879382";g.fillText("height = Day&Night wins of 48 · flat tile = 0",12,330);}
function run_kan(){const t0=performance.now();const rm=ruleTables([LIFE,HIGH,DNr,MOR]);let G=caSeed(96,[1,2,3,4],mulberry(1));for(let s=0;s<100;s++)G=caStep(G,96,rm);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE (receipts):\n  2D cut, 2 × 48 games: __D2__ s\n  oscillator census, 120 games: __OS__ s\n  persistence v4, two gates (no evolution, the gate refused): __P4__ s\n  release automata-v1: one API call\n\nTIMED NOW: 100 steps of a 96² four-rule game in this browser: "+f(ms,0)+" ms  LIT";report("kan",f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① DIMENSION · Day&Night wins 2D by birth, 3D by survival; why the mechanism flips is unmeasured\n② PERSISTENCE · B3/S234 cannot be killed by Day&Night in either arena → RECOMMEND 2\n③ BLINKERS · same shape, different survival: the cause is in the neighbourhood → RECOMMEND 3";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: the cut's answer flips with dimension (2D birth, 3D survival) · the oscillator gap is blinkers in worse neighbourhoods · the area-free gate refused to rank, because one rule never dies\nCLOSED: the thread is tagged automata-v1 with AUTOMATA.md as its notes";return true;}
"""
JS=JS.replace("__D2__",str(D2['seconds'])).replace("__OS__",str(OS['seconds'])).replace("__P4__",str(P4['seconds']))
JS=JS.replace("__D__",json.dumps(D,separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({d:fnv(JSON.stringify(d))}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps(D),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev30-1218 · ocho · the cut flips, the blinker's neighbours, the gate that refused, closed</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev30-1218 · OCHO · v0+17 · 2026-12-18 · ground tone MOSS · the automata thread, closed</h1>
<div class="sub">The closing four. (1) The 3D cut repeated on the flat board gives the opposite answer: in 2D Day&amp;Night wins by its births. (2) Extinction-only persistence: both declared arenas rank 18 of 19 rules, but B3/S234 is never killed, so the gate refused and the evolution was not run. (3) Every oscillator in the census is a blinker; the same blinker keeps 45% for Life and about 31% for HighLife: the neighbourhood, not the shape. (4) Tagged automata-v1, AUTOMATA.md as its notes.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>The flip:</b> last time we found Day&amp;Night wins the 3D world because of how it stays alive. We did the same test on a flat world. There it wins because of how it is born instead. Same team, same test, opposite answer: what makes you win depends on the shape of the world.<br>
<b>The blinkers:</b> the only blinking shape both teams make is the same little three-in-a-row "blinker". It blinks exactly the same for both teams. But HighLife's blinkers get knocked over more, because the stuff around them is messier. So it's the neighbours, not the blinker.<br>
<b>The endurance test:</b> we made it fairer (only "how long until you die"). It works for 18 rules. But one rule, Life with one extra way to stay alive, never dies at all. Our rule said "only use the test if nobody reaches the end", so we stopped there instead of cheating.<br>
<b>The end:</b> this whole cellular-automata story is now written in one file and saved as a release.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, shading, floor grid, trigram bars, index numerals. Load-bearing: every number in every box, the live 2D game, the live blinker identity test, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}
{CA3}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev30-1218.html'),'w').write(html); print('rev30 written',len(html))
