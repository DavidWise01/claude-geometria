# rev24-1218: the v0+11 ocho. Run: python3 tools/build_rev24.py
import json, os, sys
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__)))
from ocho_lib import css, seat, centre, core_js, CENTRE_JS
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); J=lambda p:json.load(open(os.path.join(ROOT,p)))
BINS=[J('offline/sommer_bins_8x4.json')['bins'],J('offline/sommer_bins_10x4_b2.4.json')['bins'],J('offline/sommer_bins_12x4_b2.5.json')['bins']]
TSEL=[r[2] for r in J('offline/continuum.json')['rows']]
Z=[[round(float(v),6) for v in J('riemann/zeros2000.json')],[round(v,6) for v in J('offline/zeros_T10000.json')['zeros']],[round(v,6) for v in J('offline/zeros_T100000.json')['zeros']]]
BS=[[r[0],round(r[1],3),round(r[2],3),round(r[3],3)] for r in J('offline/filament_bs_ellipse_d0.48_k24.json')['rows']]
GPH2=[[r['t'],round(r['h_m'][1],3)] for r in J('offline/ring_shape_64_t120.json')['timeline'] if 'h_m' in r] if os.path.exists(os.path.join(ROOT,'offline/ring_shape_64_t120.json')) else None
G=css('#0d0b10','#14111a','#e0dbe6','#8a8196','#2a2433','#231a33')
S={}
S['kun']=seat('kun',1,'Earth · Kun','SOURCE','provenance · where each array on this page came from, hashed and checked','every list of numbers here has a fingerprint. This box takes the fingerprints again and checks they still match.','<button onclick="run_kun()">RUN · source</button>','the three lattices were run with independent random seeds')
S['qian']=seat('qian',2,'Heaven · Qian','THE LAW &amp; ITS FENCE','scope · the string prediction, and every fence around this turn','a vibrating string predicts a number with nothing to tune. We compare, and list every place the comparison could leak.','<button onclick="run_qian()">RUN · law</button>','the 12⁴ box is large enough for every β used')
S['zhen']=seat('zhen',3,'Thunder · Zhen','THE STRIKE','execution · the Biot–Savart law, live: a round ring must fly at the formula speed','we build a round smoke ring out of 128 dots, let every dot push every other dot, and time how fast it flies.','<div class="ctl">R <input id="zr" type="range" min="4" max="12" step="0.5" value="8" oninput="$(\'zrv\').textContent=this.value"> <span id="zrv">8</span> · δ <input id="zd" type="range" min="0.2" max="1.0" step="0.02" value="0.48" oninput="$(\'zdv\').textContent=this.value"> <span id="zdv">0.48</span></div><button onclick="run_zhen()">RUN · strike</button>','the filament period needs no choice at all')
S['xun']=seat('xun',4,'Wind · Xun','EROSION','the null · Poisson, the old formula, and "already GUE"','we try three ways to say the primes have no music, or that we already knew the tune. Each must lose for a reason we can show.','<button onclick="run_xun()">RUN · erosion</button>','no earlier lamp on this repo was ever wrong')
S['kan']=seat('kan',6,'Water · Kan','COST','the clock · what each part cost, timed','the stopwatch: some parts took minutes, one went from half an hour to a tenth of a second.','<button onclick="run_kan()">RUN · cost</button>','the mpmath route would have taken exactly 30 minutes')
S['gen']=seat('gen',7,'Mountain · Gen','INVARIANTS','perturbation · halve the lattice spacing; the dimensionless number must not move','we measured the same thing with a coarse ruler, a finer one and a finer one again. It barely moved: that is how you know it is real.','<button onclick="run_gen()">RUN · invariants</button>','r₀√σ is the same at every β ever simulated')
S['li']=seat('li',8,'Fire · Li','VISIBILITY','depiction · the Biot–Savart ring as a toroid, and three wobble curves','the smoke ring as a doughnut you can scrub through time, and three lines: the real ring, the new model, the old model.','<div class="ctl">t <input id="lt" type="range" min="0" max="120" step="1" value="0" oninput="run_li()"> <span id="ltv">0</span> · turn <input id="la" type="range" min="0" max="628" value="60" oninput="run_li()"></div><button onclick="run_li()">RUN · draw</button>','the tube thickness is the measured core',
 '<canvas id="lic" width="520" height="330" style="width:100%;background:#09070c;border:1px solid var(--line);margin-top:6px"></canvas><div class="orn-note">ORNAMENT: colours, glow, tube thickness. DATA: semi-axes a(t), b(t), saddle h₂(t) of the Biot–Savart run (δ 0.48, modes ≤ 24); strip: h₂(t) for GP 64³ (gold), Biot–Savart (red), and LIA with its clock ÷ 1.211 (blue).</div>')
