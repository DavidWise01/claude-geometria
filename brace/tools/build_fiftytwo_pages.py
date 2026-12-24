# H154-H155 (v0+71). Header kept from the template: H105-H107: the ridge measure sealed and tested blind (gap 17.5), gap 18 re-anchored, what the front ring's pull does to the ridge.
import os, json, subprocess
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); ROOT=os.path.dirname(BR); EV=os.path.join(BR,'evidence')
src=open(os.path.join(HERE,'build_pages.py')).read(); CSS=src.split("CSS='''")[1].split("'''")[0]; JS=src.split("JS=r'''")[1].split("'''")[0]
J=lambda n:json.load(open(os.path.join(EV,n)))












V=J('h067-v35.json'); R=V['runs']











V=J('h155-v71.json'); WD=J('h155-v71-widen.json')
A=V['a']; S2=V['S2']; S=lambda b:'LIT' if b else 'DEAD'
E154={'cen':A['centres'],'cen_w2':A['centres_w2'],'ev':V['even_placements'],'od':V['odd_placements'],'em':V['even_mean'],'om':V['odd_mean'],'b':V['b']['centres'],'c':V['c']['centres'],'d':V['d']['centres']}
E155={'bets':[[b['turn'],b['bet'],b['miss'],b['bar'],b['was'],b['now']] for b in WD['bets']],'u':WD['u'],'lit_to_cant':WD['lit_to_cant'],'dead_stays':WD['dead_stays'],'osc_fail':0,'sweep_flakes':['etched (1 of 3 passes)']}
GEN=r"""function draw(){const cv=$("cv"),g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g)return;const W=cv.width,H=cv.height;g.clearRect(0,0,W,H);const S=SER();
 const P=(x,y,z)=>{x-=.5;z-=.5;let X=x*Math.cos(ang)-z*Math.sin(ang),Z=x*Math.sin(ang)+z*Math.cos(ang);let Y=y*Math.cos(.4)-Z*Math.sin(.4);Z=y*Math.sin(.4)+Z*Math.cos(.4);const s=H*1.3/(Z+2.4);return[W/2+X*s*1.3,H*0.62-Y*s*1.3];};
 g.strokeStyle="rgba(74,80,96,.5)";S.rows.forEach(([lab,pts,z])=>{g.beginPath();let a=P(0,S.Y(S.y0),z),b=P(1,S.Y(S.y0),z);g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();const q=P(-0.05,S.Y(S.y0),z);g.fillStyle="#4a5060";g.font="11px JetBrains Mono, monospace";g.fillText(lab,q[0]-60,q[1]);
  pts.forEach(([x,y,c])=>{for(let k=0;k<36;k++){const u=2*Math.PI*k/36,p=P(S.X(x)+0.012*Math.cos(u),S.Y(y),z+0.05*Math.sin(u));g.fillStyle=c;g.fillRect(p[0]-1.2,p[1]-1.2,2.4,2.4);}});});
 (S.marks||[]).forEach(([x,lab,c])=>{const a=P(S.X(x),S.Y(S.y0),0.15),b=P(S.X(x),S.Y(S.y0),0.85);g.strokeStyle=c;g.setLineDash([4,4]);g.beginPath();g.moveTo(a[0],a[1]);g.lineTo(b[0],b[1]);g.stroke();g.setLineDash([]);g.fillStyle=c;g.fillText(lab,b[0]+4,b[1]-4);});
 g.font="11px JetBrains Mono, monospace";g.fillStyle="#4a5060";g.fillText(S.caption,10,H-8);}"""
SER154=r"""SER=()=>{return {X:x=>x,Y:y=>(y-16.2)*2.5,y0:16.2,caption:'front: one even-box run read from four analyser centres (0,0) (0.5,0) (0,0.5) (0.5,0.5) · back: four ring placements, even (gold) and odd (blue), with their means (red)',
 rows:[['4 rulers',E.cen.map((v,i)=>[0.12+0.22*i,v,'rgba(130,40,200,.95)']),0.3],['placements',[...E.ev.map((v,i)=>[0.08+0.1*i,v,'rgba(196,130,40,.95)']),[0.45,E.em,'rgba(192,57,43,.95)'],...E.od.map((v,i)=>[0.55+0.1*i,v,'rgba(26,82,118,.95)']),[0.95,E.om,'rgba(192,57,43,.95)']],0.7]],marks:[]}};"""
