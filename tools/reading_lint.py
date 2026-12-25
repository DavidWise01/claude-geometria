# v0+74: from v0+74 on, every sealed bet uses reading.centred(). A turn's analysis script (brace/fluid/v<N>.py, N >= 74)
# must import reading and must not call v66_rulers.fit itself (that is how the legacy reading gets back in unnoticed).
# KNOWN-BAD: a v74-style script that fits with v66_rulers directly must be flagged.
import os, re, sys
HERE=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'brace','fluid')
def bad(src): return ('import reading' not in src and 'from reading' not in src) or bool(re.search(r'v66_rulers\.fit\(',src))
assert bad("import v66_rulers\nx=v66_rulers.fit('h',1,2,3,1.7,2.3,2.0)\n"), 'KNOWN-BAD not caught'
assert not bad("import reading\nx=reading.centred('h')\n"), 'a clean script was flagged'
out=[f for f in sorted(os.listdir(HERE)) if re.fullmatch(r'v(\d+)\.py',f) and int(f[1:-3])>=74 and bad(open(os.path.join(HERE,f)).read())]
print(f"reading lint: self-test passed; v74+ analysis scripts not on reading.centred(): {', '.join(out) or 'none'}"); sys.exit(1 if out else 0)
