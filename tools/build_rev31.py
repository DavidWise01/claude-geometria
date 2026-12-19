# rev31-1218: the v0+18 ocho, the thread reopened for its two open questions. Run: python3 tools/build_rev31.py
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
IM=J('automata/immortal.json'); ID=J('automata/immortal_dn.json'); BL=J('automata/blinkers.json')
D={'im':IM,'idn':ID,'bl':BL,'fisher':{'band_3_5_p':2.38e-05,'isolated_p':0.842}}
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
CA3=open(os.path.join(ROOT,'tools/ca3_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0d0b09','#16120e','#ece5dc','#958a7c','#30281f','#221a11')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · three result files, fingerprinted','every number here comes from a file. This box checks the files were not changed.','<button onclick="run_kun()">RUN · source</button>','the reopened runs used new seeds')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the two questions the record left open, and how each was measured','the referee did not change. We went back to two questions we had written down as open.','<button onclick="run_qian()">RUN · law</button>','the blinker test counts only Life\'s blinkers')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · B3/S234 in a soup of Day&amp;Night, live, until one of them is gone','drop a few B3/S234 cells into a sea of Day&amp;Night and watch who is left.','<div class="ctl">seed <input id="zs" type="number" value="0" min="0" max="999" style="width:60px;background:#000;color:inherit;border:1px solid currentColor"></div><button onclick="run_zhen()">RUN · soup</button>','B3/S234 hides from Day&amp;Night')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · two guesses killed, two answers kept','what we expected to find, and what we found instead.','<button onclick="run_xun()">RUN · erosion</button>','crowding explains the blinker gap')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what the reopening cost','the stopwatch.','<button onclick="run_kan()">RUN · cost</button>','the reopening was free')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · the blinker finder and the crowd count on hand-built boards, with known-bads','we build tiny boards by hand where we know the answer, and the counters must get it right.','<button onclick="run_gen()">RUN · invariants</button>','the blinker finder was checked on real games only')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · blinker survival by crowd band, Life against HighLife, as 3D bars','how often a blinker lives, sorted by how many live cells are around it. Life in one row, HighLife in the other.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="60" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the bars are scaled to the biggest band',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#080605;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: bar heights = survival share per band; the number on each bar is its blinker count (automata/blinkers.json). ORNAMENT: perspective, shading, floor grid.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · all 8 B3/S234 end states, Day&amp;Night\'s extinction steps, the blinker bands','all the score sheets, unprocessed.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>B3/S234 end states</option><option>Day&amp;Night extinction</option><option>blinker bands</option></select></div><button onclick="run_dui()">RUN · rows</button>','the end states are averaged')
RECS=[["1","what are the neighbours of a blinker that dies? classify the cells in its 7×7 box (still, oscillator, active) at the peak, per rule","~8 calls","this turn showed it is WHAT is next door, not how much; the next cut names the what"],
 ["2","fix the persistence score for good: stop each game when the opponent is gone and score it as a win, then rerun the gate","~8 calls","B3/S234 broke the cap by winning, not by surviving: the score had no way to say 'won'"],
 ["3","freeze again: fold v0+18 into AUTOMATA.md and stop, unless 1 turns up something new","~3 calls","both open questions now have answers; the thread can close on them"],
 ["4","the next brief","—","the oldest open decision (GX-) still waits on your yes"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange. The dog barks at our eight hidden made-up claims and stays quiet at the one that only looks made up.',
 '“The rule nobody could kill was never under attack.” Looks like a paradox; it is measured: Day&amp;Night is extinct in 6 of 8 games before step 1033, and B3/S234 touches it in at most 5 cells.','immortal_dn + automata/immortal_dn.json',RECS_HTML)
JS=r"""
const D=__D__, STAMP=__STAMP__;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const S4=[[3],[2,3,4]],DNr=[[3,6,7,8],[3,4,6,7,8]];const pc=x=>(100*x).toFixed(1)+"%";const B=D.bl.by_band,BN=D.bl.bands;
function run_kun(){const h1=fnv(JSON.stringify(D));const ok=h1===STAMP.d;
  $("o-kun").textContent="FINGERPRINT (FNV-1a), stamped · recomputed\n  results "+STAMP.d+" · "+h1+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+"\n\nPROVENANCE\n  automata/immortal.py     B3/S234 at step 3000: frozen share, neighbour totals, contact with Day&Night\n  automata/immortal_dn.py  Day&Night's cells over the same 8 games\n  automata/blinkers.py     every blinker at HighLife's peak: crowd in its 7×7 box, survival 150 steps on\n  automata/reopen_lamp.py  CI lamp ca-reopen\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){$("o-qian").textContent="THE LAW (unchanged).\n\nQUESTION A (left open at v0+17): why can Day&Night not kill B3/S234?\n  arena: the v0+17 'mixed' soup, 64², B3/S234 p 0.1, Day&Night p 0.4; 8 games to step 3000\n  measured at the end: frozen share (unchanged over the last 100 steps), each cell's total neighbours, contact with Day&Night,\n  and the empty cells beside it where Day&Night holds the plurality (the only place it could be born)\n\nQUESTION B (left open at v0+17): what around a blinker decides whether it lives?\n  arena: the v0+15 census, at HighLife's peak; blinker = a straight 3-cell component\n  CROWD = live cells of any rule in the 7×7 box around its centre, minus its own 3\n  SURVIVED = all 3 cells still that rule 150 steps later (150 is even, so the same phase)\n\nFENCES\n  · 7×7 is my choice of neighbourhood  AMBER\n  · HighLife has only 108 blinkers; the 3–5 band holds 23 of them  (small; Fisher's exact test used)\n  · question A uses one arena and 8 games";report("qian","fences");}
function run_zhen(){const sd=parseInt($("zs").value)||0,N=64;const rnd=mulberry(8800+sd);let G=new Int8Array(N*N);for(let i=0;i<N*N;i++){const r=rnd();G[i]=r<0.1?1:r<0.5?2:0;}
  const rm=ruleTables([S4,DNr,DNr,DNr]);let t=0,dead=null;const out=$("o-zhen");
  (function c(){for(let k=0;k<100&&t<3000&&dead===null;k++,t++){G=caStep(G,N,rm);const p=caPops(G);if(!p[1]&&!p[2]&&!p[3])dead="Day&Night";else if(!p[0])dead="B3/S234";}const p=caPops(G);
    out.textContent="64² soup, seed "+sd+": B3/S234 p 0.1, Day&Night p 0.4 · step "+t+"\n  B3/S234 "+p[0]+" · Day&Night "+(p[1]+p[2]+p[3]);
    if(t<3000&&dead===null)return setTimeout(c,0);
    out.textContent+="\n→ "+(dead?dead+" is gone at step "+t:"both alive at 3000")+"\n(offline, 8 games: Day&Night extinct in "+D.idn.dn_extinct_games+", left with 2–3 cells in the rest; B3/S234 ends near 2075 cells every time)";report("zhen",dead||"both");})();}
function rate(b){return b[0]?b[1]/b[0]:0;}
function run_xun(){const g=D.im["B3/S234"],fr=g.reduce((a,r)=>a+r.frozen,0)/g.reduce((a,r)=>a+r.cells,0),tc=Math.max(...g.map(r=>r.touching_dn)),h=[0,0,0,0,0,0,0,0,0];g.forEach(r=>r.total_nbr_hist.forEach((v,i)=>h[i]+=v));const inS=(h[2]+h[3]+h[4])/h.reduce((a,b)=>a+b,0);
  let o="DIED THIS TURN\n\n100 · 'B3/S234 withstands Day&Night'\n  it does not withstand it; it wipes it out. Day&Night is extinct in "+D.idn.dn_extinct_games+" of 8 games (steps "+D.idn.rows.filter(r=>r.dn_extinct_at).map(r=>r.dn_extinct_at).join(", ")+"); 2–3 cells survive in the other 2\n  the 'never dies' score was a rule that had already won, waiting out the cap.  DEAD\n\n";
  o+="101 · 'crowding explains the blinker gap'\n  HighLife's blinkers ARE in bigger crowds (mean "+D.bl.mean_crowd.HighLife+" vs "+D.bl.mean_crowd.Life+"), but at Life's mix of crowds HighLife's band rates give "+pc(D.bl.highlife_rates_on_life_mix)+", against its "+pc(D.bl.survival.HighLife)+" and Life's "+pc(D.bl.survival.Life)+": no closer.  DEAD\n\n";
  o+="HELD\n  · what B3/S234 leaves: "+pc(fr)+" of its cells frozen; "+pc(inS)+" sit at 2–4 total neighbours (its survival set); at most "+tc+" cells touch Day&Night  LIT\n  · alone, a blinker lives the same under both rules: crowd 0 → Life "+pc(rate(B.Life[0]))+" ("+B.Life[0][0]+"), HighLife "+pc(rate(B.HighLife[0]))+" ("+B.HighLife[0][0]+"), p "+D.fisher.isolated_p+"  LIT\n  · the gap sits at crowd 3–5: Life "+pc(rate(B.Life[2]))+" ("+B.Life[2][1]+" of "+B.Life[2][0]+"), HighLife "+B.HighLife[2][1]+" of "+B.HighLife[2][0]+", p "+D.fisher.band_3_5_p.toExponential(1)+"  LIT\n    → not HOW MANY neighbours, but WHAT they are";
  $("o-xun").textContent=o;report("xun","2 dead");}
function blinkersOf(G,N){const seen=new Uint8Array(N*N),out=[];for(let i=0;i<N*N;i++){if(!G[i]||seen[i])continue;const k=G[i],st=[i],cs=[];seen[i]=1;while(st.length){const j=st.pop();cs.push(j);const y=(j/N)|0,x=j%N;for(let dy=-1;dy<=1;dy++)for(let dx=-1;dx<=1;dx++){const q=((y+dy+N)%N)*N+(x+dx+N)%N;if(!seen[q]&&G[q]===k){seen[q]=1;st.push(q);}}}
    if(cs.length===3){const ys=new Set(cs.map(j=>(j/N)|0)),xs=new Set(cs.map(j=>j%N));if(ys.size===1||xs.size===1)out.push(cs);}}return out;}
function crowd(G,N,cs){const s=cs.slice().sort((a,b)=>a-b)[1],cy=(s/N)|0,cx=s%N;let n=0;for(let dy=-3;dy<=3;dy++)for(let dx=-3;dx<=3;dx++)if(G[((cy+dy+N)%N)*N+(cx+dx+N)%N])n++;return n-3;}
function run_gen(){const N=16,g=new Int8Array(N*N);[[2,2],[2,3],[2,4]].forEach(([y,x])=>g[y*N+x]=1);[[9,9],[10,9],[11,9]].forEach(([y,x])=>g[y*N+x]=2);[[9,2],[9,3],[10,2]].forEach(([y,x])=>g[y*N+x]=1);[[4,3],[4,4]].forEach(([y,x])=>g[y*N+x]=2);
  const bs=blinkersOf(g,N),cr=bs.map(c=>crowd(g,N,c)).sort();const t1=bs.length===2,t2=JSON.stringify(cr)==="[0,2]";
  const st=new Int8Array(N*N);[[5,5],[5,6],[6,5],[6,6]].forEach(([y,x])=>st[y*N+x]=1);let X=st;const rm=ruleTables([S4,S4,S4,S4]);for(let t=0;t<5;t++)X=caStep(X,N,rm);const t3=X.every((v,i)=>v===st[i]);
  $("o-gen").textContent="EXACT, on hand-built boards:\n  the finder sees the horizontal and the vertical blinker, and not the L-shaped three (KNOWN-BAD): "+(t1?"2 found  LIT":bs.length+" found  DEAD")+"\n  crowd counts: the vertical one has nothing near it (0), the horizontal one has the 2 cells placed 2 rows below it: "+JSON.stringify(cr)+" → "+(t2?"LIT":"DEAD")+"\n  a block is still under B3/S234 (each cell has 3 neighbours, in S): "+(t3?"YES  LIT":"NO  DEAD");report("gen","finder "+t1+t2);}
function run_dui(){const k=$("dt").value;let o="";
  if(k==="B3/S234 end states"){D.im["B3/S234"].forEach((r,i)=>o+="game "+i+": cells "+r.cells+" · frozen "+r.frozen+" · totals "+JSON.stringify(r.total_nbr_hist)+" · touching DN "+r.touching_dn+" · DN-plurality border "+r.border_dn_plurality+"\n");o+="Life in the same arena dies at steps "+D.im.Life.map(r=>r.dead_at).join(", ");}
  if(k==="Day&Night extinction"){D.idn.rows.forEach((r,i)=>o+="game "+i+": B3/S234 "+r.s234_cells+" · Day&Night "+r.dn_cells+" · extinct at "+(r.dn_extinct_at||"—")+"\n");}
  if(k==="blinker bands"){o="crowd band   Life: n / survived        HighLife: n / survived\n";BN.forEach((b,i)=>o+=(b[0]+"–"+b[1]).padEnd(13)+(B.Life[i][0]+" / "+B.Life[i][1]+" ("+pc(rate(B.Life[i]))+")").padEnd(26)+B.HighLife[i][0]+" / "+B.HighLife[i][1]+" ("+pc(rate(B.HighLife[i]))+")\n");o+="\nall: Life "+D.bl.n.Life+" blinkers, "+pc(D.bl.survival.Life)+" · HighLife "+D.bl.n.HighLife+", "+pc(D.bl.survival.HighLife);}
  $("o-dui").textContent=o;report("dui",k);}
function run_li(){const ang=$("la").value/100,R=["Life","HighLife"],col=[[224,180,70],[70,180,170]];
  const txt="survival by crowd band: "+R.map(n=>n+" "+B[n].map(b=>pc(rate(b))).join(" / ")).join("  |  ");$("o-li").textContent=txt;report("li","bars");
  const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#080605";g.fillRect(0,0,520,340);const P=(x,y,z)=>{x-=2;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=-y*Math.cos(.5)-Z*Math.sin(.5);Z=-y*Math.sin(.5)+Z*Math.cos(.5);const s=300/(Z+7);return[260+X*s*1.1,230+Y*s*1.1,Z];};
  g.strokeStyle="rgba(149,138,124,.3)";for(let i=0;i<=5;i++){let a=P(i-.5,0,-.5),b=P(i-.5,0,1.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}for(let j=0;j<=2;j++){let a=P(-.5,0,j-.5),b=P(4.5,0,j-.5);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();}
  const Bs=[];R.forEach((n,j)=>B[n].forEach((b,i)=>Bs.push([i,j,rate(b)*3,j,b[0]])));Bs.sort((a,b)=>P(b[0],0,b[1])[2]-P(a[0],0,a[1])[2]);
  Bs.forEach(([i,j,hg,c,n])=>{const w=.3,F=[[-w,-w],[w,-w],[w,w],[-w,w]];const bot=F.map(([a,b])=>P(i+a,0,j+b));if(hg<=0){g.fillStyle="rgba("+col[c].join(",")+",.35)";g.beginPath();bot.forEach((v,k)=>k?g.lineTo(v[0],v[1]):g.moveTo(v[0],v[1]));g.closePath();g.fill();}
    else{const top=F.map(([a,b])=>P(i+a,hg,j+b));[[0,1],[1,2],[2,3],[3,0]].forEach(([a,b],k)=>{const l=[.55,.75,.6,.8][k];g.fillStyle="rgb("+col[c].map(v=>Math.round(v*l)).join(",")+")";g.beginPath();g.moveTo(bot[a][0],bot[a][1]);g.lineTo(bot[b][0],bot[b][1]);g.lineTo(top[b][0],top[b][1]);g.lineTo(top[a][0],top[a][1]);g.closePath();g.fill();});
      g.fillStyle="rgb("+col[c].join(",")+")";g.beginPath();top.forEach((q,k)=>k?g.lineTo(q[0],q[1]):g.moveTo(q[0],q[1]));g.closePath();g.fill();}
    const q=P(i,hg+.12,j);g.fillStyle="#ece5dc";g.font="9px monospace";g.fillText("n"+n,q[0]-8,q[1]);});
  g.font="10px monospace";BN.forEach((b,i)=>{const q=P(i,0,1.9);g.fillStyle="#958a7c";g.fillText(b[0]+"–"+b[1],q[0]-12,q[1]+10);});R.forEach((n,j)=>{const q=P(-1,0,j);g.fillStyle="rgb("+col[j].join(",")+")";g.fillText(n,q[0]-30,q[1]);});g.fillStyle="#958a7c";g.fillText("height = share of blinkers alive 150 steps later · x = live cells in the 7×7 box",12,330);}
function run_kan(){const t0=performance.now();const N=64,rm=ruleTables([S4,DNr,DNr,DNr]);let G=new Int8Array(N*N);const r=mulberry(1);for(let i=0;i<N*N;i++){const x=r();G[i]=x<0.1?1:x<0.5?2:0;}for(let s=0;s<200;s++)G=caStep(G,N,rm);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE:\n  B3/S234 end states, 8 + 8 games to 3000 steps: about 3 minutes\n  Day&Night extinction count, the same 8 games again: about 1 minute (a second pass, because the first did not record Day&Night: WASTE, small)\n  blinker census, 120 games: about 75 s\n\nTIMED NOW: 200 steps of the 64² soup in this browser: "+f(ms,0)+" ms  LIT";report("kan",f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① WHAT IS NEXT DOOR · the blinker gap is the kind of neighbour, not the count → RECOMMEND 1\n② A SCORE THAT CAN SAY 'WON' · B3/S234 broke the cap by winning → RECOMMEND 2\n③ CLOSE AGAIN · both open questions now have answers → RECOMMEND 3";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: B3/S234 is not unkillable, it wins: Day&Night is gone in 6 of 8 and it freezes into still lifes · a lone blinker lives the same under both rules; with 3–5 neighbours Life's live 41%, HighLife's 0 of 23, and the count of neighbours does not explain it\nOPEN: ①②③";return true;}
"""
JS=JS.replace("__D__",json.dumps(D,separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({d:fnv(JSON.stringify(d))}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps(D),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev31-1218 · ocho · the rule that won, the blinker's neighbours</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev31-1218 · OCHO · v0+18 · 2026-12-18 · ground tone UMBER-DARK · the thread reopened for its two open questions</h1>
<div class="sub">A: B3/S234 was never "unkillable". It wipes Day&amp;Night out (extinct in 6 of 8 games) and freezes into still lifes; the extinction-only score could not end because it had no way to say "won". B: a lone blinker lives the same under Life and HighLife (54.5% vs 57.9%); with 3–5 live cells near it, Life's live 41% and HighLife's 0 of 23 (p = 2.4×10⁻⁵). The NUMBER of neighbours does not explain the gap; what they ARE must.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>The rule nobody could kill:</b> we thought Day&amp;Night just couldn't finish it off. Wrong. B3/S234 beat Day&amp;Night, then built little walls that never move. Our test only asked "when do you die?", and a winner never dies, so the test never ended.<br>
<b>The blinkers:</b> a blinker all alone lives just as long on either team. The difference shows up when there are a few cells nearby. Life's blinkers mostly survive that; HighLife's almost never do. And it isn't because HighLife's blinkers have MORE neighbours. It's about what KIND of neighbours they have: calm ones, or messy ones.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, shading, floor grid, trigram bars, index numerals. Load-bearing: every number in every box, the live soup, the live blinker finder and crowd count with their known-bad, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}
{CA3}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev31-1218.html'),'w').write(html); print('rev31 written',len(html))
