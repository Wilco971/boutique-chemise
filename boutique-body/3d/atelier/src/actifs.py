"""Rendus PNG -> images du thème (webp 1200 x 1500). actifs.py [qualité]"""
import os,glob,sys; from PIL import Image
A='/home/claude/boutique-chemise/boutique-body/theme-silhouette/assets/'; V={'face':'front','dos':'back','trois-quarts':'angle'}; q=int(sys.argv[1]) if len(sys.argv)>1 else 82; n=t=0
for f in sorted(glob.glob('/home/claude/w3d/final_m/*/*.png')):
    m=f.split('/')[-2]; m='midthigh' if m=='hero' else m; c,v=os.path.basename(f)[:-4].rsplit('_',1); o=f'{A}cs-{m}-{c}-{V[v]}.webp'
    if os.path.exists(o) and os.path.getmtime(o)>os.path.getmtime(f): t+=os.path.getsize(o); continue
    Image.open(f).convert('RGB').save(o,quality=q,method=6); n+=1; t+=os.path.getsize(o)
print(n,'images converties',t//1024,'Ko au total')