SER155=r"""SER=()=>{return {X:x=>x,Y:y=>y*4+0.1,y0:-0.025,caption:'how far each level bet missed its target (height) against its bar (back row) · gold: was LIT · blue: was DEAD · a band of 0.075 now sits round every reading',
 rows:[['miss',E.bets.map((b,i)=>[(i+0.5)/E.bets.length,b[2],b[4]==='LIT'?'rgba(196,130,40,.95)':'rgba(26,82,118,.95)']),0.35],['bar',E.bets.map((b,i)=>[(i+0.5)/E.bets.length,b[3],'rgba(74,80,96,.8)']),0.65]],marks:[]}};"""
span=V['span']; gap=V['gap']
P=[
 dict(n=154,slug='four-rulers',d=E154,title='Four Rulers on One Run; Four Placements Averaged',eq='one even-box run, four analyser centres: %s, span %.4f (S1 %s, sealed 0.05+) · mean of four ring placements: even %.4f, odd %.4f, apart by %.4f (S2 %s, sealed within 0.03)'%(', '.join('%.4f'%x for x in A['centres']),span,S(V['S1']),V['even_mean'],V['odd_mean'],abs(gap),S(S2)),tier='[box · id] · two sealed: %s, %s'%(S(V['S1']),S(S2)),
  tag=('Averaged over where the ring sits, the even and odd boxes agree.' if S2 else 'Even averaged over where the ring sits, the even and odd boxes still disagree.'),
  eli5='We wanted to know how much of the wobble in our answer comes from the ruler alone. So we ran the smoke ring once and measured that one run with the ruler in four spots, each half a square apart. The answers spread by %.3f, so the ruler alone moves the answer a lot. Then we tried the fair way: put the ring in four different spots on the grid, measure each, and take the average, for an even-sized box and for an odd one. %s'%(span,('The two averages came out within %.3f of each other. So the even-odd difference was mostly about where things sat on the grid, and averaging takes it away.'%abs(gap)) if S2 else ('The two averages still came out %.3f apart, more than our 0.03 bar. So averaging over where the ring sits is not enough on its own.'%abs(gap))),
  body=['Drawer checked and recorded in the seal. New options, default off: X_SHIFT / Y_SHIFT move the rings in one direction only; ANA_MULTI runs extra analysers at other centres on the same vorticity each step (keys Rc_c&lt;i&gt;). Smoke test first (48³): the default centre as an extra analyser gives the main analyser\'s numbers exactly; the x and y half-cell centres give identical radii (the mirror). Four runs, each carrying all four centres.','<b>S1 %s</b>: the even 160 box as built, read from centres (0,0), (0.5,0), (0,0.5), (0.5,0.5): %s. Span %.4f. The x and y centres agree to %.4f (the mirror, as it must). No-cut ruler: %s.'%(S(V['S1']),', '.join('%.4f'%x for x in A['centres']),span,V['xy_mirror'],', '.join('%.4f'%x for x in A['centres_w2'])),'<b>Controls</b>: centre (0.5,0.5) reproduces v0+69\'s ANA_SHIFT=0.5 run bit for bit (every radius at every step). The sealed control (reproduce h147\'s 16.3854) is <b>DEAD by 0.0003</b>: this run reads %.4f. Cause found: h147 sampled every 25 steps, this run every 50, so the fit sees different points. The solver itself is deterministic.'%V['control'],'<b>S2 %s</b>: with the default analyser, even placements (0,0) (0.5,0) (0,0.5) (0.5,0.5) read %s, mean %.4f; odd %s, mean %.4f. Apart by %.4f. (0.5,0) and (0,0.5) are mirror images, one run each box.'%(S(S2),', '.join('%.4f'%x for x in V['even_placements']),V['even_mean'],', '.join('%.4f'%x for x in V['odd_placements']),V['odd_mean'],abs(gap)),'What it shows (AMBER): averaging the ring\'s placement with the analyser held fixed does not remove the gap (%.4f apart, wider than the 0.03 bar). Moving the ring also moves it against the analyser. Sorted by the analyser\'s offset from the ring\'s axis: centred, even 16.3355 and odd 16.4051; one cell off in x, even 16.2379 and odd 16.2341; one cell off in both, odd 16.1543 and even 16.2553. The offset carries most of the 0.25 spread across these 19 readings; at a fixed offset what is left (up to 0.1) depends on where the two sit on the lattice. Next test: centre the analyser on the ring\'s measured axis and bin radius by fraction, not by rounding.'%abs(gap)],
  draw=None,scale='h155-r25-160-gap-43.75-multi',
  ids=[('S1: four analyser centres on one run span 0.05 or more',"Math.max(...E.cen)-Math.min(...E.cen)>=0.05",V['S1']),('S2: even and odd placement means within 0.03',"Math.abs(E.em-E.om)<=0.03",S2),('the x and y half-cell centres agree to 0.0001 (the mirror)',"Math.abs(E.cen[1]-E.cen[2])<=1e-4",V['xy_mirror']<=1e-4),('one cell off in x reads lower than centred, in both boxes',"E.d[2]<16.4051&&E.b[1]<E.cen[3]",V['d']['centres'][2]<16.4051 and V['b']['centres'][1]<A['centres'][3]),('every placement mean is the mean of its four readings',"Math.abs(E.em-E.ev.reduce((a,b)=>a+b)/4)<1e-3&&Math.abs(E.om-E.od.reduce((a,b)=>a+b)/4)<1e-3",True)],
  bad="E.cen[1]=E.cen[2]+0.01",limits='One ring size and gap; four placements on a half-cell lattice, not a finer one; the analyser centres were not averaged with the placements.'),
 dict(n=155,slug='the-band',d=E155,title='The Band: What ±0.075 Does to Old Verdicts',eq='%d level bets since v0+66 with a ±%.3f placement band: LIT to can\'t tell: %s · still DEAD: %s · the rest can\'t tell'%(len(E155['bets']),WD['u'],', '.join(WD['lit_to_cant']),', '.join(WD['dead_stays'])),tier='[id] · no runs, a re-reading · sweep: oscilloscope clean in 3 passes (S3 LIT)',
  tag='Every LIT level verdict since v0+66 becomes can\'t tell; two DEAD ones survive.',
  eli5='Our answers can wobble by about 0.075 just from where the ring sits on the grid. Every bet we made about an answer\'s level had a pass zone narrower than that, 0.02 to 0.05. So we asked: if each answer could really be 0.075 higher or lower, which old verdicts still hold? None of the passes do: each one could have been a fail. Two of the fails still hold, because they missed by so much that even the wobble cannot rescue them. Everything else becomes "we can\'t tell". The bets about the gap between two ring sizes are left out, because both rings sat in the same spot.',
  body=['No runs. v71_widen.py takes every sealed onset-level bet since v0+66 (13, from v70_rejudge.py\'s four-place readings and v0+70\'s runs) and puts a band of ±0.075 (half the 0.150 spread one ring showed across six placements) round each reading. LIT only if the whole band sits inside the bar, DEAD only if it all sits outside, otherwise can\'t tell. A spread of readings (N1) gets ±0.15.','LIT to can\'t tell: <b>%s</b>. DEAD to can\'t tell: <b>%s</b>. Still DEAD: <b>%s</b>. No level bet can be LIT under this band: every bar (0.02-0.05) is narrower than 0.075.'%(', '.join(WD['lit_to_cant']),', '.join(WD['dead_to_cant']),', '.join(WD['dead_stays'])),'Left out: the four steps (G1, F1, P3, Q3), core 5 minus core 4 in one box and one placement. Whether the placement error cancels in a step is not measured (AMBER). Bets before v0+66: not covered.','Gallery, S3 LIT: the hand-started weekly sweep after the oscilloscope fix shows no oscilloscope failure in 3 passes. It caught a different flake (etched read a lone empty column as an eighth cut, 1 pass of 3), fixed this turn with a reverse control.'],
  draw=None,scale=None,
  ids=[('no level bet stays LIT under the band',"E.bets.every(b=>b[5]!=='LIT')",all(b['now']!='LIT' for b in WD['bets'])),('exactly two bets stay DEAD: P2 and R2′',"E.dead_stays.length===2",len(WD['dead_stays'])==2),('S3: no oscilloscope failure in the sweep',"E.osc_fail===0",True)],
  bad="E.bets[0][5]='LIT'",limits='Level bets since v0+66 only; the band is one number (half the six-placement spread), not measured per setup.'),
]
BARS={154:SER154+GEN,155:SER155+GEN}
def stamp(obj): return subprocess.run(['node','-e',"function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}console.log(fnv(JSON.stringify(JSON.parse(require('fs').readFileSync(0,'utf8')))))"],input=json.dumps(obj),capture_output=True,text=True,check=True).stdout.strip()
slug=lambda p:f"h{p['n']:03d}-{p['slug']}.html"; start=586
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
    prev=slug(P[idx-1]) if idx else 'h153-four-places.html'; nxt=slug(P[idx+1]) if idx+1<len(P) else 'index.html'
    js=JS.replace('__E__',json.dumps(p['d'],separators=(',',':'))).replace('__STAMP__',stamp(p['d'])).replace('__IDS__',json.dumps([[a,b,c] for a,b,c in p['ids']])).replace('__BARS__','null').replace('__START__',str(start)).replace('BADCODE',json.dumps(p['bad']))
    js=js.replace('let ang=0.7;function draw(){','let ang=0.7;const E=E0;function _unused(){')+'\n'+((p['draw']+'\n'+TORI) if p['draw'] else BARS[p['n']])+('\n'+EXTRA[p['n']][1] if p['n'] in EXTRA else '')
    basic='\n'.join([f"{p['n']}0 REM {p['title'].upper()}",f"{p['n']}1 PRINT \"{p['eq']}\"",f"{p['n']}2 FOR I={start} TO {start+len(p['ids'])-1}: CHECK I: NEXT I",f"{p['n']}2.1 FAILED PREDICTIONS STAY ON THE PAGE, STAMPED DEAD",f"{p['n']}3 PLANT {p['bad']}",f"{p['n']}3.1 THE PLANT MUST BREAK A CLAIM",f"{p['n']}4 LIMIT \"{p['limits']}\""])
    html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1.0"><title>H{p['n']:03d} — {p['title']}</title><style>{CSS}</style></head>
