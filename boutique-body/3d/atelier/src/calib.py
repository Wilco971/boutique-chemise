"""Calage des coloris : le ventre éclairé doit retomber sur la couleur relevée sur photo."""
import sys,json,subprocess; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np; from PIL import Image
T=dict(noir='#1D1B1D',cocoa='#5B3A33',jasper='#855F50',khaki='#C9A58C'); l=lambda c:np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); s=lambda c:np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055); hx=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.
P='/home/claude/w3d/src/couleurs.json'
if len(sys.argv)>1 and sys.argv[1]=='r':
    import scene,bl
    C=json.load(open(P)); co=sys.argv[2]; scene.build(co,1,{}); bl.render('/home/claude/w3d/out/cal.png',320,400,24,scene.camera('face'),True); sys.exit()
for co,h in T.items():
    for it in range(2):
        subprocess.run([sys.executable,__file__,'r',co],stdout=subprocess.DEVNULL,stderr=subprocess.DEVNULL); a=np.asarray(Image.open('/home/claude/w3d/out/cal.png').convert('RGB')).astype(float)/255; m=np.median(a[165:215,146:174].reshape(-1,3),0); t=l(hx(h)); k=np.clip(t/l(m),.4,2.5); C=json.load(open(P))
        for q in('plein','leger','biais','bretelle','ourlet','boucle'): C[co][q]=[round(float(x),5) for x in np.array(C[co][q])*(k if co!='noir' else k**.9)]
        json.dump(C,open(P,'w'),indent=1); print(co,it,'mesuré','#%02X%02X%02X'%tuple(int(round(x*255)) for x in m),'cible',h,'facteur',k.round(2))
