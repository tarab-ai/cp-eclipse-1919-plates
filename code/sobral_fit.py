# Sobral 4-inch (six constants per plate) and astrographic (scale free / held) from the printed measures
import os, sys, numpy as np
sys.path.insert(0, os.path.dirname(os.path.abspath(__file__))); import sobral as S
st=S.STARS; x=np.array([S.XY[s][0] for s in st]); y=np.array([S.XY[s][1] for s in st])
EX=np.array([S.EX[s] for s in st]); EY=np.array([S.EY[s] for s in st]); o=np.ones(7); z=np.zeros(7)
def alpha6(Dx,Dy):
    X=np.c_[np.r_[o,z],np.r_[z,o],np.r_[x,z],np.r_[y,z],np.r_[z,y],np.r_[z,x],np.r_[EX,EY]]
    return np.linalg.lstsq(X,np.r_[Dx,Dy],rcond=None)[0][-1]
for fix in (False,True):
    E=dict(S.ECL); C=dict(S.CMP)
    if fix: E['I']=(E['I'][0][:6]+[-0.798],)+E['I'][1:]; C['14_2a']=(C['14_2a'][0][:6]+[-0.345],)+C['14_2a'][1:]
    ae=np.array([alpha6(*v[:2]) for v in E.values()]); ac=np.array([alpha6(*v[:2]) for v in C.values()])
    d=ae.mean()-ac.mean(); se=np.sqrt(ae.var(ddof=1)/7+ac.var(ddof=1)/7)
    print('4-inch six constants, table %s: limb %.3f arcsec (se %.3f)'%('as the sums imply' if fix else 'as printed',d*19.79,se*19.79))
st=S.ASTARS; x=np.array([S.XY[s][0] for s in st]); y=np.array([S.XY[s][1] for s in st]); E5=np.array([S.EY[s] for s in st])
def fit(held,e0=0.020):
    al=[];rss=0;dof=0;es=[]
    for p,dy in S.ADY.items():
        m=np.array([v is not None for v in dy]); r=np.array([v if v is not None else 0 for v in dy])-np.mean(S.AD[p])*x
        if held: r=r-e0*y; X=np.c_[np.ones(5),E5]
        else: X=np.c_[np.ones(5),y,E5]
        X=X[m]; r=r[m]; c=np.linalg.lstsq(X,r,rcond=None)[0]; al.append(c[-1]); rss+=((r-X@c)**2).sum(); dof+=m.sum()-X.shape[1]
        if not held: es.append(c[1])
    al=np.array(al); return al.mean(),al.std(ddof=1)/np.sqrt(len(al)),np.sqrt(rss/dof),dof,(np.mean(es) if es else np.nan)
f=fit(False); h=fit(True)
print('astrographic plates',len(S.ADY))
L=12.3*50/15.8
print("astrographic scale free: mean alpha %.4f rev = %.3f arcsec at the limb (se %.3f), rms %.4f rev, dof %d, mean scale term %.4f"%(f[0],f[0]*L,f[1]*L,f[2],f[3],f[4]))
print("astrographic scale held at 0.020: mean alpha %.4f rev = %.3f arcsec (se %.3f), rms %.4f rev, dof %d"%(h[0],h[0]*L,h[1]*L,h[2],h[3]))
print('ratio held/free %.3f ; F for the added scale constants %.1f'%(h[0]/f[0],((h[2]**2*h[3])-(f[2]**2*f[3]))/(h[3]-f[3])/(f[2]**2)))
w=np.array([-1,1,1,-.5,-.5]); print('stars',st,'report contrast 3+4-5-(6+10)/2: coefficient of scale / of alpha = %.3f'%(w@y/(w@E5)))
