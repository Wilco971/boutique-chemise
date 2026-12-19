"""Planches de contrôle avec les images du site : une ligne par modèle (face, trois-quarts, dos) et toutes ses couleurs. planches_finales.py"""
import sys; sys.path.insert(0,'/home/claude/w3d/src'); from PIL import Image,ImageDraw,ImageFont
import m_couleurs as mc
A='/home/claude/boutique-chemise/boutique-body/theme-silhouette/assets/'; BG=(231,224,213); INK=(49,31,25)
F=lambda f,s: ImageFont.truetype(f,s)
import glob; S=next(iter(glob.glob('/usr/share/fonts/**/DejaVuSerif.ttf',recursive=True))); N=next(iter(glob.glob('/usr/share/fonts/**/DejaVuSans.ttf',recursive=True)))
L={'Lot 1 - Brief Thong Boyshort':[('brief','Brief','jasper'),('thong','Thong','black'),('boyshort','Boyshort','red')],'Lot 2 - Strong-Support Plunge Backless High-Back':[('strong','Strong-Support Mid-Thigh','cocoa'),('plunge','Plunge Thong','clay'),('backless','Backless','espresso'),('highback','High-Back','cappuccino')],'Lot 3 - Fajas Firm Fajas Full-Body Waist Cincher':[('firm','Fajas Firm Control','black'),('fullbody','Fajas Full-Body','skin'),('cincher','Waist Cincher','coffee')]}
im=lambda m,c,v,h: Image.open(f'{A}cs-{m}-{c}-{v}.webp').convert('RGB').resize((int(h*.8),h),Image.LANCZOS)
for titre,R in L.items():
    H=760; w=int(H*.8); lw=w*3+420; o=Image.new('RGB',(lw,len(R)*(H+70)+20),BG); d=ImageDraw.Draw(o)
    for i,(m,n,c) in enumerate(R):
        y=20+i*(H+70); d.text((30,y+6),n,font=F(S,34),fill=INK)
        for k,v in enumerate(('front','angle','back')): o.paste(im(m,c,v,H),(k*w,y+56))
        cols=[x.lower().replace(' ','-') for x in mc.COLORIS[m]]; nb=len(cols); g=2 if nb>3 else 1; h=min(340,int((H-20)/((nb+g-1)//g))-26); cw=int(h*.8)
        for k,x in enumerate(cols): X=w*3+10+(k%g)*(400//g)+((400//g)-cw)//2; Y=y+56+(k//g)*(h+26); o.paste(im(m,x,'front',h),(X,Y)); d.text((X+cw//2,Y+h+4),mc.COLORIS[m][k],font=F(N,15),fill=INK,anchor='ma')
    o.save(f'/home/claude/w3d/envoi/{titre}.jpg',quality=93,subsampling=0); print(titre,o.size)
