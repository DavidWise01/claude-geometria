# H067 evidence: both detectors on the 9 saved dropout frames of H066 (numpy here, so the page builder needs none).
import sys, os, json, numpy as np
HERE=os.path.dirname(os.path.abspath(__file__)); EV=os.path.join(os.path.dirname(HERE),'evidence'); sys.path.insert(0,HERE)
from analyze import detect
J=lambda n:json.load(open(os.path.join(EV,n+'.json')))
MP={}; frames=found=oldfound=0
for n in ('h066-maps-gap-10','h066-maps-re300-gap-9','h066-maps-unequal-gap-10'):
    for t,M in J(n)['maps'].items():
        M=np.array(M); b=detect(M); a=detect(M,'mask4'); frames+=1; found+=int(b[1][2]>0.25*b[0][2]); oldfound+=int(a[1][2]>0.25*a[0][2])
for n,t in (('h066-maps-gap-10','380'),('h066-maps-re300-gap-9','220'),('h066-maps-unequal-gap-10','310')):
    M=np.array(J(n)['maps'][t]); b=detect(M); a=detect(M,'mask4')
    MP[n.replace('h066-maps-','')]={'t':int(t),'peaks':[[int(p[0]),int(p[1]),round(p[2]/b[0][2],2)] for p in b],'old2':round(a[1][2]/a[0][2],3),'M':M[:24].round(5).tolist()}
json.dump({'maps':MP,'frames':frames,'found':found,'oldfound':oldfound},open(os.path.join(EV,'h067-detector.json'),'w')); print(frames,found,oldfound)
