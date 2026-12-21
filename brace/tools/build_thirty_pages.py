# H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h112-v49.json')
RUNS6=[['14',0.4789,16.449],['16',0.5266,16.111],['17.5',0.5273,16.346],['19',0.516,16.541],['21',V['g21']['share'],V['g21']['Rc_rear']],['Re 300',V['re300']['share'],V['re300']['Rc_rear']]]
RUNS6[0]=['14',V['g14']['share'],V['g14']['Rc_rear']]
E112={'r':RUNS6,'M1':V['M1'],'M2':V['M2'],'M4':V['M4'],'win':{'16':[1.676,0.936],'17.5':[1.823,0.829],'19':[1.944,0.845]},'own':{'16':[1.676,0.936],'17.5':[1.989,1.021],'19':[2.297,1.1]}}
E113={'x':V['g21']['pass'],'f':1745,'err':V['M3']['err_pct'],'ok':V['M3']['lit'],'sha':V['ridge_measure_sha256_prefix']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER112=r"""SER=()=>{return {X:x=>(x-0.4)/0.25,Y:y=>(y-15)*0.25,y0:15,caption:'six onsets · across: share of the pass time (sealed 0.49–0.55, dashes) · up: the rear ring\'s radius at onset, cells (sealed 15.5–17.1) · gold: gaps at Re 200 · red: Re 300',
 rows:[['onsets',E.r.map(q=>[q[1],q[2],q[0]==='Re 300'?'rgba(192,57,43,.95)':'rgba(196,130,40,.95)']),0.5]],marks:[[0.49,'0.49','rgba(26,82,118,.8)'],[0.55,'0.55','rgba(26,82,118,.8)']]}};"""
SER113=r"""SER=()=>{return {X:x=>(x-1700)/90,Y:y=>y*0.5,y0:0,caption:'gap 21 · gold: the sealed forecast 1745 (±2% dashed) · blue: the locked ridge measure\'s pass',
 rows:[['sealed',[[E.f,0.3,'rgba(196,130,40,.95)']],0.35],['measured',[[E.x,0.3,'rgba(26,82,118,.95)']],0.65]],marks:[[E.f*0.98,'−2%','rgba(196,130,40,.7)'],[E.f*1.02,'+2%','rgba(196,130,40,.7)']]}};"""
sh=lambda k:'%.3f'%[q for q in RUNS6 if q[0]==k][0][1]
rc=lambda k:'%.2f'%[q for q in RUNS6 if q[0]==k][0][2]
P=[
 dict(n=112,slug='onset-follows-the-ring',d=E112,title='The Onset Follows the Ring, Not the Clock',eq='rear core twice as long as wide · share of the pass time: 14 → '+sh('14')+', 21 → '+sh('21')+', Re 300 → '+sh('Re 300')+' (sealed 0.49–0.55: DEAD) · rear ring radius at onset: '+rc('14')+', '+rc('21')+', '+rc('Re 300')+' cells (sealed 15.5–17.1: LIT)',tier='[box · id] · two sealed DEAD, one LIT',
  tag='It isn\'t half way. It\'s when the ring has shrunk by a fifth.',
  eli5='We guessed the back smoke ring\'s middle always gets stretched half way through the race. In a closer race it happened earlier, and in a race with thinner smoke (less sticky air) it happened later, so that guess was wrong twice. What stayed the same in every race was how small the back ring had got when it happened: about 16 squares across instead of 20. So the stretching waits for the ring to shrink, not for the clock.',
  body=['New runs, 128³: gaps 14 and 21 (Reynolds number 200) and gap 17.5 at Reynolds number 300 (τ 0.51), all from t = 0. Onset: the first row where the rear ring\'s σz/σr (the one ruler) reaches 2, interpolated between rows. Pass time: gap 14 the detector\'s 726.42; gap 21 and Re 300 the locked ridge measure in the same run.','<b>M1 DEAD</b>: gap 14 at '+sh('14')+' of the pass, under the 0.49 floor (gap 21: '+sh('21')+', inside). <b>M2 DEAD</b>: Re 300 at '+sh('Re 300')+', over the 0.55 ceiling. The half-way rule held only for gaps 16 to 19.','<b>M4 LIT</b> (appended to the sealed file mid-run, before any run output was read): the rear ring\'s centre radius at onset is '+rc('14')+', '+rc('21')+' and '+rc('Re 300')+' cells (sealed 15.5–17.1). Across all six runs it is 15.94 to 16.94 cells, about 0.82 of the starting radius (20).','Why the length-per-radius ratio rose with the gap (AMBER, no run): part of it is the fit window. Each gap was fitted from t = 100 to where tracking ended, later for larger gaps, and the curve steepens late. Fitted over one common window (t 100 to 825), the one ruler\'s σz per radius is 0.94, 0.83, 0.85 (was 0.94, 1.02, 1.10); the 80% length still rises, 1.68, 1.82, 1.94.'],
  draw=None,scale='h112-onset-128-gap-42',
  ids=[('M1: onset at 0.49–0.55 of the pass for gaps 14 and 21',"E.M1",False),('M2: the same at Re 300',"E.M2",False),('M4: rear radius at onset 15.5–17.1 cells for 14, 21 and Re 300',"E.M4",True),('all six onsets within 15.9–17.0 cells',"E.r.every(q=>q[2]>15.9&&q[2]<17)",True)],
  bad="E.M4=false",limits='One grid (128³); radius in lattice cells of one starting size (R = 20); two Reynolds numbers.'),
 dict(n=113,slug='gap-21-called',d=E113,title='Gap 21, Called to 0.06%',eq='gap 21 (128³, never run) · sealed: 1745 ± 2%, the power law through 19 and 20 extended one step · locked ridge measure: '+str(E113['x'])+' ('+('%+.2f'%E113['err'])+'%)',tier='[box · id] · out of sample',
  tag='One step past the last point, and it landed.',
  eli5='We had timed two smoke-ring races, one with the rings 19 squares apart and one with them 20 apart. Rings that start further apart take longer to pass each other, and the time grows a bit faster than the gap does. We drew the curve through those two races and kept going one more step to guess the race at 21 squares apart: 1745 ticks. We wrote that down and locked it away before running it. Then we ran it, and it came in at 1746, one tick off. One good guess one step past the data does not mean the curve keeps going the same way forever, but it is a good sign.',
  body=['128³, gap 21, Reynolds number 200, from t = 0 with maps every 50 lattice steps from 6300 to 7500. Ridge measure: v45_head.py, hash checked before use.','<b>M3 LIT</b>: '+str(E113['x'])+' against the sealed 1745 ('+('%+.3f'%E113['err'])+'%; window 1710.1–1779.9). The local exponent between 19 and 20 (2.355) carries one more step. Between 16 and 18 it was 2.07, so the curve steepens with the gap; one point beyond the data does not say how far that continues.'],
  draw=None,scale='h112-onset-128-gap-42',
  ids=[('M3: gap 21 within 2% of 1745',"Math.abs(E.err)<=2",True),('the measure\'s file is the sealed one',"E.sha==='41ed918546175483'",True)],
  bad="E.err=4",limits='One extrapolation step; the exponent is changing with the gap.'),
]
BARS={112:SER112+GEN,113:SER113+GEN}


def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=433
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
    prev=slug(P[idx-1]) if idx else 'h111-three-grids.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+49)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v48.py · v49.py · PREDICTIONS-v0+49.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H112-H113; identities I433-I%03d'%(start-1))