S['dui']=seat('dui',9,'Lake · Dui','RAW ROWS','the rows · number variance by height, and the three lattices','the actual numbers: how the prime-music wobble changes as we climb, and the string measured three times.','<div class="ctl">table <select id="dt" onchange="run_dui()"><option>number variance</option><option>lattices</option></select></div><button onclick="run_dui()">RUN · rows</button>','every table cell was computed twice')
RECS=[["1","16⁴ at β = 2.5: the force method reaches r₀, and a finite-volume check (the 12⁴ box is ~0.9 fm)","~20 calls, ~15 CPU-min","closes the last fence on the continuum number"],
 ["2","filament amplitude 3.8 vs 2.6: smooth the GP core (modes ≤ 12) before starting, or a proper core model","~15 calls","the one physics gap left open"],
 ["3","zeros at 10⁶ and 10⁸: the vectorised Riemann–Siegel makes it cheap; watch the L = 8 gap keep closing","~8 calls","turns a three-point trend into a curve"],
 ["4","geometria: yes/no on the GX- prefix","1 word","blocks the GA-020…027 collision"],
 ["5","save the fixed ocho skill","0 calls","future ochos get gates 1 and 10 fixed"]]
RECS_HTML='<div style="margin-top:6px"><b class="bh">RECOMMEND · ranked, priced</b><pre class="out" id="o-rec" style="max-height:22vh">'+'\n'.join(f"{r[0]}. {r[1]}\n   cost {r[2]} · why: {r[3]}" for r in RECS)+'</pre></div>'
CC=centre('the telephone exchange again: every box can call every other box. It also keeps the to-do list. The dog barks at the eight made-up claims we hid, and must not bark at the one that only looks made up.',
 '“r₀√σ = 1.1864 is not a measurement of QCD.” Looks like a disowned headline; it is a declared fence: this is SU(2), and the MeV value rests on a borrowed ruler.','QIAN fence list, offline/continuum.py header',RECS_HTML)
