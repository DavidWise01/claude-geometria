# v0+61. Sealed in PREDICTIONS-v0+61.txt before the run. Both rulers reported; fitted is default. L = 2 (cell units).
import sys, os, json
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
import onset
res={}
for k,n in (('wide','h135-r24s-154-gap-42'),('tight','h125-r24s-128-gap-42')):
    b=onset.both(n,1300.0,2.0); res[k]={'run':n,'fit':b['fit']['Rc_rear_128'],'first_row':b['first_row']['Rc_rear_128'],'fit_onset':b['fit']['onset']}; print(k,res[k])
res['W1']=abs(res['wide']['fit']-19.603)<=0.1
print('W1',res['W1'])
json.dump(res,open(os.path.join(EV,'h135-v61.json'),'w'))
