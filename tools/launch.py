#!/usr/bin/env python3
# v0+64 MEMORY GUARD for rings_run.py launches. A run's peak memory (python analyser + lbm_c) is estimated from its grid:
# 880 bytes a cell, fitted to the PEAKS (VmHWM) of v0+64's runs: h140 160^3 3.61 GB (881 B/cell), h141 180^3 5.03 GB
# (862). A first fit (645 B/cell + 190 MB) used v0+63's RSS snapshots, which miss the analyser's peaks, and ran 16% low. A launch is refused
# while the runs already going plus this one plus a 1.0 GB reserve for the page and reader checks would cross the
# shared memory limit (read from the cgroup; 6 GB here). The v0+63 loss: a 180^3 run started beside a 128^3 run and the
# page check, all three under one 6 GB limit; the kernel killed the 180 run.
#   launch.py --check N            print the estimate and whether it fits now
#   launch.py [--wait] NAME N ...  same arguments as rings_run.py; refuses (exit 3) or, with --wait, waits until it fits
#   launch.py --selftest           the known-bad (v0+63's launch) must be refused, a lone 180 must fit
import os, sys, subprocess, time, glob
RESERVE=1.0e9; PER_CELL=880; BASE=0
def limit():
    for f in glob.glob('/sys/fs/cgroup/memory/process_api/*/claude-code-bash/memory.limit_in_bytes')+['/sys/fs/cgroup/memory.max']:
        try:
            v=open(f).read().strip()
            if v.isdigit() and int(v)<1<<50: return int(v)
        except OSError: pass
    return 6*1024**3
def est(N): return PER_CELL*int(N)**3+BASE
def running():
    out=subprocess.run(['ps','-eo','args'],capture_output=True,text=True).stdout.splitlines(); ns=[]
    for l in out:
        a=l.split()
        n=parse(l)
        if n: ns.append(n)
    return ns
def parse(line):
    # v0+65: a run is a process with an argument that ENDS in rings_run.py followed by a name and a grid size; a line
    # that only mentions it (pgrep -f 'rings_run.py|lbm_c', the peak logger) is not a run. Before this, such a line
    # crashed the guard and killed a queued launch (h144 core 4).
    a=line.split()
    if 'launch.py' in line: return None
    i=[k for k,x in enumerate(a) if x.endswith('rings_run.py')]
    if not i or len(a)<=i[0]+2 or not a[i[0]+2].isdigit(): return None
    return int(a[i[0]+2])
def fits(N,others,lim=None):
    lim=lim or limit(); need=sum(est(n) for n in others)+est(N)+RESERVE; return need<=lim,need,lim
_last=[None]
def report(N,others):
    ok,need,lim=fits(N,others); msg=f"launch guard: new {N}^3 ~{est(N)/1e9:.2f} GB, running {others or 'none'} ~{sum(est(n) for n in others)/1e9:.2f} GB, reserve 1.00 GB: {need/1e9:.2f} of {lim/1e9:.2f} GB ~~> {'FITS' if ok else 'REFUSED'}"
    if msg!=_last[0]: print(msg,flush=True)   # v0+66: a waiting launch prints only when what it sees changes, not every 30 s
    _last[0]=msg; return ok
if __name__=='__main__':
    a=sys.argv[1:]
    if a[:1]==['--selftest']:
        lim=6*1024**3; r=[]
        r.append(not fits(180,[128],lim)[0]); print(('  LIT  ' if r[-1] else '  DEAD ')+'KNOWN-BAD: v0+63 launch, 180^3 beside a running 128^3, is refused')
        r.append(fits(180,[],lim)[0]); print(('  LIT  ' if r[-1] else '  DEAD ')+'a lone 180^3 fits')
        r.append(not fits(154,[154],lim)[0]); print(('  LIT  ' if r[-1] else '  DEAD ')+'two 154^3 runs side by side are refused (v0+62 ran them so: ~6.4 GB at peak, no room left for the checks)')
        r.append(not fits(160,[180],lim)[0]); print(('  LIT  ' if r[-1] else '  DEAD ')+'a 160^3 beside a 180^3 is refused')
        r.append(abs(est(160)-3.61e9)/3.61e9<0.05 and abs(est(180)-5.03e9)/5.03e9<0.05); print(('  LIT  ' if r[-1] else '  DEAD ')+f'estimates within 5% of measured peaks (160: {est(160)/1e9:.2f} vs 3.61, 180: {est(180)/1e9:.2f} vs 5.03 GB)')
        r.append(parse("pgrep -f rings_run.py|lbm_c") is None and parse("python3 -I brace/fluid/rings_run.py h1 154 20 4 1 38 0.515 3200 50")==154); print(('  LIT  ' if r[-1] else '  DEAD ')+'KNOWN-BAD: a line that only mentions rings_run.py (the peak logger) is not counted, a real run is')
        sys.exit(0 if all(r) else 1)
    if a[:1]==['--check']: sys.exit(0 if report(int(a[1]),running()) else 3)
    # v0+65: the check and the start happen under one lock, so two launchers waiting at once cannot both pass on the
    # same free memory. The lock's file descriptor is not inherited (PEP 446), so exec releases it, and from then on the
    # started run is visible to the next launcher's ps.
    import fcntl
    wait=a[:1]==['--wait']; a=a[1:] if wait else a; N=int(a[1])
    # v0+67: a run whose evidence already exists is not run again. The container has restarted mid-queue in five turns
    # running; each time the queue began again from its first line and redid finished runs. Now it resumes.
    ev=os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','brace','evidence',a[0]+'.json')
    if os.path.exists(ev): print(f'launch guard: {a[0]} already has evidence; skipped',flush=True); sys.exit(0)
    while True:
        lk=open('/tmp/rings-launch.lock','w'); fcntl.flock(lk,fcntl.LOCK_EX)
        if report(N,running()): break
        lk.close()
        if not wait: sys.exit(3)
        time.sleep(30)
    os.execvp('python3',['python3','-I',os.path.join(os.path.dirname(os.path.abspath(__file__)),'..','brace','fluid','rings_run.py')]+a)
