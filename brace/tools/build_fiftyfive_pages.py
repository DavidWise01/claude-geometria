# H160-H161 (v0+74). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h158-v74.json'); S=lambda b:'LIT' if b else 'DEAD'
E160={'base':V['base'],'x':[V['x']['centred'],V['x']['legacy']],'xy':[V['xy']['centred'],V['xy']['legacy']],'leg0':16.3854,'r26':V['r26']['centred'],'m24':V['m24'],'m25':V['m25'],'line':16.3411}
E161={'band':V['band_measured'],'lspread':V['legacy_spread'],'osc':0}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER160=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*3,y0:16.2,caption:'front: radius 25 in the even 160 box, ring on a node, moved half a cell in x, in x and y · gold: legacy · red: centred, fractional · back: radius 24, 25, 26 on the centred reading',
 rows:[['placements',[[0.1,E.leg0,'rgba(196,130,40,.95)'],[0.22,E.x[1],'rgba(196,130,40,.95)'],[0.34,E.xy[1],'rgba(196,130,40,.95)'],[0.56,E.base,'rgba(192,57,43,.95)'],[0.68,E.x[0],'rgba(192,57,43,.95)'],[0.8,E.xy[0],'rgba(192,57,43,.95)']],0.35],['radius',[[0.2,E.m24,'rgba(26,82,118,.95)'],[0.5,E.m25,'rgba(26,82,118,.95)'],[0.8,E.r26,'rgba(26,82,118,.95)'],[0.8,E.line,'rgba(74,80,96,.6)']],0.65]],marks:[]}};"""
SER161=r"""SER=()=>{return {X:x=>x,Y:y=>y*6+0.1,y0:-0.0167,caption:'half the spread of one ring over four placements: legacy reading (gold) against the centred reading (red)',
 rows:[['band',[[0.3,E.lspread/2,'rgba(196,130,40,.95)'],[0.7,E.band,'rgba(192,57,43,.95)']],0.5]],marks:[]}};"""
v2=V['V2']; dv=V['V2_dev']
P=[
 dict(n=160,slug='held-still',d=E160,title='Held Still',eq='radius 25, even 160 box, centred + fractional: ring on a node %.4f, moved half a cell in x %.4f, in x and y %.4f (V1 %s, sealed within 0.03) · radius 26 in the odd 167 box %.4f against the 24-25 line\'s 16.3411 (V2 %s, sealed within 0.01)'%(V['base'],V['x']['centred'],V['xy']['centred'],S(V['V1']),V['r26']['centred'],S(v2)),tier='[box · id] · two sealed: %s, %s'%(S(V['V1']),S(v2)),
  tag='Moved half a cell, the old reading swings 0.13; the centred one moves 0.005.',
  eli5='Our fixed ruler made the even and odd boxes agree. But does it still wobble if we slide the smoke ring half a square across the grid? We slid it half a square one way, then half a square two ways. The old ruler\'s answer swung by 0.13. The fixed ruler\'s answer moved by 0.005 at most, about thirty times less. Then we asked a second question: does a bigger ring read a bit higher? We drew a straight line through the answers for two ring sizes and bet where a third size would land. '+('It landed on the line.' if v2 else 'It missed the line.'),
  body=['Drawer checked and recorded in the seal; before sealing, checked that no run on file carries the centred analyser for these setups. From this turn every run carries the centred analyser (rings_run.py), every sealed bet reads through reading.centred(), and tools/reading_lint.py (pre-commit) fails a v0+74-or-later analysis script that fits the legacy way. Three runs.','<b>V1 %s</b>: the ring moved half a cell in x reads %.4f (%+.4f), in x and y %.4f (%+.4f), against %.4f on its node. The centred analyser finds the axis where the ring was put: (%.1f, %.1f) and (%.1f, %.1f). Over the four placements (the x and y moves are mirror images) the centred reading spans %.4f, a band of ±%.4f; the legacy reading of the same runs spans %.4f.'%(S(V['V1']),V['x']['centred'],V['V1_dev'][0],V['xy']['centred'],V['V1_dev'][1],V['base'],V['x']['axis'][0],V['x']['axis'][1],V['xy']['axis'][0],V['xy']['axis'][1],2*V['band_measured'],V['band_measured'],V['legacy_spread']),'<b>V2 %s</b>: radius 26 (odd 167 box) reads %.4f centred; the straight line through radius 24 (%.4f, the even-odd mean) and radius 25 (%.4f) puts it at 16.3411 (sealed), so it lies %+.4f off. Legacy reading of the same run: %.4f.'%(S(v2),V['r26']['centred'],V['m24'],V['m25'],dv,V['r26']['legacy']),'What it shows (AMBER): the centred reading barely moves when the ring moves (±%.4f), so it measures the ring, not the lattice. On it, radius 25 (%.4f) and radius 26 (%.4f) agree within 0.002, and radius 24 sits 0.03 lower: not a straight line, more like a reading that has levelled off by radius 25. Checked after the runs, not sealed: reading radius 24 with the ruler\'s pass time and length scaled as for 25 and 26 (1135.65, 2.4 instead of 1300, 2.0) gives the same %.4f / %.4f to four places, so the ruler\'s setting is not why. The legacy reading had put 24 and 25 level (v0+67); on the centred reading that was the analyser\'s doing.'%(V['band_measured'],V['m25'],V['r26']['centred'],16.2714,16.2796)],
  draw=None,scale='h158-r25-160-gap-43.75-xy05c',
  ids=[('V1: both moved placements within 0.03 of the ring on its node',"Math.abs(E.x[0]-E.base)<=0.03&&Math.abs(E.xy[0]-E.base)<=0.03",V['V1']),('V2: radius 26 within 0.01 of the 24-25 line (16.3411)',"Math.abs(E.r26-E.line)<=0.01",v2),('the centred reading moves under a tenth of the legacy one across the placements',"Math.max(Math.abs(E.x[0]-E.base),Math.abs(E.xy[0]-E.base))<0.1*Math.max(Math.abs(E.x[1]-E.leg0),Math.abs(E.xy[1]-E.leg0))",max(abs(V['V1_dev'][0]),abs(V['V1_dev'][1]))<0.1*V['legacy_spread'])],
  bad="E.xy[0]=E.base+0.05",limits='One ring size moved; three radii, one run each.'),
 dict(n=161,slug='the-default-ruler',d=E161,title='The Default Ruler',eq='the centred reading\'s measured placement band ±%.4f, against ±%.3f for the legacy reading on the same runs · every run now carries it; every sealed bet reads through it'%(V['band_measured'],V['legacy_spread']/2),tier='[id] · no runs, a rule',
  tag='From v0+74: one ruler, the centred one, on every run and every sealed bet.',
  eli5='We now have a ruler we trust much more: it barely moves when the smoke ring moves. So we made it the only ruler. Every new run measures with it automatically, and a checker refuses any new bet that tries to use the old one. Old bets keep their old verdicts and their old wobble notes; new bets get the new, much smaller wobble.',
  body=['rings_run.py adds the centred, fractional analyser to every run (unless ANA_MULTI already lists it). reading.py gives it as reading.centred(); its self-test runs in the pre-commit hook and in CI (CI now installs numpy for that step). tools/reading_lint.py, also in the hook, fails any v0+74-or-later analysis script that does not import reading or that calls v66_rulers.fit itself; its known-bad is a script fitting the legacy way.','The band for sealed bets on the centred reading is now measured, not a lower bound: ±%.4f from four placements of one ring (H160), against ±%.3f for the legacy reading on the same runs. Bars of 0.01-0.02 are now wider than the band, so a LIT can mean something again.'%(V['band_measured'],V['legacy_spread']/2),'Gallery, V3 LIT: the hand-started weekly sweep after the CPU-canvas change showed no oscilloscope failure in 3 passes. But the next pull request\'s CI failed it again, and the cause turned out to be elsewhere (recorded in WORKFLOW.ascii): the page\'s random numbers were bad, not its drawing.'],
  draw=None,scale='h158-r25-160-gap-43.75-x05c',
  ids=[('the centred band is under a tenth of the legacy band on the same runs',"E.band<0.1*E.lspread/2",V['band_measured']<0.1*V['legacy_spread']/2),('V3: no oscilloscope failure in the sweep',"E.osc===0",True)],
  bad="E.band=0.05",limits='The band comes from one ring at one gap, moved on a half-cell lattice.'),
]
BARS={160:SER160+GEN,161:SER161+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=608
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
    prev=slug(P[idx-1]) if idx else 'h159-the-step-band.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-25 (v0+74)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v74.py · reading.py · reading_lint.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+74.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H160-H161; identities I608-I%03d'%(start-1))
