# H102-H104: two-ring vision (the rear core is a ridge), 160^3 at gap 19, the front core is not a tail.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']










V=J('h104-v45.json'); HD=J('h105-head.json'); TL=J('h107-tail.json')
def mids(k): return [[o['t'],o['mid'],o['head'],o['tail']] for o in HD[k]['series'] if 'mid' in o]
E102={'g19':mids('h102-maps-128-gap-38'),'g20':mids('h103-maps-128-gap-40'),'x19':V['mid_cross']['19'],'x20':V['mid_cross']['20'],'t20':V['tail_cross']['20'],'trk':V['tracker']}
E103={'b':V['g160'],'fc':1352.87,'x':V['mid_cross'].get('160'),'ok':V['I3']}
E104={'f':[[float(t),o['spread_aspect'],o['peak_aspect'],o['skew_z']] for t,o in TL['h102_front'].items()]}
G=V['g160']; X160=V['mid_cross'].get('160')
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(0),z),b=P(1,S.Y(0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-50,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.022*Math.cos(u),S.Y(y),z+0.07*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.3,p[1]-1.3,2.6,2.6);}});});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER102=r"""SER=()=>{return {X:x=>(x-1240)/800,Y:y=>(y+40)/70*0.75,y0:-40,caption:'rear core relative to the front ring (cells; above 0 = ahead) · gap 19 front, gap 20 behind · head (light), middle (dark), tail (light)',rows:[['gap 19',E.g19.flatMap(o=>[[o[0],o[2],'rgba(26,82,118,.4)'],[o[0],o[1],'rgba(26,82,118,.95)'],[o[0],o[3],'rgba(26,82,118,.4)']]),0.3],['gap 20',E.g20.flatMap(o=>[[o[0],o[2],'rgba(192,57,43,.4)'],[o[0],o[1],'rgba(192,57,43,.95)'],[o[0],o[3],'rgba(192,57,43,.4)']]),0.7]]}};"""
SER103=r"""SER=()=>{return {X:x=>(x-1300)/150,Y:y=>y*0.5,y0:0,caption:'160³ gap 19 · gold: the curve\'s time · blue: what the 160³ run shows',rows:[['curve',[[E.fc,0.3,'rgba(196,130,40,.9)']],0.3],['160³',[[E.x||E.b.first_single||1300,0.3,'rgba(26,82,118,.9)']],0.7]]}};"""
SER104=r"""SER=()=>{return {X:x=>(x-1240)/200,Y:y=>(y-1)/1.2*0.75,y0:1,caption:'front core aspect over time, 128³ gap 19 · blue: over the half-peak region · gold: from the curvature at the peak alone',rows:[['spread',E.f.map(o=>[o[0],o[1],'rgba(26,82,118,.9)']),0.3],['peak',E.f.map(o=>[o[0],o[2],'rgba(196,130,40,.9)']),0.7]]}};"""
TORI=r'''function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const P=(x,y,z)=>{let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.35)-Z*Math.sin(.35);Z=y*Math.sin(.35)+Z*Math.cos(.35);const s=H*1.5/(Z+70);return[W/2+X*s*1.1,H/2-Y*s*1.1,Z];};
 const S=SERIES();const col=[[196,163,90],[26,82,118]];const pts=[];
 S.forEach(([t,dZ,dR,two,z0],n)=>{const R=[S.R+dR/2,S.R-dR/2],zz=[dZ/2,-dZ/2];[0,1].forEach(k=>{if(k===1&&!two)return;for(let a=0;a<72;a++)for(let b=0;b<10;b++){const u=2*Math.PI*a/72,v=2*Math.PI*b/10,r=1.5;const x=(R[k]+r*Math.cos(v))*Math.cos(u),y=(R[k]+r*Math.cos(v))*Math.sin(u),z=z0+zz[k]+r*Math.sin(v);pts.push([...P(x,z,y),col[k],Math.cos(v)]);}});});
 pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,z,c,cv2])=>{const l=Math.max(.35,Math.min(1,.8+.2*cv2));g.fillStyle="rgb("+c.map(q=>Math.round(q*l)).join(",")+")";g.fillRect(x-1.3,y-1.3,2.6,2.6);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";S.forEach(([t,dZ,dR,two,z0])=>{const q=P(S.R+6,z0,0);g.fillText("t="+t+"  ΔZ="+dZ+" ΔR="+dR+(two?"":"  (one ring)"),q[0],q[1]);});
 g.fillText("measured ΔZ, ΔR and ring count, drawn as tori · radii shown as R₀ ± ΔR/2 (the mean radius is not stored: ornament)",10,H-8);}'''
