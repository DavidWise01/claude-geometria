# H138-H139 (v0+63). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h138-v63.json'); F=V['falloff']
E138={'fit':[V['tight_r24_unshifted'],V['ts']['fit']],'first_row':[19.985,V['ts']['first_row']],'wide':V['wide_r24'],'five':0.103}
E139={'c4':V['c4_steps'],'radii':[6.4,7.7,9.0],'p':F['p'],'finf':F['f_inf']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER138=r"""SER=()=>{const pu=i=>(E.fit[i]-E.wide)/1.2;return {X:x=>x,Y:y=>y*2.5,y0:0,caption:'push of the tight box (radius-20 cells) · gold: tied (h125) · red: moved 0.25 cell (h138) · blue: the 5-cell push',
 rows:[['4.8 cells',[[0.3,pu(0),'rgba(196,130,40,.95)'],[0.6,pu(1),'rgba(192,57,43,.95)']],0.4],['5 cells',[[0.45,E.five,'rgba(26,82,118,.95)']],0.7]],marks:[]}};"""
SER139=r"""SER=()=>{return {X:x=>(x-6)/3.5,Y:y=>(y-16.2)*3.0,y0:16.2,caption:'core 4, gap 18: fitted onset radius against box width in radii (6.4, 7.7, 9.0) · dashed: the fitted box-free value (AMBER)',
 rows:[['core 4',E.radii.map((r,i)=>[r,E.c4[i],i===2?'rgba(192,57,43,.95)':'rgba(26,82,118,.95)']),0.5],['box-free',[[9.6,E.finf,'rgba(196,130,40,.9)']],0.5]],marks:[]}};"""
P=[
 dict(n=138,slug='the-tie-moved',d=E138,title='The Tight Box at 4.8 Cells, Moved a Quarter Cell: the Same Push',eq='radius 24, core 4.8, gap 42 in the 128 box, both rings moved 0.25 cells: fitted onset %.3f (unshifted %.3f) · push %.3f vs %.3f over the 154 box (U1 LIT, sealed 0.20 ± 0.05)'%(E138['fit'][1],E138['fit'][0],(E138['fit'][1]-E138['wide'])/1.2,(E138['fit'][0]-E138['wide'])/1.2),tier='[box · id] · one sealed, LIT',
  tag='Where the rings sit inside a cell does not change the push. The 0.20 is a real reading.',
  eli5='We squeezed a smoke ring into a small box and it got pushed out by 0.2. We weren\'t sure that number was real, so we moved both rings a tiny bit, a quarter of one grid square, and did it again. It got pushed out by almost exactly the same amount. So the 0.2 isn\'t a fluke of where the ring happened to sit. But a nearly identical ring last turn was pushed only 0.1, and we still don\'t know why.',
  body=['Drawer checked and recorded in the seal: one match, h125, the unshifted run; this run is its shifted twin. One new run: radius 24, core 4.8, gap 42, Re 200, 128 box (5.33 radii), Z_SHIFT 0.25.','<b>U1 LIT</b>: fitted onset %.3f against %.3f unshifted, a move of %.3f. The push over the wide (154) box is %.3f against %.3f: the 4.8-cell push is about 0.205, not a high draw.'%(E138['fit'][1],E138['fit'][0],E138['fit'][1]-E138['fit'][0],(E138['fit'][1]-E138['wide'])/1.2,(E138['fit'][0]-E138['wide'])/1.2),'The retired first-row ruler moves %.3f under the same shift (%.3f to %.3f). The fitted ruler moves %.3f: one more case where the fitted ruler holds still and the first-row one does not.'%(abs(E138['first_row'][1]-E138['first_row'][0]),E138['first_row'][0],E138['first_row'][1],abs(E138['fit'][1]-E138['fit'][0])),'What it shows (AMBER): placement inside the cell is ruled out as the reason the 5-cell setup (radius 25) pushes 0.10 while this one pushes 0.20. The two setups match in box width (5.32 vs 5.33 radii) and core-to-radius ratio (0.2). What differs is the resolution (24 vs 25 cells a radius) and the wide reference each push is measured against (154 box vs 160³). Which of those carries the 0.10 is not known.'],
  draw=None,scale='h138-r24s-128-gap-42-s25',
  ids=[('U1: the shifted push lies within 0.20 ± 0.05',"(E.fit[1]-E.wide)/1.2>=0.15&&(E.fit[1]-E.wide)/1.2<=0.25",True),('the fitted ruler moves under 0.02 with the shift',"Math.abs(E.fit[1]-E.fit[0])<0.02",True),('the retired first-row ruler moves over 0.2 with the same shift',"Math.abs(E.first_row[1]-E.first_row[0])>0.2",True),('both 4.8-cell pushes exceed the 5-cell push by 0.09 or more',"[0,1].every(i=>(E.fit[i]-E.wide)/1.2-E.five>=0.09)",True)],
  bad="E.fit[1]=19.70",limits='One shift (0.25 cell). Placement is ruled out for this setup only; the source of the 0.20 vs 0.10 difference is open.'),
 dict(n=139,slug='nine-radii',d=E139,title='Gap 18 in a Nine-Radius Box: Still Moving, by Less',eq='core 4, gap 18, 180 box (9 radii): fitted onset %.3f vs 16.304 in the 154 box (U2 DEAD, sealed within 0.03) · boxes 6.4 / 7.7 / 9.0 radii read 16.392 / 16.304 / %.3f'%(E139['c4'][2],E139['c4'][2]),tier='[box · id] · one sealed, DEAD',
  tag='The wider the box, the smaller the move: 0.088, then 0.033. The 7.7-radius box is not box-free.',
  eli5='We kept giving the smoke ring a bigger and bigger room. Each time, it started stretching a little sooner. The first move was 0.09, the next only 0.03, so the walls matter less and less. We bet the last move would be under 0.03. It was 0.033, just over, so the bet missed. The room with 7.7 widths isn\'t quite far enough from the walls. If the shrinking keeps going the same way, a ring with no walls at all would sit about 0.15 below our everyday box.',
  body=['Drawer checked and recorded in the seal: empty. One new run: radius 20, core 4, gap 18, Re 200, in a 180-cell box (9 radii). Its first launch was killed for memory (the page check ran beside it); it ran again alone.','<b>U2 DEAD</b>: %.3f, %.3f below the 154 box (sealed 0.03). Moves: 0.088 from 6.4 to 7.7 radii, %.3f from 7.7 to 9.0.'%(E139['c4'][2],E139['c4'][1]-E139['c4'][2],E139['c4'][1]-E139['c4'][2]),'What it shows (AMBER): a curve f = f<sub>∞</sub> + A·L<sup>−p</sup> through the three points gives p = %.1f and a box-free onset of %.3f. On that curve the 128 box (6.4 radii) sits %.3f above box-free, the 154 box %.3f and the 180 box %.3f. Getting under 0.01 would take about %.1f radii. Three points and no error bar: the exponent is not pinned, only the direction.'%(E139['p'],E139['finf'],F['offset_at_6.4'],F['offset_at_7.7'],F['offset_at_9'],F['radii_for_0.01']),'For the gap curve: the step between core 4 and core 5 held when the box widened (H136). If that holds here too, the curve\'s shape is safe and its radii carry an offset of about %.2f in the 128 box, larger than the 0.5%% read last turn.'%F['offset_at_6.4']],
  draw=None,scale='h139-core4-180-gap-36',
  ids=[('U2: the 180 box within 0.03 of the 154 box',"Math.abs(E.c4[2]-E.c4[1])<=0.03",False),('each wider box moves onset down',"E.c4[0]>E.c4[1]&&E.c4[1]>E.c4[2]",True),('the second move is under half the first',"(E.c4[1]-E.c4[2])<0.5*(E.c4[0]-E.c4[1])",True),('the fitted box-free value is 0.12-0.18 below the 128 box (AMBER: three points, no error bar)',"E.c4[0]-E.finf>=0.12&&E.c4[0]-E.finf<=0.18",True)],
  bad="E.c4[2]=16.31",limits='One core (4), one gap (18), three box widths. Core 5 was not run at 9 radii, so whether the step still holds there is not tested.'),
]
BARS={138:SER138+GEN,139:SER139+GEN}







def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=529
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
    prev=slug(P[idx-1]) if idx else 'h137-push-at-five-cells.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-23 (v0+63)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v63.py · tools/drawer.py --seal · PREDICTIONS-v0+63.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H138-H139; identities I529-I%03d'%(start-1))
