# H132-H133 (v0+59). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h132-v59.json')
E132={'box':[6.4,5.35],'r20':[16.336,V['box107']['fit']],'Y1':V['Y1'],'scale':[1.0,1.2,1.5],'unit':[16.336,round(19.904/1.2,3),round(19.865*1.25/1.5,3)]}
E133={'c7':[17.932,V['c7m']['fit']],'c8':[17.883,V['c8m']['fit']],'c7f':[17.926,V['c7m']['first_row']],'c8f':[17.83,V['c8m']['first_row']],'Y2':V['Y2'],'Y2b':V['Y2b']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER132=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*1.6,y0:16.2,caption:'radius-20 setup, onset radius in radius-20 cells · gold: box 6.4 radii (128) and 5.35 radii (107) · blue: the same shape scaled 1.0, 1.2, 1.5 · grey: the Y1 target 16.587',
 rows:[['box',[[0.25,E.r20[0],'rgba(196,130,40,.95)'],[0.45,E.r20[1],'rgba(196,130,40,.95)'],[0.35,16.587,'rgba(120,120,120,.8)']],0.35],['scale',E.scale.map((s,i)=>[0.25+0.25*i,E.unit[i],'rgba(26,82,118,.95)']),0.65]],marks:[]}};"""
SER133=r"""SER=()=>{return {X:x=>x,Y:y=>(y-17.6)*1.5,y0:17.6,caption:'core 7 and core 8 at gap 17.5, fitted onset radius, rings unmoved and moved 0.25 cells · gold: core 7 · red: core 8',
 rows:[['unmoved',[[0.3,E.c7[0],'rgba(196,130,40,.95)'],[0.6,E.c8[0],'rgba(192,57,43,.95)']],0.35],['moved 0.25',[[0.3,E.c7[1],'rgba(196,130,40,.95)'],[0.6,E.c8[1],'rgba(192,57,43,.95)']],0.65]],marks:[]}};"""
P=[
 dict(n=132,slug='not-the-box',d=E132,title='Not the Box: Why the Scaled Ring Missed, Narrowed',eq='radius 20, core 4, gap 35, Re 200 in a 107-cell box (5.35 radii, like the scaled runs): fitted onset %.3f (sealed 16.587 ± 0.12: Y1 DEAD) · 128 box: 16.336 · in radius-20 units, the same shape scaled 1.0, 1.2, 1.5 reads 16.336, %.3f, %.3f'%(E132['r20'][1],E132['unit'][1],E132['unit'][2]),tier='[box · id] · one sealed, DEAD',
  tag='The box was innocent. The smallest ring is the odd one out.',
  eli5='The bigger copy of our smoke ring started stretching a little late. We guessed the box was too tight around the bigger ring, since the box had not grown with it. So we shrank the box around the small ring to the same tightness. The small ring did not change at all. The box was not it. What is left: our smallest ring may be drawn with too few squares across its middle.',
  body=['Recommendation 1 was replaced before running, and the seal says why: Re here is Γ/ν, and the scaled run already had the same Γ and ν as radius 20, so the same Re. With Γ and ν fixed, scaling every length by 1.2 gives exactly the same flow in the Navier–Stokes equations, slower by 1.44 in time. Raising Γ by 1.2 would have changed Re to 240 and tested nothing. The one length the scaled runs did not scale was the periodic box: 6.4 radii for radius 20, 5.33 for both scaled runs.','One new run: radius 20 in a 107-cell box. <b>Y1 DEAD</b>: %.3f, 0.02 from the 128-box value, not near 16.587. The box does not explain the miss.'%E132['r20'][1],'What is left (AMBER): resolution. In radius-20 units the three scalings read 16.336 (core 4 cells), %.3f (4.8 cells), %.3f (6 cells): the last two agree within 0.04, the first sits 0.22–0.25 low. Against it: core 3 on 160³ against 128³ moves only +0.095 (16.053 vs 15.958, fitted), and core 3 is thinner still. Not settled.'%(E132['unit'][1],E132['unit'][2])],
  draw=None,scale='h132-r20-107-gap-35',
  ids=[('Y1: the 107 box lands at 16.587 ± 0.12',"E.Y1",False),('the 107 box is within 0.05 of the 128 box',"Math.abs(E.r20[1]-E.r20[0])<0.05",True),('the 1.2 and 1.5 scalings agree within 0.05 in radius-20 units',"Math.abs(E.unit[1]-E.unit[2])<0.05",True),('scale 1.0 sits more than 0.15 below both',"E.unit[1]-E.unit[0]>0.15&&E.unit[2]-E.unit[0]>0.15",True)],
  bad="E.unit[0]=16.57",limits='One box size; the resolution reading is unsealed and core 3\'s grid pair cuts against it.'),
 dict(n=133,slug='core8-dip-holds',d=E133,title='Core 8\'s Dip Survives a Nudge',eq='gap 17.5, rings moved 0.25 cells, fitted: core 7 %.3f (was 17.932), core 8 %.3f (was 17.883): core 8 still under (Y2 LIT), each within 0.03 of unmoved (Y2b LIT) · dip 0.049 unmoved, %.3f moved'%(E133['c7'][1],E133['c8'][1],E133['c7'][1]-E133['c8'][1]),tier='[box · id] · two sealed, both LIT',
  tag='Small, but bigger than the ruler\'s wobble.',
  eli5='The fattest-middle ring started stretching a tiny bit before the next fattest. That gap was so small it could have been our ruler wobbling. We nudged both rings and measured again. The fattest one was still first, and each answer moved less than the gap. So the dip is small but real.',
  body=['Two new runs at 128³, Re 200: core 7 and core 8, gap 17.5, both rings moved 0.25 cells.','<b>Y2 LIT</b>: core 8 %.3f under core 7 %.3f. <b>Y2b LIT</b>: core 7 moved %.3f, core 8 moved %.3f from their unmoved values.'%(E133['c8'][1],E133['c7'][1],E133['c7'][1]-E133['c7'][0],E133['c8'][1]-E133['c8'][0]),'What it shows (AMBER): across two lattice positions the dip is 0.049 and %.3f; the largest movement of either core under the nudge is %.3f. The dip is about twice the wobble. The first-row ruler, for the record, reads %.3f and %.3f moved.'%(E133['c7'][1]-E133['c8'][1],abs(E133['c7'][1]-E133['c7'][0]),E133['c7f'][1],E133['c8f'][1])],
  draw=None,scale='h133-core8-128-gap-35-s25',
  ids=[('Y2: core 8 under core 7 when moved',"E.Y2",True),('Y2b: each within 0.03 of unmoved',"E.Y2b",True),('the smaller dip exceeds the largest nudge movement',"Math.min(E.c7[0]-E.c8[0],E.c7[1]-E.c8[1])>Math.max(Math.abs(E.c7[1]-E.c7[0]),Math.abs(E.c8[1]-E.c8[0]))",True)],
  bad="E.c8=[17.95,17.97]",limits='Two lattice positions, one gap, one grid.'),
]
BARS={132:SER132+GEN,133:SER133+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=504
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
    prev=slug(P[idx-1]) if idx else 'h131-second-reading.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-22 (v0+59)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v59.py · PREDICTIONS-v0+59.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H132-H133; identities I504-I%03d'%(start-1))
