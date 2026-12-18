#!/usr/bin/env python3
"""
verify_ocho.py <page.html>

Twelve structural gates. Static — it reads the shipped file, not your notes.
Exit 0 = all gates pass. Exit 1 = at least one gate failed.

This verifier can only see what it was built to see. Gate 9 in particular
checks that planted voids are DECLARED, not that a detector actually fired on
them; that part needs the page's own self-check, which is why gate 10 exists.
Read the last line and the exit code, not the middle.
"""
import re, sys, itertools

def norm(s):
    return re.sub(r'\s+', ' ', s)

def main(path):
    raw = open(path, encoding='utf-8').read()
    # Strip HTML comments FIRST. Twice in one session a gate was satisfied by a
    # comment describing the thing the gate was looking for. A control that reads
    # commentary as evidence is a control that grades intentions.
    src = re.sub(r'<!--.*?-->', '', raw, flags=re.S)
    commented = len(raw) - len(src)
    flat = norm(src)
    G = []           # (id, name, ok, detail)
    def gate(i, name, ok, detail=""):
        G.append((i, name, bool(ok), detail))

    # 1 — nine seats
    #     v2: PARSE the markup. v1 matched data-seat="..." as text and, three times on
    #     record, counted a JS string literal (a selector built in a template string) as
    #     a tenth seat. A control that reads text eventually reads text ABOUT itself; only
    #     parsing structure fixes it. html.parser hands <script> bodies over as data, never
    #     as tags, so code can no longer be mistaken for markup.
    from html.parser import HTMLParser
    class _Seats(HTMLParser):
        def __init__(self):
            super().__init__(); self.found = []
        def handle_starttag(self, tag, attrs):
            for k, v in attrs:
                if k == 'data-seat':
                    self.found.append(v)
    _p = _Seats(); _p.feed(src); seats = _p.found
    gate(1, "nine cells", len(seats) == 9, f"found {len(seats)}: {','.join(seats) or '(none)'}")

    # 2 — equal thirds
    m = re.search(r'grid-template-columns:\s*([^;}]+)', flat)
    cols = m.group(1).strip() if m else ""
    equal = bool(m) and len(set(cols.split())) == 1 and len(cols.split()) == 3
    gate(2, "equal thirds", equal, f"grid-template-columns: {cols or '(absent)'}")

    # 3 — one --cell variable driving three rows
    ncell_decl = len(re.findall(r'--cell\s*:', src))
    m = re.search(r'grid-template-rows:\s*([^;}]+)', flat)
    rows = m.group(1).strip() if m else ""
    rows_ok = rows.count('var(--cell)') == 3
    gate(3, "one --cell, three rows", ncell_decl == 1 and rows_ok,
         f"--cell declared {ncell_decl}x; rows: {rows or '(absent)'}")

    # 4 — the cell is pinned, the body scrolls
    pinned = re.search(r'\.seat\s*\{[^}]*height:\s*var\(--cell\)', flat) is not None
    body_scrolls = re.search(r'\.body\s*\{[^}]*overflow\s*:\s*auto', flat) is not None
    gate(4, "cell pinned / body scrolls", pinned and body_scrolls,
         f"pinned={pinned} body-scrolls={body_scrolls}")

    # 5 — trigrams drawn as bars, not glyphs
    bars = len(re.findall(r'class="bar[ "]', src))
    gate(5, "trigrams drawn as bars", bars >= 24, f"{bars} bar elements (need >= 8 seats x 3)")

    # 6 — the centre exists and is declared a CC plane
    cc = re.search(r'data-seat="(cc|centre|center)"', src) is not None
    gate(6, "centre declared", cc, "data-seat=\"cc\"" if cc else "no centre seat")

    # 7 — routing is real: a single dispatch both ends observe
    disp = re.search(r'function\s+route\s*\(\s*from\s*,\s*to\s*,', src) is not None
    gate(7, "centre routes A->centre->B", disp,
         "route(from,to,...) present" if disp else "no route(from,to,...) dispatch")

    # 8 — the 56 is computed, not typed
    computed = re.search(r'SEATS\.length\s*\*\s*\(\s*SEATS\.length\s*-\s*1\s*\)', src) is not None
    truth = len([p for p in itertools.permutations(range(8), 2)])
    gate(8, "56 computed not typed", computed and truth == 56,
         f"arithmetic truth 8*7={truth}; page computes it: {computed}")

    # 9 — one disclosed planted void per attribute
    #     v2: the token must live INSIDE an element carrying data-void="<seat>".
    #     v1 matched PLANT: anywhere in the file and passed an empty shell whose
    #     only mention of a plant was a comment saying where one should go. See
    #     graveyard/gate-9-v1.md — a control satisfied by talking about the thing.
    mentions = set(re.findall(r'PLANT:([a-z]+)', src))
    real = set()
    for seat, inner in re.findall(r'data-void="([a-z]+)"(.*?)</div>', src, re.S):
        if f"PLANT:{seat}" in inner:
            real.add(seat)
    gate(9, "planted void per seat", len(real) == 8,
         f"{len(real)} planted: {','.join(sorted(real)) or '(none)'}"
         + (f"   [{len(mentions - real)} mentioned but not planted]" if mentions - real else ""))

    # 10 — the detector must be able to make noise, and to stay quiet on purpose
    #     v2: MUST-MISS must sit inside a data-lookalike element, not in prose.
    #     v3: MUST-HIT must sit inside a planted data-void element too. v2 matched it
    #     anywhere, and the bare shell PASSED this gate because its own JavaScript prints
    #     the words "MUST-HIT planted voids found" — the shell documents that it fails here.
    musthit = any("MUST-HIT" in inner for _, inner in
                  re.findall(r'data-void="([a-z]+)"(.*?)</div>', src, re.S))
    mustmiss = any("MUST-MISS" in inner for _, inner in
                   re.findall(r'data-lookalike="([a-z]+)"(.*?)</div>', src, re.S))
    gate(10, "known-bad + false-positive control", musthit and mustmiss,
         f"MUST-HIT={musthit} MUST-MISS-in-lookalike={mustmiss}")

    # 11 — motion confined to the ninth cell
    anim = re.findall(r'@keyframes\s+([A-Za-z0-9_-]+)', src)
    stray = [a for a in anim if not a.startswith('cc')]
    gate(11, "effects only in the ninth cell", not stray,
         f"keyframes: {anim or '(none)'}; outside centre: {stray or 'none'}")

    # 12 — standalone: nothing loaded from anywhere
    ext = len(re.findall(r'<script[^>]+src=', src)) + len(re.findall(r'\bfetch\s*\(', src)) \
        + len(re.findall(r'XMLHttpRequest', src)) + len(re.findall(r'<link[^>]+href="https?:', src))
    gate(12, "zero external dependencies", ext == 0, f"{ext} external references")

    w = max(len(n) for _, n, _, _ in G)
    print(f"OCHO STRUCTURAL GATE  ·  {path}")
    print(f"  ({commented} bytes of HTML comment stripped before any gate ran)")
    print("=" * 72)
    for i, name, ok, detail in G:
        print(f"  {i:>2}  {name.ljust(w)}  {'PASS' if ok else 'FAIL'}   {detail}")
    failed = [i for i, _, ok, _ in [(g[0], g[1], g[2], g[3]) for g in G] if not ok]
    print("=" * 72)
    print(f"  {len(G) - len(failed)}/{len(G)} gates pass"
          + ("" if not failed else f"   FAILED: {failed}"))
    print("  this gate is static: it sees shape, never truth. A page can pass all")
    print("  twelve and still say something false in every seat.")
    return 1 if failed else 0

if __name__ == "__main__":
    if len(sys.argv) != 2:
        print(__doc__)
        sys.exit(2)
    sys.exit(main(sys.argv[1]))
