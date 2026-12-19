"""Planche d'un lot : lignes = modèles, colonnes = face, trois-quarts, dos. planche_lot.py sortie.jpg 'Titre' modele:Nom:Couleur ..."""
import sys,glob; from PIL import Image,ImageDraw,ImageFont
out=sys.argv[1]; L=[a.split(':') for a in sys.argv[2:]]; w,h=640,800; tx=74; g=10; W=3*w+2*g+60; H=len(L)*(h+tx)+50; im=Image.new('RGB',(W,H),'#E7DFD5'); d=ImageDraw.Draw(im)
ser=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if any(k in f for k in('PlayfairDisplay','LiberationSerif-Regular','DejaVuSerif.ttf','Tinos-Regular'))]; san=[f for f in glob.glob('/usr/share/fonts/**/*.ttf',recursive=True) if any(k in f for k in('LiberationSans-Regular','DejaVuSans.ttf','Arimo'))]
F=ImageFont.truetype(sorted(ser)[0],34); f=ImageFont.truetype(sorted(san)[0],21); y=20
for m,n,c in L:
    d.text((30,y+14),n,font=F,fill='#311F19'); d.text((W-30-d.textlength(c,font=f),y+26),c,font=f,fill='#59352B'); y+=tx
    for k,v in enumerate(('face','trois_quarts','dos')): im.paste(Image.open(f'/home/claude/w3d/out/mr_{m}_{v}.jpg').convert('RGB').resize((w,h),Image.LANCZOS),(30+k*(w+g),y))
    y+=h
im.save(out,quality=92); print(im.size)
