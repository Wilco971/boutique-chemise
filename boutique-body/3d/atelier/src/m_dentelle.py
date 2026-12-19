"""Dessine la dentelle (bande répétable de 96 x 60 mm) et le filet gainant : opacité et relief."""
import numpy as np, cv2
TX='/home/claude/w3d/tex/'; W,H=1536,960; K=W/96.   # pixels par millimètre
r=np.random.default_rng(7)
op=np.zeros((H,W),np.float32); hm=np.zeros((H,W),np.float32); F=4
def tr(a,pts,ep,v=1.,ferme=False):
    """trait lissé, répété horizontalement"""
    p=np.asarray(pts,float)*K
    for d in(-W,0,W): q=np.round((p+[d,0])*16).astype(np.int32); cv2.polylines(a,[q.reshape(-1,1,2)],ferme,float(v),max(int(round(ep*K)),1),cv2.LINE_AA,4)
def plein(a,pts,v):
    p=np.asarray(pts,float)*K
    for d in(-W,0,W): cv2.fillPoly(a,[np.round((p+[d,0])*16).astype(np.int32).reshape(-1,1,2)],float(v),cv2.LINE_AA,4)
# fond de tulle : alvéoles de 2 mm
a=2.0; dx=a*np.sqrt(3)/2*2; nx=int(round(96/dx)); dx=96/nx; dy=a*1.5; tul=np.zeros((H,W),np.float32)
for j in range(-1,int(60/dy)+2):
    for i in range(-1,nx+1):
        cx=i*dx+(j%2)*dx/2; cy=j*dy; h=[(cx+dx/2*np.sin(k*np.pi/3)*1.1547,cy+a*np.cos(k*np.pi/3)) for k in range(6)]; tr(tul,h,.20,1.,True)
op=np.maximum(op,tul); hm=np.maximum(hm,tul*.35)
corps=np.zeros((H,W),np.float32); cord=np.zeros((H,W),np.float32); ner=np.zeros((H,W),np.float32)
def petale(cx,cy,ang,L,l,n=26):
    s=np.linspace(0,1,n); w=l*np.sin(np.pi*np.clip(s,0,1)**1.35)**.52; up=np.column_stack([s*L,w]); dn=np.column_stack([s[::-1]*L,-w[::-1]]); p=np.vstack([up,dn]); c,d=np.cos(ang),np.sin(ang); return np.column_stack([cx+p[:,0]*c-p[:,1]*d,cy+p[:,0]*d+p[:,1]*c])
def fleur(cx,cy,R,n,ph=0.):
    for k in range(n): q=petale(cx,cy,ph+k*2*np.pi/n,R,R*.36); plein(corps,q,1.); tr(cord,q,.55,1.,True); g=ph+k*2*np.pi/n; tr(ner,[(cx+R*.22*np.cos(g),cy+R*.22*np.sin(g)),(cx+R*.78*np.cos(g),cy+R*.78*np.sin(g))],.32)
    t=np.linspace(0,2*np.pi,30); plein(cord,np.column_stack([cx+R*.17*np.cos(t),cy+R*.17*np.sin(t)]),1.)
def foliole(cx,cy,ang,L,l,n=26):
    s=np.linspace(0,1,n); w=l*np.sin(np.pi*s**.80)**.85; p=np.vstack([np.column_stack([s*L,w]),np.column_stack([s[::-1]*L,-w[::-1]])]); c,d=np.cos(ang),np.sin(ang); return np.column_stack([cx+p[:,0]*c-p[:,1]*d,cy+p[:,0]*d+p[:,1]*c])
