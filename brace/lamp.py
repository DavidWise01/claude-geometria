# CI lamp ca-brace: the {brace[box(torroid)]} overlay, checked exactly, with known-bads.
import sys, os, re, numpy as np
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(HERE)
sys.path.insert(0,os.path.join(ROOT,'automata')); sys.path.insert(0,os.path.join(HERE,'box','torroid')); sys.path.insert(0,HERE)
from engine import RULES; import others, self as selfmod
n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
def links_resolve(readme_path,text):
    base=os.path.dirname(readme_path); links=re.findall(r'\]\(([^)#]+)\)',text)
    return bool(links) and all(os.path.exists(os.path.normpath(os.path.join(base,l))) for l in links if not l.startswith('http'))
for p in ('brace/README.md','brace/box/README.md','brace/box/torroid/README.md'):
    full=os.path.join(ROOT,p); check(links_resolve(full,open(full).read()),f'every link in {p} resolves')
full=os.path.join(ROOT,'brace/README.md'); check(not links_resolve(full,open(full).read()+'\n[gone](nowhere/nothing.py)'),'KNOWN-BAD: a README linking a missing file is caught')
check(others.complement_ok(RULES['DayNight'],trials=10),'Day&Night: stepping the complement = the complement of the step')
check(not others.complement_ok(RULES['Life'],trials=10),'KNOWN-BAD: Life is not complement-symmetric')
check(F(360,96)==F(15,4) and 1296000%96==0 and 1296000%28!=0,'one cell of the 96-torus is 3°45\' exactly; the 28-torus does not land on a whole arcsecond')
s,o=selfmod.selves(RULES['Life']); check(len(s)==8 and min(len(x) for x in s)==4 and len(o)==2,'Life inside 3x3: 8 still selves, smallest 4 cells, 2 oscillating')
print({'assertions':n_})
