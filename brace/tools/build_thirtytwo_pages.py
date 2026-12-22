# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h116-v51.json')
E116={'c':[[3,V['core3']['Rc_rear'],V['core3']['onset']],[4,16.346,598.79],[5,17.123,508.18],[6,V['core6']['Rc_rear'],V['core6']['onset']]],'P1':V['P1'],'P2':V['P2']}
E117={'t':V['P3']['onset'],'f':1224.6,'err':V['P3']['err_pct'],'ok':V['P3']['lit'],'on':[[16,498.82],[17.5,598.79],[19,711.15],[21,859.48],[23,1035.77],[25,V['P3']['onset']]]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER116=r"""SER=()=>{return {X:x=>(x-2.5)/4,Y:y=>(y-15.5)*0.4,y0:15.5,caption:'gap 17.5, Re 200 · rear ring radius at onset, cells, for cores 3 to 6 · gold: run before · blue: cores 3 and 6, sealed first on the line through 4 and 5',
 rows:[['radius',E.c.map(q=>[q[0],q[1],(q[0]===3||q[0]===6)?'rgba(26,82,118,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[]}};"""
SER117=r"""SER=()=>{return {X:x=>(x-15)/11,Y:y=>y/2400,y0:0,caption:'onset time against gap (Re 200, core 4) · gold: 16–23 · blue: gap 25, sealed at 1224.6 ± 4% from the power law through 16–23',
 rows:[['onsets',E.on.map(q=>[q[0],q[1],q[0]===25?'rgba(26,82,118,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[[25,'sealed 1224.6','rgba(26,82,118,.8)']]}};"""
c3,c6=V['core3'],V['core6']
P=[
 dict(n=116,slug='core-size',d=E116,title='Fatter Cores Stretch Sooner',eq='gap 17.5 · rear radius at onset for cores 3, 4, 5, 6: %.2f, 16.35, 17.12, %.2f cells · sealed on the line through 4 and 5: core 3 15.57 ± 0.5 (LIT), core 6 17.90 ± 0.5 (LIT)'%(c3['Rc_rear'],c6['Rc_rear']),tier='[box · id] · two sealed, both LIT',
  tag='The thicker the core, the sooner it stretches, and the bigger its ring still is.',
  eli5='We made the smoke ring\'s middle thinner and fatter and timed when the back ring\'s middle first got twice as long as it was wide. The fattest one did it soonest, while its ring was still the biggest; the thinnest one did it last, when its ring had shrunk the most. Before running the thinnest and the fattest, we drew a straight line through the two middle sizes we had and guessed where they would land, allowing half a square either way. Both landed inside.',
  body=['Two new runs, 128³, gap 17.5, Reynolds number 200, from t = 0: core 3 and core 6 (cores 4 and 5 are H110 and H114). Onset: v49.onset, unchanged.','<b>P1 LIT</b>: core 3 at %.2f cells (sealed 15.07–16.07; the line said 15.57). <b>P2 LIT</b>: core 6 at %.2f (sealed 17.40–18.40; the line said 17.90).'%(c3['Rc_rear'],c6['Rc_rear']),'Not sealed (AMBER): the steps are 0.37, 0.78 and 0.54 cells per core cell, so the straight line is a fair summary, not a law. Onset time falls steadily with core size: %.0f, 599, 508, %.0f. Before sealing, I tried the rings\' starting separation over their radius as a second variable; the gap trend is not monotonic (gap 14 sits above 16), so with seven runs it was not used.'%(c3['onset'],c6['onset'])],
  draw=None,scale='h116-core6-128-gap-35',
  ids=[('P1: core 3 onset radius in 15.07–16.07',"E.P1",True),('P2: core 6 onset radius in 17.40–18.40',"E.P2",True),('the onset radius rises with core size, 3 to 6',"E.c.every((q,i)=>i===0||q[1]>E.c[i-1][1])",True),('the onset comes sooner with core size, 3 to 6',"E.c.every((q,i)=>i===0||q[2]<E.c[i-1][2])",True)],
  bad="E.P1=false",limits='One gap, one grid, one Reynolds number; core 3 is only 3 cells across on 128³.'),
 dict(n=117,slug='gap-25-clock',d=E117,title='The Onset Clock at Gap 25',eq='power law through gaps 16–23 (exponent 2.006) · sealed for gap 25: 1224.6 ± 4%% · measured %.1f (%+.2f%%)'%(E117['t'],E117['err']),tier='[box · id] · out of sample, second step',
  tag='The exponent was not falling; the forecast that trusted that landed.',
  eli5='Last time I guessed the stretch clock would slow down more for far-apart rings. When I checked before guessing, it wasn\'t slowing: from gap 16 on, every step grew by about the square of the gap. So I drew the curve through gaps 16 to 23, read off gap 25, and wrote down 1225 ticks. It came in at 1233, less than one percent late.',
  body=['Before sealing: v0+50\'s recommendation assumed the local exponent keeps falling. It does not; between neighbouring gaps it is 2.70 (14–16), 2.04, 2.09, 1.89, 2.05 (21–23). Only the first step is steep. Fitted to 16–21 alone, the power law would have called gap 23 at 1036.3 against the measured 1035.8, so the forecast used 16–23 and was not pushed lower.','<b>P3 LIT</b>: gap 25 (128³, core 4, Re 200) reached onset at %.1f, against 1224.6 (%+.2f%%; window 1175.6–1273.6).'%(E117['t'],E117['err'])],
  draw=None,scale='h116-onset-128-gap-50',
  ids=[('P3: gap 25 onset within 4% of 1224.6',"Math.abs(E.err)<=4",True),('onset time rises with gap through 25',"E.on.every((q,i)=>i===0||q[1]>E.on[i-1][1])",True)],
  bad="E.err=9",limits='Two steps beyond the data used to fit; one Reynolds number; one grid.'),
]
BARS={116:SER116+GEN,117:SER117+GEN}




def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=445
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
    prev=slug(P[idx-1]) if idx else 'h115-clock-from-the-curve.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+51)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · v51.py · PREDICTIONS-v0+51.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H116-H117; identities I445-I%03d'%(start-1))
