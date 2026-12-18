# rev26-1218: the v0+13 ocho, the four follow-ups. Run: python3 tools/build_rev26.py
import json, os, sys, subprocess
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
D={'duel':J('automata/duel.json'),'third':J('automata/third_party.json'),'long':J('automata/long_games.json')['summary'],
   'mut':J('automata/mutants.json')['local'],'lin':[[h[0]]+[x for i,x in enumerate(h[1:],1) if x!=h[i-1]] for h in J('automata/mutants.json')['lineages']],
   't1':J('automata/torus3d_set1.json'),'t2':J('automata/torus3d_set2.json')}
X3=J('automata/crosscheck3d.json')
CA=open(os.path.join(ROOT,'tools/ca_core.js')).read().split("if(typeof module!=='undefined')")[0]
CA3=open(os.path.join(ROOT,'tools/ca3_core.js')).read().split("if(typeof module!=='undefined')")[0]
G=css('#0b0d10','#12151a','#dde3ea','#7f8996','#232a33','#14202e')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · seven result files and one 3D replay, fingerprinted','every table on this page comes from a file. This box checks the files were not changed.','<button onclick="run_kun()">RUN · source</button>','each experiment was repeated on a second machine')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the shared law, the arenas, and what "wins" was taken to mean','the referee is the same as last time. What changed is what counts as winning, and that is a choice we wrote down.','<button onclick="run_qian()">RUN · law</button>','"most cells" is the only sensible meaning of winning')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · Life against any one-digit mutant, in open space, live','pick a mutant of Life, drop both into a mostly empty board, and watch who takes it.','<div class="ctl">mutant <select id="zm"></select> seed <input id="zs" type="number" value="1" min="0" max="999" style="width:60px;background:#000;color:inherit;border:1px solid currentColor"></div><button onclick="run_zhen()">RUN · duel</button>','every mutant was tested at four board sizes')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · three explanations for the HighLife paradox; two died','we had three guesses for why HighLife loses. We tested all three. Two were wrong, and we kept their headstones.','<button onclick="run_xun()">RUN · erosion</button>','the surviving explanation is the whole story')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what each of the four follow-ups cost','the stopwatch: the long games, the duels, the mutants and the 3-torus.','<button onclick="run_kan()">RUN · cost</button>','the 3-torus is as cheap as the 2-torus')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · the B0 mutant must be Life, exactly; the 3D game must replay exactly','one of Life\'s mutants can never use its new rule, so it must play exactly like Life. We check that dot for dot, and replay a 3D game.','<button onclick="run_gen()">RUN · invariants</button>','the 2D and 3D engines share code')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · the 3-torus game, voxel by voxel, at any step','a board that wraps in three directions at once: the dots live in a cube whose opposite faces are glued.','<div class="ctl">step <input id="lt" type="range" min="0" max="150" step="10" value="0" oninput="run_li()"> <span id="ltv">0</span> · turn <input id="la" type="range" min="0" max="628" value="60" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the voxels are drawn at their measured density',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#07090c;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">DATA: every voxel is a live cell of the set-2 game (Python replay grid, evolved here), coloured by rule. ORNAMENT: perspective, lighting, the glued-face cube outline.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · mutants, third parties, long games, the 3-torus, the lineages','all the score sheets, unprocessed.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>mutants</option><option>third party</option><option>long games</option><option>3-torus</option><option>lineages</option></select></div><button onclick="run_dui()">RUN · rows</button>','each row is the mean of ten runs')
RECS=[["1","evolve with a different fitness (persistence, or pattern variety) instead of area","~20 calls","area selects flooding; the question is what else can win"],
 ["2","why open space hurts HighLife: census the patterns each rule leaves in empty space (gliders, replicators, ash)","~15 calls","the paradox is located, not yet mechanised"],
 ["3","dimension sweep: sole-survivor rate on 2-, 3- and 4-tori under matched rules","~20 calls","0 of 960 in 2D vs 102 of 240 in 3D wants a curve"],
 ["4","finish the 41 unfinished 2D long games (to 50 000 steps or until frozen)","~8 calls","the 2D 'one survivor' rate is a lower bound until then"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange, again with the to-do list. The dog barks at our eight hidden made-up claims and stays quiet at the one that only looks made up.',
 '“Life is not the best rule.” Looks like a provocation; it is measured and fenced: under THIS law with fitness = cells at the end, 8 one-digit mutants beat Life 60–0; under another fitness it could differ.','ZHEN duels + automata/mutants.json + QIAN fence',RECS_HTML)
JS=r"""
const D=__D__, X3=__X3__, STAMP=__STAMP__; let lastBoard=null;
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
function parseRule(s){const m=s.match(/^B(\d*)\/S(\d*)$/);return [m[1].split("").map(Number),m[2].split("").map(Number)];}
const LIFE=[[3],[2,3]];
function zz(a,b){return (a-b)/Math.sqrt(a+b);}
function run_kun(){const h1=fnv(JSON.stringify(D)),h2=fnv(X3.grid0);const ok=h1===STAMP.d&&h2===STAMP.g;
  $("o-kun").textContent="FINGERPRINTS (FNV-1a), stamped · recomputed\n  results "+STAMP.d+" · "+h1+"\n  3D grid "+STAMP.g+" · "+h2+"\n→ "+(ok?"MATCH  LIT":"MISMATCH  DEAD")+"\n\nPROVENANCE\n  automata/duel.py          Life vs HighLife: duels, extra-birth lifetimes, counterfactual\n  automata/third_party.py   which third rule makes HighLife fall behind; ablations; EMPTY\n  automata/long_games.py    24 × 5 games to 5000 steps or until frozen\n  automata/mutants.py       Life vs its 18 one-digit mutants; 3 evolutionary lineages\n  automata/torus3d.py       the tournament on a 24³ 3-torus, two rule sets\n  automata/depth.py         CI lamp ca-depth\nreports routed to KUN: "+inbox.kun.length;ran.kun=true;}
function run_qian(){$("o-qian").textContent="THE LAW (unchanged): survival on the TOTAL live neighbours by your own S; birth only to a strict plurality, if your B allows; ties stay empty.\nConsequence: B0 can never fire (birth needs a live neighbour), so a B0 flip is a free null.\n\nARENAS\n  duel: two rules, two quadrants each, 96², 600 steps\n  open space: one quadrant each, two left EMPTY (the arena that decided the paradox; mutants use it at 64², 400 steps)\n  3-torus: 24³, 26 neighbours, quads = x-y columns, sectors = z-slabs\n\nFENCES\n  · FITNESS = most cells at the end. It rewards area, and evolution under it floods the board.  AMBER (a choice)\n  · 3D rule set 1 was chosen first; set 2 was declared AFTER set 1's D swept every game  AMBER, disclosed\n  · 41 of 120 long 2D games were still changing at step 5000: the 2D sole-survivor rate is a lower bound\n  · the open-space mechanism is located, not explained at the level of patterns";report("qian","fences");}
function run_zhen(){const sel=$("zm").value,mu=parseRule(sel),sd=parseInt($("zs").value)||0,N=64,rm=ruleTables([LIFE,mu,LIFE,LIFE]);const P=[[1,2,0,0],[2,1,0,0],[1,0,2,0],[0,1,0,2],[1,0,0,2],[0,2,1,0]];const out=$("o-zhen");let gi=0,w=[0,0,0];
  (function game(){if(gi<P.length){let G=caSeed(N,P[gi],mulberry(4242+sd*7+gi));for(let t=0;t<400;t++)G=caStep(G,N,rm);const p=caPops(G);w[p[0]===p[1]?0:(p[0]>p[1]?1:2)]++;lastBoard=G;gi++;out.textContent="Life vs "+sel+" · open space · placement "+gi+"/6 · seed "+sd+"\n  so far: Life "+w[1]+" · mutant "+w[2]+" · tie "+w[0];setTimeout(game,0);}
    else{out.textContent+="\n→ "+(w[2]>w[1]?"the MUTANT takes the board":(w[1]>w[2]?"LIFE holds":"even"))+"\n(offline, 60 games: "+(D.mut.find(m=>m.mutant===sel)||{tie_life_mut:["?","?","?"]}).tie_life_mut.slice(1).join(" : ")+" Life : mutant)";report("zhen","Life vs "+sel+": "+w.slice(1).join(":"));}})();}
function run_xun(){const d=D.duel,t=D.third;let o="THE PARADOX: in the 4-rule tournament HighLife (B36/S23, births ⊃ Life's) lost to Life 166 : 291.\n\nH0 · it is a head-to-head weakness:\n  duel Life : HighLife = "+d.duel_tie_life_high[1]+" : "+d.duel_tie_life_high[2]+" (z "+f(zz(d.duel_tie_life_high[1],d.duel_tie_life_high[2]),1)+"σ), same as Life vs Life "+d.null_life_life[1]+" : "+d.null_life_life[2]+" → DEAD (no duel effect)\n";
  o+="H1 · its extra 6-neighbour births poison its own cells:\n  causally, each such birth leaves HighLife "+(d.per_B6_birth_dHighLife_after30>0?"+":"")+d.per_B6_birth_dHighLife_after30+" cells after 30 steps → they HELP → DEAD (tombstone 91)\n";
  o+="H2 · it loses fights over 6-births shared with Day&Night / Morley:\n  remove the 6 from the third party: Life : HighLife goes "+t.DayNight.tie_life_high.slice(1).join(":")+" → "+t["DayNight-no6"].tie_life_high.slice(1).join(":")+" and "+t.Morley.tie_life_high.slice(1).join(":")+" → "+t["Morley-no6"].tie_life_high.slice(1).join(":")+": WORSE, not gone → DEAD (tombstone 92)\n";
  const e=t.EMPTY.tie_life_high;o+="H3 · it loses in OPEN SPACE:\n  third party = empty quadrants: Life : HighLife = "+e[1]+" : "+e[2]+" (z "+f(zz(e[1],e[2]),1)+"σ); crowded third party (Life ×2): "+t.Life.tie_life_high.slice(1).join(":")+" → SURVIVES  LIT\n\nNULLS THAT HELD: B0 flip vs Life "+D.mut[0].tie_life_mut.slice(1).join(":")+" · 3D same-rule "+Object.values(D.t1.wins_null).slice(1).join("/");
  $("o-xun").textContent=o;report("xun","H3 survives");}
function evolve(G,N,rm,n){for(let t=0;t<n;t++)G=caStep(G,N,rm);return G;}
function run_gen(){const N=64,G0=caSeed(N,[1,2,0,0],mulberry((Math.random()*1e9)|0));const A=evolve(G0,N,ruleTables([LIFE,LIFE,LIFE,LIFE]),200),B=evolve(G0,N,ruleTables([LIFE,[[0,3],[2,3]],LIFE,LIFE]),200);
  const same=A.every((v,i)=>v===B[i]);const sh=x=>{const o=new Int8Array(N*N);for(let y=0;y<N;y++)for(let xx=0;xx<N;xx++)o[((y+N/2)%N)*N+xx]=x[y*N+xx];return o;};
  const rmL=ruleTables([LIFE,[[3,6],[2,3]],LIFE,LIFE]);const s1=sh(evolve(G0,N,rmL,150)),s2=evolve(sh(G0),N,rmL,150);const shOK=s1.every((v,i)=>v===s2[i]);
  let G=Int8Array.from(X3.grid0,c=>+c);const rm3=ruleTables([[[5],[4,5]],[[6],[5,6,7]],[[5],[5,6]],[[6],[5,6]]]);let bad=0;
  for(let t=0;t<=150;t++){if(t%10===0){const p=[0,0,0,0];G.forEach(v=>{if(v)p[v-1]++});if(p.join()!==X3.traj[t/10].join())bad++;}if(t<150)G=ca3Step(G,24,rm3);}
  $("o-gen").textContent="EXACT, fresh random board each press:\n  Life vs B03/S23 ≡ Life vs Life, 200 steps: "+(same?"IDENTICAL  LIT (B0 is inert)":"DIFFERENT  DEAD")+"\n  shift by half commutes (Life vs HighLife, 150 steps): "+(shOK?"YES  LIT":"NO  DEAD")+"\n\nCROSS-IMPLEMENTATION: this browser replays the Python 3-torus game (24³, set 2)\n  mismatches at 16 checkpoints: "+bad+" → "+(bad===0?"IDENTICAL  LIT":"DIFFERENT  DEAD");report("gen","B0 "+same+" · 3D replay "+bad);}
function run_dui(){const k=$("dt").value;let o="";
  if(k==="mutants"){o="flip  mutant          Life : mutant (60 games, open space)\n";D.mut.forEach(m=>o+=m.flip.padEnd(6)+m.mutant.padEnd(16)+m.tie_life_mut[1]+" : "+m.tie_life_mut[2]+(m.tie_life_mut[2]>=55?"   mutant sweeps":(m.tie_life_mut[1]>=55?"   Life sweeps":""))+"\n");}
  if(k==="third party"){o="third rule     Life : HighLife   third-party cells (mean)\n";for(const x in D.third)o+=x.padEnd(15)+D.third[x].tie_life_high.slice(1).join(" : ").padEnd(16)+D.third[x].third_party_cells_mean+"\n";}
  if(k==="long games"){const L=D.long;o="games "+L.games+" · finished (frozen or period ≤ 12) "+L.finished+" · median end step "+L.end_t_median+" · latest "+L.end_t_max+"\nspecies alive at the end: "+JSON.stringify(L.alive_count_hist)+"\nsole survivors: "+L.sole_survivor+" "+JSON.stringify(L.sole_by_rule);}
  if(k==="3-torus"){[D.t1,D.t2].forEach(t=>{o+=t.set+" "+JSON.stringify(t.rules)+"\n  wins "+JSON.stringify(t.wins_real)+"\n  species alive at the end "+JSON.stringify(t.alive_hist_real)+"\n  null "+JSON.stringify(t.wins_null)+" · symmetry "+JSON.stringify(t.symmetry_bitwise)+"\n";});}
  if(k==="lineages"){D.lin.forEach((h,i)=>o+="lineage "+i+" ("+h.length+" champions):\n  "+h.join(" → ")+"\n");}
  $("o-dui").textContent=o;report("dui",k);}
function run_li(){const t=parseInt($("lt").value),ang=$("la").value/100;$("ltv").textContent=t;let G=Int8Array.from(X3.grid0,c=>+c);const rm3=ruleTables([[[5],[4,5]],[[6],[5,6,7]],[[5],[5,6]],[[6],[5,6]]]);for(let s=0;s<t;s++)G=ca3Step(G,24,rm3);
  const p=[0,0,0,0];G.forEach(v=>{if(v)p[v-1]++});const txt="3-torus 24³, set 2, step "+t+": A "+p[0]+" · B "+p[1]+" · C "+p[2]+" · D2 "+p[3];$("o-li").textContent=txt;report("li","3D step "+t);
  const cv=$("lic"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#07090c";g.fillRect(0,0,520,340);const N=24,col={1:[224,180,70],2:[70,180,170],3:[160,110,230],4:[230,90,70]};
  const P=(x,y,z)=>{x-=12;y-=12;z-=12;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.55)-Z*Math.sin(.55);Z=y*Math.sin(.55)+Z*Math.cos(.55);const s=360/(Z+60);return[260+X*s*1.5,170+Y*s*1.5,Z];};
  g.strokeStyle="rgba(120,140,170,.35)";const E=[[0,0,0],[24,0,0],[24,24,0],[0,24,0],[0,0,24],[24,0,24],[24,24,24],[0,24,24]];[[0,1],[1,2],[2,3],[3,0],[4,5],[5,6],[6,7],[7,4],[0,4],[1,5],[2,6],[3,7]].forEach(([a,b])=>{const u=P(...E[a]),v=P(...E[b]);g.beginPath();g.moveTo(u[0],u[1]);g.lineTo(v[0],v[1]);g.stroke();});
  const V=[];for(let x=0;x<N;x++)for(let y=0;y<N;y++)for(let z=0;z<N;z++){const s=G[(x*N+y)*N+z];if(s)V.push([P(x+.5,y+.5,z+.5),s]);}
  V.sort((a,b)=>b[0][2]-a[0][2]).forEach(([q,s])=>{const l=Math.max(.35,Math.min(1,1.25-q[2]/40));g.fillStyle="rgb("+col[s].map(k=>Math.round(k*l)).join(",")+")";const r=Math.max(1.2,5.5*360/(q[2]+60)/9);g.fillRect(q[0]-r,q[1]-r,2*r,2*r);});
  g.fillStyle="#7f8996";g.font="10px monospace";g.fillText("cube with opposite faces glued = 3-torus · step "+t,12,330);}
function run_kan(){const t0=performance.now();let G=Int8Array.from(X3.grid0,c=>+c);const rm3=ruleTables([[[5],[4,5]],[[6],[5,6,7]],[[5],[5,6]],[[6],[5,6]]]);for(let s=0;s<50;s++)G=ca3Step(G,24,rm3);const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE (receipts):\n  long games, 120 × up to 5000 steps: 178.6 s\n  duels + extra-birth tracking + counterfactual: 121.4 s\n  third-party games (5 variants × 120): ~42 s each\n  mutants: 18 × 60 duels + 3 lineages × 60 generations: 370.9 s\n  3-torus tournaments: 87.1 s (set 1) + 85.8 s (set 2)\n\nTIMED NOW: 50 steps of the 24³ game in this browser: "+f(ms,0)+" ms  LIT";report("kan","3D 50 steps "+f(ms,0)+" ms");}
function boards(){$("o-dis").textContent="① DIMENSION · sole survivor: 2D 0 of 960 (600 steps), 1 of 120 (≤5000);\n   3D set 2: 102 of 240 in 150 steps. Why? → RECOMMEND 3\n② FITNESS · area as fitness selects flooding (lineages end near B12345678);\n   the brief's 'compete' may mean something else → RECOMMEND 1\n③ PATTERNS · HighLife's open-space deficit is located, not mechanised → RECOMMEND 2";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: the HighLife deficit is an open-space effect (two other explanations died) · 'one survivor' is rare in 2D, common on the 3-torus · under area fitness, expansion wins and Life is not a local optimum\nOPEN: ①②③";return true;}
(function(){const s=$("zm");D.mut.forEach(m=>{const o=document.createElement("option");o.value=m.mutant;o.textContent=m.flip+" · "+m.mutant;s.appendChild(o);});s.selectedIndex=1;})();
"""
JS=JS.replace("__D__",json.dumps(D,separators=(',',':'))).replace("__X3__",json.dumps({'grid0':X3['grid0'],'traj':X3['traj']},separators=(',',':')))
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({d:fnv(JSON.stringify(d.D)),g:fnv(d.g)}));"
JS=JS.replace("__STAMP__",subprocess.run(['node','-e',stamp_js],input=json.dumps({'D':D,'g':X3['grid0']}),capture_output=True,text=True,check=True).stdout.strip())
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev26-1218 · ocho · the paradox, the long game, the mutants, the 3-torus</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev26-1218 · OCHO · v0+13 · 2026-12-18 · ground tone SLATE</h1>
<div class="sub">The four follow-ups to the competing automata. (1) The HighLife paradox, explained as far as measured: it is an open-space effect; two other explanations died. (2) Long games: one sole survivor in 120. (3) The same tournament on a 3-torus: sole survivors become common. (4) Life's one-digit mutants: eight beat it 60–0, and evolution under area fitness floods the board.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>The puzzle:</b> HighLife can do everything Life can, plus one more trick, and it still lost. We tried three explanations. "It is just weaker one-on-one": no, one-on-one they tie. "Its extra trick hurts its own team": no, the extra trick helps it. "It fights other teams for the same trick": no, taking that away made it lose even more. What was left: HighLife does badly when there is lots of <b>empty space</b>. Give it a crowded board and it does fine.<br>
<b>Can one team win everything?</b> On a flat doughnut board, almost never: once in 120 long games. On a 3D doughnut (a cube whose opposite sides are glued), it happens all the time.<br>
<b>What kind of rule wins?</b> We let rules change one digit at a time and kept whatever won. They always turned into "grow everywhere, never die": when winning means covering the most board, the greediest rule wins.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, lighting, cube outline, trigram bars, index numerals. Load-bearing: every number in every box, the live duels, the bitwise B0 test, the 3D replay, the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CA}
{CA3}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev26-1218.html'),'w').write(html); print('rev26 written',len(html))
