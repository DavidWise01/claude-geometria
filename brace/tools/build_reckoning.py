# H010 — the reckoning: the series' running totals, re-checked in the browser from the nine pages' own identity lists.
import os, json, subprocess, re
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR)
sys_pages=json.load(open(os.path.join(BR,'evidence','pages.json')))
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]
tot={'instruments':len(sys_pages)+1,'identities':sum(len(p['ids']) for p in sys_pages),'lit':sum(1 for p in sys_pages for t,e in p['ids'] if e),'dead':sum(1 for p in sys_pages for t,e in p['ids'] if not e),
     'corrections':[['N1','q-ring-split was the one CI lamp with no planted bad input; one was appended and the count re-measured (H003)'],['N2','AUTOMATA.md was edited in place in v0+17: 6 lines deleted; the append-only rule was broken there (H006)']],
     'tiers':{'{brace · i · self}':[1,2,3],'[box · id · time]':[4,5,6],'(torroid · sid · others)':[7,8,9]}}
D={'pages':sys_pages,'totals':tot}
fp=subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(D),capture_output=True,text=True,check=True).stdout.strip()
rows=''.join(f"<tr><td>H{p['n']:03d}</td><td><a href='{p['file']}'>{p['title']}</a></td><td>{p['tier']}</td><td>I{p['start']:03d}–I{p['start']+len(p['ids'])-1:03d}</td><td>{p['eq']}</td></tr>" for p in sys_pages)
basic='\n'.join(['100 REM THE RECKONING · {brace[box(torroid)]}','110 FOR T=1 TO 3: FOR S=1 TO 3: H=3*(T-1)+S: OPEN H: NEXT S: NEXT T',f"120 PRINT \"{tot['identities']} IDENTITIES · {tot['lit']} LIT · {tot['dead']} DEAD (A RECORDED BREAK)\"",
  '120.1 A DEAD STAMP HERE IS A CLAIM THAT FAILS ON PURPOSE: AUTOMATA.MD WAS NOT APPEND-ONLY','130 PRINT "2 CORRECTIONS"','130.1 N1 FIXED (A PLANTED BAD INPUT ADDED); N2 RECORDED, NOT UNDONE','140 END'])
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H010 — The Reckoning</title><style>{CSS}</style></head>
<body data-n="010"><div class="c">
<div class="hd"><div class="num">H010 — The Reckoning</div><div class="eq">{{brace[box(torroid)]}} · 10 instruments · {tot['identities']} identities · {tot['lit']} LIT · {tot['dead']} DEAD · 2 corrections</div><div class="tag">Self, time, others: the cellular automata, measured three tiers deep.</div></div>
<div class="iid">the series closes · claude-geometria · 2026-12-18</div>
<div class="eli5"><p>Three boxes, one inside the other. The big box is "me": what shapes each rule can hold still (Life has the most). The middle box is "time": on a doughnut-shaped board every square is an angle, and the games that repeat every 16 steps are all keeping Day&amp;Night's own beat. The little box is "the others": Day&amp;Night wins the 3D world only because the other teams' cells keep it alive. Take them away and it loses almost every game.</p></div>
<div class="body"><p>Nine instruments, one per section of the brace brief, each with its own measurement, evidence file and identities re-checked in the browser; this tenth page re-checks the totals from their lists.</p>
<p><b>The thread through the tiers.</b> Self: Day&amp;Night has the fewest still selves (2) but period-16 oscillating ones (H001). Time: those set the period of every one of the 38 period-16 long games (H004). Others: its 3D dominance depends on counting the others' cells (48 → 9, H009). One rule, read three tiers deep.</p></div>
<div class="box"><h3>The series</h3><table><tr><th>no.</th><th>instrument</th><th>tier · section</th><th>identities</th><th>headline</th></tr>{rows}</table></div>
<div class="box"><h3>Totals, re-checked here</h3><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>Corrections</h3><table>{''.join(f"<tr><td>{a}</td><td>{b}</td></tr>" for a,b in tot['corrections'])}</table></div>
<div class="box"><h3>The nesting, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="460"></canvas></div>
<div class="box"><h3>What this cannot see</h3><p>Rules outside the four and their one-digit mutants; boards other than one size per dimension; any neighbourhood but the Moore one; whether the brace's tiers mean anything beyond the reading given here (that reading is AMBER: a choice).</p></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: the background numeral, the gold rules, the torus shading. The totals and the table are load-bearing.</div>
<div class="nav"><a href="h009-others-not-self.html">← previous</a><a href="index.html">index</a><a href="h001-define-self.html">first →</a></div>
</div><script>
const D={json.dumps(D,separators=(',',':'))},STAMP="{fp}";
function fnv(s){{let h=0x811c9dc5;for(let i=0;i<s.length;i++){{h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}}return("00000000"+h.toString(16)).slice(-8);}}
const $=id=>document.getElementById(id);
function totals(X){{const ids=X.pages.reduce((a,p)=>a+p.ids.length,0),lit=X.pages.reduce((a,p)=>a+p.ids.filter(i=>i[1]).length,0);let contiguous=true,next=1;X.pages.forEach(p=>{{if(p.start!==next)contiguous=false;next+=p.ids.length;}});
  return{{ids,lit,dead:ids-lit,inst:X.pages.length+1,contiguous,tiers:Object.values(X.totals.tiers).every(t=>t.length===3)}};}}
