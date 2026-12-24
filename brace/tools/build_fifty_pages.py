# H150-H151 (v0+69). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h152-v69.json')
E150={'lev':{'even':[16.385,16.366],'odd':[16.276,16.220]},'q1':[V['q1']['fit'],V['q1']['w2']],'q2':[V['q2']['fit'],V['q2']['w2']]}
Q3=('c4' in V and 'c5' in V)
E151={'c4':V['c4']['fit4'] if Q3 else None,'c5':V['c5']['fit4'] if Q3 else None,'w2':[V['c4']['w2'],V['c5']['w2']] if Q3 else None,'s128':0.625,'s128_185':0.527,'s154_185':0.612}
st151=(E151['c5']-E151['c4']) if Q3 else float('nan')
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER150=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*2.5,y0:16.2,caption:'even 160 box · fitted ruler (front row) and no-cut ruler (back row) · gold: as built · blue: ring and analyser shifted half a cell · violet: analyser only',
 rows:[['fitted',[[0.2,E.lev.even[0],'rgba(196,130,40,.95)'],[0.5,E.q1[0],'rgba(26,82,118,.95)'],[0.8,E.q2[0],'rgba(130,40,200,.95)']],0.35],['no-cut',[[0.2,E.lev.even[1],'rgba(196,130,40,.95)'],[0.5,E.q1[1],'rgba(26,82,118,.95)'],[0.8,E.q2[1],'rgba(130,40,200,.95)']],0.65]],marks:[]}};"""
SER151=r"""SER=()=>{return {X:x=>x,Y:y=>y*1.2,y0:0,caption:'core-5 minus core-4 step · gold: 128 box · blue: 154 box · gap 18.25 (front) and 18.5 (back)',
 rows:[['gap 18.25',[[0.3,E.s128,'rgba(196,130,40,.95)'],[0.7,E.c5-E.c4,'rgba(26,82,118,.95)']],0.35],['gap 18.5',[[0.3,E.s128_185,'rgba(196,130,40,.95)'],[0.7,E.s154_185,'rgba(26,82,118,.95)']],0.65]],marks:[]}};"""
held=Q3 and abs(st151-0.625)<=0.03
P=[
 dict(n=150,slug='half-a-pane',d=E150,title='Half a Pane: the Ruler Is Part of the Switch',eq='even 160 box: as built %.3f · ring axis and analyser shifted half a cell (odd geometry) %.3f (Q1 LIT) · analyser alone centred on the axis %.3f (Q2 DEAD, sealed to stay at 16.385)'%(E150['lev']['even'][0],E150['q1'][0],E150['q2'][0]),tier='[box · id] · two sealed: one LIT, one DEAD',
  tag='Give an even box an odd box\'s geometry and it reads odd. Move only the analyser and it reads halfway.',
  eli5='Last time we learned that rings in even-sized boxes measure high and in odd-sized boxes low, and our guess at why was wrong. In an even box the ring sits right on a grid point and our measuring tool sits half a square off; in an odd box it is the other way round. So we moved both, half a square, inside an even box. It measured low, like an odd box. Then we moved only the measuring tool, so it sat exactly on the ring. It measured halfway between. That means part of the even-odd difference is where our ruler sits, not the ring itself. We bet that the ruler had nothing to do with it, and lost that bet.',
  body=['Drawer checked and recorded in the seal: 160 matched h109, h140, h147 and h149 (all high). Two runs through the memory guard, each with a new option (default off): XY_SHIFT moves both rings\' axis off N/2 in x and y; ANA_SHIFT moves the analyser\'s centre. Their saved radii are measured from the moved centre.','<b>Q1 LIT</b>: XY_SHIFT=0.5 with ANA_SHIFT=0.5 (axis between nodes, analyser on a node: an odd box\'s geometry) reads %.3f, within 0.03 of the odd level 16.276. The no-cut ruler reads %.3f against the odd boxes\' 16.218-16.222 and the even box\'s 16.366.'%(E150['q1'][0],E150['q1'][1]),'<b>Q2 DEAD</b>: ANA_SHIFT=0.5 alone (axis on a node, analyser centred exactly on it) reads %.3f, not 16.385: %.3f of the way down to the odd level (no-cut ruler %.3f, %.0f%% of the way).'%(E150['q2'][0],(16.385-E150['q2'][0])/(16.385-E150['q1'][0]),E150['q2'][1],100*(16.366-E150['q2'][1])/(16.366-E150['q1'][1])),'What it shows (AMBER): the level depends on where the analyser\'s grid sits against the ring, not only on the ring\'s place in the lattice. About half the even-odd shift on the fitted ruler (more on the no-cut ruler) comes from the analyser alone. The fourth corner, the ring shifted with the analyser left where it was, would show whether the two halves add.'],
  draw=None,scale='h152-r25-160-gap-43.75-oddgeom',
  ids=[('Q1: odd geometry in the even box within 0.03 of the odd level 16.276',"Math.abs(E.q1[0]-16.276)<=0.03",True),('Q2: the analyser on the axis stays within 0.03 of 16.385',"Math.abs(E.q2[0]-16.385)<=0.03",False),('the no-cut ruler puts Q1 within 0.01 of the odd boxes (16.218-16.222)',"E.q1[1]>=16.208&&E.q1[1]<=16.232",True),('Q2 lies strictly between the even and Q1 readings on both rulers',"E.q2[0]<E.lev.even[0]&&E.q2[0]>E.q1[0]&&E.q2[1]<E.lev.even[1]&&E.q2[1]>E.q1[1]",True)],
  bad="E.q1[0]=16.385",limits='One box size, one ring. The fourth corner (ring shifted, analyser not) is not run, so whether the halves add is open.'),
 dict(n=151,slug='where-the-fork-starts',d=E151,title='Gap 18.25 in the Wide Box',eq=('gap 18.25, 154 box: core 4 %.4f, core 5 %.4f, step %.4f vs the 128 box\'s 0.625 (Q3 %s, sealed within 0.03)'%(E151['c4'],E151['c5'],st151,'LIT' if held else 'DEAD')) if Q3 else 'gap 18.25, 154 box: runs not finished',tier='[box · id] · one sealed, %s'%('LIT' if held else 'DEAD'),
  tag=('At gap 18.25 the wider box leaves the step where the 128 box had it.' if held else 'At gap 18.25 the wider box pushes the step just past the bar, and lowers both cores.'),
  eli5=('Our curve has a touchy spot at gap 18.5, where a bigger box changes the answer. At gap 18 a bigger box changes nothing. So we tried halfway, gap 18.25, in the bigger box. The answer stayed the same as in the small box. So the box only starts to matter somewhere between 18.25 and 18.5.' if held else 'Our curve has a touchy spot at gap 18.5, where a bigger box changes the answer. At gap 18 a bigger box changes nothing. So we tried halfway, gap 18.25, in the bigger box. The gap between thin and fat rings came out 0.656 against 0.625 in the small box. We had said it must stay within 0.03, and it missed by a hair, 0.001. Both rings also measured a little smaller in the bigger box. So the box is already starting to matter here, but only just.'),
  body=['Drawer checked and recorded in the seal: empty for both. Two runs: radius 20, core 4 and core 5, gap 18.25 (d0 36.5), 154 box, 3000 steps each, through the memory guard.',('<b>Q3 %s</b>: core 4 reads %.4f (128 box 16.420), core 5 %.4f (17.045); step %.4f against 0.625. The ruler rounds to 0.001 and gives 0.655, on the bar\'s edge, so the step is judged on four places: outside by 0.0008. No-cut ruler: %.3f and %.3f.'%('LIT' if held else 'DEAD',E151['c4'],E151['c5'],st151,E151['w2'][0],E151['w2'][1])) if Q3 else 'Runs not finished.','What it shows (AMBER): '+('the box effect at the fork (0.527 to 0.61-0.63 at gap 18.5) has not begun at 18.25; it switches on within a quarter gap.' if held else 'at 18.25 the wider box lowers both cores (by 0.10 and 0.07) and moves the step by 0.031, a third of its 0.09 at 18.5. The box effect is starting here, small; at 18 it was absent.')],
  draw=None,scale='h153-core4-154-gap-36.5',
  ids=[('Q3: the 154-box step at gap 18.25 within 0.03 of 0.625',"Math.abs((E.c5-E.c4)-0.625)<=0.03",held),('each core reads within 0.15 of the 128 box (16.420, 17.045)',"Math.abs(E.c4-16.420)<=0.15&&Math.abs(E.c5-17.045)<=0.15",bool(Q3 and abs(E151["c4"]-16.420)<=0.15 and abs(E151["c5"]-17.045)<=0.15)),('core 5 reads above core 4',"E.c5>E.c4",True)],
  bad="E.c5=E.c4",limits='One gap between 18 and 18.5; the 128-box step at 18.25 is one run per core.'),
]
BARS={150:SER150+GEN,151:SER151+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=571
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
    prev=slug(P[idx-1]) if idx else 'h149-the-fork-holds-still.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-24 (v0+69)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v69.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+69.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    import sys; sys.path.insert(0,HERE); import bandnote; html=html.replace('<div class="nav">',bandnote.note(p['n'])+'<div class="nav">',1)   # v0+72: appended band note (declared in docs/APPENDED.txt)
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H150-H151; identities I571-I%03d'%(start-1))
