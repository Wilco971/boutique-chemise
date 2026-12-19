"""Gros plans d'un modèle : m_zoom.py modele couleur nom:face,x,t:dirx,diry,dirz:largeur[;...] px spp"""
import sys,time,os; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, bpy, bl, scene, m_scene, m_base as mb
from mathutils import Vector
from PIL import Image
n,col,specs,px,spp=sys.argv[1],sys.argv[2],sys.argv[3].split(';'),int(sys.argv[4]),int(sys.argv[5]); RA=float(os.environ.get('RATIO','1')); import m_couleurs as mc
G,info=scene.build(mc.HEROS[col],3,{'seuil':.03}) if n=='hero' else m_scene.build(n,col,3,{'seuil':.03}); B=mb.base(); B.large(True); ims=[]
for sp in specs:
    nm,p,d,o=sp.split(':'); k,x,t=p.split(','); x=float(x); sd=1 if x>=0 else -1; q=B.pt((k,abs(x),float(t)) if k!='en' else ('en',float(x),float(t)),sd if k!='en' else 1); i=np.argmin(np.linalg.norm(B.R-q,axis=1)); P=Vector(B.P[i]); d=Vector([float(v) for v in d.split(',')]).normalized(); o=float(o)
    az=np.degrees(np.arctan2(d[0],-d[1])); scene.eclairer((az,0)); c=bl.cam(P+d*2.2,P,name='z'); c.data.sensor_width=36; c.data.lens=36*2.2/o; f=f'/home/claude/w3d/out/mz_{n}_{nm}.png'; t=time.time(); bl.render(f,px,int(px/RA),spp,c,True); scene.compose(f,f[:-3]+'jpg'); ims.append(Image.open(f[:-3]+'jpg')); print(nm,round(time.time()-t,1),'s')
W=Image.new('RGB',(px*len(ims)+6*(len(ims)-1),int(px/RA)),'white'); [W.paste(i,((px+6)*k,0)) for k,i in enumerate(ims)]; W.save(f'/home/claude/w3d/out/mz_{n}.jpg',quality=92)
