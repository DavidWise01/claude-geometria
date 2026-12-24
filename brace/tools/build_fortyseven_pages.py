# H144-H145 (v0+66). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h145-v66.json'); A=J('h145-a1.json')
E144={'cpr':V['cpr'],'wide':V['wide_series'],'w2':[V['w245']['w2'],V['w255']['w2']],'jit':[A[k]['jitter'] for k in ('default 1.7-2.3 @2.0','window 1.6-2.4 @2.0','window 1.8-2.2 @2.0','level 1.8 (1.5-2.1)')]}
E145={'c4':[16.919,V['c4']['fit']],'c5':[17.284,V['c5']['fit']],'w2step':round(V['c5']['w2']-V['c4']['w2'],3)}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER144=r"""SER=()=>{return {X:x=>(x-23.5)/3,Y:y=>(y-16.2)*2.5,y0:16.2,caption:'wide box (6.4 radii), fitted onset against cells per radius · gold: 24 and 25 (older runs) · blue: 24.5, 25.5, 26 (new)',
 rows:[['wide',E.cpr.map((c,i)=>[c,E.wide[i],(i===0||i===2)?'rgba(196,130,40,.95)':'rgba(26,82,118,.95)']),0.5]],marks:[]}};"""
SER145=r"""SER=()=>{return {X:x=>x===128?0.3:0.65,Y:y=>(y-16.6)*0.9,y0:16.6,caption:'gap 21, fitted onset · blue: core 4 · gold: core 5 · left: 128 box · right: 154 box',
 rows:[['core 4',[[128,E.c4[0],'rgba(26,82,118,.95)'],[154,E.c4[1],'rgba(26,82,118,.95)']],0.35],['core 5',[[128,E.c5[0],'rgba(196,130,40,.95)'],[154,E.c5[1],'rgba(196,130,40,.95)']],0.65]],marks:[]}};"""
