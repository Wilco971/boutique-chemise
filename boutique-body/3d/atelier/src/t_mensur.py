import sys; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np,body,shape
arm=np.load('/home/claude/w3d/out/arm.npy'); FT=shape.F[arm[shape.F].max(1)<.5]
def mes(t):
    V=shape.rest(); r=[]
    for z in np.arange(-.04,.45,.005): p=body.slice_circ(V,FT,z); r.append((z,body.hull_len(p),np.ptp(p[:,0]),np.ptp(p[:,1])))
    w=min((x for x in r if .15<x[0]<.33),key=lambda x:x[1]); h=max((x for x in r if x[0]<.12),key=lambda x:x[1]); b=max((x for x in r if x[0]>.33),key=lambda x:x[1]); u=np.unique(shape.F)
    print(t,'taille %.1f hanches %.1f poitrine %.1f cm | tours %.2f | largeur taille/hanches %.3f (photos .64-.68) | profondeur taille %.3f hanches %.3f'%(w[1]*100,h[1]*100,b[1]*100,w[1]/h[1],w[2]/h[2],w[3],h[3]))
if len(sys.argv)>1:
    for a in sys.argv[1:]:
        d=eval('dict('+a+')'); shape.MORPH['extra']['measure/measure-waist-circ-decr']=0; shape.MORPH['extra']['measure/measure-waist-circ-incr']=d.get('w',0); shape.MORPH['extra']['torso/torso-scale-horiz-incr']=d.get('t',0); shape.MORPH['weight']=d.get('p',.84); mes(a)
else: mes('actuel')
