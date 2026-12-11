import numpy as np, runpy
import os; P=runpy.run_path(os.path.join(os.path.dirname(os.path.abspath(__file__)),'principe.py'))
XY,EX34,EY,AY,C=P['XY'],P['EX34'],P['EY'],P['AY'],P['CMPS']
for frac in (0.75,1.0):
  out=[]
  for k,c in C.items():
    y=np.array([XY[s][1] for s in c['stars']]); d2=np.array(c['d1x'])-np.array([EX34[s] for s in c['stars']])*frac/0.75
    th=np.polyfit(y,d2,1)[0]; out.append((k,round(th,1),c['theta']))
  print('frac',frac,out)
def limb(c,th):
    x=np.array([XY[s][0] for s in c['stars']]); ey=np.array([EY[s] for s in c['stars']],float)
    yy=np.array(c['d1y'])+th*x; A=np.stack([np.ones(5),ey/184],1); return np.linalg.lstsq(A,yy,rcond=None)[0][1]*1.75/184
for lab,get in (('printed',lambda c:c['theta']),('lsq3/4',None)):
    v=[]
    for k,c in C.items():
        if get: th=get(c)
        else:
            y=np.array([XY[s][1] for s in c['stars']]); th=np.polyfit(y,np.array(c['d1x'])-np.array([EX34[s] for s in c['stars']]),1)[0]
        v.append(limb(c,th))
    print(lab,np.round(v,3),'mean %.3f  -0.04: %.3f'%(np.mean(v),np.mean(v)-.04))
