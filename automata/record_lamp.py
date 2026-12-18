# v0+16 CI lamp ca-record: the record and the new instruments, checked exactly, with known-bads.
import sys, os, re
sys.path.insert(0, __file__.rsplit('/',1)[0]); from engine import RULES; import persist3, dims
ROOT=os.path.dirname(os.path.dirname(os.path.abspath(__file__))); n_=0
def check(c,label):
    global n_
    if not c: raise AssertionError(label)
    n_+=1
def cited_tombstones_exist(text):
    have={int(f.split('_')[0]) for f in os.listdir(os.path.join(ROOT,'graveyard')) if f[:2].isdigit()}
    cited={int(x) for x in re.findall(r'DEAD \((\d+)\)',text)}
    return bool(cited) and cited<=have
rec=open(os.path.join(ROOT,'AUTOMATA.md')).read()
check(cited_tombstones_exist(rec),'every tombstone AUTOMATA.md cites exists in graveyard/')
check(not cited_tombstones_exist(rec+'\n| v0+99 | a claim | DEAD (199) |'),'KNOWN-BAD: a record citing a missing tombstone is caught')
check(persist3.score(((),()))==1.0,'KNOWN-BAD rule B/S scores 1 on the crowded board')
check(persist3.score(((0,3),(2,3)))==persist3.score(RULES['Life']),'B0 mutant scores exactly what Life scores (B0 can never fire)')
b=dims.rules_for(3); check((b[3][0],b[1][1])==(tuple([9,10,11,18,19,20,21,22,23,24,25,26]),tuple(range(5,12))),'the 3D cut: Day&Night births with Life survival, digit for digit')
print({'assertions':n_})
