"""Atelier multi-modèles : corps de base, tracés posés sur la peau, découpe par lignes de bord."""
import sys,os,pickle,time; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, scipy.sparse as sp
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline,PchipInterpolator
from scipy.ndimage import gaussian_filter1d
from scipy.sparse.csgraph import connected_components
import bpy,cc,shape,garment
from mathutils.bvhtree import BVHTree
M=shape.M; CACHE='/home/claude/w3d/out/m_base.pkl'
unit=lambda v: v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
class Base:
    """corps au niveau 3 (repos R, pose P), repères de hauteur t (0 = épaule, 1 = entrejambe) et lancers de rayons"""
    def __init__(s,level=3):
        if os.path.exists(CACHE): s.__dict__.update(pickle.load(open(CACHE,'rb')))
        else:
            V0=shape.rest(); VP,rig=shape.posed(V0); arm=np.load('/home/claude/w3d/out/arm.npy'); F=M.F; c=V0[F].mean(1)
            S2,F2=cc.subdiv(F,len(V0),2); P2=S2@V0; used=np.zeros(len(P2),bool); used[F2.reshape(-1)]=True
            k=used&(np.abs(P2[:,0]-.12)<.004)&(P2[:,2]>.4)&(P2[:,2]<.7); zst=P2[k,2].max(); k=used&(np.abs(P2[:,0])<.004)&(P2[:,2]>-.2)&(P2[:,2]<.1); zcr=P2[k,2].min(); L=zst-zcr
            reg=(c[:,2]<zst+.075)&(c[:,2]>zst-1.62*L)&(arm[F].min(1)<.97)&(np.abs(c[:,0])<.30)
            S,F3=cc.subdiv(F[reg],len(V0),level); R=S@V0; P=S@VP; aw=S@arm; T=garment.tri_of_quads(P,F3); n=len(R)
            Ad=sp.csr_matrix((np.ones(len(F3)*4),(F3.reshape(-1),np.roll(F3,-1,1).reshape(-1))),(n,n)); Ad=((Ad+Ad.T)>0).astype(float).tocsr()
            J=lambda a:V0[M.meta['joints'][a]].mean(0); leg={}
            for nm,sd in(('L',1),('R',-1)):
                h,kn=J(f'upperleg01.{nm}____head'),J(f'lowerleg01.{nm}____head'); ax=(kn-h)/np.linalg.norm(kn-h); inn=np.array([-sd,0,0.]); inn-=inn@ax*ax; inn/=np.linalg.norm(inn); bk=np.cross(ax,inn); bk*=np.sign(bk[1]); leg[sd]=(h,kn,ax,inn,bk)
            s.__dict__.update(V0=V0,VP=VP,arm=arm,R=R,P=P,aw=aw,F3=F3,T=T,Ad=Ad,zst=zst,zcr=zcr,L=L,yc=-.02,leg=leg,Nb=cc.vnormals(P,F3),Nr=cc.vnormals(R,F3))
            pickle.dump(s.__dict__,open(CACHE,'wb'))
        tor=s.aw[s.T].max(1)<.60; c=s.R[s.T].mean(1); s.tri_t=s.T[tor]; s.bvh=BVHTree.FromPolygons(s.R.tolist(),s.tri_t.tolist()); s.bvh0=s.bvh; s.tri_t0=s.tri_t; hau=(s.zst-c[:,2])/s.L; lg=s.aw[s.T].max(1)<np.where(hau<.16,.92,.60); s.tri_l=s.T[lg]; s.bvhl=BVHTree.FromPolygons(s.R.tolist(),s.tri_l.tolist()); s.bv={sd:BVHTree.FromPolygons(s.R.tolist(),s.T[(c[:,0]*sd>-.0005)&(s.aw[s.T].max(1)<.1)].tolist()) for sd in(1,-1)}
        s.used=np.zeros(len(s.R),bool); s.used[s.T.reshape(-1)]=True
    def large(s,oui=True):
        '''épaule comprise : nécessaire aux hauts à larges bretelles prises dans le corsage'''
        s.bvh,s.tri_t=(s.bvhl,s.tri_l) if oui else (s.bvh0,s.tri_t0)
    def zt(s,t): return s.zst-t*s.L
    def _h(s,b,o,d):
        h=b.ray_cast(tuple(o),tuple(d))
        if h[0] is None: raise ValueError(f'rayon sans contact {np.round(o,3)} {np.round(d,2)}')
        return np.array(h[0])
    def pt(s,q,sd=1):
        """point de contrôle -> position sur la peau (côté sd). ('av',x,t) face, ('ar',x,t) dos, ('cy',angle,t) autour du buste, ('jb',phi,t) autour de la cuisse (0 intérieur, 90 arrière, 180 extérieur, -90 avant)"""
        k,a,t=q[:3]; z=s.zt(t)
        if k=='av': p=s._h(s.bvh,(a,-1,z),(0,1,0))
        elif k=='ar': p=s._h(s.bvh,(a,1,z),(0,-1,0))
        elif k=='cy': th=np.radians(a); d=np.array([np.sin(th),-np.cos(th),0]); p=s._h(s.bvh,np.array([0,s.yc,z])+d*.8,-d)
        elif k=='jb':
            h,kn,ax,inn,bk=s.leg[1]; c=h+(kn-h)*((h[2]-z)/(h[2]-kn[2])); f=np.radians(a); d=inn*np.cos(f)+bk*np.sin(f); p=s._h(s.bv[1],c+d*.45,-d)
        elif k=='ep': p=s._h(s.bvh,(a,t,1.),(0,0,-1))     # dessus de l'épaule : (x, y)
        elif k=='en': p=s.entre(a,t)     # entrejambe : (profondeur y, distance au milieu le long de la peau)
        p=p.copy(); p[0]*=sd; return p
    def entre(s,y0,w):
        '''point situé à la distance w du milieu, mesurée sur la peau dans le plan y = y0, sous l'entrejambe'''
        R,T=s.R,s.tri_t; a=R[T]; m=(np.abs(a[:,:,0]).max(1)<.09)&(a[:,:,2].min(1)>s.zt(1.16))&(a[:,:,2].max(1)<s.zt(.80))&((a[:,:,1].min(1)-y0)*(a[:,:,1].max(1)-y0)<0); seg=[]
        for t in a[m]:
            q=[]
            for i in range(3):
                u,v=t[i],t[(i+1)%3]
                if (u[1]-y0)*(v[1]-y0)<0: q.append(u+(v-u)*(y0-u[1])/(v[1]-u[1]))
            if len(q)==2: seg.append(q)
        Z=np.array(seg); p=s._h(s.bvh,(0.,y0,-1),(0,0,1)); reste=list(range(len(Z))); d=0.; cur=p
        # marche vers x > 0
        k=np.argmin([min(np.linalg.norm(Z[i][0]-p),np.linalg.norm(Z[i][1]-p)) for i in reste]); i=reste.pop(k); e=Z[i]; nx=e[0] if e[0][0]>e[1][0] else e[1]
        while d<w:
            pas=np.linalg.norm(nx-cur)
            if d+pas>=w: return cur+(nx-cur)*(w-d)/max(pas,1e-9)
            d+=pas; cur=nx; D=[min(np.linalg.norm(Z[i][0]-cur),np.linalg.norm(Z[i][1]-cur)) for i in reste]; k=int(np.argmin(D))
            if D[k]>1e-5: return cur
            e=Z[reste.pop(k)]; nx=e[1] if np.linalg.norm(e[0]-cur)<np.linalg.norm(e[1]-cur) else e[0]
        return cur
    def proj(s,Q):
        o=np.zeros_like(Q); n=np.zeros_like(Q)
        for i,p in enumerate(Q): h=s.bvh.find_nearest(tuple(p)); o[i]=h[0]; n[i]=h[1]
        return o,n
    def ligne(s,pts,coins=(),ferme=True,pas=.001,lis=.003):
        """courbe lisse posée sur la peau par des points ; coins : indices à angle vif"""
        n=len(pts); C=[]; coins=sorted(coins); K=[]
        if ferme and coins: pts=np.roll(pts,-coins[0],0); dec=[(c-coins[0])%n for c in coins]; pts=np.vstack([pts,pts[:1]]); bornes=dec+[n]
        elif ferme: bornes=None
        else: bornes=[0]+[c for c in coins]+[n-1]
        def spl(P,per=False):
            if per: P=np.vstack([P,P[:1]])
            d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1)**.75)]
            cs=CubicSpline(d,P,bc_type='periodic' if per else 'natural'); q=cs(np.linspace(0,d[-1],60*len(P))); dd=np.r_[0,np.cumsum(np.linalg.norm(np.diff(q,axis=0),axis=1))]; m=max(int(dd[-1]/pas),8); u=np.linspace(0,dd[-1],m+1); return np.column_stack([np.interp(u,dd,q[:,j]) for j in range(3)])
        if bornes is None:
            Q=spl(pts,True)[:-1]
            for _ in range(2): Q,_n=s.proj(Q); Q=gaussian_filter1d(Q,lis/pas,axis=0,mode='wrap')
            Q,_n=s.proj(Q); return Q,[]
        for a,b in zip(bornes[:-1],bornes[1:]):
            q=spl(pts[a:b+1])
            for _ in range(2):
                q,_n=s.proj(q); e=np.vstack([2*q[0]-q[1:][::-1],q,2*q[-1]-q[:-1][::-1]]); m=len(q); r=gaussian_filter1d(e,lis/pas,axis=0)[m-1:2*m-1]; r[0],r[-1]=q[0],q[-1]; q=r
            q,_n=s.proj(q); K.append(len(C)); C+=list(q[:-1])
        if not ferme: C.append(q[-1])
        return np.array(C),K
    def champ(s,C,ref,ferme=True,bande=.030,coins=()):
        """distance signée au tracé C le long de la peau ; >0 du côté du point ref ; signe propagé au loin"""
        t=np.roll(C,-1,0)-np.roll(C,1,0); t=unit(t); _,n=s.proj(C); b=np.cross(t,n)
        for k in coins: b[k]=unit(b[k-2])+unit(b[(k+2)%len(b)])
        b=unit(b); i0=np.argmin(np.linalg.norm(C-ref[0],axis=1)); b*=np.sign((np.asarray(ref[1])-C[i0])@b[i0])
        d,i=cKDTree(C).query(s.R); sg=np.sign(np.einsum('ij,ij->i',s.R-C[i],b[i])); sg[sg==0]=1; near=(d<bande)&s.used; f=np.where(near,sg*d,0.)
        far=np.where(s.used&~near)[0]; sub=s.Ad[far][:,far]; nc,lab=connected_components(sub,directed=False); nb=s.Ad[far]@np.where(near,sg,0.); vote=np.zeros(nc); np.add.at(vote,lab,nb); f[far]=np.where(vote[lab]>=0,bande,-bande); return f