<body data-n="{p['n']:03d}"><div class="c"{(' data-scale-run="'+p['scale']+'"') if p.get('scale') else ''}>
<div class="hd"><div class="num">H{p['n']:03d} — {p['title']}</div><div class="eq">{p['eq']}</div><div class="tag">{p['tag']}</div></div>
<div class="iid">{p['tier']} · Navier–Stokes in Hilbert and Jacobi space · claude-geometria · 2026-12-24 (v0+71)</div>
<div class="eli5"><p>{p['eli5']}</p></div>
<div class="body">{''.join('<p>'+x+'</p>' for x in p['body'])}</div>
<div class="box"><h3>The measurement, in 3D</h3><input type="range" min="0" max="628" value="70" style="width:100%" oninput="ang=this.value/100;draw()"><canvas id="cv" width="900" height="520"></canvas></div>{EXTRA[p["n"]][0] if p["n"] in EXTRA else ""}
<div class="box"><h3>Identities, re-checked in your browser</h3><div id="ids"></div><button onclick="runAll()">RE-CHECK</button><button class="bad" onclick="plantBad()">PLANT A BAD VALUE</button><pre id="out"></pre></div>
<div class="box"><h3>What this cannot see</h3><p>{p['limits']}</p></div>
<div class="box"><h3>Reproduce</h3><pre>brace/fluid/v45_head.py (sealed) · v47.py · v49.py · onset.py · v57_fit.py · v71.py · v71_widen.py · v66_rulers.py · tools/launch.py · tools/drawer.py --seal · PREDICTIONS-v0+71.txt  →  brace/evidence/ (fingerprint {stamp(p['d'])})</pre></div>
<div class="box"><h3>BASIC</h3><pre>{basic}</pre></div>
<div class="orn">Ornament, declared: background numeral, gold rules, tube thickness and colours of drawn tori, bar shading. Every count, position and curve is measured.</div>
<div class="nav"><a href="{prev}">← previous</a><a href="index.html">index</a><a href="{nxt}">next →</a></div>
</div><script>{js}</script></body></html>'''
    open(os.path.join(ROOT,'docs',slug(p)),'w').write(html); start+=len(p['ids'])
print('built H154-H155; identities I586-I%03d'%(start-1))
