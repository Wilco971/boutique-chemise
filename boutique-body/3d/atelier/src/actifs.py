"""Images du thème (webp 1200 x 1500) : rendu définitif s'il existe, sinon capture provisoire. actifs.py"""
import os,glob,json; import numpy as np; from PIL import Image
W='/home/claude/w3d/'; A='/home/claude/boutique-chemise/boutique-body/theme-silhouette/assets/'; V={'face':'front','dos':'back','trois-quarts':'angle','trois_quarts':'angle'}; J=W+'out/actifs.json'; fait=json.load(open(J)) if os.path.exists(J) else {}; BG=(0xE7,0xDF,0xD5); src={}
for f in glob.glob(W+'provisoire/*/*.png'): m=f.split('/')[-2]; c,v=os.path.basename(f)[:-4].rsplit('-',1); src[f'cs-{m}-{c}-{v}']=f
for f in glob.glob(W+'final/*.png'):
    n=os.path.basename(f)[:-4]
    if n.endswith('alpha'): continue
    c,v=n.split('_',1); src[f"cs-midthigh-{c.replace('noir','black')}-{V[v]}"]=f
for f in glob.glob(W+'final_m/*/*.png'): m=f.split('/')[-2].replace('hero','midthigh'); c,v=os.path.basename(f)[:-4].rsplit('_',1); src[f'cs-{m}-{c}-{V[v]}']=f
for f in glob.glob(W+'provisoire_macros/*.png'): src['cs-'+os.path.basename(f)[:-4]]=f
for f in glob.glob(W+'macros/*.png'): src['cs-'+os.path.basename(f)[:-4]]=f
ch=[]
for n,f in sorted(src.items()):
    k=f'{f}:{int(os.path.getmtime(f))}'
    if fait.get(n)==k and os.path.exists(A+n+'.webp'): continue
    im=Image.open(f)
    if im.mode=='RGBA': o=Image.new('RGB',im.size,BG); o.paste(im,(0,0),im); im=o
    im.convert('RGB').save(A+n+'.webp',quality=82 if '-mac-' not in n else 84,method=6); fait[n]=k; ch.append(n+('' if 'provisoire' not in f else '*'))
json.dump(fait,open(J,'w')); print(len(src),'images,',len(ch),'nouvelles'); print(' '.join(ch)[:6000]); print(sum(os.path.getsize(x) for x in glob.glob(A+'*.webp'))//1024,'Ko')