_B=None
def base():
    global _B
    if _B is None: _B=Base()
    return _B
# ---------- champ du haut du héros, réutilisé tel quel
def haut_heros(B):
    """bord haut identique au héros validé (décolleté, emmanchures, dos)"""
    G0=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); l=G0['loops'][0]; C=G0['R'][l]; return C
def decoupe(B,f,P=None,N=None,eps=2.5e-4,graine=(0,-.13,.2)):
    """découpe f>0 dans le corps ; renvoie le dictionnaire de vêtement attendu par la suite"""
    R=B.R; P=B.P if P is None else P; n=len(R); N=B.Nb if N is None else N; f=f.copy(); f[~B.used]=-1
    T2,a,b,w=garment.cut(B.T,f,n,eps); at=lambda X:(X[a]*(1-w)[:,None]+X[b]*w[:,None]) if X.ndim>1 else X[a]*(1-w)+X[b]*w
    th=np.arctan2(np.abs(R[:,0]),-(R[:,1]-B.yc)); o=np.where(w>0,-1,a)   # sommet d'origine, -1 sur les bords coupés
    R2,PP,f2,th2,NN=at(R),at(P),at(f),at(th),at(N); NN=unit(NN); T2,(R2,PP,f2,th2,NN,o)=garment.compact(T2,R2,PP,f2,th2,NN,o); lab=garment.components(T2,len(R2)); i0=np.argmin(np.linalg.norm(R2-np.array(graine),axis=1)); keep=lab==lab[i0]
    T2=T2[keep[T2[:,0]]]; T2,(R2,PP,f2,th2,NN,o)=garment.compact(T2,R2,PP,f2,th2,NN,o); LP=garment.loops(T2)
    return dict(R=R2,P=PP,N=NN,T=T2,ft=f2,th=th2,loops=LP,orig=o,zst=B.zst,zcr=B.zcr,L=B.L,yc=B.yc,V0=B.V0,VP=B.VP,arm3=B.aw)