function check(X){{const t=totals(X),T=X.totals;return[["instruments = 10",t.inst===10&&T.instruments===10],["identities counted from the pages = the stated total ("+T.identities+")",t.ids===T.identities],["LIT + DEAD = all",t.lit+t.dead===t.ids&&t.lit===T.lit&&t.dead===T.dead],["identity numbers run I001 upward without a gap",t.contiguous],["three tiers of three",t.tiers]];}}
function runAll(){{const fp=fnv(JSON.stringify(D));const c=check(JSON.parse(JSON.stringify(D)));$("out").textContent="fingerprint "+STAMP+" · recomputed "+fp+" → "+(fp===STAMP?"MATCH  LIT":"MISMATCH  DEAD")+"\\n"+c.map(([t,ok])=>(ok?"LIT   ":"BROKEN ")+t).join("\\n")+"\\n→ "+(c.every(x=>x[1])&&fp===STAMP?"RECKONING HOLDS":"RECKONING BROKEN");}}
function plantBad(){{const X=JSON.parse(JSON.stringify(D));X.pages[3].ids.push(["a forged extra identity",true]);const c=check(X);const br=c.filter(x=>!x[1]).length;$("out").textContent="KNOWN-BAD planted: a forged identity added to H004's list\\nchecks broken: "+br+" → "+(br>0?"CAUGHT  LIT":"MISSED  DEAD");return br;}}
let ang=0.7;function draw(){{const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
  const shells=[[3.2,1.05,[196,163,90],"{{ brace · self }}"],[2.25,0.75,[26,82,118],"[ box · time ]"],[1.4,0.45,[125,60,152],"( torroid · others )"]];const pts=[];
  shells.forEach(([R,r,c,l],si)=>{{for(let a=0;a<64;a++)for(let b=0;b<20;b++){{const u=2*Math.PI*a/64,v=2*Math.PI*b/20;let x=(R+r*Math.cos(v))*Math.cos(u),y=r*Math.sin(v)+si*0.0,z=(R+r*Math.cos(v))*Math.sin(u);
    let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(1.0)-Z*Math.sin(1.0);Z=y*Math.sin(1.0)+Z*Math.cos(1.0);const s=H*0.9/(Z+9);pts.push([W/2+X*s,H/2+Y*s,Z,c,Math.cos(v)]);}}}});
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{{const l=Math.max(.35,Math.min(1,.8+.2*cv2-z/14));g.fillStyle="rgb("+c.map(k=>Math.round(k*l)).join(",")+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);}});
  g.font="12px JetBrains Mono, monospace";shells.forEach(([R,r,c,l],i)=>{{g.fillStyle="rgb("+c.join(",")+")";g.fillText(l,14,22+i*18);}});g.fillStyle="#4a5060";g.fillText("three nested tori: the brace holds the box holds the torroid · turn with the slider",14,H-10);}}
window.addEventListener("load",()=>{{runAll();draw();}});
</script></body></html>'''
open(os.path.join(ROOT,'docs','h010-the-reckoning.html'),'w').write(html); print('H010 built',tot)
