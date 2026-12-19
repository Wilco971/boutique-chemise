"""Textures de rendu : relief, zones, maille, satin, peau."""
import numpy as np, cv2, sys
sys.path.insert(0,'/home/claude/w3d/src'); import mh
TX='/home/claude/w3d/tex/'
s2l=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); l2s=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
def w16(p,a): cv2.imwrite(p,(np.clip(a,0,1)*65535+.5).astype(np.uint16))
def fabric():
    import features
    Z=np.load('/home/claude/w3d/out/feat.npz'); m=Z['mask']; h=features.dilate(Z['h'],m,30); w16(TX+'relief16.png',(h/2+.5)[::-1])
    M=np.dstack([features.dilate(Z[k],m,30) for k in('lisse','dark','sheer')]); cv2.imwrite(TX+'zones.png',(np.clip(M,0,1)*255+.5).astype(np.uint8)[::-1])   # BGR -> R=sheer G=dark B=lisse
def knit(n=8,px=64):
    S=n*px; y,x=np.mgrid[0:S,0:S].astype(np.float32); u=(x/px)%1; v=(y/px); h=np.zeros((S,S),np.float32)
    for k in(-1,0,1):
        for sg in(-1,1):
            vv=(v%1)-k; t=np.clip(vv,-.15,1.25); cx=.5+sg*(.07+.27*np.sin(np.clip((t+.15)/1.4,0,1)*np.pi*.62)); d=np.abs(u-cx); r=.205; hh=np.sqrt(np.clip(1-(d/r)**2,0,1))*(.72+.28*np.sin(np.clip((t+.15)/1.4,0,1)*np.pi)); hh*=(vv>-.15)&(vv<1.25); h=np.maximum(h,hh*(1-.10*k))
    h=cv2.GaussianBlur(np.tile(h,(3,3)),(0,0),2.2)[S:2*S,S:2*S]; w16(TX+'maille16.png',((h-h.min())/np.ptp(h))[::-1])
def satin(S=512):
    """satin élastique : flottés dans la longueur ; u = longueur, v = largeur ; 4 mm x 4 mm"""
    y,x=np.mgrid[0:S,0:S].astype(np.float32); ny=40; row=np.floor(y/S*ny); ph=(x/S*10+row*.375)%1; a=(.5+.5*np.cos(2*np.pi*(y/S*ny)+np.pi))**.7*(1-.55*np.exp(-((ph-.5)/.10)**2)); w16(TX+'satin16.png',cv2.GaussianBlur(np.tile(a,(3,3)),(0,0),1.6)[S:2*S,S:2*S])
    b=(.5+.5*np.cos(2*np.pi*(x/S*16+y/S*16)))*(.75+.25*np.cos(2*np.pi*(y/S*16))); w16(TX+'biais16.png',b)
def skin(tone=(206,160,134)):
    R=mh.ROOT+'textures/'; a=s2l(cv2.imread(R+'skin_young_caucasian_female.jpg')[...,::-1].astype(np.float32)/255); b=s2l(cv2.imread(R+'skin_young_african_female.jpg')[...,::-1].astype(np.float32)/255)
    ref=a[520:1000,560:1000].reshape(-1,3).mean(0); r=a/ref; rb=b/b[520:1000,560:1000].reshape(-1,3).mean(0); L=r.mean(2,keepdims=True); ch=r/np.maximum(L,1e-4)
    md=np.clip(L,.35,1.6)**.45*np.clip(ch,.6,1.6)**.28*np.clip(rb.mean(2,keepdims=True),.6,1.4)**.12; t=s2l(np.array(tone)/255.); out=np.clip(l2s(t*md),0,1); cv2.imwrite(TX+'peau.png',(out[...,::-1]*255+.5).astype(np.uint8))
if __name__=='__main__':
    q=sys.argv[1:] or ['fabric','knit','satin','skin']
    for f in q: globals()[f]()
    print('textures ok',q)
