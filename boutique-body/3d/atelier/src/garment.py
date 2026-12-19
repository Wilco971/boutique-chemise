"""Construction du body MT000459 : surface de base découpée, tissu tendu sur la silhouette."""
import sys,time; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.spatial import cKDTree
from scipy.interpolate import PchipInterpolator
from scipy.sparse.csgraph import connected_components
import cc, shape
M=shape.M
def tri_of_quads(V,F):
    d1=np.linalg.norm(V[F[:,0]]-V[F[:,2]],axis=1); d2=np.linalg.norm(V[F[:,1]]-V[F[:,3]],axis=1); k=d1<=d2
    return np.vstack([np.where(k[:,None],F[:,[0,1,2]],F[:,[0,1,3]]),np.where(k[:,None],F[:,[0,2,3]],F[:,[1,2,3]])])
def cut(T,f,n,eps):
    """coupe un maillage triangulé selon f=0, garde f>0. Renvoie triangles, (a,b,t) par sommet"""
    f=f.copy(); f[np.abs(f)<eps]=0.
    keep_all=(f[T]>=0).all(1)&(f[T]>0).any(1); mix=(f[T]>0).any(1)&(f[T]<0).any(1)
    out=[T[keep_all]]; cache={}; A=[];B=[];W=[]
    def ev(a,b):
        k=(a,b) if a<b else (b,a)
        if k not in cache:
            a0,b0=k; t=f[a0]/(f[a0]-f[b0]); cache[k]=n+len(A); A.append(a0);B.append(b0);W.append(t)
        return cache[k]
    ex=[]
    for tr in T[mix]:
        s=f[tr]
        poly=[]
        for i in range(3):
            a,b=tr[i],tr[(i+1)%3]; fa,fb=f[a],f[b]
            if fa>=0: poly.append(a)
            if (fa>0 and fb<0) or (fa<0 and fb>0): poly.append(ev(a,b))
        for i in range(1,len(poly)-1): ex.append((poly[0],poly[i],poly[i+1]))
    if ex: out.append(np.array(ex))
    T2=np.vstack(out); A=np.r_[np.arange(n),np.array(A,int)]; B=np.r_[np.arange(n),np.array(B,int)]; W=np.r_[np.zeros(n),np.array(W)]
    return T2,A,B,W
def compact(T,*arr):
    u,inv=np.unique(T,return_inverse=True); return inv.reshape(T.shape),[a[u] for a in arr]
def components(T,n):
    g=sp.csr_matrix((np.ones(len(T)*3),(T.reshape(-1),np.roll(T,-1,1).reshape(-1))),(n,n)); return connected_components(g,directed=False)[1]
def loops(T):
    """boucles de bord ordonnées"""
    E=np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]); k=np.sort(E,1); u,ix,c=np.unique(k,axis=0,return_index=True,return_counts=True)
    be=E[ix[c==1]]; nx={int(a):int(b) for a,b in be}; seen=set(); L=[]
    for a in list(nx):
        if a in seen: continue
        l=[a]; seen.add(a); b=nx[a]
        while b!=a and b in nx and b not in seen: l.append(b); seen.add(b); b=nx[b]
        L.append(np.array(l))
    return sorted(L,key=len,reverse=True)
def lap(T,n,V=None):
    """laplacien (uniforme si V absent, cotangente sinon) : L = D-A (symétrique)"""
    I,J,W=[],[],[]
    for i in range(3):
        a,b,c=T[:,i],T[:,(i+1)%3],T[:,(i+2)%3]
        if V is None: w=np.full(len(T),.5)
        else:
            u,v=V[a]-V[c],V[b]-V[c]; w=.5*np.einsum('ij,ij->i',u,v)/np.maximum(np.linalg.norm(np.cross(u,v),axis=1),1e-14); w=np.clip(w,1e-3,50)
        I+=[a,b]; J+=[b,a]; W+=[w,w]
    A=sp.csr_matrix((np.concatenate(W),(np.concatenate(I),np.concatenate(J))),(n,n)); return sp.diags(np.asarray(A.sum(1)).ravel())-A
