# H126-H127 (v0+56). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h126-v56.json'); s4,s5,q4,q5,u3=V['s4'],V['s5'],V['q4'],V['q5'],V['U3']
E126={'st':[[17.5,0.777,0],[18,0.79,0],[18.25,V['U2']['step'],1],[18.5,0.296,0],[18.5,V['U1']['step'],1],[19,0.357,0],[21,0.308,0]],'U1':V['U1']['lit'],'U1b':V['U1b']['lit'],'U2':V['U2']['lit'],
      'c4':[16.457,s4['Rc_rear_128']],'c5':[16.753,s5['Rc_rear_128']],'t5':[616.56,s5['onset'],q5['onset'],534.86]}
E127={'r':u3['Rc_rear_128'],'U3':u3['lit'],'on':u3['onset'],'r128':19.985,'on128':856.93}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER126=r"""SER=()=>{return {X:x=>(x-16.5)/5.5,Y:y=>y*0.9,y0:0,caption:'the core-4-to-5 step against gap · gold: measured before · red: this turn (18.25, and 18.5 with both rings moved 0.37 cells) · gap 18.5 now has two values',
 rows:[['step',E.st.map(q=>[q[0],q[1],q[2]?'rgba(192,57,43,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[[18.5,'18.5: 0.30 or 0.78','rgba(192,57,43,.7)']]}};"""
SER127=r"""SER=()=>{return {X:x=>x,Y:y=>(y-15)*0.25,y0:15,caption:'rear radius at onset, scaled radius-24 setup · gold: 128³ · blue: 160³ · grey: radius 20 × 1.2',
 rows:[['scaled',[[0.3,E.r128,'rgba(196,130,40,.95)'],[0.5,E.r,'rgba(26,82,118,.95)'],[0.7,16.35*1.2,'rgba(120,120,120,.8)']],0.5]],marks:[]}};"""
P=[
 dict(n=126,slug='two-branches',d=E126,title='Gap 18.5 Has Two Answers',eq='core-4-to-5 step at gap 18.5 · rings as before: 0.296 · both rings moved 0.37 cells: %.3f (sealed under 0.4, DEAD) · gap 18.25: %.3f (sealed under 0.574, LIT) · core 4 barely moves (16.457, %.3f); core 5 jumps (16.753, %.3f)'%(V['U1']['step'],V['U2']['step'],s4['Rc_rear_128'],s5['Rc_rear_128']),tier='[box · id] · three sealed: one LIT, two DEAD',
  tag='Not a cliff at one gap: a fork that half a cell of lattice can tip.',
  eli5='We thought there was a cliff between 18 and 18½. To check, we ran 18½ again with both smoke rings nudged a third of a square along the grid, which should change nothing. The fat-middle ring jumped back up to the high answer. So at 18½ the answer can be high or low, and a tiny nudge decides which, like a ball balanced on a ridge rolling into one valley or the other. At 18¼ it came out low.',
  body=['Four new runs at 128³, Re 200. Gap 18.5 repeated with both rings moved 0.37 cells along the axis (a new Z_SHIFT switch in rings_run.py, default 0, so no earlier run changes; the solver is deterministic, so a plain rerun would give identical numbers). Gap 18.25 (36.5 cells), rings as before. Onset: v49.onset, unchanged.','<b>U1 DEAD</b>: the shifted step is %.3f, not under 0.4. <b>U1b DEAD</b>: it is %.3f from the first 18.5 step, not within 0.061. <b>U2 LIT</b>: at 18.25 the step is %.3f (core 4 %.3f, core 5 %.3f), under 0.574.'%(V['U1']['step'],V['U1b']['dist'],V['U2']['step'],q4['Rc_rear_128'],q5['Rc_rear_128']),'What it shows (AMBER): core 4 moves 0.016 when the rings are shifted; core 5 moves %.3f. The core-5 ring has two outcomes near gap 18.5, an onset near 16.75 (low step, ~0.29) and one near 17.22 (high step, ~0.78), and its placement on the lattice picks one. The high-branch onsets come earlier: core 5 reached onset at t = %.1f shifted against %.1f unshifted; at 18.25 (low) %.1f; at gap 18 (high) %.1f. The "cliff" of H124 is a fork. Gaps 17.5, 18 and 19 were each run at one lattice position, so whether they too have two answers is not known.'%(s5['Rc_rear_128']-16.753,s5['onset'],616.56,q5['onset'],534.86)],
  draw=None,scale='h127-core5-128-gap-37-shift',
  ids=[('U1: the shifted 18.5 step under 0.4',"E.U1",False),('U1b: within 0.061 of 0.296',"E.U1b",False),('U2: the 18.25 step under 0.574',"E.U2",True),('core 5 moves more than 10× core 4 under the shift',"Math.abs(E.c5[1]-E.c5[0])>10*Math.abs(E.c4[1]-E.c4[0])",True),('the high-branch core-5 onset comes earlier than the low-branch one',"E.t5[1]<E.t5[0]",True)],
  bad="E.c5[1]=16.76",limits='One shift (0.37 cells); one repeat. Gaps 17.5, 18, 19, 21 were not repeated, so the two-branch behaviour is shown only near 18.5.'),
 dict(n=127,slug='scaled-ring-fine',d=E127,title='The Scaled Ring on a Finer Grid',eq='radius 24, gap 42, core 4.8 (in 128³ cells) on 160³: onset radius %.3f (sealed 19.985 ± 0.2, LIT by 0.012) · 128³: 19.985 · onset time %.1f against %.1f on 128³'%(u3['Rc_rear_128'],u3['onset'],856.93),tier='[box · id] · one sealed, LIT at the edge',
  tag='The scaling holds on the finer grid, by a hair.',
  eli5='Last time the blown-up smoke ring started stretching where the bigger copy should. Its middle was thinner in grid squares, so we checked it again on a finer grid. It started stretching a little sooner in size, about a fifth of a square, just inside our window.',
  body=['One new run: the scaled radius-24 setup on 160³ (radius 30, core 6, gap 52.5 lattice cells, L = 2.5), Re 200. Rear ring chosen at half a pass of 2031.','<b>U3 LIT</b>: onset radius %.3f in 128³ cells, inside 19.785–20.185 by 0.012. On 128³ it was 19.985: the finer grid moves it %.3f.'%(u3['Rc_rear_128'],u3['Rc_rear_128']-19.985),'Not sealed (AMBER): onset at t = %.1f, %.1f%% later than on 128³ (856.9). Against radius 20 × 1.2 = 19.62 the finer grid lands %.2f above, closer than 128³ did (0.37).'%(u3['onset'],(u3['onset']/856.93-1)*100,u3['Rc_rear_128']-19.62)],
  draw=None,scale='h126-r24s-160-gap-52.5',
  ids=[('U3: 160³ in 19.785–20.185',"E.U3",True),('the finer grid lands closer to radius 20 × 1.2 than 128³ did',"Math.abs(E.r-16.35*1.2)<Math.abs(E.r128-16.35*1.2)",True),('onset time within 3% of 128³',"Math.abs(E.on/E.on128-1)<0.03",True)],
  bad="E.r=20.4",limits='Two grids for the scaled ring; the radius-20 reference itself was not rerun on 160³ in this setup.'),
]
BARS={126:SER126+GEN,127:SER127+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=478
EXTRA0={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
EXTRA={}
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h125-scaled-ring.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+56)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v56.py · PREDICTIONS-v0+56.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H126-H127; identities I478-I%03d'%(start-1))
