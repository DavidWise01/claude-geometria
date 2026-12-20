# v0+40 (D4): every evidence file that records ring radii (Rc) must, after ringorder.front_first, list the ring that has
# grown first. The self-test runs first: a known-swapped input must be reordered, an ordered one left alone.
import json, os, sys, glob
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'brace', 'fluid'))
import ringorder
assert ringorder.selftest(); print('ring order: self-test passed (swapped input reordered, ordered input kept)')
n = sw = 0; bad = []
for p in sorted(glob.glob(os.path.join(os.path.dirname(os.path.abspath(__file__)), '..', 'brace', 'evidence', '*.json'))):
    try: d = json.load(open(p))
    except Exception: continue
    if not isinstance(d, dict) or 'Rc' not in d or 't' not in d: continue
    xc = d.get('crossings') or []; tc = xc[0][1] if xc and isinstance(xc[0], list) else None
    R, s = ringorder.front_first(d['t'], d['Rc'], tc); i = ringorder.mid_index(d['t'], tc); n += 1; sw += s
    if R[i][0] < R[i][1]: bad.append(os.path.basename(p))
print('files with radii: %d; detector order was rear-first in %d; wrong after reordering: %s' % (n, sw, ', '.join(bad) or 'none'))
sys.exit(1 if bad else 0)