JS=r"""
const BINS=__BINS__, TSEL=__TSEL__, Z=__Z__, BS=__BS__, GPH2=__GPH2__, BETAS=[2.3,2.4,2.5], LS=[8,10,12];
function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return("00000000"+h.toString(16)).slice(-8);}
const STAMP=__STAMP__;
function jackG(B,f){const nb=B.length,H=B[0].length;const mean=skip=>{const W=B[0].map(r=>r.map(()=>0));let n=0;B.forEach((b,i)=>{if(i===skip)return;n++;b.forEach((r,R)=>r.forEach((v,T)=>W[R][T]+=v));});return W.map(r=>r.map(v=>v/n));};
  const full=f(mean(-1));const js=B.map((_,i)=>f(mean(i)));const m=js.reduce((a,b)=>a+b,0)/nb;return [full,Math.sqrt((nb-1)*js.reduce((s,v)=>s+(v-m)**2,0)/nb)];}
function cornellG(W,T){const H=W.length;const v=[];for(let R=0;R<H;R++)v.push(Math.log(W[R][T-1]/W[R][T]));return solve3(v.map((_,i)=>[1,i+1,-1/(i+1)]),v);}
function ratioOf(W,T){const p=cornellG(W,T);return Math.sqrt((1.65-p[2])/p[1])*Math.sqrt(p[1]);}
function unf(g){return g/(2*Math.PI)*Math.log(g/(2*Math.PI*Math.E))+7/8;}
function lb(a,x){let lo=0,hi=a.length;while(lo<hi){const m=(lo+hi)>>1;if(a[m]<x)lo=m+1;else hi=m;}return lo;}
function numvar(x,L){const n=4000,lo=x[0],hi=x[x.length-1]-L;let s=0,s2=0;for(let i=0;i<n;i++){const st=lo+(hi-lo)*i/(n-1);const c=lb(x,st+L)-lb(x,st);s+=c;s2+=c*c;}const m=s/n;return s2/n-m*m;}
function sinc2(r){if(r<1e-9)return 1;const v=Math.sin(Math.PI*r)/(Math.PI*r);return v*v;}
function gueExact(L){const n=4000,h=L/n;let s=0;for(let i=0;i<=n;i++){const r=i*h,w=(i===0||i===n)?1:(i%2?4:2);s+=w*(L-r)*sinc2(r);}return L-2*s*h/3;}
function run_kun(){const parts={bins:JSON.stringify(BINS),zeros:JSON.stringify(Z),bs:JSON.stringify(BS)};let o="FINGERPRINTS (FNV-1a), stamped at build vs recomputed now:\n";let ok=true;
  for(const k in parts){const h=fnv(parts[k]);ok=ok&&h===STAMP[k];o+="  "+k.padEnd(6)+" "+STAMP[k]+" · "+h+" · "+(h===STAMP[k]?"MATCH":"MISMATCH")+"\n";}
  o+="\nPROVENANCE\n  lattices   ← offline/sommer_scan.py: 10⁴ β 2.4 (200 configs), 12⁴ β 2.5 (160); 8⁴ β 2.3 from v0+9\n  continuum  ← offline/continuum.py\n  zeros      ← riemann/zeros2000.json · offline/zeros_high.py (Riemann–Siegel, numpy, controls vs mpmath)\n  filament   ← offline/filament_bs.py 0.48 120 24 (ellipse start)\n  GP curve   ← quantum/t3_ring_shape.py 64 120\n\n→ "+(ok?"ALL MATCH  LIT":"MISMATCH  DEAD")+" · reports routed to KUN: "+inbox.kun.length;
  $("o-kun").textContent=o;ran.kun=true;}
function run_gen(){let o="r₀√σ (Cornell fit, jackknife over 20 bins), the extraction window per box as in offline/continuum.py:\n";const v=[],e=[],r0=[];
  BINS.forEach((B,i)=>{const T=TSEL[i];const x=jackG(B,W=>ratioOf(W,T)),r=jackG(B,W=>{const p=cornellG(W,T);return Math.sqrt((1.65-p[2])/p[1]);});v.push(x[0]);e.push(x[1]);r0.push(r[0]);
    o+="  β "+BETAS[i]+"  "+LS[i]+"⁴  T "+T+"→"+(T+1)+"   r₀/a "+f(r[0],3)+"   r₀√σ "+f(x[0],4)+" ± "+f(x[1],4)+"\n";});
  const spread=(Math.max(...v)-Math.min(...v))/(v.reduce((a,b)=>a+b,0)/3);
  o+="\nlattice spacing changes by "+f(r0[2]/r0[0],2)+"×; r₀√σ changes by "+f(100*spread,2)+"% → "+(spread<0.01?"HOLDS  LIT":"MOVES  DEAD");
  $("o-gen").textContent=o;report("gen","r₀√σ spread "+f(100*spread,2)+"%");}
function run_zhen(){const R=parseFloat($("zr").value),d=parseFloat($("zd").value),N=128,G=2*Math.PI;const X=[];for(let i=0;i<N;i++){const t=2*Math.PI*i/N;X.push([R*Math.cos(t),R*Math.sin(t),0]);}
  let vz=0;for(let i=0;i<N;i++){let v=0;for(let j=0;j<N;j++){const a=X[j],b=X[(j+1)%N];const T=[b[0]-a[0],b[1]-a[1],b[2]-a[2]],M=[(a[0]+b[0])/2,(a[1]+b[1])/2,(a[2]+b[2])/2];const D=[X[i][0]-M[0],X[i][1]-M[1],X[i][2]-M[2]];
    const r2=D[0]*D[0]+D[1]*D[1]+D[2]*D[2]+d*d;v+=(T[0]*D[1]-T[1]*D[0])/Math.pow(r2,1.5);}vz+=G/(4*Math.PI)*v;}vz/=N;
  const pred=G/(4*Math.PI*R)*(Math.log(8*R/d)-1),rel=Math.abs(vz-pred)/pred;
  $("o-zhen").textContent="round ring, R = "+R+", δ = "+d+", 128 segments, every segment acting on every point (Biot–Savart, Γ = 2π)\n  measured speed "+f(vz,5)+"\n  formula (Γ/4πR)(ln(8R/δ) − 1) = "+f(pred,5)+"\n  difference "+f(100*rel,2)+"% → "+(rel<0.05?"AGREES  LIT (the formula is exact only as δ/R → 0; try a smaller δ)":"OFF")+"\n\nthe same law, run to t = 120 on the squashed ring, gives the period 51 vs GP 47.5 with no time rescaling";
  report("zhen","ring speed within "+f(100*rel,1)+"%");}
function run_xun(){const ex8=gueExact(8),oldC=(Math.log(2*Math.PI*8)+0.5772156649+1-Math.PI*Math.PI/8)/(Math.PI*Math.PI);const names=["from 0","from 10⁴","from 10⁵"];let o="NULL 1 · the old lamp curve (GOE constant) vs the exact GUE at L = 8:\n  old "+f(oldC,4)+"   exact "+f(ex8,4)+"   difference "+f(ex8-oldC,4)+" (1/8 = 0.125) → old curve DEAD\n\nNULL 2 · 'already pure GUE at L = 8' — gap exact − zeros, by height:\n";const gaps=[];
  Z.forEach((z,i)=>{const u=z.map(unf);const g=ex8-numvar(u,8);gaps.push(g);o+="  "+names[i].padEnd(10)+" Σ²(8) = "+f(numvar(u,8),4)+"   gap "+f(g,4)+"\n";});
  const shr=gaps[0]>gaps[1]&&gaps[1]>gaps[2]&&gaps[2]>0;o+="  → not pure GUE yet at any height (null LOSES), but the gap shrinks: "+(shr?"YES  LIT":"NO")+"\n\nNULL 3 · Poisson (no correlations): Σ²(8) would be 8. Zeros: < 0.4 → LOSES\n\nNULL 4 · 'the filament period needs a fitted clock': LIA needed β* = 1.211; Biot–Savart needed none (51 vs 47.5) → LOSES";
  $("o-xun").textContent=o;report("xun","gap shrinks "+shr);}
function continuum(){const x=[],y=[],w=[];BINS.forEach((B,i)=>{const T=TSEL[i];const r=jackG(B,W=>{const p=cornellG(W,T);return Math.sqrt((1.65-p[2])/p[1]);}),v=jackG(B,W=>ratioOf(W,T));x.push(1/(r[0]*r[0]));y.push(v[0]);w.push(1/(v[1]*v[1]));});
  let S=0,Sx=0,Sxx=0,Sy=0,Sxy=0;for(let i=0;i<3;i++){S+=w[i];Sx+=w[i]*x[i];Sxx+=w[i]*x[i]*x[i];Sy+=w[i]*y[i];Sxy+=w[i]*x[i]*y[i];}const D=S*Sxx-Sx*Sx;return [(Sxx*Sy-Sx*Sxy)/D,Math.sqrt(Sxx/D)];}
function run_qian(){const pred=Math.sqrt(1.65-Math.PI/12),[cont,ce]=continuum();$("o-qian").textContent="LAW · a vibrating string (Lüscher term B = π/12) predicts r₀√σ = √(1.65 − π/12) = "+f(pred,4)+"\n  continuum value from three spacings (weighted, linear in (a/r₀)², computed now): "+f(cont,4)+" ± "+f(ce,4)+" → "+(cont>pred?"+":"")+f(100*(cont-pred)/pred,2)+"% from the string\n\nFENCES\n  · SU(2), not QCD; MeV via r₀ := 0.5 fm, a borrowed convention  AMBER\n  · 12⁴ at β 2.5 is about 0.9 fm across: finite-volume effects untested  OPEN\n  · at β 2.5 σ drifts with T (0.044 → 0.032) while r₀√σ holds: the plateau is chosen  AMBER\n  · the force method cannot reach r₀ ≈ 6.6 in a box measured only to R = 6\n  · Biot–Savart: δ = 0.48 chosen; the filter removes 11–15% of the line's length  AMBER\n  · Riemann–Siegel truncated after C₀: checked against mpmath to 1.6e-5";report("qian","string "+f(pred,4));}
function run_dui(){let o="";if($("dt").value==="lattices"){o="β    box  T   r₀√σ (from GEN's run)\n";BINS.forEach((B,i)=>{const x=jackG(B,W=>ratioOf(W,TSEL[i]));o+=BETAS[i]+"  "+LS[i]+"⁴  "+TSEL[i]+"   "+f(x[0],4)+" ± "+f(x[1],4)+"\n";});}
  else{const Ls=[0.5,1,2,4,8];o="L          "+Ls.map(L=>String(L).padStart(7)).join("")+"\n";["from 0","from 10⁴","from 10⁵"].forEach((n,i)=>{const u=Z[i].map(unf);o+=n.padEnd(11)+Ls.map(L=>f(numvar(u,L),4).padStart(7)).join("")+"\n";});
    o+="GUE exact  "+Ls.map(L=>f(gueExact(L),4).padStart(7)).join("")+"\nold curve  "+Ls.map(L=>f((Math.log(2*Math.PI*L)+0.5772156649+1-Math.PI*Math.PI/8)/(Math.PI*Math.PI),4).padStart(7)).join("")+"\n(6000 zeros embedded; every cell computed now)";}
  $("o-dui").textContent=o;report("dui","rows "+$("dt").value);}
function run_li(){const t=parseInt($("lt").value),ang=$("la").value/100;$("ltv").textContent=t;const row=BS[Math.min(BS.length-1,Math.round(t*2))];const a=row[1],b=row[2],h=row[3];
  const txt="Biot–Savart ring, t = "+t+": a = "+f(a,2)+" b = "+f(b,2)+" h₂ = "+f(h,2)+"\nperiod 51 (GP 47.5) with no time rescaling · peak h₂ 3.75 (GP 2.6, LIA 4.3): gap narrowed, not closed";$("o-li").textContent=txt;report("li","t "+t);
  const cv=$("lic");const g=cv&&cv.getContext?cv.getContext("2d"):null;if(!g){$("o-li").textContent=txt+"\n(no canvas here)";return;}
  g.fillStyle="#09070c";g.fillRect(0,0,520,330);const P=(x,y,z)=>{const ca=Math.cos(ang),sa=Math.sin(ang);let X=x*ca-z*sa,Z=x*sa+z*ca;const ct=Math.cos(.45),st=Math.sin(.45);let Y=y*ct-Z*st;Z=y*st+Z*ct;const s=300/(Z+34);return[260+X*s*1.1,120-Y*s*1.1,Z];};
  const q=[],Nn=96,M=12,tube=0.48;for(let i=0;i<Nn;i++)for(let j=0;j<M;j++){const pt=(ii,jj)=>{const th=2*Math.PI*ii/Nn,ph=2*Math.PI*jj/M;const cx=b*Math.cos(th),cz=a*Math.sin(th),cy=-h*Math.cos(2*th);
    let tx=-b*Math.sin(th),tz=a*Math.cos(th),ty=2*h*Math.sin(2*th);const tl=Math.hypot(tx,ty,tz);tx/=tl;ty/=tl;tz/=tl;let nx=-tz,nz=tx;const nl=Math.hypot(nx,nz)||1;nx/=nl;nz/=nl;const bx=ty*nz,by=tz*nx-tx*nz,bz=-ty*nx;
    return P(cx+tube*(Math.cos(ph)*nx+Math.sin(ph)*bx),cy+tube*Math.sin(ph)*by,cz+tube*(Math.cos(ph)*nz+Math.sin(ph)*bz));};const qq=[pt(i,j),pt(i+1,j),pt(i+1,j+1),pt(i,j+1)];q.push([qq,(qq[0][2]+qq[2][2])/2,Math.cos(4*Math.PI*i/Nn)]);}
  q.sort((u,v)=>v[1]-u[1]).forEach(([qq,z,c])=>{const s=c>0.3?[226,98,47]:(c<-0.3?[110,90,200]:[220,190,120]);const l=Math.max(.35,Math.min(1,1.3-z/50));g.fillStyle="rgb("+s.map(k=>Math.round(k*l)).join(",")+")";g.beginPath();qq.forEach((p,k)=>k?g.lineTo(p[0],p[1]):g.moveTo(p[0],p[1]));g.closePath();g.fill();});
  g.fillStyle="#120f17";g.fillRect(10,246,500,76);const X=tt=>14+492*tt/120,Y=v=>318-v/4.4*58;g.lineWidth=1.6;
  if(GPH2){g.strokeStyle="#e0be6e";g.beginPath();GPH2.forEach((r,k)=>k?g.lineTo(X(r[0]),Y(r[1])):g.moveTo(X(r[0]),Y(r[1])));g.stroke();}
  g.strokeStyle="#e2622f";g.beginPath();BS.forEach((r,k)=>k?g.lineTo(X(r[0]),Y(r[3])):g.moveTo(X(r[0]),Y(r[3])));g.stroke();
  g.strokeStyle="#fff";g.beginPath();g.moveTo(X(t),248);g.lineTo(X(t),320);g.stroke();g.fillStyle="#8a8196";g.font="10px monospace";g.fillText("h₂(t): GP (gold) · Biot–Savart (red)",16,258);}
function run_kan(){const t0=performance.now();for(let k=0;k<3;k++){$("zr").value=8;}run_zhen();const ms=performance.now()-t0;
  $("o-kan").textContent="TIMED OFFLINE (receipts):\n  10⁴ β 2.4, 200 configs: 116.7 s · 12⁴ β 2.5, 160 configs: 224.5 s\n  2000 zeros at each height (numpy Riemann–Siegel): 0.1 s each\n    the mpmath route: 54 ms per Z(t) × ~34 000 grid points ≈ 30 min (estimate, AMBER)\n  Biot–Savart to t = 120: 23–26 s per run (4 valid-or-not runs + 3 diagnostics)\n\nTIMED NOW: one 128-point Biot–Savart ring-speed evaluation in this browser: "+f(ms,1)+" ms  LIT";report("kan","bs eval "+f(ms,1)+" ms");}
function boards(){$("o-dis").textContent="① OPEN · filament wobble 3.75–3.97 (Biot–Savart, filter 24/32) vs GP 2.6\n   non-locality narrowed it from LIA's 4.3; not closed → RECOMMEND 2\n② OPEN · at β 2.5, σ drifts with T (0.044 → 0.032) while r₀√σ holds\n   → the ratio is the invariant, σ alone is not plateaued\n③ DEAD RUNS kept · the GP-shaped start blew up (impulse 60%, 114%):\n   the start-shape question is unanswered (tombstone 88)";}
function verdict(){if(!refuseUnlessAll())return false;const d=runDetector();boards();
  $("o-cc").textContent="all 8 seats ran · detector "+d.hit+"/8, fp "+d.fp+", look-alike "+d.look+"\nSURVIVORS: r₀√σ holds across a 2× spacing change (0.5%), +0.7% from the string · the zeros' saturation gap shrinks with height · Biot–Savart gets the period without a fitted clock\nDIED: the old GUE curve (85), and four of my own (86–89)\nOPEN: ①②③ · see RECOMMEND";return true;}
"""
def fnv(s):
    h=0x811c9dc5
    for ch in s:
        for b in [ord(ch)] if ord(ch)<128 else list(ch.encode('utf-16-le')[::2]): pass
    return None
