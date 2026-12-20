# v0+36: which ring detector each evidence file was analysed with, and a loader that refuses the wrong one.
# Runs before v0+35 used the old detector (mask4: blind to two rings within 4 cells, H066); their ring positions,
# separations, penetrations, crossings and pass labels must not be read as if seen by the basin detector (H067).
# Fields that do not depend on the detector (energy, transfer, flux, circulation totals) are still readable from them.
import os, json
EV=os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))),'evidence')
MANIFEST=os.path.join(EV,'DETECTOR.json')
def detector_of(name):
    d=json.load(open(os.path.join(EV,name+'.json')))
    if isinstance(d,dict) and 'detector' in d: return d['detector']
    return json.load(open(MANIFEST)).get(name,'unknown')
def load(name,need='basin'):
    """Load evidence `name`. need='basin' refuses a file analysed with the old detector (or none recorded)."""
    det=detector_of(name)
    if need=='basin' and det in ('basin','basin-derived'): pass
    elif need and det!=need: raise ValueError(f'{name}: analysed with detector {det!r}, need {need!r} (see H066/H067)')
    return json.load(open(os.path.join(EV,name+'.json')))
