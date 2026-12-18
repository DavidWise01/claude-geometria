# rev23-1218: the recap ocho, everything v0 .. v0+9, plus the recommend. Run: python3 tools/build_rev23.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
BINS=json.load(open(os.path.join(ROOT,'offline/sommer_bins_8x4.json')))['bins']
V=[  # version, PR(s), merge sha, lamps added, domain, headline, stamp
 ["v0","#1","b4b5f37",["receipt","ga-020-reconstructed","ga-023","ga-024","ga-025","ga-026","ga-027"],"bench","verification bench: notes engine receipt + GA verifiers, two known-bad watches","LIT"],
 ["v0+1","#3","eb6a7ec",["ns-torus","riemann-turing","ym-lattice","lean"],"three problems","Taylor-Green on T² exact (19) · Riemann: 29 zeros below t=100 · SU(2) gauge invariance (327)","LIT"],
 ["v0+2","#4","ab9176f",["vac-casimir","vac-cmb","ns-kelvin"],"vacuum","Casimir −1.3001 mPa at 1 µm · CMB 410.7 photons/cm³ · Kelvin Γ = +8e^(−2νt)","LIT"],
 ["v0+3","#5","2b4abc0",["q-madelung","q-vortex-torus","riemann-gue"],"quantum","Madelung · circulation quantum h/m(He-4) 9.969297e-08 · zero spacings vs GUE","LIT"],
 ["v0+4","#6","c3c6182",["q-gp-dipole","riemann-numvar"],"superfluid","GP vortex pair translates (not orbits) · 2000 zeros: number variance","LIT"],
 ["v0+5","#7 #8","5c9d7d6",["q-t3-reconnect"],"superfluid T³","vortex lines reconnect on T³ · H·O·N bands 0.49 / 93.6 / 5.91 %","LIT"],
 ["v0+6","#9","25c38d1",["q-t3-tracker"],"superfluid T³","lines tracked as objects: reconnection at t = 0.7, two lines → ONE ring","LIT"],
 ["v0+7","#10 #11","a1d0c6f",["q-ring-shape","qed-flux-tube"],"Kelvin · QED","ring saddle oscillates, period ≈ 50, 128³ agrees · QED flux tube: 2π exact, E = 0.995 × 2π (Bogomolny)","LIT"],
 ["v0+8","#12","570cc2b",["ym-wilson","q-ring-split"],"QCD · split","confinement: χ(3,3) > 0 at 13σ, heat frees it (|P| 0.046 → 0.62) · ring splits t=47, rejoins t=53","LIT"],
 ["v0+9","#13","10dcde2",["ocho-gate"],"scale · period","√σ = 463 ± 38 MeV IF r₀ := 0.5 fm · Lüscher 1.04 × π/12 · filament core 0.758 vs 0.707","AMBER"]]
