"""Fermetures et garnitures : patte à agrafes, fermeture à glissière, dentelle de bas de jambe, galons cousus."""
import sys; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
import trims as tr, m_base as mb
from trims import Surf,band,grid_mesh,merge,tube,ribbon,stitches,unit,tang,resample,smooth
MM=.001
class Devant:
    """repère du milieu devant posé sur l'étoffe : (x, hauteur t) -> point et normale"""
    def __init__(s,G,S): s.S=S; s.z=lambda t:G['zst']-t*G['L']; s.G=G
    def p(s,x,z):
        x=np.atleast_1d(x).astype(float); z=np.broadcast_to(np.atleast_1d(z),x.shape); o=[]
        for a,b in zip(x,z):
            h=s.S.b.ray_cast((a,-1.,b),(0,1,0)); o.append(np.array(h[0]) if h[0] is not None and h[0][1]<-.05 else np.full(3,np.nan))
        o=np.array(o); ok=~np.isnan(o[:,0]); o[~ok]=o[ok][0] if ok.any() else 0; return s.S.near(o)
def nappe(D,xs,hs,zs,lis=.004):
    """patte plate posée sur l'étoffe : profil de hauteur hs le long de x, le long des hauteurs zs"""
    A=[]; N=[]
    for z in zs: q,n=D.p(np.asarray(xs),z); A.append(q); N.append(n)
    A=np.array(A); N=np.array(N); st=abs(zs[1]-zs[0]); A=gaussian_filter1d(A,lis/st,axis=0,mode='nearest'); N=unit(gaussian_filter1d(N,lis/st,axis=0,mode='nearest')); return A+N*np.asarray(hs)[None,:,None],A,N
def tige(P,r,m=6): return tube(np.asarray(P),r,False,m,(.3,.2,.9))
def agrafes(G,S,bs,step,web,sp,info):
    """patte agrafée : rabat bordé d'agrafes sur une patte à colonnes d'œillets"""
    D=Devant(G,S); pat=[]; met=[]; sts=[]
    for seg in sp['agrafes']:
        t0,t1=seg['t']; n=seg['n']; cx=seg.get('cx',0.); z0,z1=D.z(t0),D.z(t1); zs=np.linspace(z0,z1,max(int((z0-z1)/(.006 if web else .003)),8))
        xr=cx+np.array([-.0026,-.0024,0.,.0060,.0125,.0132,.0139,.0200,.0262,.0268,.0274,.0276]); hr=np.array([.0002,.0008,.00085,.00085,.00085,.00072,.00085,.00085,.00085,.00085,.0004,-.0003]); V,_,_=nappe(D,xr,hr,zs); pat.append(grid_mesh(V[:,::-1]))
        xl=cx+np.array([-.0206,-.0204,-.0198,-.0150,-.0090,-.0050,-.0024,-.0014,-.0011,-.0012]); hl=np.array([-.0003,.0005,.00095,.0011,.0012,.0014,.0017,.0016,.0012,.0007]); V,_,_=nappe(D,xl,hl,zs); pat.append(grid_mesh(V[:,::-1]))
        if not web:
            for x,h in((-.0188,.00112),(-.0055,.00150),(.0110,.00094),(.0122,.00094),(.0154,.00094),(.0250,.00094)):
                q,nn=D.p(np.full(len(zs),cx+x),zs); q=gaussian_filter1d(q,1.4,axis=0,mode='nearest'); sts.append((q+nn*h,nn))
        for z in np.linspace(z0,z1,n+2)[1:-1]:
            c,nn=D.p(np.array([cx-.0016]),z); nn=nn[0]; a=unit(np.array([1.,0,0])-nn[0]*nn); b=np.cross(nn,a); c=c[0]; f=lambda L,h:np.array([c+a*u+b*v+nn*h for u,v in L])
            met.append(tige(f([(-.0030,-.0011),(.0012,-.0011),(.0021,-.0007),(.0024,0),(.0021,.0007),(.0012,.0011),(-.0030,.0011)],.00215),.00042,5 if web else 8))
            for x in(.0094,.0192):
                c2,n2=D.p(np.array([cx+x]),z); n2=n2[0]; a2=unit(np.array([1.,0,0])-n2[0]*n2); b2=np.cross(n2,a2); c2=c2[0]; th=np.linspace(np.pi/2,3*np.pi/2,5 if web else 11); U=[(.0024,.0018)]+[(.0018*np.cos(k)-.0004,.0018*np.sin(k)) for k in th]+[(.0024,-.0018)]; met.append(tige(np.array([c2+a2*u+b2*v+n2*(.00125+(.0005 if u<.001 else 0.)) for u,v in U]),.00040,5 if web else 8))
    o=dict(patte_agrafes=merge(pat),agrafes=merge(met)); 
    if sts: o['piqures']=merge([stitches(q,m,L=.0026,gap=.0010) for q,m in sts])
    return o
