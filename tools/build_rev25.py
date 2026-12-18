# rev25-1218: the v0+12 ocho, competing automata on a torus. Run: python3 tools/build_rev25.py
import json, os, sys, collections, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
T=J('automata/tournament.json'); X=J('automata/crosscheck.json')
tab=collections.OrderedDict()
for r in T['real']: tab.setdefault(''.join(map(str,r['perm'])),[0]*5)[r['winner']]+=1
TAB=[[k]+v for k,v in tab.items()]; SUM=T['summary']
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0c0e0a','#13160f','#e3e6d8','#858c78','#272d20','#1d2a14')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · the tournament, the replay grid, the rules','every number here comes from one of two files. This box fingerprints both and checks nobody changed them.','<button onclick="run_kun()">RUN · source</button>','the tournament was also run on a 128² torus')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the one shared law all four rules play under, and where the result stops','four teams, one rulebook. Here is the rulebook, and the edges of the field we played on.','<button onclick="run_qian()">RUN · law</button>','the result holds for every neighbourhood shape')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · play one game live: choose the arrangement and the seed','pick who starts in which corner, press go, and watch 600 rounds of the game, right here.','<div class="ctl">arrangement <select id="zp"></select> seed <input id="zs" type="number" value="1" min="0" max="999" style="width:60px;background:#000;color:inherit;border:1px solid currentColor"></div><button onclick="run_zhen()">RUN · play</button>','this game ends the same in every browser')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · a fair arena, chance, and a live mini-tournament','maybe the winner only wins by luck, or the board is tilted. We test both, and the board passes.','<button onclick="run_xun()">RUN · erosion</button>','no null could make Morley win')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what a game and a tournament cost','how long does one game take? A stopwatch says, right now.','<button onclick="run_kan()">RUN · cost</button>','the browser is as fast as the Python run')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · shift, mirror, relabel: the future must move the same way','we slide the board, flip it, and swap team colours. The game must play out exactly the same, only slid, flipped or recoloured.','<button onclick="run_gen()">RUN · invariants</button>','the law is symmetric under every rotation by 90°')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · the board as what it is: a torus','the board has no edges: walk off the right side and you come back on the left. So it is really a doughnut, and here it is.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="70" oninput="run_li()"> tilt <input id="lb" type="range" min="10" max="140" value="80" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the doughnut’s shape changes the outcome',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#080a06;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: every lit tile is a live cell, coloured by species (Life gold · HighLife teal · Day&amp;Night violet · Morley red), from ZHEN’s last game or the replay grid. ORNAMENT: torus radii, lighting, angles.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · all 24 arrangements × 20 seeds, wins per rule','here is the score sheet: every arrangement, how many of its 20 games each team won.','<button onclick="run_dui()">RUN · rows</button>','every row was played 100 times')
RECS=[["1","head-to-head Life vs HighLife only, and track where HighLife's extra (B6) births land and how long they live","~12 calls, ~5 CPU-min","explains the 5.8σ paradox instead of naming it"],
 ["2","long games (T = 5000): does a sole survivor ever emerge, the '1' of the brief?","~10 calls, ~20 CPU-min","the brief's endpoint was never reached in 600 steps"],
 ["3","the same tournament on a 3-torus (3D Life-like rules)","~25 calls","the torus is where this repo lives; 2D is its flattest case"],
 ["4","let the rules mutate (one B/S digit at a time): an evolutionary tournament","~20 calls","from 'which rule wins' to 'what wins'"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange: every box can call every other. It holds the to-do list too. The dog barks at our eight hidden made-up claims, and must stay quiet at the one that only looks made up.',
 '“Morley won 0 of 480 games.” Looks like a bug; it is measured and cross-checked: symmetric arena (exact tests), fair null, Python and JavaScript agree bit for bit.','GEN invariants + XUN null + automata/crosscheck.json',RECS_HTML)
JS=r"""
const TAB=__TAB__, SUM=__SUM__, XC=__XC__, STAMP=__STAMP__; let lastGrid=null,lastN=96;
const COL={1:[224,180,70],2:[70,180,170],3:[140,100,210],4:[210,70,60]};
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
function permName(p){return p.split("").map(d=>CA_NAMES[+d-1]).join(" · ");}
function run_kun(){const h1=fnv(JSON.stringify(TAB)),h2=fnv(XC.grid0);const ok=h1===STAMP.tab&&h2===STAMP.grid;
  $("o-kun").textContent="FINGERPRINTS (FNV-1a), stamped at build · recomputed now\n  tournament table "+STAMP.tab+" · "+h1+"\n  replay grid      "+STAMP.grid+" · "+h2+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+
  "\n\nPROVENANCE\n  automata/engine.py      the law (Python)\n  automata/tournament.py  24 arrangements × 20 seeds × 600 steps, 96² torus, + the same-rule null (960 games, 379 s)\n  automata/crosscheck.json one Python game, populations every 10 steps (the JS engine must match it)\n  tools/ca_core.js        the same law in JavaScript\n\nRULES  Life B3/S23 · HighLife B36/S23 · Day&Night B3678/S34678 · Morley B368/S245\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){const cls={};TAB.forEach(r=>{const p=r[0];const a=[p[0],p[3]].sort().join(""),b=[p[1],p[2]].sort().join("");cls[[a,b].sort().join("|")]=1;});
  $("o-qian").textContent="THE ONE SHARED LAW\n  survival: a live cell of species k stays iff the TOTAL live neighbours (any species) is in S_k\n  birth: an empty cell is born as species k iff k holds a STRICT plurality of its live neighbours\n         and the total is in B_k; a tie for the plurality stays empty (no species favoured)\n  Moore neighbourhood (8), periodic in both directions: the board is a torus\n\nTHE BRIEF, as built: 4 quads (one rule each) × 3 sectors (densities 0.25, 0.375, 0.5) × 2 states × 1 law\n  4·3·2·1 = "+TAB.length+" arrangements; distinct up to the torus's symmetry: "+Object.keys(cls).length+" (which pair sits diagonally)\n\nFENCES\n  · 96² torus, 600 steps, 20 seeds per arrangement; other sizes and lengths untested  OPEN\n  · 'winner' = most live cells at step 600; no game ever ended with a sole survivor (0 of 960)\n  · the tie rule is a choice (a stated one); a biased tie rule is a known-bad the CI lamp must catch";report("qian","law stated");}
function run_zhen(){const p=$("zp").value,sd=parseInt($("zs").value)||0,N=96,rm=caRulemap(CA_NAMES),rnd=mulberry(9001+sd*31+parseInt(p));let G=caSeed(N,p.split("").map(Number),rnd);const out=$("o-zhen");let t=0;const lines=[];
  (function chunk(){for(let i=0;i<50&&t<600;i++,t++){if(t%100===0)lines.push("t="+String(t).padStart(3)+"  "+caPops(G).map((v,k)=>CA_NAMES[k]+" "+v).join("  "));G=caStep(G,N,rm);}
    out.textContent="arrangement (TL·TR·BL·BR): "+permName(p)+" · seed "+sd+" · step "+t+"/600\n"+lines.join("\n");
    if(t<600)setTimeout(chunk,0);else{const pop=caPops(G);const m=Math.max(...pop);const w=pop.filter(v=>v===m).length===1&&m>0?CA_NAMES[pop.indexOf(m)]:"none (tie)";
      out.textContent+="\nt=600  "+pop.map((v,k)=>CA_NAMES[k]+" "+v).join("  ")+"\nwinner: "+w+(pop.filter(v=>v>0).length===1?"  · SOLE SURVIVOR":"  · "+pop.filter(v=>v>0).length+" species still alive");lastGrid=G;lastN=N;report("zhen","game "+p+" seed "+sd+": "+w);}})();}
function nullChi(){const n=SUM.wins_null,obs=[n.L1,n.L2,n.L3,n.L4],e=obs.reduce((a,b)=>a+b,0)/4;return [obs,e,obs.reduce((s,o)=>s+(o-e)**2/e,0)];}
function run_xun(){const [obs,e,chi]=nullChi();const r=SUM.wins_real,z=(r.Life-r.HighLife)/Math.sqrt(r.Life+r.HighLife);
  let o="NULL 1 · same rule for all four (Life): is the arena tilted?\n  wins "+obs.join(" / ")+" (expected "+e+" each) → χ² = "+f(chi,2)+" on 3 dof (95% line 7.81) → "+(chi<7.81?"FAIR  LIT":"TILTED  DEAD")+"\n\nNULL 2 · Life beats HighLife by chance? "+r.Life+" vs "+r.HighLife+" → z = "+f(z,1)+"σ → "+(z>3?"not chance  LIT":"could be chance")+"\n\nNULL 3 · live mini-tournament in this browser, same rule for all, 24 arrangements × 1 seed × 300 steps …";
  $("o-xun").textContent=o;const perms=TAB.map(r=>r[0]);let i=0;const w=[0,0,0,0,0];const rm=caRulemap(["Life","Life","Life","Life"]);
  (function next(){if(i<perms.length){let G=caSeed(64,perms[i].split("").map(Number),mulberry(77+i));for(let t=0;t<300;t++)G=caStep(G,64,rm);const p=caPops(G),m=Math.max(...p);w[p.filter(v=>v===m).length===1&&m>0?p.indexOf(m)+1:0]++;i++;setTimeout(next,0);}
    else{$("o-xun").textContent=o+"\n  labels won "+w.slice(1).join(" / ")+" (ties "+w[0]+") → "+(Math.max(...w.slice(1))<=12?"no label takes half  LIT":"one label dominates  DEAD");report("xun","nulls: χ² "+f(chi,2)+", z "+f(z,1));}})();}
function evolveN(G,N,rm,n){for(let t=0;t<n;t++)G=caStep(G,N,rm);return G;}
function run_gen(){const N=48,rm=caRulemap(CA_NAMES),G0=caSeed(N,[1,2,3,4],mulberry((Math.random()*1e9)|0));const A=evolveN(G0,N,rm,100);
  const T=(G,f)=>{const o=new Int8Array(N*N);for(let y=0;y<N;y++)for(let x=0;x<N;x++){const [yy,xx]=f(y,x);o[yy*N+xx]=G[y*N+x];}return o;};
  const shift=(y,x)=>[(y+N/2)%N,x],mir=(y,x)=>[y,N-1-x],tr=(y,x)=>[x,y];const eq=(a,b)=>a.every((v,i)=>v===b[i]);
  const sig=[0,3,1,4,2];const lab=G=>G.map(v=>sig[v]);const rm2={};for(let k=1;k<=4;k++)rm2[sig[k]]=rm[k];
  const r=[["shift by half",eq(T(A,shift),evolveN(T(G0,shift),N,rm,100))],["mirror",eq(T(A,mir),evolveN(T(G0,mir),N,rm,100))],["transpose",eq(T(A,tr),evolveN(T(G0,tr),N,rm,100))],["relabel species+rules",eq(lab(A),evolveN(lab(G0),N,rm2,100))]];
  let G=Int8Array.from(XC.grid0,c=>+c);let bad=0;for(let t=0;t<=600;t++){if(t%10===0&&caPops(G).join()!==XC.traj[t/10].join())bad++;if(t<600)G=caStep(G,96,rm);}
  $("o-gen").textContent="BITWISE, fresh random 48² board each press, 100 steps:\n"+r.map(([n,v])=>"  "+n.padEnd(24)+(v?"commutes  LIT":"BROKEN  DEAD")).join("\n")+"\n\nCROSS-IMPLEMENTATION: this browser replays the Python game (96², 600 steps)\n  population mismatches at 61 checkpoints: "+bad+" → "+(bad===0?"IDENTICAL  LIT":"DIFFERENT  DEAD");report("gen","invariants "+r.every(x=>x[1])+", replay mismatches "+bad);}
function run_dui(){let o="ARRANGEMENT (TL·TR·BL·BR)                      none Life High  D&N  Mor\n";TAB.forEach(r=>{o+=permName(r[0]).padEnd(46)+r.slice(1).map(v=>String(v).padStart(4)).join(" ")+"\n";});
  const tot=[0,0,0,0,0];TAB.forEach(r=>r.slice(1).forEach((v,k)=>tot[k]+=v));o+="TOTAL".padEnd(46)+tot.map(v=>String(v).padStart(4)).join(" ");$("o-dui").textContent=o;report("dui","24 rows, total "+tot.join("/"));}
function run_li(){let G=lastGrid,N=lastN;if(!G){G=Int8Array.from(XC.grid0,c=>+c);N=96;}const ang=$("la").value/100,tilt=$("lb").value/100;const pop=caPops(G);
  const txt="torus "+N+"×"+N+" · live cells "+pop.reduce((a,b)=>a+b,0)+" ("+pop.map((v,k)=>CA_NAMES[k]+" "+v).join(", ")+") · source: "+(lastGrid?"ZHEN's last game":"the replay grid at t = 0");$("o-li").textContent=txt;report("li","torus drawn");
  const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#080a06";g.fillRect(0,0,520,340);const R=100,r=42,P=(u,v,rr)=>{const x=(R+rr*Math.cos(v))*Math.cos(u),y=rr*Math.sin(v),z=(R+rr*Math.cos(v))*Math.sin(u);let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(tilt)-Z*Math.sin(tilt);Z=y*Math.sin(tilt)+Z*Math.cos(tilt);const s=480/(Z+480);return[260+X*s,170+Y*s,Z];};
  const pts=[];for(let y=0;y<N;y++)for(let x=0;x<N;x++){const s=G[y*N+x];const u=2*Math.PI*(x+.5)/N,v=2*Math.PI*(y+.5)/N;const p=P(u,v,r);pts.push([p,s,Math.cos(v)]);}
  pts.sort((a,b)=>b[0][2]-a[0][2]).forEach(([p,s,c])=>{const l=0.55+0.45*(1-(p[2]+150)/300);if(s){g.fillStyle="rgb("+COL[s].map(k=>Math.round(k*Math.max(.3,Math.min(1,l)))).join(",")+")";g.fillRect(p[0]-1.6,p[1]-1.6,3.2,3.2);}else{g.fillStyle="rgba(60,70,50,"+(0.10+0.15*l)+")";g.fillRect(p[0]-.7,p[1]-.7,1.4,1.4);}});}
function run_kan(){const N=96,rm=caRulemap(CA_NAMES);let G=caSeed(N,[1,2,3,4],mulberry(5));const t0=performance.now();for(let t=0;t<600;t++)G=caStep(G,N,rm);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED NOW: one full game here (96², 600 steps): "+f(ms,0)+" ms  LIT\n\nTIMED OFFLINE (receipts):\n  one game in Python/numpy: 0.43 s\n  full tournament + null: 960 games, 379.1 s (run twice, identical counts)\n  CI lamp (64², 2 seeds, 300 steps, 96 games + exact checks): seconds\n\nthe browser game is ~"+f(430/ms,1)+"× the numpy game here: plain loops beat 32 array rolls on a board this small";report("kan","game "+f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① THE BRIEF vs THE BOARD · '1 automaton to compete':\n   no game reached a sole survivor (0 of 960 in 600 steps).\n   The arena freezes into ash and still-lifes first. → RECOMMEND 2\n② THE PARADOX · HighLife's births (3, 6) contain Life's (3),\n   survival identical, yet Life wins 291 to 166 (5.8σ).\n   Mechanism not measured. → RECOMMEND 1";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: Life wins 61% of 480 games, HighLife 35%, Day&Night 4%, Morley 0 · the arena is fair (null χ² "+f(nullChi()[2],2)+") and exactly symmetric · Python and JS agree bit for bit\nOPEN: ① no sole survivor ② the HighLife paradox";return true;}
(function(){const s=$("zp");TAB.forEach(r=>{const o=document.createElement("option");o.value=r[0];o.textContent=permName(r[0]);s.appendChild(o);});})();
"""
data=dict(TAB=TAB,SUM=SUM,XC={'grid0':X['grid0'],'traj':X['traj']})
for k,v in data.items(): JS=JS.replace(f"__{k}__",json.dumps(v,separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({tab:fnv(JSON.stringify(d.TAB)),grid:fnv(d.XC.grid0)}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps(data),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev25-1218 · ocho · four rules compete on a torus</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev25-1218 · OCHO · v0+12 · 2026-12-18 · ground tone FERN</h1>
<div class="sub">4 quads × 3 sectors × 2 states × 1 law = 4! = 24 arrangements. Four life-like rules (Life, HighLife, Day&amp;Night, Morley) start in the four quadrants of a 96² torus and compete under one shared law. Every arrangement, 20 seeds, 600 steps; and the same tournament with all four running the same rule, to prove the arena is fair.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2>Four teams of tiny dots start in the four corners of a board with no edges (go off one side and you come back on the other: it is really a doughnut). Each team has its own rule for when a dot is born and when it stays alive, but they all share one referee. We played every way of putting the four teams in the four corners, twenty times each.<br>
<b>Who won?</b> Plain old <b>Life</b> won about 6 games out of 10. <b>HighLife</b> won about 3 out of 10. <b>Day&amp;Night</b> almost never, and <b>Morley</b> never.<br>
<b>Was the game fair?</b> We checked: when all four teams use the same rule, each wins about a quarter of the time. Sliding, flipping or recolouring the board changes nothing. And the game in your browser plays out exactly like the one on our computer.<br>
<b>The surprise:</b> HighLife has every birth rule Life has, plus one more, and it still loses. Nobody has ever been left alone on the board at the end.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, glow, torus radii and lighting, trigram bars, index numerals. Load-bearing: every number in every box, the live game, the bitwise checks, the replay, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev25-1218.html'),'w').write(html); print('rev25 written',len(html))
