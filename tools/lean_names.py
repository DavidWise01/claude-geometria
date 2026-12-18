# Guard: Lean rejects a duplicate declaration, and an append-only file invites one (v0+12 reused `lamps_now`).
# Fails fast, before the Lean toolchain spins up, with the duplicate's name.
import re, collections, sys
s=open('lean/Torus.lean').read(); names=re.findall(r'^(?:theorem|def|lemma|abbrev)\s+([A-Za-z_][\w.]*)',s,re.M)
dup=[n for n,c in collections.Counter(names).items() if c>1]
print(f'{len(names)} declarations, duplicates: {dup or "none"}'); sys.exit(1 if dup else 0)