def boite(c,a,b,n,w,l,h,ch=.25):
    """petit bloc chanfreiné : centre c, axes a (largeur w), b (longueur l), n (hauteur h)"""
    k=1-ch; P=[(-w/2,-l/2,0),(w/2,-l/2,0),(w/2,l/2,0),(-w/2,l/2,0),(-w/2*k,-l/2*k,h),(w/2*k,-l/2*k,h),(w/2*k,l/2*k,h),(-w/2*k,l/2*k,h)]; V=np.array([c+a*x+b*y+n*z for x,y,z in P]); F=np.array([(0,1,5,4),(1,2,6,5),(2,3,7,6),(3,0,4,7),(4,5,6,7)]); return V,F,np.tile(np.array([[0,0],[1,0],[1,1],[0,1]])*.001,(5,1,1))
def zip_(G,S,bs,step,web,sp,info):
    """fermeture à glissière : rubans, dents, curseur et tirette"""
    D=Devant(G,S); t0,t1=sp['zip']; z0,z1=D.z(t0),D.z(t1); zs=np.linspace(z0,z1,max(int((z0-z1)/(.006 if web else .003)),8)); ru=[]; de=[]; sts=[]
    for sg in(1,-1):
        x=sg*np.array([.0020,.0024,.0030,.0062,.0104,.0110,.0113]); h=np.array([.0006,.0014,.0016,.0012,.0010,.0006,-.0003]); V,_,_=nappe(D,x,h,zs); ru.append(grid_mesh(V[:,::-1] if sg>0 else V))
        if not web: q,nn=D.p(np.full(len(zs),sg*.0096),zs); q=gaussian_filter1d(q,1.4,axis=0,mode='nearest'); sts.append((q+nn*.0011,nn))
    x=np.array([-.0021,-.001,0,.001,.0021]); V,A,N=nappe(D,x,np.full(5,.0004),zs); ru.append(grid_mesh(V[:,::-1])); L=abs(z1-z0); n=int(L/.0019); zz=np.linspace(z0-.004,z1+.003,n); C,Nn=D.p(np.zeros(n),zz); C=gaussian_filter1d(C,3,axis=0,mode='nearest'); Nn=unit(gaussian_filter1d(Nn,3,axis=0,mode='nearest')); T=unit(np.gradient(C,axis=0))
    for i in range(n): sg=1 if i%2 else -1; a=unit(np.cross(Nn[i],T[i])); de.append(boite(C[i]+a*sg*.00075+Nn[i]*.0005,a,T[i],Nn[i],.0030,.0013,.0011))
    # curseur et tirette, en haut de la glissière
    k=int(n*.035)+2; c,nn,t=C[k],Nn[k],T[k]; a=unit(np.cross(nn,t)); met=[boite(c+nn*.0012,a,t,nn,.0078,.0098,.0024,.22),boite(c+nn*.0034,a,t,nn,.0026,.0060,.0016,.3)]; an=np.linspace(0,2*np.pi,12 if web else 26,endpoint=False); r0=c+t*.0052+nn*.0042; met.append(tube(np.array([r0+a*.0022*np.cos(q)+t*.0030*np.sin(q) for q in an]),.00055,True,6 if web else 10,nn))
    y=np.linspace(0,1,9 if web else 22); w=.0036*np.sqrt(np.clip(np.sin(np.pi*np.clip(y*.93+.05,0,1)),0,1))*(.72+.5*y); P=[]
    for v_,w_ in zip(y,w): q,m=S.near((c+t*(.0078+v_*.0225)+nn*.001)[None]); P.append([q[0]+a*(w_*s_)+m[0]*(.0022+.0010*(1-s_*s_)) for s_ in np.linspace(-1,1,5 if web else 9)]+[q[0]+a*(w_*s_)+m[0]*.0014 for s_ in np.linspace(1,-1,3)])
    P=np.array(P); met.append(grid_mesh(np.concatenate([P,P[:,:1]],1))); o=dict(ruban_zip=merge(ru),dents=merge(de),curseur=merge(met))
    if sts: o['piqures']=merge([stitches(q,m) for q,m in sts])
    return o
def bas(G):
    '''distance au bas de jambe, mesurée au repos le long de la cuisse ; 9 au-dessus de l'entrejambe'''
    import m_modeles as mm; B=mb.base(); t=mm.MODELES[G['nom']]['ourlet']; R=G['R']; d=np.full(len(R),9.)
    for sd in(1,-1): h,kn,ax,inn,bk=B.leg[sd]; q=h+(kn-h)*((h[2]-B.zt(t))/(h[2]-kn[2])); s=R[:,0]*sd>0; d[s]=((R-q)@(-ax))[s]
    return np.where(R[:,2]<G['zcr']+.01,np.maximum(d,0),9.)
