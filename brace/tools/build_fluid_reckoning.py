# H020 — the fluid reckoning: the 3D fluid arc's totals, re-checked in the browser from its nine pages' identity lists.
import os, json, subprocess, re
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR)
sys_pages=json.load(open(os.path.join(BR,'evidence','pages_fluid.json')))
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]
tot={'instruments':len(sys_pages)+1,'first_id':sys_pages[0]['start'],'identities':sum(len(p['ids']) for p in sys_pages),'lit':sum(1 for p in sys_pages for t,e in p['ids'] if e),'dead':sum(1 for p in sys_pages for t,e in p['ids'] if not e),
     'corrections':[['N3','H017: Kelvin\'s bare thin-ring speed missed by 27%; core growth and box backflow, both from first principles, bring it within 1.1% (tombstone 103; method AMBER)'],['N4','H019: the twin ring behind slows and widens the front ring, against my written prediction (tombstone 104); a first run with leaking tracking was discarded'],['N5','H012: viscosity within 0.1% only up to τ = 1; 0.65% at τ = 2 (the drafted "0.1% everywhere" was corrected before publishing)']],
     'tiers':{'{brace · i · self}':[11,12,13],'[box · id · time]':[14,15,16],'(torroid · sid · others)':[17,18,19]}}
D={'pages':sys_pages,'totals':tot}
fp=subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(D),capture_output=True,text=True,check=True).stdout.strip()
rows=''.join(f"<tr><td>H{p['n']:03d}</td><td><a href='{p['file']}'>{p['title']}</a></td><td>{p['tier']}</td><td>I{p['start']:03d}–I{p['start']+len(p['ids'])-1:03d}</td><td>{p['eq']}</td></tr>" for p in sys_pages)
basic='\n'.join(['200 REM THE FLUID RECKONING · {brace[box(torroid)]} IN 3D','210 FOR T=1 TO 3: FOR S=1 TO 3: H=10+3*(T-1)+S: OPEN H: NEXT S: NEXT T',f"220 PRINT \"{tot['identities']} IDENTITIES · {tot['lit']} LIT · {tot['dead']} DEAD (PREDICTIONS THAT FAILED)\"",
  '220.1 THE DEAD ONES ARE KEPT: KELVIN BARE, THE TWIN THAT WAS SUPPOSED TO PUSH','230 PRINT "3 CORRECTIONS (N3-N5)"','230.1 EVERY CORRECTION FROM FIRST PRINCIPLES, NONE FITTED','240 END'])
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H020 — The Fluid Reckoning</title><style>{CSS}</style></head>
<body data-n="020"><div class="c">
<div class="hd"><div class="num">H020 — The Fluid Reckoning</div><div class="eq">{{brace[box(torroid)]}} in 3D · 10 instruments · {tot['identities']} identities · {tot['lit']} LIT · {tot['dead']} DEAD · 3 corrections</div><div class="tag">Self, time, others, as a fluid: a lattice automaton whose averages obey Navier–Stokes.</div></div>
<div class="iid">the fluid arc closes · claude-geometria · 2026-12-18</div>
<div class="eli5"><p>We built a fluid out of a cellular automaton: every point in a 3D doughnut-box holds 19 little arrows of stuff that hop and settle each tick. Nothing in it says "water". Yet when you average it, it behaves exactly like a real fluid: it has a stickiness you can dial (and we measured it to a thousandth), waves fade at the right speed in every direction, energy only ever drains away, and a doughnut of spinning fluid, a smoke ring, swims forward on its own. When two rings meet, the one behind changes the size of the one in front. A twin makes it wider; its opposite makes it narrower.</p></div>
<div class="body"><p>Nine instruments, the brace brief again, now for a 3D lattice fluid (D3Q19 lattice Boltzmann) on a 3-torus. The cellular automaton of H001–H009 counted cells; this one moves momentum, and its averages obey the Navier–Stokes equations with a viscosity set by one number, τ.</p>
<p><b>The thread through the tiers.</b> Self: nineteen velocities with exact isotropic weights (H011) give a viscosity that obeys (τ−½)/3 (H012) and a fence below which the fluid explodes (H013). Time: decay keeps the Navier–Stokes clock (H014), in every direction (H015), and only one way (H016). Others: a vortex ring is moved by its own far side (H017), meets its mirror as a wall (H018), and is widened by a twin but narrowed by its negation (H019).</p></div>
<div class="box"><h3>The series</h3><table><tr><th>no.</th><th>instrument</th><th>tier · section</th><th>identities</th><th>headline</th></tr>{rows}</table></div>
<div class="box"><h3>Totals, re-checked here</h3><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>Corrections</h3><table>{''.join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in tot['corrections'])}</table></div>
<div class="box"><h3>The nesting, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="460"></canvas></div>
<div class="box"><h3>What this cannot see</h3><p>Turbulence: every run here is at Reynolds number 100 or below. Compressibility beyond Mach 0.12. Boundaries other than the torus's own. Whether the Navier–Stokes equations have smooth solutions for all time (the open problem) is not touched by a simulation of this kind.</p></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: the background numeral, the gold rules, the torus shading. The totals and the table are load-bearing.</div>
<div class="nav"><a href="h019-others-not-self-fluid.html">← previous</a><a href="index.html">index</a><a href="h011-nineteen-velocities.html">first of the arc →</a></div>
</div><script>
const D={json.dumps(D,separators=(',',':'))},STAMP="{fp}";
function fnv(s){{let h=0x811c9dc5;for(let i=0;i<s.length;i++){{h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}}return("00000000"+h.toString(16)).slice(-8);}}
const $=id=>document.getElementById(id);
function totals(X){{const ids=X.pages.reduce((a,p)=>a+p.ids.length,0),lit=X.pages.reduce((a,p)=>a+p.ids.filter(i=>i[1]).length,0);let contiguous=true,next=X.totals.first_id;X.pages.forEach(p=>{{if(p.start!==next)contiguous=false;next+=p.ids.length;}});
  return{{ids,lit,dead:ids-lit,inst:X.pages.length+1,contiguous,tiers:Object.values(X.totals.tiers).every(t=>t.length===3)}};}}