def areas(T,V,n):
    a=.5*np.linalg.norm(np.cross(V[T[:,1]]-V[T[:,0]],V[T[:,2]]-V[T[:,0]]),axis=1); m=np.zeros(n)
    for i in range(3): np.add.at(m,T[:,i],a/3)
    return m
def build(level=3):
    t0=time.time(); V0=shape.rest(); VP,rig=shape.posed(V0); arm=np.load('/home/claude/w3d/out/arm.npy')
    F=M.F; c=V0[F].mean(1)
    # surface complète niveau 2 pour repères
    S2,F2=cc.subdiv(F,len(V0),2); P2=S2@V0; a2=S2@arm; used=np.zeros(len(P2),bool); used[F2.reshape(-1)]=True
    k=used&(np.abs(P2[:,0]-.12)<.004)&(P2[:,2]>.4)&(P2[:,2]<.7); zst=P2[k,2].max()
    k=used&(np.abs(P2[:,0])<.004)&(P2[:,2]>-.2)&(P2[:,2]<.1); zcr=P2[k,2].min(); L=zst-zcr; zt=lambda t: zst-t*L
    yc=-.02
    def surf(x,z,front):
        k=used&(np.abs(P2[:,0]-x)<.006)&(np.abs(P2[:,2]-z)<.006)&(a2<.75)&((P2[:,1]<yc) if front else (P2[:,1]>yc))
        if not k.any():
            q=np.where(used&(a2<.85)&((P2[:,1]<yc) if front else (P2[:,1]>yc)))[0]; d=np.hypot(P2[q,0]-x,P2[q,2]-z); q=q[np.argsort(d)[:6]]
            return P2[q].mean(0)
        return P2[k].mean(0)
    # points de contrôle du bord haut : (x, t, face?)
    FRONT=[(.0,.227),(.012,.2235),(.028,.208),(.053,.177),(.084,.137),(.108,.105),(.120,.086)]
    ARMF=[(.120,.086),(.1265,.132),(.136,.184),(.149,.243)]
    SIDE=.305
    ARMB=[(.152,.282),(.142,.236),(.131,.198)]
    BACK=[(.131,.198),(.118,.226),(.095,.262),(.065,.293),(.032,.311),(.0,.317)]
    def th(x,t,front):
        p=surf(x,zt(t),front); return np.arctan2(abs(x) if x else 0.,-(p[1]-yc)) if True else 0
    A=[(0. if x==0 else th(x,t,True),zt(t)) for x,t in FRONT]; B=[(th(x,t,True),zt(t)) for x,t in ARMF]+[(np.radians(96),zt(SIDE))]+[(th(x,t,False),zt(t)) for x,t in ARMB]
    C=[(np.pi if x==0 else th(x,t,False),zt(t)) for x,t in BACK]
    segs=[]
    for s in (A,B,C):
        s=np.array(s); o=np.argsort(s[:,0]); s=s[o]; s=s[np.r_[True,np.diff(s[:,0])>1e-4]]; segs.append(PchipInterpolator(s[:,0],s[:,1])); 
    th1,th2=A[-1][0],C[0][0]; print('L',round(L,4),'zst',round(zst,4),'zcr',round(zcr,4),'apex θ',np.degrees(th1).round(1),'coin dos θ',np.degrees(th2).round(1))
    def ztop(th):
        z=np.where(th<=th1,segs[0](np.clip(th,0,th1)),np.where(th<=th2,segs[1](np.clip(th,th1,th2)),segs[2](np.clip(th,th2,np.pi)))); return z
    # région large du vêtement
    reg=(c[:,2]<zst+.02)&(c[:,2]>zt(1.30)-.09)&(arm[F].min(1)<.97)&(np.abs(c[:,0])<.30)
    FR=F[reg]; S,F3=cc.subdiv(FR,len(V0),level); R=S@V0; P=S@VP; aw=S@arm; n=len(R)
    T=tri_of_quads(P,F3)
    th_=np.arctan2(np.abs(R[:,0]),-(R[:,1]-yc)); ft=ztop(th_)-R[:,2]
    # ourlets : plan perpendiculaire à l'axe de la cuisse
    J=lambda a:V0[M.meta['joints'][a]].mean(0); fh=np.full(n,1.)
    for s,kx in(('L',1),('R',-1)):
        h,kn=J(f'upperleg01.{s}____head'),J(f'lowerleg01.{s}____head'); ax=(h-kn)/np.linalg.norm(h-kn); q=h+(kn-h)*((h[2]-zt(1.30))/(h[2]-kn[2])); side=(R[:,0]*kx>0)
        fh[side]=((R-q)@ax)[side]
    # lissage du tracé sur la surface (hors angles d'attache des bretelles)
    Ad=sp.csr_matrix((np.ones(len(F3)*4),(F3.reshape(-1),np.roll(F3,-1,1).reshape(-1))),(n,n)); Ad=((Ad+Ad.T)>0).astype(float); dg=np.maximum(np.asarray(Ad.sum(1)).ravel(),1)
    wm=np.ones(n)
    for a0,z0 in ((th1,float(segs[0](th1))),(th2,float(segs[2](th2)))):
        wm*=1-np.exp(-((th_-a0)*.13/.022)**2-((R[:,2]-z0)/.022)**2)
    bas=np.clip((R[:,2]-zt(.185))/(zt(.115)-zt(.185)),0,1); bas=bas*bas*(3-2*bas)   # 0 à l'emmanchure, 1 à l'attache de bretelle
    ft=np.minimum(ft,(.60+.55*bas-aw)*.075)   # le bras n'appartient jamais au vêtement
    for _ in range(60): ft=ft+wm*.8*((Ad@ft)/dg-ft)
    ft=np.minimum(ft,(.66+.55*bas-aw)*.075)
    for _ in range(8): ft=ft+wm*.8*((Ad@ft)/dg-ft)
    f=np.minimum(ft*.8,fh)
    f[aw>.999]=-1
    T2,a,b,w=cut(T,f,n,2.5e-4); at=lambda X:(X[a]*(1-w)[:,None]+X[b]*w[:,None]) if X.ndim>1 else X[a]*(1-w)+X[b]*w
    R2,PP,f2,ft2,fh2,thh=at(R),at(P),at(f),at(ft),at(fh),at(th_); Nb=cc.vnormals(P,F3); NN=at(Nb); NN/=np.linalg.norm(NN,axis=1,keepdims=True)
    T2,(R2,PP,ft2,fh2,thh,NN)=compact(T2,R2,PP,ft2,fh2,thh,NN); lab=components(T2,len(R2)); i0=np.argmin(np.linalg.norm(R2-np.array([0,-.13,.2]),axis=1)); keep=lab==lab[i0]
    T2=T2[keep[T2[:,0]]]; T2,(R2,PP,ft2,fh2,thh,NN)=compact(T2,R2,PP,ft2,fh2,thh,NN)
    LP=loops(T2); print('body: sommets',len(R2),'triangles',len(T2),'boucles',[len(l) for l in LP][:8],round(time.time()-t0,1),'s')
    return dict(R=R2,P=PP,N=NN,T=T2,ft=ft2,fh=fh2,th=thh,loops=LP,zst=zst,zcr=zcr,L=L,bodyP=P,bodyF=F3,bodyN=Nb,bodyR=R,V0=V0,VP=VP,rig=rig,arm3=aw,thc=(th1,th2),yc=yc)
if __name__=='__main__':
    import pickle
    G=build(); pickle.dump({k:v for k,v in G.items() if k!='rig'},open('/home/claude/w3d/out/g0.pkl','wb'))
    import bl,bpy
    bl.reset(); bl.world((.8,.8,.8),.3); bl.area((-2.2,-2.6,2.0),(0,0,.1),1.4,130); bl.area((3,-2,1),(0,0,0),3,18); bl.area((0,3,1.5),(0,0,0),2.5,70)
    o=bl.mesh('b',G['VP'],M.F,mat=bl.clay('sk',(.55,.33,.22),.5)); o.modifiers.new('s','SUBSURF').render_levels=2
    g=bl.mesh('g',G['P']+G['N']*.0012,G['T'],mat=bl.clay('fb',(.10,.045,.035),.6))
    print(bl.views('/home/claude/w3d/out/g0',.13,.95,520,820,10,('front','side','back','q')))
