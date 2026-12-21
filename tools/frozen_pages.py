# v0+38 frozen-page guard. Pages are frozen at the version that made them; later material is appended and declared.
# Every docs/h0NN-*.html that exists on main must be byte-identical in this tree, unless this tree's docs/APPENDED.txt
# carries a declaration line for it that main's does not (one new line per appended block). Two faults this closes:
# v0+32 (H054 quoting the live lamp output) and v0+37 (H074 reading the live manifest) each changed a frozen page through
# a growing input; the old gate only caught them because the page had not been rebuilt in the same commit.
import subprocess, os, sys, re
def git(*a): return subprocess.run(['git',*a],capture_output=True,text=True)
def check(old_pages,new_pages,old_decl,new_decl):
    """old_pages/new_pages: {name: text}. old_decl/new_decl: sets of declaration lines. Returns the list of violations."""
    added={l.split()[0] for l in new_decl-old_decl if l.strip()}
    return [n for n,t in old_pages.items() if n in new_pages and new_pages[n]!=t and n not in added]
# self-test, before anything else: an undeclared change must fail, a declared one must pass
assert check({'h001.html':'a'},{'h001.html':'b'},set(),set())==['h001.html'], 'KNOWN-BAD not caught'
assert check({'h001.html':'a'},{'h001.html':'b'},set(),{'h001.html v0+9 appended'})==[], 'declared change refused'
assert check({'h001.html':'a'},{'h001.html':'a'},set(),set())==[], 'unchanged page refused'
print('frozen-page guard: self-test passed (known-bad caught, declared change allowed)')
base='origin/main'
if git('rev-parse','--verify',base).returncode!=0:
    print('no origin/main to compare against: nothing to check'); sys.exit(0)
names=[l.split('\t')[-1].split('/')[-1] for l in git('ls-tree','-r',base,'docs/').stdout.splitlines() if re.search(r'docs/h\d\d\d-.*\.html$',l)]
old={n:git('show',f'{base}:docs/{n}').stdout for n in names}
new={n:open(os.path.join('docs',n)).read() for n in names if os.path.exists(os.path.join('docs',n))}
rd=lambda txt:{l.strip() for l in txt.splitlines() if l.strip() and not l.startswith('#')}
old_decl=rd(git('show',f'{base}:docs/APPENDED.txt').stdout); new_decl=rd(open('docs/APPENDED.txt').read()) if os.path.exists('docs/APPENDED.txt') else set()
bad=check(old,new,old_decl,new_decl); missing=[n for n in names if n not in new]
print(f'{len(names)} frozen pages compared with main; changed without a declaration: {bad or "none"}; removed: {missing or "none"}')
sys.exit(1 if bad or missing else 0)
