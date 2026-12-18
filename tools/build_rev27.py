# rev27-1218: the v0+14 ocho, the second four follow-ups. Run: python3 tools/build_rev27.py
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
C=J('automata/census.json'); DM=J('automata/dims.json'); EV=J('automata/evolve_variety.json'); EP=J('automata/evolve_persistence.json'); FL=J('automata/finish_long.json'); LP=J('automata/long_period.json')
D={'inv':C['invasion_every50'],'comp':C['census_components'],'cells':C['census_cells'],'dims':DM['by_dim'],'T':DM['T'],
   'var':[{k:l[k] for k in ('final','fitness_first','fitness_last')}|{'changes':len(l['chain'])-1} for l in EV['lineages']],
   'per':[{k:l[k] for k in ('final','fitness_first','fitness_last')}|{'changes':len(l['chain'])-1} for l in EP['lineages']],
   'fin':{'games':len(FL),'finished_by_p12':sum(x['end_t'] is not None for x in FL),'control_ok':sum(bool(x['control_5000_matches_python']) for x in FL),'alive':[sum(len(x['alive'])==k for x in FL) for k in range(5)]},
   'per_hist':{str(p):sum(x['period']==p for x in LP) for p in sorted({x['period'] for x in LP})},'lp':[[x['perm'],x['seed'],x['period']] for x in LP]}
