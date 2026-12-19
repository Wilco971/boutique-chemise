"""Assemble les rendus finaux : toutes les couleurs à partir des deux passes, fond #E7DFD5. m_teindre.py modele[,modele]"""
import sys,os,glob; sys.path.insert(0,'/home/claude/w3d/src'); os.environ['OPENCV_IO_ENABLE_OPENEXR']='1'
import numpy as np, cv2; from PIL import Image
import m_couleurs as mc
OUT='/home/claude/w3d/passes/'; FIN='/home/claude/w3d/final_m/'; BG=np.array([0xE7,0xDF,0xD5],np.float32)/255
l2s=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,1e-9,None)**(1/2.4)-.055)
lire=lambda f: cv2.imread(f,cv2.IMREAD_UNCHANGED)[...,[2,1,0,3]].astype(np.float32)
def composer(L):
    a=np.clip(L[...,3:],0,1); c=np.clip(L[...,:3]/np.maximum(a,1e-4),0,1); return (np.clip(l2s(c)*a+BG*(1-a),0,1)*255+.5).astype(np.uint8)
def faire(nom,coul=None):
    d=OUT+nom+'/'; os.makedirs(FIN+nom,exist_ok=True); cl=mc.CLAIRE[nom]; c0=np.array(mc.cycles('Black',nom)['plein'],np.float32); c1=np.array(mc.cycles(cl,nom)['plein'],np.float32); n=0
    for f in sorted(glob.glob(d+'0_*.exr')):
        v=os.path.basename(f)[2:-4]
        if not os.path.exists(d+f'1_{v}.exr'): continue
        A=lire(f); B=lire(d+f'1_{v}.exr'); H,W=A.shape[:2]; x0,x1,y0,y1=np.load(d+f'cadre_{v}.npy'); X=np.arange(W)[None]/W; Y=1-np.arange(H)[:,None]/H; m=np.clip(np.minimum.reduce([(X-x0)*np.ones((H,1)),(x1-X)*np.ones((H,1)),(Y-y0)*np.ones((1,W)),(y1-Y)*np.ones((1,W))])/.018,0,1).astype(np.float32)[...,None]; D=(B-A)*m; D[...,3]=0
        for k in mc.COLORIS[nom]:
            if coul and k not in coul: continue
            if k in mc.IMPRIMES:
                P=lire(d+f"a_{k.replace(' ','_')}_{v}.exr"); a=P[...,3:]; moy=(P[...,:3].sum((0,1))/np.maximum(a.sum(),1e-6)); c=np.where(a>.02,P[...,:3]/np.maximum(a,.02),moy)
            else: c=np.array(mc.cycles(k,nom)['plein'],np.float32)
            q=(c-c0)/(c1-c0); L=A.copy(); L[...,:3]+=D[...,:3]*q; im=Image.fromarray(composer(L)); im.save(FIN+f"{nom}/{k.lower().replace(' ','-')}_{v.replace('_','-')}.png"); n+=1
    print(nom,n,'images')
if __name__=='__main__':
    for m in sys.argv[1].split(','): faire(m)