TOMB=[[64,"admin bypass merge"],[65,".nojekyll"],[66,"manuscript drift"],[67,"GA-024 first flip"],[68,"repo purpose misread"],[69,"circulation sign −8 → +8"],[70,"'the pair orbits' (it translates)"],[71,"NaN-blind known-bad"],[72,"syntax check read the wrong script"],[73,"tensor means vs fields"],[74,"round-off digits in a receipt"],[75,"inferred reconnection t = 2.0"],[76,"'ring shrinks forever'"],[77,"guessed thresholds (QED)"],[78,"C in the wrong place"],[79,"winding without the flux"],[80,"'blip' guess"],[81,"3.4σ from my head"],[82,"gate reads text"],[83,"strike tested at a tie"],[84,"Creutz vs fit filed as a disagreement"]]
SAME=[["reconnection time","64³",0.7,"128³",0.7],["ring split time","64³",47.0,"128³",47.0],["ring rejoin time","64³",53.0,"128³",53.0],["ring wobble (rms)","64³",1.789,"128³",1.811],["flux / 2π (QED)","exact",1.0,"lattice",1.0],["filament core vs healing length","LIA",0.758,"GP ξ",0.707]]
NULLS=[["Coulomb-only potential (no string)","LOST","χ² 77 vs 0.13"],["string-only potential","LOST","χ² 52"],["cold (ordered) gauge field","correctly 'not confined'","χ = 0"],["off-Bogomolny QED (λ = 0.2)","correctly misses 2π","1.327 × 2π"],["uniform superfluid","correctly no vortices","0 objects"],["short run (t ≤ 30)","correctly NO oscillation claimed","half a cycle"],["tampered data digit","hash MISMATCH","FNV-1a"],["laundered planted void","detector drops to 7/8","rev22"]]
FENCE=[["√σ = 463 ± 38 MeV","only with r₀ := 0.5 fm, borrowed from QCD; one β; no continuum limit","AMBER"],["Kelvin mode 2, period ≈ 50","64³ to t = 120; the CI window (t ≤ 30) holds half a cycle","LIT"],["filament core 0.758","LIA's log needs a radius; chosen as length/2π for a squashed ring","AMBER"],["confinement","SU(2) on 6⁴, β = 2.3; not SU(3), not QCD with quarks","LIT"],["QED flux tube","2D lattice, scalar QED at the self-dual point only","LIT"],["'the ring shrinks and never vanishes'","true for t ≤ 30 only; it re-grows after","LIT (fenced)"],["Riemann count","29 zeros up to t = 100; says nothing beyond","LIT"],["number variance","2000 zeros; departs from GUE at L = 8 (0.288 vs 0.432)","LIT"]]
COST=[["v0..v0+5 (earlier turns)",None,"not itemised in this record"],["v0+6",16,"128³ old path: 16 CPU-min, killed, no result"],["v0+7",30,"128³ 3 m 22 s; 64³ t=120 ~45 s"],["v0+8",32,"Wilson 4.5 s; split 17 s; 128³ split ~6 min"],["v0+9",45,"Sommer 40.8 s ×2; filament t=120 ~4 min"]]
RECS=[["1","continuum check: repeat the scale at β = 2.4, 2.5 (8⁴, 10⁴); r₀√σ must hold","~25 calls, ~6 CPU-min","turns the AMBER MeV into a tested number"],
 ["2","filament amplitude 4.3 vs GP 2.6: add the non-local (Biot–Savart) term","~15 calls, ~10 CPU-min","the open item on the disagreement board"],
 ["3","number variance at L = 8: higher zeros (t ~ 10⁴) to see the saturation move","~12 calls","the one Riemann number that departs from GUE"],
 ["4","geometria: yes/no on the GX- prefix","1 word from you","blocks the GA-020…027 collision"],
 ["5","save the fixed ocho skill (gates 1 and 10 parse structure)","0 calls","every future ocho gets the fix"]]
G=css('#0b0d0b','#111511','#dbe2d8','#7f8b7b','#243024','#17261a')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE · THE RECORD','provenance · ten versions, thirteen pull requests, one repo','this box is the diary. Every page of the diary says which merge it came from.','<button onclick="run_kun()">RUN · the record</button>','every merge on this list was reviewed by a second person')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · each claim, and where it stops being true','every rule we found has a fence around it. This box shows the fences, so nobody walks a claim past where it holds.','<div class="ctl">show <select id="qs" onchange="run_qian()"><option>all</option><option>LIT</option><option>AMBER</option></select></div><button onclick="run_qian()">RUN · fences</button>','every fenced claim also holds in the continuum')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · re-run a piece of the work, live, right now','we do not just tell you it worked; we press go and you watch it work again.','<div class="ctl">β = <input id="zb" type="range" min="0.5" max="3.0" step="0.1" value="2.3" oninput="$(\'zbv\').textContent=this.value"> <span id="zbv">2.3</span></div><button onclick="run_zhen()">RUN · strike</button>','this live run is bit-identical to the CI run')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · every attempt to knock the headlines down, and what died','we tried hard to prove ourselves wrong. Some of our ideas died; their headstones are here.','<button onclick="run_xun()">RUN · erosion</button>','no headline on this page was ever wrong')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · calls and CPU, per turn, as recorded','how much did this cost? Only the parts that were counted are counted; the rest says "not counted".','<button onclick="run_kan()">RUN · cost</button>','the whole run fit inside one usage window')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · what stayed put when the grid, the method or the window changed','we measured things twice in different ways. If the answer stayed the same, it was really there.','<button onclick="run_gen()">RUN · invariants</button>','every invariant was tested at three resolutions')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · the whole run drawn on one torus','the work is a necklace on a doughnut: one bead per check, coloured by which version added it.','<div class="ctl">turn <input id="la" type="range" min="0" max="628" value="80" oninput="run_li()"> tilt <input id="lb" type="range" min="10" max="140" value="70" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the bead positions encode measured values',
 '<canvas id="lic" width="520" height="340" style="width:100%;background:#070907;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">ORNAMENT: the torus, colours, angles. DATA: one bead per required lamp (26), placed in the order the lamps were added; ten arcs = ten versions.</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · all 26 required lamps, which version added each','here is the actual list of every automatic check that must stay green.','<div class="ctl">version <select id="dv" onchange="run_dui()"><option>all</option></select></div><button onclick="run_dui()">RUN · rows</button>','each lamp ran on three operating systems')
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, each with its price</b><pre class="out" id="o-rec" style="max-height:24vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the middle box is the telephone exchange, and this time it also holds the to-do list: what to do next, cheapest-to-most-useful, each with its price tag. The dog still barks at made-up claims; one claim only LOOKS made up, and the dog must stay quiet at it.',
 '“the ring’s period ≈ 50 is not checked in CI.” Looks like an unverified headline; it is a disclosed fence: the CI window (t ≤ 30) holds half a cycle, and the full period is an offline receipt.','offline/ring_shape_64_t120.txt + quantum/t3_ring_shape.py guard',RECS_HTML)