P=[
 dict(n=144,slug='two-levels',d=E144,title='The Jitter Has Two Levels',eq='wide box at 24 / 24.5 / 25 / 25.5 / 26 cells a radius: %s (J1, J2 DEAD: half steps sit 0.107 and 0.057 from their neighbours\' mean) · the jitter survives every readable ruler variant (A1: 3 of 4, one unreadable)'%' / '.join('%.3f'%v for v in E144['wide']),tier='[box · id] · three sealed: two DEAD, one AMBER',
  tag='Not scatter: two values. 24 and 25 read 16.385; 24.5, 25.5 and 26 read 16.275.',
  eli5='We had five measurements of the same smoke ring, each drawn on a slightly different grid. We bet the in-between grids would land in the middle of their neighbours. They didn\'t. Instead the five numbers came out as two groups: two of them at about 16.39 and three at about 16.27, with nothing in between. That isn\'t random wobble. It\'s like a light switch that\'s either on or off. The two "on" ones are our two oldest runs. Something about them is different, and the next job is to find what.',
  body=['Drawer checked and recorded in the seal: empty for both. Two new wide-box runs: radius 24.5 (157 box) and 25.5 (163 box), Re 200, the same shape in radius units. Launched one at a time by the memory guard; the container restarted once during the first, and the queue began again from it (about 25 minutes lost).','<b>J1 DEAD</b>: 24.5 cells a radius reads %.3f, %.3f from 16.3855. <b>J2 DEAD</b>: 25.5 reads %.3f, %.3f from 16.330.'%(E144['wide'][1],16.3855-E144['wide'][1],E144['wide'][3],16.330-E144['wide'][3]),'<b>A1 AMBER</b> (sealed before the re-read): with the fit window widened or narrowed and the crossing level lowered, the largest neighbour step stays %s (all over 0.08). The fourth variant (crossing 2.2) cannot be read: three runs end before their ratio reaches it. So the jitter is not the ruler\'s window or level.'%', '.join('%.3f'%j for j in E144['jit'][1:]),'What it shows (AMBER): the five wide readings fall on two levels, 16.385 ± 0.001 (24 and 25: h135 and h109) and 16.276 ± 0.003 (24.5, 25.5 and 26: this and last turn\'s runs). The no-cut ruler (recorded from this turn on) reads 24.5 and 25.5 at %.3f and %.3f: they agree within 0.007 there too. The two high runs are the two oldest of the five. h109 sampled every 25 steps, the rest every 50. Something those two share may set the level, and not the resolution.'%(E144['w2'][0],E144['w2'][1])],
  draw=None,scale='h145-r24.5-157-gap-42.875',
  ids=[('J1: 24.5 within 0.05 of its neighbours\' mean',"Math.abs(E.wide[1]-(E.wide[0]+E.wide[2])/2)<=0.05",False),('J2: 25.5 within 0.05 of its neighbours\' mean',"Math.abs(E.wide[3]-(E.wide[2]+E.wide[4])/2)<=0.05",False),('two levels: 24 and 25 within 0.005 of each other, 24.5 / 25.5 / 26 within 0.01 (AMBER)',"Math.abs(E.wide[0]-E.wide[2])<0.005&&Math.max(E.wide[1],E.wide[3],E.wide[4])-Math.min(E.wide[1],E.wide[3],E.wide[4])<0.01",True),('A1 where readable: every ruler variant leaves a jitter over 0.08',"E.jit.every(j=>j>=0.08)",True)],
  bad="E.wide[1]=16.39",limits='Five wide-box runs, one each. Which property of the two older runs sets the higher level is not tested.'),
 dict(n=145,slug='the-step-at-twenty-one',d=E145,title='Gap 21 in a Wider Box: the Step Holds a Third Time',eq='gap 21, 154 box: core 4 %.3f, core 5 %.3f, step %.3f vs 0.365 in the 128 box (G1 LIT, sealed within 0.03)'%(E145['c4'][1],E145['c5'][1],E145['c5'][1]-E145['c4'][1]),tier='[box · id] · one sealed, LIT',
  tag='Third gap, same answer: both cores drop 0.16, the step moves 0.001.',
  eli5='We tried the bigger-room test at a third distance between the rings. Both rings started stretching 0.16 sooner, and the gap between thin and fat stayed exactly the same, to a thousandth. Three distances now, same answer every time: the room moves both rings, never the difference between them.',
  body=['Drawer checked and recorded in the seal: empty. Two new runs: radius 20, core 4 and core 5, gap 21 (d0 42), Re 200, 154 box, one at a time under the memory guard.','<b>G1 LIT</b>: core 4 reads %.3f (128 box: 16.919), core 5 %.3f (17.284), step %.3f against 0.365.'%(E145['c4'][1],E145['c5'][1],E145['c5'][1]-E145['c4'][1]),'What it shows (AMBER): the step is box-free at gaps 18, 19 and 21 (moves 0.011 / 0.013 / 0.001), while both cores drop 0.09-0.16. The no-cut ruler reads the step at gap 21 as %.3f, not 0.364: the two rulers agree that the box leaves the step alone but not on its size, so the step\'s size belongs to the ruler that measured it.'%E145['w2step']],
  draw=None,scale='h146-core4-154-gap-42',
  ids=[('G1: the gap-21 step in the 154 box within 0.03 of 0.365',"Math.abs((E.c5[1]-E.c4[1])-0.365)<=0.03",True),('both cores move down in the wider box',"E.c4[1]<E.c4[0]&&E.c5[1]<E.c5[0]",True),('the two cores move within 0.02 of each other',"Math.abs((E.c4[0]-E.c4[1])-(E.c5[0]-E.c5[1]))<0.02",True)],
  bad="E.c5[1]=17.20",limits='Two box widths at gap 21; the no-cut ruler was not recorded for the 128-box runs, so its step there is unknown.'),
]
BARS={144:SER144+GEN,145:SER145+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=550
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
    prev=slug(P[idx-1]) if idx else 'h143-the-step-at-nineteen.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-23 (v0+66)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v66.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+66.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    import sys; sys.path.insert(0,HERE); import bandnote; html=html.replace('<div class="nav">',bandnote.note(p['n'])+'<div class="nav">',1)   # v0+72: appended band note (declared in docs/APPENDED.txt)
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H144-H145; identities I550-I%03d'%(start-1))
