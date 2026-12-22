# v0+58: the onset ruler, one import for every page from now on.
#   onset(name, tc, L)  -> the fitted ruler (v57_fit.fitonset): DEFAULT
#   first_row(...)      -> the retired first-row ruler (v49.onset), kept so old pages re-run exactly (tombstone 160)
#   both(...)           -> both, side by side: every new page reports both
# Both return the rear ring's onset radius in 128^3 cells as 'Rc_rear_128'.
import sys, os
HERE=os.path.dirname(os.path.abspath(__file__)); sys.path.insert(0,HERE)
import v49, v57_fit
def onset(name,tc,L=2.0): return v57_fit.fitonset(name,tc,L)
def first_row(name,tc,L=2.0):
    o=v49.onset(name,tc,L)
    if o: o['Rc_rear_128']=round(o['Rc_rear']*2.0/L,3)
    return o
def both(name,tc,L=2.0): return {'fit':onset(name,tc,L),'first_row':first_row(name,tc,L)}
