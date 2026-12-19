# CI lamp brace-evidence: the deterministic measurements behind H002 and H008 are recomputed and must equal the
# committed evidence; a tampered copy of the evidence must not.
import sys, os, json, io, contextlib, shutil, tempfile
HERE=os.path.dirname(os.path.abspath(__file__)); BR=os.path.dirname(HERE); sys.path.insert(0,HERE); import measure
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
tmp=tempfile.mkdtemp(); measure.EV=tmp; shutil.copy(os.path.join(BR,'evidence','h001-selves4.json'),tmp)
with contextlib.redirect_stdout(io.StringIO()): measure.h002(); measure.h008()
for f in ('h002-refine.json','h008-mirror.json'):
    fresh=json.load(open(os.path.join(tmp,f))); kept=json.load(open(os.path.join(BR,'evidence',f)))
    check(fresh==kept,f'{f}: recomputed = committed')
bad=json.load(open(os.path.join(BR,'evidence','h002-refine.json'))); bad['Life']['kept_by_flip']['B1']=3
check(bad!=json.load(open(os.path.join(tmp,'h002-refine.json'))),'KNOWN-BAD: a tampered evidence file differs from the recomputation')
shutil.rmtree(tmp); print({'assertions':n_})
