# H134 (v0+60). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h134-v60.json')
E134={'g':[14,16,17.5,19],'r128':[V[g]['r128'] for g in ('14','16','17.5','19')],'r160':[V[g]['r160'] for g in ('14','16','17.5','19')],'share':[V[g]['share'] for g in ('14','16','17.5','19')],
      'Z1':V['Z1'],'Z2':V['Z2'],'Z3':V['Z3'],'scale':[1.0,1.0,1.2,1.25,1.5],'unit':[16.336,16.355,16.587,16.385,16.554],'boxR':[6.4,5.35,5.33,6.4,5.33],'acell':[4,4,4.8,5,6]}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER134=r"""SER=()=>{return {X:x=>(x-13)/7,Y:y=>(y-16.0)*1.2,y0:16.0,caption:'core 4, onset radius in radius-20 cells, fitted ruler · gold: 128³ · blue: the same runs on 160³ (radius 25, core 5), already on file · grey: the sealed Z1/Z2 targets',
 rows:[['128³',E.g.map((g,i)=>[g,E.r128[i],'rgba(196,130,40,.95)']),0.3],['160³',E.g.map((g,i)=>[g,E.r160[i],'rgba(26,82,118,.95)']).concat([[17.5,16.57,'rgba(120,120,120,.8)'],[19,16.817,'rgba(120,120,120,.8)']]),0.7]],marks:[]}};"""
P=[
 dict(n=134,slug='not-resolution-either',d=E134,title='Not Resolution Either: the Scaled Ring Stays Unexplained',eq='core 4 on 160³ against 128³, fitted, radius-20 cells: gaps 14, 16, 17.5, 19 read %s against %s (up %s) · sealed 16.57 ± 0.06 at 17.5 (Z1 DEAD), 16.817 ± 0.06 at 19 (Z2 DEAD), 0.5–2.5%% up at 14 and 16 (Z3 DEAD)'%('/'.join('%.3f'%v for v in E134['r160']),'/'.join('%.3f'%v for v in E134['r128']),'/'.join('%.1f%%'%(100*v) for v in E134['share'])),tier='[box · id] · three sealed, all DEAD',
  tag='Three suspects cleared. The odd result stands alone.',
  eli5='The bigger copy of our smoke ring started stretching a little late. We had blamed the box, and the box was cleared. Next we blamed the grid being too coarse. We found we had already run the same ring on a finer grid weeks ago, at four distances, and never checked it this way. The finer grid moves the answer only a tiny bit, not enough. So the grid is cleared too, and we still don\'t know why the bigger copy is late.',
  body=['No new runs. The run recommendation 1 asked for (radius 25, core 5, gap 43.75 on 160³: the radius-20 setup at 1.25×) was already on file from v0+44 (h109), with gap 19 (h104), 14 and 16. They had been scored only by the older basin detector. Z1–Z3 were sealed and pushed before any onset was computed; the gap-16 partner was swapped before its values were read, because the first one stored no ring radii (recorded in the seal).','<b>Z1 DEAD</b>: gap 17.5 on 160³ reads %.3f, up %.1f%%, not 16.57. <b>Z2 DEAD</b>: gap 19 reads %.3f, up %.1f%%, not 16.817. <b>Z3 DEAD</b>: gap 16 is up %.1f%%, under 0.5%% (gap 14 up %.1f%%). Resolution lifts core 4 by 0.1–0.9%%, about 0.05 cells at 17.5: a fifth of the 0.25 the scaled ring is off.'%(E134['r160'][2],100*E134['share'][2],E134['r160'][3],100*E134['share'][3],100*E134['share'][1],100*E134['share'][0]),'Also checked (no runs): the pass time used to pick the rear ring changes no onset (tried 1135, 1300, 1635, 2031 on five runs); the initial rings are scaled exactly (Gaussian core, cut nowhere); every threshold in the ring measurer is relative to each ring\'s own peak. In radius-20 cells, the same shape reads 16.336 (×1.0, box 6.4 radii, core 4 cells), 16.355 (×1.0, box 5.35, core 4), 16.587 (×1.2, box 5.33, core 4.8), 16.385 (×1.25, box 6.4, core 5), 16.554 (×1.5, box 5.33, core 6). The two high readings are the only ones with both a tight box and a core of 4.8 cells or more (AMBER: an interaction, or something not yet named).'],
  draw=None,scale='h109-blind-160-gap-43.75',
  ids=[('Z1: gap 17.5 on 160³ in 16.51–16.63',"E.Z1",False),('Z2: gap 19 on 160³ in 16.757–16.877',"E.Z2",False),('Z3: gaps 14 and 16 up 0.5–2.5%',"E.Z3",False),('the finer grid reads higher at every gap',"E.share.every(v=>v>0)",True),('no gap moves more than 1%',"E.share.every(v=>v<0.01)",True),('the two high readings are the only ones with a tight box and a core of 4.8 cells or more',"E.unit.every((u,i)=>(u>16.5)===(E.boxR[i]<6&&E.acell[i]>=4.8))",True)],
  bad="E.share[2]=0.0143",limits='Four grid pairs at core 4, Re 200. The tight-box-and-fat-core pattern is two runs; it is a lead, not a finding.'),
]
BARS={134:SER134+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=511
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
    prev=slug(P[idx-1]) if idx else 'h133-core8-dip-holds.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-23 (v0+60)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v60.py · PREDICTIONS-v0+60.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H134; identities I511-I%03d'%(start-1))
