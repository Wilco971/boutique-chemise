"""Contrôle des images du thème : taille, fond studio exact aux bords, aucun blanc de fond, modèle centré. qa_images.py"""
import glob,os,sys; import numpy as np; from PIL import Image
A='/home/claude/boutique-chemise/boutique-body/theme-silhouette/assets/'; BG=np.array([231,223,213]); L=sorted(f for v in('front','back','angle') for f in glob.glob(A+f'cs-*-{v}.webp')); ko=0; C=[]
for f in L:
    a=np.asarray(Image.open(f).convert('RGB')).astype(int); n=os.path.basename(f)[:-5]; e=[]
    if a.shape[:2]!=(1500,1200): e.append(f'taille {a.shape}')
    b=np.concatenate([a[:,:40].reshape(-1,3),a[:,-40:].reshape(-1,3)]); d=np.abs(b-BG).max()
    if d>6: e.append(f'fond écart {d}')
    if (a.min(2)>=252).mean()>.0005: e.append(f'blanc pur {(a.min(2)>=252).mean():.4f}')
    m=np.abs(a-BG).max(2)>14; x=np.nonzero(m.any(0))[0]; c=(x[0]+x[-1])/2-600; C.append(c)
    if abs(c)>70: e.append(f'décentré {c:.0f}px')
    if e: ko+=1; print(n,' ; '.join(e))
print(len(L),'images,',len(L)-ko,'conformes ; centrage moyen',round(float(np.mean(C)),1),'px')
