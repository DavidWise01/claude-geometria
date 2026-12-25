# v0+72: the placement-band note appended to each page that carries a sealed onset-LEVEL bet (v0+66 to v0+70). Built from
# brace/evidence/h155-v71-widen.json (v71_widen.py), so the note and H155 cannot disagree. The page's own verdicts stay as sealed.
import os, json
EV=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'evidence')
PAGES={144:['J1','J2'],146:['K1','K2','N1'],148:['P1a','P1b','P2'],150:['Q1','Q2'],152:['R1','R2',"R2'"]}
def note(n):
    if n not in PAGES: return ''
    B={b['bet']:b for b in json.load(open(os.path.join(EV,'h155-v71-widen.json')))['bets']}
    say=lambda k:(f"spread {B[k]['reading']:.4f} across four readings (each ±0.075, so the spread ±0.15)" if k=='N1' else f"reading {B[k]['reading']:.4f}, {B[k]['miss']:.4f} from its target")
    rows=''.join(f"<li><b>{k}</b>: {say(k)}, against a bar of {B[k]['bar']}; sealed {B[k]['was']}, with the band <b>{B[k]['now']}</b></li>" for k in PAGES[n])
    return ('<div class="box"><h3>v0+72 · 2026-12-24 · appended: the placement band</h3><p>Written after this page, and '
            'changing nothing above it: the verdicts above stand as sealed. Since then (v0+70 to v0+71, '
            '<a href="h154-four-rulers.html">H154</a>) the same ring read anywhere from 16.15 to 16.41 depending only on '
            'where it and the analyser sit on the grid. With a band of ±0.075 round each reading (<a href="h155-the-band.html">H155</a>), '
            'a bet is LIT only if the whole band sits inside its bar and DEAD only if the whole band sits outside it:</p><ul>'+rows+'</ul></div>')

# v0+73: the step band (+-0.045, v73_stepband.py) on the four pages carrying a sealed step bet
STEP={145:'G1',147:'F1',149:'P3',151:'Q3'}
_note_levels=note
def note(n):
    if n not in STEP: return _note_levels(n)
    B={b['bet']:b for b in json.load(open(os.path.join(EV,'h157-v73-stepband.json')))['bets']}; k=STEP[n]; b=B[k]
    return ('<div class="box"><h3>v0+73 · 2026-12-25 · appended: the step band</h3><p>Written after this page, and changing '
            'nothing above it: the verdict above stands as sealed. Since then (<a href="h157-the-steps-too.html">H157</a>) one '
            'core-4/core-5 step read anywhere from 0.527 to 0.618 depending only on where the analyser sat: the error does not '
            'cancel in a difference, because the thinner core carries most of it. With a band of ±0.045 round each step '
            '(half that span), a bet is LIT only if the whole band sits inside its bar and DEAD only if it all sits outside it:</p>'
            f"<ul><li><b>{k}</b>: step {b['reading']:.4f}, {b['miss']:.4f} from its target, against a bar of {b['bar']}; sealed {b['was']}, with the band <b>{b['now']}</b></li></ul></div>")
