# v0+40 (D4): which ring is in front. The basin detector lists the two rings in an order that differs between runs
# (v0+39 found the 160^3 and 96^3 files disagree). Physics fixes it: while the rear ring is drawn through, it shrinks
# and the front ring grows, so at half the crossing time (or half the run, if it never crosses) the larger ring is the
# front one. Pure Python (the CI gate has no numpy).
def mid_index(t, tc=None):
    target = (tc if tc is not None else t[-1]) / 2.0
    return min(range(len(t)), key=lambda i: abs(t[i] - target))
def front_index(t, Rc, tc=None):
    i = mid_index(t, tc); return 0 if Rc[i][0] >= Rc[i][1] else 1
def front_first(t, Rc, tc=None):
    """Rc rows reordered so column 0 is the front ring; also returns whether a swap was needed."""
    f = front_index(t, Rc, tc)
    return ([[r[f], r[1 - f]] for r in Rc], f == 1)
def selftest():
    t = [0, 10, 20, 30, 40]; front = [10, 10.5, 11, 11.5, 12]; rear = [10, 9.5, 9, 8.5, 8]
    ok, sw = front_first(t, [[a, b] for a, b in zip(front, rear)])
    assert not sw and ok[2] == [11, 9], 'an already-ordered input was changed'
    bad, sw = front_first(t, [[b, a] for a, b in zip(front, rear)])
    assert sw and bad[2] == [11, 9], 'a known-swapped input passed unchanged'
    return True