def feuille(cx,cy,ang,L): q=foliole(cx,cy,ang,L,L*.24); plein(corps,q,1.); tr(cord,q,.45,1.,True); tr(ner,[(cx,cy),(cx+L*.9*np.cos(ang),cy+L*.9*np.sin(ang))],.30)
# y = 0 en haut de la bande, 60 en bas (feston)
for cx,cy,R,n,p in((20,27,14.5,6,.2),(68,33,14.5,6,.75),(44,13,8.2,5,.3),(92,13,8.2,5,.9),(44,46,8.0,5,1.2),(92,49,7.0,5,.1)): fleur(cx,cy,R,n,p)
for cx,cy,g,L in((34,30,.35,12),(34,24,-.5,11),(54,31,2.75,11),(81,28,-.5,11),(82,37,.45,10),(6,30,2.9,11),(6,22,3.6,10),(30,42,1.0,9),(12,44,2.1,9),(57,17,-2.6,8),(80,17,-.6,8),(60,47,2.3,8),(76,48,.9,8)): feuille(cx,cy,g,L)
for p in([(0,40),(12,41),(26,44),(40,40),(52,43),(66,50),(80,47),(96,40)],[(0,8),(14,10),(30,6),(48,4),(62,10),(78,9),(96,8)]):
    from scipy.interpolate import CubicSpline
    p=np.array(p,float); cs=CubicSpline(p[:,0],p[:,1],bc_type='periodic'); x=np.linspace(0,96,200); tr(cord,np.column_stack([x,cs(x)]),.55)
# remplissage des pétales : fils serrés
y,x=np.mgrid[0:H,0:W].astype(np.float32); fil=.5+.5*np.cos(2*np.pi*(x*.5+y)/K/.55); trame=.5+.5*np.cos(2*np.pi*(x-y*.35)/K/.9)
cor=cv2.GaussianBlur(cord,(0,0),1.2); cps=cv2.GaussianBlur(corps,(0,0),1.); op=np.maximum.reduce([op,cps*(.80+.20*fil),np.clip(cor*1.3,0,1),ner]); hm=np.maximum.reduce([hm,cps*(.45+.12*fil+.06*trame),cor*.95,cv2.GaussianBlur(ner,(0,0),1.)*.75])
# feston du bas et picots ; lisière droite du haut
xs=np.linspace(0,96,800); fe=56.6+2.3*np.abs(np.sin(np.pi*xs/12.))**.8; lim=np.interp(np.arange(W)/K,xs,fe)*K; hors=np.clip((lim[None]-np.arange(H)[:,None])/2+.5,0,1); op*=hors; hm*=hors; b=np.zeros((H,W),np.float32); tr(b,np.column_stack([xs,fe-.45]),.95)
for i in range(64): cx=96*(i+.5)/64; cy=np.interp(cx,xs,fe)+.15; t=np.linspace(0,2*np.pi,12); tr(b,np.column_stack([cx+.42*np.cos(t),cy+.42*np.sin(t)]),.30,1.,True)
tr(b,[(0,1.0),(96,1.0)],1.6); tr(b,[(0,3.0),(96,3.0)],.5); b=cv2.GaussianBlur(b,(0,0),1.); op=np.maximum(op,np.clip(b*1.2,0,1)); hm=np.maximum(hm,b*.8)
op=np.clip(cv2.GaussianBlur(op,(0,0),.7),0,1); hm=np.clip(cv2.GaussianBlur(np.hstack([hm,hm,hm]),(0,0),1.4)[:,W:2*W],0,1)
cv2.imwrite(TX+'dentelle_op.png',(op*255+.5).astype(np.uint8)); cv2.imwrite(TX+'dentelle16.png',(hm*65535+.5).astype(np.uint16)); print('dentelle : part pleine',op.mean().round(2))
# filet gainant : mailles hexagonales, tuile de 8 x 7 alvéoles (8,0 x 6,93 mm)
S=512; n=8; a2=S/n; y,x=np.mgrid[0:S,0:S].astype(np.float32); d=np.full((S,S),1e9,np.float32); d2=d.copy(); ry=S/8
for j in range(-1,10):
    for i in range(-1,n+2): q=((x-(i+(j%2)*.5)*a2)**2+((y-j*ry)*.98)**2); m=q<d; d2=np.where(m,d,np.minimum(d2,q)); d=np.minimum(d,q)
e=(np.sqrt(d2)-np.sqrt(d))/a2; h=1-np.clip(e/.42,0,1)**1.6; cv2.imwrite(TX+'filet16.png',(cv2.GaussianBlur(np.tile(h,(3,3)),(0,0),1.6)[S:2*S,S:2*S]*65535+.5).astype(np.uint16))
