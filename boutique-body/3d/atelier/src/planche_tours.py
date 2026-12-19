"""Planches tournantes 6 x 4 (fond transparent) et affiches : planche_tours.py modele,modele [affiches]"""
import sys,numpy as np; from PIL import Image
R='/home/claude/w3d/tours/'; A='/home/claude/boutique-chemise/boutique-body/theme-silhouette/assets/'
def red(im,w,h):
    a=np.asarray(im.convert('RGBA')).astype(np.float32)/255; a[...,:3]*=a[...,3:]; ch=[np.asarray(Image.fromarray(a[...,k]).resize((w,h),Image.LANCZOS)) for k in range(4)]; a=np.clip(np.stack(ch,-1),0,1); al=a[...,3:]; a[...,:3]=np.where(al>.004,a[...,:3]/np.maximum(al,.004),0); return Image.fromarray((np.clip(a,0,1)*255+.5).astype(np.uint8),'RGBA')
for m in [x for x in sys.argv[1].split(',') if x]:
    w,h=400,500; o=Image.new('RGBA',(w*6,h*4))
    for k in range(24): o.paste(red(Image.open(f'{R}{m}/{k}.png'),w,h),((k%6)*w,(k//6)*h))
    o.save(f'{A}cs-turn-{m}.webp',quality=74,alpha_quality=80,method=6); import os; print(m,os.path.getsize(f'{A}cs-turn-{m}.webp')//1024,'Ko')
if len(sys.argv)>2:
    import os
    for n,f in (('bureau','cs-hero-poster'),('mobile','cs-hero-poster-m')): im=Image.open(f'{R}affiche_{n}.png').convert('RGBA'); im.save(f'{A}{f}.webp',quality=82,alpha_quality=88,method=6); print(f,im.size,os.path.getsize(f'{A}{f}.webp')//1024,'Ko')