def contour_jambe(G,d,sd):
    """ligne du tissu à la distance d du bas de jambe, côté sd, fermée et ordonnée"""
    T,X,R,f=G['T'],G['X'],G['R'],bas(G); h,kn,ax,inn,bk=mb.base().leg[sd]; m=(R[T][:,:,0].mean(1)*sd>0)&(R[T][:,:,2].max(1)<G['zcr']+.01); P=[]
    for t in T[m]:
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if (f[a]-d)*(f[b]-d)<0: w=(d-f[a])/(f[b]-f[a]); P.append(np.r_[X[a]*(1-w)+X[b]*w,R[a]*(1-w)+R[b]*w])
    P=np.array(P); q=P[:,3:]-h; q=q-(q@ax)[:,None]*ax; ph=np.arctan2(q@bk,q@inn); o=np.argsort(ph); return P[o,:3]
def zone_dentelle(G,H):
    """triangles du bas de jambe remplacés par la dentelle ; UV : tours entiers du motif, hauteur 0 à 1"""
    T,R=G['T'],G['R']; f=ft=bas(G); B=mb.base(); haut=(ft[T]>H+.0005).any(1); den=(ft[T]<H+.0035).all(1); U=np.zeros((den.sum(),3,2)); Td=T[den]; n=G.get('rep_dentelle',5)
    for sd in(1,-1):
        k=R[Td][:,:,0].mean(1)*sd>0; h,kn,ax,inn,bk=B.leg[sd]; q=R[Td[k]]-h; q=q-(q@ax)[...,None]*ax; ph=np.arctan2(q@bk,q@inn)/(2*np.pi); w=np.ptp(ph,axis=1)>.5; ph[w]=np.where(ph[w]<0,ph[w]+1,ph[w]); U[k]=np.stack([ph*n*sd,f[Td[k]]/H],2)
    return ~(~haut),Td,U
def dentelle(G,S,bs,step,web,sp,info):
    """galon plat qui recouvre la couture de la dentelle"""
    H=sp['dentelle']; L=[]; sts=[]
    for sd in(1,-1):
        C=contour_jambe(G,H+.0015,sd); C=resample(C,step,True); C=resample(smooth(C,.005,step,True,2),step,True); pr=[(-3.4,-.2),(-3.2,.45),(-2.4,.62),(0,.66),(2.4,.62),(3.2,.45),(3.4,-.2)]; A,b,n,t=band(S,C,[(a*MM,c*MM) for a,c in pr],True,tr.outward(S,G,resample(G['X'][G['loops'][1]],step,True),True),step=step)
        # ruban à cheval : largeur des deux côtés du contour
        q,n=S.near(C); n=unit(gaussian_filter1d(n,.004/step,axis=0,mode='wrap')); bb=unit(np.cross(tang(C,True),n)); rows=np.stack([S.near(C+bb*(a*MM))[0]+n*(c*MM) for a,c in pr],1); L.append(grid_mesh(rows,True))
        if not web:
            for a in(-2.3,2.3): sts.append((S.near(C+bb*(a*MM))[0]+n*.00068,n))
    o=dict(galon=merge(L))
    if sts: o['piqures']=merge([stitches(q,m) for q,m in sts])
    return o

def sous_buste(G,S,bs,step,web,sp,info):
    """élastique rapporté sous le buste, tout autour"""
    T,X,R=G['T'],G['X'],G['R']; z=G['zst']-sp['sous_buste']*G['L']; f=R[:,2]-z; P=[]
    for t in T[(f[T].min(1)<0)&(f[T].max(1)>0)]:
        for i in range(3):
            a,b=t[i],t[(i+1)%3]
            if f[a]*f[b]<0: w=f[a]/(f[a]-f[b]); P.append(np.r_[X[a]*(1-w)+X[b]*w,R[a]*(1-w)+R[b]*w])
    P=np.array(P); o=np.argsort(np.arctan2(P[:,3],-(P[:,4]-G['yc']))); C=resample(P[o,:3],step,True); C=resample(smooth(C,.006,step,True,2),step,True); q,n=S.near(C); n=unit(gaussian_filter1d(n,.004/step,axis=0,mode='wrap')); bb=unit(np.cross(tang(C,True),n)); pr=[(-6.6,-.2),(-6.4,.55),(-5.6,.80),(-2.5,.92),(0,.95),(2.5,.92),(5.6,.80),(6.4,.55),(6.6,-.2)]
    rows=np.stack([S.near(C+bb*(a*MM))[0]+n*(c*MM) for a,c in pr],1); L=[grid_mesh(rows,True)]
    if not web:
        # petits picots le long du bord bas
        d=resample(C,.0024,True); q,n2=S.near(d); b2=unit(np.cross(tang(d,True),n2)); b2*=np.sign(b2[:,2:3]+1e-9)*-1; L+=[tube(np.array([p+m*.0006+b*(.0066+.0010*np.sin(a))+t*(.0009*np.cos(a)) for a in np.linspace(0,np.pi,6)]),.00022,False,5) for p,m,b,t in zip(q,n2,b2,tang(d,True))]
    return dict(galon=merge(L),**({} if web else dict(piqures=merge([stitches(S.near(C+bb*(a*MM))[0]+n*.00090,n) for a in(-5.0,5.0)]))))