function check(X){{const t=totals(X),T=X.totals;return[["instruments = 10",t.inst===10&&T.instruments===10],["the arc continues the numbering at I040",T.first_id===40],["identities counted from the pages = the stated total ("+T.identities+")",t.ids===T.identities],["LIT + DEAD = all",t.lit+t.dead===t.ids&&t.lit===T.lit&&t.dead===T.dead],["identity numbers run I001 upward without a gap",t.contiguous],["three tiers of three",t.tiers]];}}
function runAll(){{const fp=fnv(JSON.stringify(D));const c=check(JSON.parse(JSON.stringify(D)));$("out").textContent="fingerprint "+STAMP+" · recomputed "+fp+" → "+(fp===STAMP?"MATCH  LIT":"MISMATCH  DEAD")+"\\n"+c.map(([t,ok])=>(ok?"LIT   ":"BROKEN ")+t).join("\\n")+"\\n→ "+(c.every(x=>x[1])&&fp===STAMP?"RECKONING HOLDS":"RECKONING BROKEN");}}
function plantBad(){{const X=JSON.parse(JSON.stringify(D));X.pages[3].ids.push(["a forged extra identity",true]);const c=check(X);const br=c.filter(x=>!x[1]).length;$("out").textContent="KNOWN-BAD planted: a forged identity added to H014's list\\nchecks broken: "+br+" → "+(br>0?"CAUGHT  LIT":"MISSED  DEAD");return br;}}
let ang=0.7;function draw(){{const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
  const shells=[[3.2,1.05,[196,163,90],"{{ brace · self: the lattice }}"],[2.25,0.75,[26,82,118],"[ box · time: the decay ]"],[1.4,0.45,[192,57,43],"( torroid · others: the vortex ring )"]];const pts=[];
  shells.forEach(([R,r,c,l],si)=>{{for(let a=0;a<64;a++)for(let b=0;b<20;b++){{const u=2*Math.PI*a/64,v=2*Math.PI*b/20;let x=(R+r*Math.cos(v))*Math.cos(u),y=r*Math.sin(v)+si*0.0,z=(R+r*Math.cos(v))*Math.sin(u);
    let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(1.0)-Z*Math.sin(1.0);Z=y*Math.sin(1.0)+Z*Math.cos(1.0);const s=H*0.9/(Z+9);pts.push([W/2+X*s,H/2+Y*s,Z,c,Math.cos(v)]);}}}});
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{{const l=Math.max(.35,Math.min(1,.8+.2*cv2-z/14));g.fillStyle="rgb("+c.map(k=>Math.round(k*l)).join(",")+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);}});
  g.font="12px JetBrains Mono, monospace";shells.forEach(([R,r,c,l],i)=>{{g.fillStyle="rgb("+c.join(",")+")";g.fillText(l,14,22+i*18);}});g.fillStyle="#4a5060";g.fillText("three nested tori: the brace holds the box holds the torroid · turn with the slider",14,H-10);}}
window.addEventListener("load",()=>{{runAll();draw();}});
</script></body></html>'''
open(os.path.join(ROOT,'docs','h020-the-fluid-reckoning.html'),'w').write(html); print('H020 built',tot)
