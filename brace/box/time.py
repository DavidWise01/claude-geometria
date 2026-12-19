# [box] `id` · sec 2 {{year,month,day[[hour,minute,second((degree,arcminute,arcsecond))]]}}: the innermost (( )) is
# ANGLE, and on a torus a cell IS an angle. Exact arithmetic (fractions): how many degrees / arcminutes / arcseconds one
# cell spans on each board this repo ran, whether that is a whole arcsecond (N divides 360*60*60 = 1,296,000), and the
# loop periods of the 120 long games read as turns of the 96-torus (a ship moving one cell every 4 steps).
import os, json
from fractions import Fraction as F
HERE=os.path.dirname(os.path.abspath(__file__)); ROOT=os.path.dirname(os.path.dirname(HERE))
def dms(x):
    d=int(x); m=int((x-d)*60); s=(x-d-F(m,60))*3600; return d,m,s
BOARDS={'2D tournament 96':96,'2D dims 144':144,'crowded board 64':64,'3D 24 (v0+13)':24,'3D dims 28':28,'4D dims 12':12,'loop-finder glider 16':16}
if __name__=='__main__':
    rows={}
    for name,N in BOARDS.items():
        a=F(360,N); d,m,s=dms(a)
        rows[name]={'N':N,'deg_per_cell':str(a),'dms':[d,m,str(s)],'whole_arcsecond':s.denominator==1,'divides_1296000':1296000%N==0}
    LA=json.load(open(os.path.join(ROOT,'automata/long_all.json')))['summary']['period_hist']
    turns={p:{'games':n,'degrees_of_96_torus_if_ship':str(F(int(p),4)*F(360,96))} for p,n in LA.items()}
    out={'boards':rows,'periods_as_angle':turns,'one_full_turn':'a ship crossing the 96-torus once takes 4 x 96 = 384 steps = 360 degrees'}
    print(json.dumps(out,indent=1)); json.dump(out,open(os.path.join(HERE,'time.json'),'w'))