JS=r"""
const V=__V__, TOMB=__TOMB__, SAME=__SAME__, NULLS=__NULLS__, FENCE=__FENCE__, COST=__COST__, BINS=__BINS__;
function run_kun(){let o="VERSION  PR(s)   MERGE    +LAMPS  TOTAL  STAMP  DOMAIN\n";let tot=0;const counts=[];
  V.forEach(r=>{tot+=r[3].length;counts.push(tot);o+=r[0].padEnd(8)+" "+r[1].padEnd(7)+" "+r[2]+"  +"+String(r[3].length).padEnd(5)+" "+String(tot).padEnd(6)+" "+r[6].padEnd(6)+" "+r[4]+"\n";});
  const mono=counts.every((c,i)=>i===0||c>counts[i-1]);
  o+="\nrequired lamps now: "+tot+" (branch protection reads 26) → "+(tot===26?"MATCH  LIT":"MISMATCH  DEAD")+"\nlamp count never fell: "+(mono?"yes  LIT":"NO  DEAD")+"\nfeedback board (reports routed to KUN): "+inbox.kun.length;
  $("o-kun").textContent=o;ran.kun=true;}
function run_gen(){let o="QUANTITY                         A            B           |A−B|/A\n";let worst=0;
  SAME.forEach(r=>{const d=Math.abs(r[2]-r[4])/Math.abs(r[2]);worst=Math.max(worst,d);o+=r[0].padEnd(33)+(r[1]+" "+r[2]).padEnd(13)+(r[3]+" "+r[4]).padEnd(12)+f(d,3)+"\n";});
  const [p,e]=[1,2,3].map(T=>jack(BINS,W=>r0of(W,T))).reduce((a,x)=>[a[0].concat(x[0]),a[1].concat(x[1])],[[],[]]);
  o+="\nr₀/a across extraction windows T=1,2,3 (live from the rows): "+p.map((x,i)=>f(x,3)+"±"+f(e[i],3)).join("  ")+"\n";
  o+="largest relative change across resolutions: "+f(100*worst,1)+"% (the filament-vs-GP core, AMBER)\nall others ≤ "+f(100*Math.max(...SAME.slice(0,5).map(r=>Math.abs(r[2]-r[4])/r[2])),1)+"% → HOLDS  LIT";
  $("o-gen").textContent=o;report("gen","invariants hold; worst "+f(100*worst,1)+"%");}
function run_zhen(){const beta=parseFloat($("zb").value),lat=lattice(4,(Math.random()*1e9)|0),out=$("o-zhen");let k=0;const meas=[];const u=besselI(2,beta)/besselI(1,beta),weak=1-3/(4*beta);
  (function step(){for(let i=0;i<5;i++){sweep(lat,beta);k++;if(k>15)meas.push(plaquette(lat));}const m=meas.length?meas.reduce((a,b)=>a+b,0)/meas.length:NaN;
    out.textContent="re-running v0+8's engine live · SU(2), 4⁴ torus, β = "+beta+" · sweep "+k+" / 60\n"+(meas.length?"plaquette = "+f(m):"thermalising…")+"\nstrong coupling I₂/I₁ = "+f(u)+" · weak 1 − 3/(4β) = "+f(weak);
    if(k<60)setTimeout(step,0);else{const near=Math.abs(m-u)<Math.abs(m-weak)?"strong":"weak";out.textContent+="\nclosest formula: "+near+"\n(the CI lamp ym-wilson runs the 6⁴ version of this on every change)";report("zhen","β "+beta+" plaquette "+f(m));}})();}
function run_xun(){const [v,ev]=jack(BINS,W=>Vrow(W,3));const c=wfit(R=>[1,R,-1/R],v,ev),n=wfit(R=>[1,-1/R],v,ev);
  let o="NULLS THROWN AT THE HEADLINES\n";NULLS.forEach(r=>o+="  "+r[0].padEnd(38)+" → "+r[1]+" ("+r[2]+")\n");
  o+="  live re-fit, Coulomb-only null: χ² "+f(n.chi,2)+" vs "+f(c.chi,2)+" → "+(n.chi>10*c.chi+5?"still LOSES  LIT":"WINS  DEAD")+"\n\nGRAVEYARD · "+TOMB.length+" tombstones (64–"+TOMB[TOMB.length-1][0]+")\n";
  TOMB.forEach(t=>o+="  "+t[0]+"  "+t[1]+"\n");$("o-xun").textContent=o;report("xun","nulls held; "+TOMB.length+" tombstones");}
function run_qian(){const s=$("qs").value;let o="";let k=0;FENCE.forEach(r=>{if(s!=="all"&&!r[2].startsWith(s))return;k++;o+="CLAIM  "+r[0]+"\nFENCE  "+r[1]+"\nSTAMP  "+r[2]+"\n\n";});
  o+=k+" claim(s) shown · AMBER never absorbs into LIT: a LIT claim resting on an AMBER one is AMBER";$("o-qian").textContent=o;report("qian",k+" fences shown");}
function run_dui(){const sel=$("dv");if(sel.options.length===1)V.forEach(r=>{const o=document.createElement("option");o.textContent=r[0];sel.appendChild(o);});
  let o="LAMP                    ADDED IN  MERGE\n";let n=0;V.forEach(r=>{if(sel.value!=="all"&&sel.value!==r[0])return;r[3].forEach(l=>{o+=l.padEnd(24)+r[0].padEnd(10)+r[2]+"\n";n++;});});
  $("o-dui").textContent=o+"\nrows: "+n;report("dui",n+" lamp rows");}
function run_li(){const cv=$("lic");const ang=$("la").value/100,tilt=$("lb").value/100;const txt="26 beads · 10 arcs · turn "+f(ang,2)+" · tilt "+f(tilt,2);$("o-li").textContent=txt;report("li","torus drawn");
  const g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas in this environment)";return;}
  g.fillStyle="#070907";g.fillRect(0,0,520,340);const R=95,r=36,P=(u,v)=>{const x=(R+r*Math.cos(v))*Math.cos(u),y=r*Math.sin(v),z=(R+r*Math.cos(v))*Math.sin(u);
    let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(tilt)-Z*Math.sin(tilt);Z=y*Math.sin(tilt)+Z*Math.cos(tilt);const s=420/(Z+420);return [260+X*s,165+Y*s,Z];};
  g.strokeStyle="rgba(120,150,120,.22)";for(let i=0;i<36;i++){g.beginPath();for(let j=0;j<=40;j++){const p=P(i/36*6.283,j/40*6.283);j?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]);}g.stroke();}
  const hues=[45,95,190,265,300,20,0,330,120,210];let idx=0;const beads=[];V.forEach((row,vi)=>{row[3].forEach(l=>{const u=idx/26*6.283;beads.push([P(u,0),vi,l]);idx++;});});
  beads.sort((a,b)=>b[0][2]-a[0][2]).forEach(([p,vi])=>{g.fillStyle="hsl("+hues[vi]+",70%,58%)";g.shadowColor=g.fillStyle;g.shadowBlur=8;g.beginPath();g.arc(p[0],p[1],5+3*(1-p[2]/200),0,7);g.fill();});
  g.shadowBlur=0;g.font="10px monospace";V.forEach((row,vi)=>{g.fillStyle="hsl("+hues[vi]+",70%,58%)";g.fillText(row[0],12+vi*50,330);});}
function run_kan(){let o="TURN                          CALLS   CPU (as recorded)\n";let tot=0,n=0;COST.forEach(r=>{o+=r[0].padEnd(30)+String(r[1]===null?"—":r[1]).padEnd(8)+r[2]+"\n";if(r[1]!==null){tot+=r[1];n++;}});
  const t0=performance.now();const lat=lattice(4,5);for(let i=0;i<5;i++)sweep(lat,2.3);const ms=(performance.now()-t0)/5;
  o+="\ncounted calls, "+n+" itemised turns: "+tot+" (my own ledger counts: AMBER, not audited)\nearlier turns: not itemised; not estimated here\ntimed now in this browser: one 4⁴ sweep "+f(ms,2)+" ms  LIT";$("o-kan").textContent=o;report("kan","calls counted "+tot);}
function boards(){const cr=jack(BINS,W=>-Math.log(W[2][2]*W[1][1]/(W[2][1]*W[1][2]))),F=jack(BINS,W=>{const v=Vrow(W,2);return v[2]-v[1];}),s=jack(BINS,W=>cornell(W,3));
  const same=Math.abs(cr[0]-F[0])<1e-12;
  $("o-dis").textContent="① RESOLVED · was misfiled (tombstone 84):\n   Creutz χ(3,3) = "+f(cr[0],4)+"\n   force V(3)−V(2) at T=2 = "+f(F[0],4)+"  → identical: "+(same?"YES  LIT":"NO")+"\n   χ(R,T) ≡ V(R)−V(R−1) by algebra (Lean: omega).\n   It is a FORCE; σ = "+f(s[0][1],3)+" is a tension. Not comparable.\n② OPEN · filament amplitude 4.3 vs GP 2.6\n   (timing matches, size does not) → RECOMMEND 2\n③ OPEN · number variance L=8: 0.288 vs GUE 0.432\n   → RECOMMEND 3";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nRUN SO FAR: 10 versions · 26 lamps · "+TOMB.length+" tombstones · 0 red on main\nOPEN: 2 disagreements (②③), 1 AMBER headline (the MeV ruler)\nNEXT: see RECOMMEND below, ranked by what it buys.";return true;}
"""
for k,v in dict(V=V,TOMB=TOMB,SAME=SAME,NULLS=NULLS,FENCE=FENCE,COST=COST,BINS=BINS).items(): JS=JS.replace(f"__{k}__",json.dumps(v,ensure_ascii=False,separators=(',',':')))
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev23-1218 · ocho · what we did, and what next</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev23-1218 · OCHO · RECAP · v0 → v0+9 · 2026-12-18 · ground tone MOSS</h1>
<div class="sub">One repo, ten versions, three problems on the torus (fluid, primes, gauge fields), then the vacuum, the quantum, QED and QCD.
This page is the record of all of it, eight ways, with the next steps ranked in the centre. Every table is computed in your browser from data embedded in this file.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2>We built a little machine that checks itself. Every time we learn something, we add an automatic checker (a "lamp") that must stay green forever: there are 26 now. We watched water swirl on a doughnut, counted the hidden notes of the prime numbers, measured the invisible rubber band that holds tiny particles together, and watched a smoke ring wobble, split in two, and join back up. When we got something wrong (21 times!) we did not hide it: each mistake has a little headstone. The middle box lists what to do next, cheapest and most useful first.</div>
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
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, all colours and glow, the torus in LI, trigram bars, index numerals. Load-bearing: every table, the router, the detector, both boards, the live re-run in ZHEN.
Sources: git history of this repository (merges b4b5f37 … 10dcde2) · graveyard/64–84 · offline/sommer_bins_8x4.json · branch protection (26 required checks).</div></div>
<script>{core_js()}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev23-1218.html'),'w').write(html); print('rev23 written',len(html))