PG=J('automata/period_game.json')
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
CA3=open(os.path.join(ROOT,'tools/ca3_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0d0b08','#17130e','#ece4d6','#94877a','#2f281f','#241b10')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · six result files and one replayed game, fingerprinted','every number here comes from a file. This box checks the files were not changed.','<button onclick="run_kun()">RUN · source</button>','the census was run on every rule pair')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the same law; two new meanings of winning; one meaning of "matched" across dimensions','the referee did not change. We changed what counts as a win, and what counts as "the same rule" in a bigger world.','<button onclick="run_qian()">RUN · law</button>','matched rules are the only fair way to compare dimensions')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · Life against HighLife with two empty quadrants, invasion counted live','two teams, two empty rooms. Watch who moves into the empty rooms, and who stays.','<div class="ctl">seed <input id="zs" type="number" value="0" min="0" max="999" style="width:60px;background:#000;color:inherit;border:1px solid currentColor"></div><button onclick="run_zhen()">RUN · invade</button>','gliders carry the invasion')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · what this turn killed: a detector, a fitness, an interpretation','three things we believed at the start of this turn were wrong. Here are their headstones.','<button onclick="run_xun()">RUN · erosion</button>','the 41 games were still evolving at step 5000')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what each of the four cost, including the wasted run','the stopwatch, and the run that was mostly wasted.','<button onclick="run_kan()">RUN · cost</button>','every run was worth its cost')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · replay one "unfinished" game here and find its period; matched 2D rules must be Life exactly','we said this game never settled. Your browser plays it again and finds the beat it repeats on.','<button onclick="run_gen()">RUN · invariants</button>','the period is found by the 12-step detector')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · wins by rule and dimension, as 3D bars','who wins as the world gets more directions. Each tower is a number of games won.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="70" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the bar heights are smoothed',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#0a0806;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: bar heights = games won (automata/dims.json). ORNAMENT: perspective, shading, floor grid.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · census, dimensions, both evolutions, the 41 periods','all the score sheets, unprocessed.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>census</option><option>dimensions</option><option>evolution</option><option>periods</option></select></div><button onclick="run_dui()">RUN · rows</button>','the census counts every shape on the board')
RECS=[["1","fix the persistence fitness: score time-to-extinction under crowding, so it can discriminate (it hit its ceiling)","~12 calls","an instrument that gives every candidate full marks measures nothing"],
 ["2","sweep the matching rule, not just the dimension: fraction-matched vs count-matched vs 'tuned to sustain' rules in 3D and 4D","~20 calls","the dimension curve 0, 17, 0 is a property of the matching as much as of dimension"],
 ["3","explain why Life keeps the oscillators it plants: census at birth time, not at step 600","~15 calls","the census shows WHAT is left, not HOW HighLife loses it"],
 ["4","rerun the 2D long-game rate with the long-period detector (period ≤ 1000) on all 120","~5 calls","the old 79-of-120 'finished' figure used a detector that missed period 16"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange. The dog barks at our eight hidden made-up claims and stays quiet at the one that only looks made up.',
 '“The 41 unfinished games were never unfinished.” Looks like a provocation; it is measured: every one repeats with period 16 or 384, found by replay.','GEN replay + automata/long_period.json',RECS_HTML)
JS=r"""
const D=__D__, PG=__PG__, STAMP=__STAMP__;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const LIFE=[[3],[2,3]],HIGH=[[3,6],[2,3]],RL=[LIFE,HIGH,[[3,6,7,8],[3,4,6,7,8]],[[3,6,8],[2,4,5]]];
function scale(dg,n){const o=new Set();dg.forEach(k=>{const lo=(k-.5)*n/8,hi=(k+.5)*n/8;for(let m=0;m<=n;m++)if(m>=lo&&m<hi)o.add(m);});return [...o].sort((a,b)=>a-b);}
function run_kun(){const h1=fnv(JSON.stringify(D)),h2=fnv(PG.grid0);const ok=h1===STAMP.d&&h2===STAMP.g;
  $("o-kun").textContent="FINGERPRINTS (FNV-1a), stamped · recomputed\n  results "+STAMP.d+" · "+h1+"\n  replay grid "+STAMP.g+" · "+h2+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+"\n\nPROVENANCE\n  automata/census.py       Life vs HighLife, two empty quadrants: invasion + shape census\n  automata/dims.py         the tournament on 2-, 3-, 4-tori, rules matched by neighbour fraction\n  automata/evolve2.py      evolution under VARIETY and under PERSISTENCE\n  automata/finish_long.js  the 41 unfinished games to 50 000 steps\n  automata/long_period.js  the same 41, searched for periods up to 1000\n  automata/sweep.py        CI lamp ca-sweep\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){const m=n=>"Life B"+scale([3],n).join(",")+" / S"+scale([2,3],n).join(",");
  $("o-qian").textContent="THE LAW (unchanged): survive on the TOTAL live neighbours by your own S; birth only to a strict plurality, if your B allows; ties stay empty.\n\nMATCHED RULES (computed here): each digit k of an 8-neighbour rule becomes every count m with m/n in [(k-½)/8, (k+½)/8)\n  n=8:  "+m(8)+"   (= Life exactly)\n  n=26: "+m(26)+"\n  n=80: "+m(80)+"\n\nNEW MEANINGS OF WINNING\n  variety     = distinct shapes your cells form at the end (canonical, seam-joined)\n  persistence = your live cells summed over the run\n\nFENCES\n  · 'matched' is ONE choice of matching. The dimension curve belongs to it.  AMBER\n  · persistence reached its ceiling (6 games × 400 steps = 2400) for every champion: it could not rank  DEAD as an instrument\n  · the census looks at the board at step 600, not at the moment HighLife loses ground  AMBER\n  · boards: 144² · 28³ · 12⁴ (about 21 000 cells each), "+D.T+" steps, 48 games per dimension";report("qian","fences");}
function run_zhen(){const sd=parseInt($("zs").value)||0,N=64,rm=ruleTables([LIFE,HIGH,LIFE,LIFE]);const out=$("o-zhen");let G=caSeed(N,[1,2,0,0],mulberry(777+sd*13));const h=N/2;
  const inv=()=>{let a=0,b=0;for(let y=h;y<N;y++)for(let x=0;x<N;x++){const v=G[y*N+x];if(v===1)a++;else if(v===2)b++;}return[a,b];};let t=0,rows=["step   Life  HighLife   (cells in the two empty quadrants)"];
  (function chunk(){for(let k=0;k<50&&t<600;k++,t++)G=caStep(G,N,rm);const p=inv();rows.push(String(t).padStart(4)+"  "+String(p[0]).padStart(5)+"  "+String(p[1]).padStart(8));out.textContent="Life (top-left) vs HighLife (top-right), bottom half empty, 64², seed "+sd+"\n"+rows.join("\n");
    if(t<600)setTimeout(chunk,0);else{const p=inv();out.textContent+="\n→ at 600: "+(p[0]>p[1]?"LIFE holds more of the empty space":(p[1]>p[0]?"HIGHLIFE holds more":"even"))+"\n(offline, 120 games on 96²: Life "+D.inv.Life[12]+" vs HighLife "+D.inv.HighLife[12]+" cells; HighLife peaked at "+Math.max(...D.inv.HighLife)+" then receded)";report("zhen","invasion "+p.join(":"));}})();}
function run_xun(){const v=D.var,p=D.per;let o="DIED THIS TURN\n\n93 · '41 long games were still evolving at step 5000'\n  the period detector looked only up to 12. Replayed with a window of 1000: "+Object.entries(D.per_hist).map(([k,n])=>n+" games period "+k).join(", ")+".\n  The 50 000-step run found nothing because nothing was left to find: "+D.fin.finished_by_p12+" of "+D.fin.games+" 'finished'.  DEAD\n";
  o+="94 · persistence as a fitness\n  every lineage's champion scored "+p.map(x=>x.fitness_last).join(", ")+" of a possible 2400: it cannot tell rules apart.  DEAD as an instrument\n";
  o+="95 · 'gliders carry the invasion'\n  ships are "+D.comp.Life.ship+" of "+Object.values(D.comp.Life).reduce((a,b)=>a+b)+" Life shapes and "+D.comp.HighLife.ship+" of "+Object.values(D.comp.HighLife).reduce((a,b)=>a+b)+" HighLife shapes.  DEAD\n\nSURVIVED\n  · Life keeps what it invades; HighLife invades then recedes (peak "+Math.max(...D.inv.HighLife)+" → "+D.inv.HighLife[12]+")  LIT\n  · Life leaves "+(D.comp.Life.oscillator/D.comp.HighLife.oscillator).toFixed(1)+"× the oscillators and "+(D.comp.Life.still/D.comp.HighLife.still).toFixed(1)+"× the still lifes  LIT\n  · variety is not a stable prize: lineages went "+v.map(x=>x.fitness_first+"→"+x.fitness_last).join(", ")+"  LIT";
  $("o-xun").textContent=o;report("xun","3 dead");}
function run_gen(){const N=96,rm=ruleTables(RL);let G=Int8Array.from(PG.grid0,c=>+c);const h=x=>fnv(Array.prototype.join.call(x,""));const seen=new Map();let per=null,at=null;
  for(let t=0;t<=PG.found_at+5;t++){if(t>=PG.found_at-1000){const k=h(G);if(seen.has(k)){per=t-seen.get(k);at=t;break;}seen.set(k,t);}G=caStep(G,N,rm);}
  const okS=JSON.stringify(scale([3],8))==="[3]"&&JSON.stringify(scale([2,3],8))==="[2,3]"&&JSON.stringify(scale([3,6,7,8],8))==="[3,6,7,8]";
  $("o-gen").textContent="REPLAY: an 'unfinished' game (rules "+PG.perm.join(",")+", seed "+PG.seed+"), 96², played here from step 0\n  repeated state found at step "+at+", period "+per+"; the file says "+PG.period+"\n  → "+(per===PG.period?"IDENTICAL  LIT":"DIFFERENT  DEAD")+"\n  (the old detector looked for periods ≤ 12: it could not see this)\n\nEXACT: matched rules at n = 8 return Life, HighLife, Day&Night, Morley unchanged → "+(okS?"YES  LIT":"NO  DEAD");report("gen","period "+per);}
function run_dui(){const k=$("dt").value;let o="";
  if(k==="census"){o="shapes left in the two empty quadrants at step 600, 120 games\nclass        Life (shapes / cells)   HighLife (shapes / cells)\n";["still","oscillator","ship","active","dies"].forEach(c=>o+=c.padEnd(13)+(D.comp.Life[c]+" / "+D.cells.Life[c]).padEnd(24)+D.comp.HighLife[c]+" / "+D.cells.HighLife[c]+"\n");o+="\ninvasion (mean cells), every 50 steps\n  Life     "+D.inv.Life.join(" ")+"\n  HighLife "+D.inv.HighLife.join(" ");}
  if(k==="dimensions"){o="d  board   nbrs  games  sole  alive-hist      wins\n";for(const d in D.dims){const r=D.dims[d];o+=d+"  "+(r.N+"^"+d).padEnd(7)+String(r.neighbours).padEnd(6)+String(r.games).padEnd(7)+String(r.sole_survivor).padEnd(6)+JSON.stringify(r.alive_hist).padEnd(16)+JSON.stringify(r.wins)+"\n";}}
  if(k==="evolution"){o="VARIETY (start: Life)\n";D.var.forEach((x,i)=>o+="  lineage "+i+" → "+x.final+" · "+x.changes+" changes · fitness "+x.fitness_first+" → "+x.fitness_last+"\n");o+="PERSISTENCE (start: Life; ceiling 2400)\n";D.per.forEach((x,i)=>o+="  lineage "+i+" → "+x.final+" · "+x.changes+" changes · fitness "+x.fitness_first+" → "+x.fitness_last+"\n");}
  if(k==="periods"){o="the 41 'unfinished' games: rules order, seed, period found (window ≤ 1000)\n";D.lp.forEach(r=>o+=r[0].join("")+"  seed "+r[1]+"  period "+r[2]+"\n");o+="\n50 000-step run: control (step 5001 equals Python) "+D.fin.control_ok+"/"+D.fin.games+" · species alive "+JSON.stringify(D.fin.alive);}
  $("o-dui").textContent=o;report("dui",k);}
function run_li(){const ang=$("la").value/100;const dims=["2","3","4"],names=["Life","HighLife","DayNight","Morley"],col=[[224,180,70],[70,180,170],[160,110,230],[230,90,70]];
  const txt="games won of 48: "+dims.map(d=>d+"D "+names.map(n=>n[0]+D.dims[d].wins[n]).join(" ")).join(" · ")+" · sole survivors "+dims.map(d=>D.dims[d].sole_survivor).join(", ");$("o-li").textContent=txt;report("li","bars");
  const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#0a0806";g.fillRect(0,0,520,340);const P=(x,y,z)=>{x-=1.5;z-=1;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=300/(Z+8);return[260+X*s*1.1,215+Y*s*1.1,Z];};
  g.strokeStyle="rgba(150,135,120,.3)";for(let i=0;i<=4;i++){let a=P(i-.5,0,-.5),b=P(i-.5,0,2.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}for(let j=0;j<=3;j++){let a=P(-.5,0,j-.5),b=P(3.5,0,j-.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}
  const B=[];dims.forEach((d,j)=>names.forEach((n,i)=>B.push([i,j,D.dims[d].wins[n]/48*3,i])));B.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
  B.forEach(([i,j,hgt,c])=>{if(hgt<=0)return;const w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]];const top=F.map(([a,b])=>P(i+a,hgt,j+b)),bot=F.map(([a,b])=>P(i+a,0,j+b));
    [[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.55,.75,.6,.8][k];g.fillStyle="rgb("+col[c].map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
    g.fillStyle="rgb("+col[c].join(",")+")";g.beginPath();top.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();});
  g.fillStyle="#94877a";g.font="10px monospace";dims.forEach((d,j)=>{const q=P(-1,0,j);g.fillText(d+"D",q[0]-10,q[1]);});names.forEach((n,i)=>{const q=P(i,0,2.9);g.fillStyle="rgb("+col[i].join(",")+")";g.fillText(n,q[0]-14,q[1]+10);});g.fillStyle="#94877a";g.fillText("height = games won of 48 · matched rules",12,330);}
function run_kan(){const t0=performance.now();const N=64,rm=ruleTables([LIFE,HIGH,LIFE,LIFE]);let G=caSeed(N,[1,2,0,0],mulberry(5));for(let s=0;s<100;s++)G=caStep(G,N,rm);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE (receipts):\n  census, 120 games + shape classification: "+"__CS__"+" s\n  dimension sweep: 2D "+D.dims[2].seconds+" s · 3D "+D.dims[3].seconds+" s · 4D "+D.dims[4].seconds+" s\n  evolution, 2 fitnesses × 3 lineages × 60 generations: ran in the background\n  50 000-step run of 41 games: 530 s → found nothing (WASTE: the right instrument was a longer period window)\n  period replay of the same 41 to step ≤ 6000: about a minute\n\nTIMED NOW: 100 steps of a 64² game in this browser: "+f(ms,0)+" ms  LIT";report("kan",f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① MATCHING · sole survivors by dimension: 2D "+D.dims[2].sole_survivor+", 3D "+D.dims[3].sole_survivor+", 4D "+D.dims[4].sole_survivor+" of 48 — not monotone, and a different rule wins each dimension → RECOMMEND 2\n② FITNESS · persistence saturated; variety drifted down in 2 of 3 lineages → RECOMMEND 1\n③ MECHANISM · the census says what Life leaves behind, not how HighLife loses it → RECOMMEND 3";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: Life keeps the empty space it takes, as still lifes and oscillators; HighLife takes and loses it · the 41 'unfinished' games were periodic all along · under matched rules the winner changes with dimension\nOPEN: ①②③";return true;}
"""
JS=JS.replace("__CS__",str(C['seconds'])).replace("__D__",json.dumps(D,separators=(',',':'))).replace("__PG__",json.dumps(PG,separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({d:fnv(JSON.stringify(d.D)),g:fnv(d.g)}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps({'D':D,'g':PG['grid0']}),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev27-1218 · ocho · open space, dimension, two fitnesses, the long games</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev27-1218 · OCHO · v0+14 · 2026-12-18 · ground tone UMBER</h1>
<div class="sub">The second four follow-ups. (1) Evolution under two other meanings of winning: persistence could not rank anything; variety drifted. (2) A census of what each rule leaves in empty space: Life plants still lifes and oscillators and keeps them; HighLife's invasion recedes; gliders are not the story. (3) Dimension sweep under matched rules: sole survivors 0, 17, 0 of 48, a different winner in each dimension. (4) The 41 "unfinished" games: none finished by 50 000 steps, because all 41 were periodic (16 or 384) from before step 5000.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>Empty rooms:</b> we put Life and HighLife next to two empty rooms. Both teams walk in. Life builds little things that stay put (blocks, blinkers) and keeps the room. HighLife walks in and then slowly fades back out. That is why HighLife loses when there is space.<br>
<b>The games that "never ended":</b> we thought 41 games were still going. They weren't. They were stuck going round in a loop, like a song on repeat. Our loop-finder only listened for very short songs (12 steps or less). These songs were 16 and 384 steps long. Playing them to 50 000 steps found nothing new, because there was nothing new.<br>
<b>Bigger worlds:</b> on flat boards nobody wins everything. On 3D boards sometimes one team is left alone. On 4D boards never. And each size of world has a different champion. So "more directions = more lonely winners" is not true. It goes up and back down.<br>
<b>Different prizes:</b> "who lasts longest" was a bad prize: everybody lasted the whole game, so it could not pick a winner. "Who makes the most different shapes" kept changing its mind.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, shading, floor grid, trigram bars, index numerals. Load-bearing: every number in every box, the live invasion, the live period replay, the matched-rule computation, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}
{CA3}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev27-1218.html'),'w').write(html); print('rev27 written',len(html))
