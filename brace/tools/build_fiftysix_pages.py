# H162-H163 (v0+75). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











import sys; sys.path.insert(0,os.path.join(BR,'fluid')); import reading as _rd; LEG26O=_rd.legacy('h158-r26-167-gap-45.5-c')
V=J('h159-v75.json'); S=lambda b:'LIT' if b else 'DEAD'
E162={'r23':V['r23']['centred'],'r24':V['r24'],'r25':V['r25'],'r26o':V['r26o'],'r26e':V['r26e']['centred'],'r27':V['r27']['centred'],'lvl':16.3075}
E163={'r26o':V['r26o'],'r26e':V['r26e']['centred'],'l26o':LEG26O,'l26e':V['r26e']['legacy']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER162=r"""SER=()=>{return {X:x=>(x-22.5)/5,Y:y=>(y-16.2)*4,y0:16.2,caption:'the centred reading against ring radius (radius-20 cells) · red: radius 23, 24, 25, 26 (both boxes), 27 · grey dashes: the 25-26 level',
 rows:[['radius',[[23,E.r23,'rgba(192,57,43,.95)'],[24,E.r24,'rgba(196,130,40,.95)'],[25,E.r25,'rgba(192,57,43,.95)'],[26,E.r26o,'rgba(192,57,43,.95)'],[26,E.r26e,'rgba(26,82,118,.95)'],[27,E.r27,'rgba(192,57,43,.95)']],0.5]],marks:[]}};"""
SER163=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*4,y0:16.2,caption:'radius 26: odd 167 box and even 166 box · gold: legacy reading · red: centred reading',
 rows:[['legacy',[[0.3,E.l26o,'rgba(196,130,40,.95)'],[0.7,E.l26e,'rgba(196,130,40,.95)']],0.35],['centred',[[0.3,E.r26o,'rgba(192,57,43,.95)'],[0.7,E.r26e,'rgba(192,57,43,.95)']],0.65]],marks:[]}};"""
P=[
 dict(n=162,slug='the-short-hour',d=E162,title='The Short Hour',eq='centred reading by radius: 23 %.4f, 24 %.4f, 25 %.4f, 26 %.4f / %.4f, 27 %.4f · radius 27 within 0.01 of 16.3075 (W1 %s) · radius 23 at least 0.02 below radius 24 (W2 %s)'%(E162['r23'],E162['r24'],E162['r25'],E162['r26o'],E162['r26e'],E162['r27'],S(V['W1']),S(V['W2'])),tier='[box · id] · two sealed: %s, %s'%(S(V['W1']),S(V['W2'])),
  tag='Radius 25, 26 and 27 read level. Radius 24 is the one out of line, and radius 23 sits above it, not below.',eli5='We wanted to know whether a bigger smoke ring gives a bigger answer. We had three sizes and one looked low, size 24. So we added a smaller one, 23, and a bigger one, 27. We bet 27 would match 25 and 26, and it did, to within 0.001. We also bet 23 would be even lower than 24, which would mean small rings read low. It was not: 23 came out higher than 24. So the answer is flat from 25 up, and 24 alone is odd. Our best guess is that the size-24 runs were stopped a little too early for the ruler to see enough of the ring after the moment it measures.',body=['Drawer checked and recorded in the seal: empty for radius 23 (147 box) and 27 (173 box). Two runs, scaled from radius 25 (core 0.2R, gap 1.75R, box about 6.4R, ruler R/10; steps as R squared: 4000 and 5600).','<b>W1 %s</b>: radius 27 reads %.4f, %+.4f from the 25-26 level 16.3075. <b>W2 %s</b>: radius 23 reads %.4f, which is %.4f <i>above</i> radius 24 (%.4f), not 0.02 below it.'%(S(V['W1']),E162['r27'],V['W1_dev'],S(V['W2']),E162['r23'],-V['W2_below24'],E162['r24']),'Legacy reading of the same new runs, for comparison: radius 23 %.4f, radius 27 %.4f.'%(V['r23']['legacy'],V['r27']['legacy']),'What it shows (AMBER): from radius 25 up the centred reading is level (16.3083, 16.3067 and 16.3032, 16.3069), and radius 23 (16.2905) sits close below it. Radius 24 (16.2755) is the outlier. Its runs differ in one way: 3800 steps. Checked after the runs, not sealed: the ruler fits the ring\'s shape up to 100 time units past the moment it reads, and the radius-24 runs end only 62 to 75 units after that moment (radius 23: 170, 25: 152, 26: 133), so the fit loses its late points (23 instead of 28). A radius-24 rerun with enough steps would test it.'],
  draw=None,scale='h159-r27-173-gap-47.25-c',
  ids=[('W1: radius 27 within 0.01 of the 25-26 level',"Math.abs(E.r27-E.lvl)<=0.01",V['W1']),('W2: radius 23 at least 0.02 below radius 24',"E.r23<=E.r24-0.02",V['W2']),('radius 24 is the lowest of the five radii',"E.r24<Math.min(E.r23,E.r25,E.r26o,E.r27)",E162['r24']<min(E162['r23'],E162['r25'],E162['r26o'],E162['r27']))],
  bad="E.r24=16.31",limits='One run per radius (two at 26); radius 24\'s runs are 3800 steps, the others scaled up from 4600.'),
 dict(n=163,slug='parity-on-the-trusted-ruler',d=E163,title='Parity on the Trusted Ruler',eq='radius 26, centred: odd 167 %.4f, even 166 %.4f, apart %.4f (W3 %s, sealed within 0.01) · legacy: %.4f and %.4f, apart %.4f'%(E163['r26o'],E163['r26e'],abs(E163['r26o']-E163['r26e']),S(V['W3']),E163['l26o'],E163['l26e'],abs(E163['l26o']-E163['l26e'])),tier='[box · id] · one sealed: %s'%S(V['W3']),
  tag='Re-sealed on the trusted reading at a third radius: even and odd boxes agree.',
  eli5='We already showed, at two ring sizes, that our fixed ruler makes even-sized and odd-sized boxes agree. This time we tried a third size and bet on it before running. The two boxes came out 0.0035 apart, well inside the 0.01 we bet on. The old ruler on the same pair disagreed by %.3f.'%abs(E163['l26o']-E163['l26e']),
  body=['Drawer checked and recorded in the seal: empty for the even 166 box. One run, radius 26, core 5.2, gap 45.5, 4800 steps.','<b>W3 %s</b>: centred, the even 166 box reads %.4f against the odd 167 box\'s %.4f: %+.4f. The legacy reading of the same two runs: %.4f and %.4f.'%(S(V['W3']),E163['r26e'],E163['r26o'],E163['r26e']-E163['r26o'],E163['l26e'],E163['l26o']),'What it shows (AMBER): three radii (24, 25, 26) now give even and odd boxes within 0.013 on the centred reading, where the legacy reading split them by 0.12-0.15. Box parity is retired as a cause.'],
  draw=None,scale='h159-r26-166-gap-45.5-c',
  ids=[('W3: radius 26, even and odd within 0.01 on the centred reading',"Math.abs(E.r26o-E.r26e)<=0.01",V['W3']),('the centred gap is under a fifth of the legacy gap',"5*Math.abs(E.r26o-E.r26e)<Math.abs(E.l26o-E.l26e)",5*abs(E163['r26o']-E163['r26e'])<abs(E163['l26o']-E163['l26e']))],
  bad="E.r26e=E.r26o+0.02",limits='One pair at radius 26.'),
]
BARS={162:SER162+GEN,163:SER163+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=613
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
    prev=slug(P[idx-1]) if idx else 'h161-the-default-ruler.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-25 (v0+75)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v75.py · reading.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+75.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H162-H163; identities I613-I%03d'%(start-1))