P=[
 dict(n=102,slug='the-ridge',d=E102,title='The Rear Ring Is a Ridge',eq='saved swirl maps: the rear core is a near-flat ridge along the axis, 34 cells behind to 5–11 ahead of the front ring · its middle passes the front ring at t ≈ 1378 (gap 19) and 1555 (gap 20); at gap 20 its tail passes too (1663)',tier='[box · id] · the instrument, rebuilt',
  tag='Not a ball through a hoop: a noodle sliding through it.',
  eli5='We saved pictures of the spin around the rings, many times a second, around the moment they meet. The back ring is not a round tube any more. It has been stretched into a long ridge, like a noodle, lying along the path. Its front end is already through the front ring while the rest is behind. Then the whole noodle slides through. So the rings do pass through each other at distances 19 and 20. Our ring-spotter kept getting this wrong because it was looking for a ball.',
  body=['Swirl maps saved every 25 steps around each meeting (128³, gaps 19 and 20, Reynolds number 200). Two measures, both written down: the sealed one (I1), following each ring as a peak from map to map, and the ridge measure, chosen after seeing the maps (AMBER): the tail, head and swirl-weighted middle of the rear core\'s region above 80% of its maximum, against the front ring\'s peak.','I1 DEAD (tombstone 157): the peak tracker finds no crossing at 19 and loses the front ring at 20. Its self-test used compact rings; the real rear core is a ridge whose peak can sit anywhere along it.','By the ridge: gap 19 middle passes at 1378 (the curve through 16 and 18 said 1352.9: +1.9%); gap 20 middle at 1555, tail at 1663 (the power law from 14–16 said 1476: +5.4%). Last turn\'s "closing from 16.4 to 3.3 cells" at gap 19 was the basin centroid sliding along the ridge (tombstone 158). Both gaps cross.'],
  draw=None,scale='h102-maps-128-gap-38,h103-maps-128-gap-40',
  ids=[('I1: the peak tracker sees a crossing at gaps 19 and 20',"E.trk['19']!==null&&E.trk['20']!==null",False),('the ridge middle passes the front ring at gap 19',"E.x19!==null&&E.x19>1340&&E.x19<1420",True),('the ridge middle passes at gap 20, later than at 19',"E.x20!==null&&E.x20>E.x19",True),('at gap 20 the whole ridge is through (tail passes)',"E.t20!==null",True)],
  bad="E.x20=null",limits='One grid; the ridge threshold (80%) is my choice.'),
 dict(n=103,slug='160-gap-19',d=E103,title='160³ at Gap 19',eq='160³ (core 5), gap 19, never run · '+(('basin detector crossing at %.1f'%G['interp']) if G['out']=='cross' else 'basin detector: no crossing seen')+((' · ridge middle passes at %.1f'%X160) if X160 else ''),tier='[box · id] · the edge, on a finer grid',
  tag='The old instrument fails again; the new one agrees with itself across grids.',
  eli5='We ran the distance-19 race again on an even finer grid, to see whether the answer depends on how closely we look. The old ring-spotter got confused again at the same moment, because the back ring turns into a noodle on the finer grid too. But the noodle-measure gave almost exactly the same passing time on both grids, less than half a percent apart. When two different grids agree like that, the answer is about the smoke, not about the grid.',
  body=['160³ (L 2.5, core 5), gap 19, Reynolds number 200, swirl maps every 25 steps around the meeting.','Prediction written first (I3): the basin detector sees a crossing within 2% of 1352.87. '+('LIT' if V['I3'] else 'DEAD (tombstone 159)')+'.','By the ridge measure (AMBER): '+(('middle passes at %.1f'%X160) if X160 else 'no pass in the saved window')+', against 1378.3 on 128³ (0.4% apart); the tail passes at '+str(V['tail_cross']['160'])+'. The rear core is a ridge on this grid too: from 42 cells behind to 9 ahead of the front ring at t = 1280.'],
  draw=None,scale='h104-blind-160-gap-47.5',
  ids=[('I3: the basin detector sees a crossing within 2%',"E.b.out==='cross'&&Math.abs(E.b.interp/E.fc-1)<=0.02",bool(V['I3'])),('the ridge middle passes inside the saved window',"E.x!==null",X160 is not None)],
  bad="E.x=(E.x===null?1400:null)",limits='One run.'),
 dict(n=104,slug='front-core-not-a-tail',d=E104,title='The Front Core Is Not a Tail',eq='128³ gap 19, t = 1250–1425: the front core\'s aspect from its half-peak spread 1.33–1.57 and from the curvature at its peak alone 1.32–1.87; the mean sits within a cell of the peak',tier='[box · id] · a suspect cleared',
  tag='The front core really is oval.',
  eli5='We wondered if the front ring\'s tube only looked stretched because a wisp of smoke trailed behind it. So we measured the tube\'s shape right at its centre, where a trailing wisp cannot reach. It is stretched there too, about one and a half times longer along the path than across. So the stretch is real, and we still do not know what does it.',
  body=['Two measures per map: the half-peak spread (the runner\'s own) and the curvature of ln(swirl) at the peak (a tail cannot change it); and the skew of the half-peak region\'s mean from the peak. No prediction written ahead (AMBER).','Both measures agree (1.3–1.9, along the path) and the skew is under one cell. At 64³ the stored maps could not settle it: the t = 0 control was not round there (2-cell cores).','So the front core is genuinely oval, and H101 stands: nothing computed so far stretches it that way.'],
  draw=None,
  ids=[('the peak curvature also shows the front core longer along the path',"E.f.every(o=>o[2]>1.2)",True),('the half-peak mean sits within a cell of the peak',"E.f.every(o=>Math.abs(o[3])<1)",True),('the lengthening is a tail (peak aspect near 1)',"E.f.every(o=>o[2]<1.1)",False)],
  bad="E.f.forEach(o=>o[2]=1)",limits='One run, late times; no 128³ t = 0 control map was saved.'),
]
DRAW102=SER102+GEN
DRAW103=SER103+GEN
DRAW104=SER104+GEN
BARS={102:DRAW102,103:DRAW103,104:DRAW104}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=403
EXTRA={32:('''<div class="box"><h3>v0+1 · 2026-12-19 · zoomed: z 55–85</h3><p>Appended, not edited: the drawing above shows each moment whole, and at step 950 the two rings blur into one shape. Here only z = 55 to 85 and r up to 30 are drawn, so the two peaks stand apart (z 64 and 71) before the swallow and one remains after it.</p><input type="range" min="0" max="628" value="40" style="width:100%" oninput="ang2=this.value/100;draw2()"><canvas id="cv2" width="900" height="520"></canvas></div>''',r"""let ang2=0.4;function draw2(){const cv=document.getElementById("cv2"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);
 const ts=["950","1025","1100"],Z0=55,Z1=85,RM=30,col=[[196,163,90],[192,57,43],[26,82,118]];let mx=0;ts.forEach(t=>E.maps[t].slice(0,RM).forEach(r=>r.slice(Z0,Z1+1).forEach(v=>mx=Math.max(mx,v))));
 ts.forEach((t,k)=>{const M=E.maps[t],cx=W*(0.2+0.3*k),pts=[];
  const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang2)-z*Math.sin(ang2),Zd=x*Math.sin(ang2)+z*Math.cos(ang2);let Y=y*Math.cos(.55)-Zd*Math.sin(.55);Zd=y*Math.sin(.55)+Zd*Math.cos(.55);const sc=H*0.75/(Zd+2.4);return[cx+X*sc,H*0.62-Y*sc,Zd];};
  for(let r=0;r<RM;r++)for(let z=Z0;z<=Z1;z++){const v=M[r][z];if(v<=mx*0.03)continue;pts.push([...P(r/RM,v/mx*0.9,(z-Z0)/(Z1-Z0)),v/mx]);}
  pts.sort((a,b)=>b[2]-a[2]).forEach(([x,y,zz,v])=>{g.fillStyle="rgba("+col[k].join(",")+","+(0.3+0.7*v)+")";g.fillRect(x-1.6,y-1.6,3.2,3.2);});
  const row=E.rows.find(q=>q.t===+t);g.font="11px JetBrains Mono, monospace";g.fillStyle="rgb("+col[k].join(",")+")";g.fillText("t="+t+"  peaks z "+row.peaks.map(p=>p[1]).join(" & "),cx-80,24);});
 g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText("zoom z 55–85, r 0–30 · height = ω_θ(r,z) · one shared height scale across the three moments",10,H-8);}
if(typeof window!=="undefined")window.addEventListener("load",draw2);""")}
for idx,p in enumerate(P):
    prev=slug(P[idx-1]) if idx else 'h101-front-core.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-21 (v0+45)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_track.py · v45_head.py · v45_tail.py · v45.py · PREDICTIONS-v0+45.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H102-H104; identities I403-I%03d'%(start-1))