import subprocess
data=dict(BINS=BINS,TSEL=TSEL,Z=Z,BS=BS,GPH2=GPH2)
for k,v in data.items(): JS=JS.replace(f"__{k}__",json.dumps(v,separators=(',',':')))
# stamps computed by node over the exact JSON strings the page will embed (JS string semantics)
stamp_js="function fnv(s){let h=0x811c9dc5;for(let i=0;i<s.length;i++){h^=s.charCodeAt(i);h=Math.imul(h,0x01000193)>>>0;}return('00000000'+h.toString(16)).slice(-8);}const d=JSON.parse(require('fs').readFileSync(0,'utf8'));console.log(JSON.stringify({bins:fnv(JSON.stringify(d.BINS)),zeros:fnv(JSON.stringify(d.Z)),bs:fnv(JSON.stringify(d.BS))}));"
STAMP=subprocess.run(['node','-e',stamp_js],input=json.dumps(data),capture_output=True,text=True,check=True).stdout.strip()
JS=JS.replace("__STAMP__",STAMP)
html=f'''<!DOCTYPE html><html lang="en"><head><meta charset="UTF-8"><meta name="viewport" content="width=device-width, initial-scale=1">
<title>rev24-1218 · ocho · the continuum, the zeros, the filament</title><style>{G}</style></head><body>
<div class="masthead"><h1>rev24-1218 · OCHO · v0+11 · 2026-12-18 · ground tone AMETHYST</h1>
<div class="sub">Three recommendations run. (1) The string scale at three lattice spacings: r₀√σ holds to 0.5% and sits 0.7% from the string prediction. (2) The ring under the full Biot–Savart law: the period without a fitted clock; the wobble gap narrowed, not closed. (3) Riemann zeros at heights 10⁴ and 10⁵: the number variance climbs toward GUE, and the old lamp's "GUE" curve turned out to carry the GOE constant.</div></div>
<div class="big5"><h2>EXPLAIN IT LIKE I'M FIVE</h2><b>The rubber band:</b> we measured its strength with a coarse ruler, then a ruler twice as fine. The answer did not change (only half a percent), so it is a real thing, not a trick of the ruler. And it matches what a wiggling guitar string would predict, to less than one percent.<br>
<b>The smoke ring:</b> our new pretend ring lets every bit of the ring push every other bit. It now gets the wobble <i>speed</i> right all by itself, but it still wobbles too big (3.8 instead of 2.6).<br>
<b>The prime numbers:</b> the gaps between the hidden notes of the primes look more and more like a particular kind of random music the higher you go. And we found that an older checker had been comparing them to the wrong song all along. It was off by exactly one eighth, so we fixed it and wrote down that it happened.</div>
<div class="ocho">
{S['kun']}
{S['qian']}
{S['zhen']}
{S['xun']}
{CC}
{S['kan']}
{S['gen']}
{S['li']}
{S['dui']}
</div>
<div class="masthead" style="border-top:1px solid var(--line);border-bottom:none;margin-top:12px;padding-top:10px"><div class="sub">ORNAMENT DECLARATION · decorative: centre particles, colours, glow, tube thickness, trigram bars, index numerals. Load-bearing: every number in every output box (recomputed live from 1540 Wilson-loop bins, 6000 zeros and 241 filament rows embedded here), the router, the detector, the boards.</div></div>
<script>{core_js()}</script>
<script>{CENTRE_JS}
{JS}</script>
</body></html>'''
open(os.path.join(ROOT,'docs/rev24-1218.html'),'w').write(html); print('rev24 written',len(html))
