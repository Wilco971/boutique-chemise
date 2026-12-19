"""Silhouette CurveSonnet : réglages de morphologie, lissage local et pose."""
import sys; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, body
from pose import Rig,rot,X,Y,Z
M=body.Morph()
MORPH=dict(muscle=.5,weight=.84,height=.5,cup=.84,firm=.90,prop=.85,race=(.5,.5,0),extra={
 'buttocks/buttocks-volume-incr':.6,'measure/measure-waist-circ-incr':.36,'torso/torso-scale-horiz-incr':.13,'hip/hip-scale-horiz-incr':.2,'stomach/stomach-tone-incr':.35,
 'breast/breast-dist-decr':.6,'breast/breast-trans-up':.9,'neck/neck-scale-vert-incr':.55,'neck/neck-scale-horiz-decr':.35,
 'measure/measure-shoulder-dist-decr':.45,'armslegs/l-upperarm-shoulder-muscle-decr':.6,'armslegs/r-upperarm-shoulder-muscle-decr':.6,
 'armslegs/l-hand-fingers-distance-decr':.95,'armslegs/r-hand-fingers-distance-decr':.95,'armslegs/l-upperleg-fat-incr':.15,'armslegs/r-upperleg-fat-incr':.15})
F=M.F; N=len(M.base)
ARM=dict(abL=14.,abR=15.4,faL=7.,faR=8.,fwL=.17,fwR=.24,haL=0.,haR=1.,hwL=.12,hwR=.17,twL=14.,twR=11.)
THUMB=24.
FLEX=.62
SERRE={2:5.,4:4.,5:9.}
ADD={('2','1'):0.,('4','1'):0.,('5','1'):0.}
def smooth_local(V,c,r,it,lam=.6):
    E,_=__import__('cc').edges_of(F); import scipy.sparse as sp
    A=sp.csr_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(N,N)); d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    w=np.clip(1-np.linalg.norm(V-np.asarray(c),axis=1)/r,0,1); w=(w*w*(3-2*w))[:,None]*lam
    for _ in range(it): V=V+w*((A@V)/d[:,None]-V)
    return V
def fill(V,sel,w=1.):
    """remplissage biharmonique : remplace un relief par la surface lisse qui prolonge son contour"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    from cc import edges_of
    E,_=edges_of(F); A=sp.csr_matrix((np.ones(len(E)*2),(np.r_[E[:,0],E[:,1]],np.r_[E[:,1],E[:,0]])),(N,N)); d=np.maximum(np.asarray(A.sum(1)).ravel(),1)
    L=sp.identity(N)-sp.diags(1/d)@A; B=(L@L).tocsr(); i=np.where(sel)[0]; o=np.where(~sel)[0]
    X=V.copy(); rhs=-B[i][:,o]@V[o]; X[i]=sl.splu(B[i][:,i].tocsc()).solve(rhs); return V+w*(X-V)
def dome(V,c,used,r0=.026,r1=.052,rf=.078):
    '''galbe lisse : surface polynomiale ajustée sur la couronne autour du sommet, fondue dans le galbe'''
    from cc import vnormals
    d=np.linalg.norm(V-c,axis=1); n=vnormals(V,F); k=used&(d>.030)&(d<rf); ax=n[used&(d<.06)].mean(0); ax/=np.linalg.norm(ax)
    k&=(n@ax)>.25
    u=np.cross(ax,[0,0,1.]); u/=np.linalg.norm(u); v=np.cross(ax,u); q=(V-c); a,b,h=q@u/rf,q@v/rf,q@ax
    B=lambda a,b: np.column_stack([np.ones_like(a),a,b,a*a,a*b,b*b,a**3,a*a*b,a*b*b,b**3,a**4,a*a*b*b,b**4])
    R=np.diag([0,0,0,0,0,0,.02,.02,.02,.02,.05,.05,.05]); A=B(a[k],b[k]); co=np.linalg.solve(A.T@A+R*k.sum(),A.T@h[k])
    rr=np.hypot(a,b)*rf; w=np.clip((r1-rr)/(r1-r0),0,1); w=w*w*(3-2*w); w[~used|(d>.07)]=0
    H=B(a,b)@co; print('dome : releve max',round(float(np.abs((H-h)[w>.5]).max()*1000),1),'mm'); return V+((H-h)*w)[:,None]*ax
def rest():
    V=body.to_blender(M.build(**MORPH)); J=lambda a:V[M.meta['joints'][a]].mean(0)
    used=np.zeros(N,bool); used[F.reshape(-1)]=True
    for s in 'LR': V=dome(V,J(f'breast.{s}____tail'),used)
    c=used&(np.abs(V[:,0])<.006)&(V[:,2]>-.2)&(V[:,2]<.1); k=np.where(c)[0]; k=k[np.argmin(V[k,2])]
    V=fill(V,used&(np.linalg.norm((V-V[k])*np.array([1.35,1,1.]),axis=1)<.062))
    return V
def posed(V,arms=1.,legs=1.,contra=1.):
    r=Rig(M,V); P={}; c=contra
    P['root']=rot(X,3.2)@rot(Y,-3.2*c)@rot(Z,3.5*c)
    P['spine04']=rot(Y,1.8*c)@rot(X,-.6); P['spine03']=rot(Y,1.9*c)@rot(Z,-1.8*c)@rot(X,-.6); P['spine02']=rot(Y,1.6*c)@rot(X,-.5); P['spine01']=rot(Y,1.0*c)@rot(Z,-1.5*c)
    P['neck01']=rot(Y,-1.6*c)@rot(X,-4); P['neck02']=rot(X,-3)
    P['upperleg01.L']=rot(Y,(5.5+2.8*c)*legs)@rot(X,-3.6); P['lowerleg01.L']=rot(Y,-3.2*legs)@rot(X,1.2)
    P['upperleg01.R']=rot(Y,(-6.1+1.2*c)*legs)@rot(X,-3.0-9.*c)@rot(Z,-5.*c); P['lowerleg01.R']=rot(Y,2.8*legs)@rot(X,1.2+15.*c)
    for s,k in(('L',1),('R',-1)):
        P['clavicle.'+s]=rot(Y,k*5.5*arms); P['shoulder01.'+s]=rot(Y,k*5.*arms)
        TW=dict(L=ARM['twL'],R=ARM['twR'])[s]*k
        P['upperarm01.'+s]=r.aim('upperarm01.'+s,'upperarm02.'+s,(k*np.sin(np.radians(ARM['ab'+s])),.05,-np.cos(np.radians(ARM['ab'+s]))),twist=TW*.12)
        P['lowerarm01.'+s]=r.aim('lowerarm01.'+s,'lowerarm02.'+s,(k*np.sin(np.radians(ARM['fa'+s])),-ARM['fw'+s],-np.cos(np.radians(ARM['fa'+s]))),twist=TW*.36)
        dl=r.tail[r.ix['lowerarm02.'+s]]-r.head[r.ix['lowerarm02.'+s]]
        P['lowerarm02.'+s]=rot(dl,TW*.52)
        P['wrist.'+s]=r.aim('wrist.'+s,'finger3-1.'+s,(k*np.sin(np.radians(ARM['ha'+s])),-ARM['hw'+s],-np.cos(np.radians(ARM['ha'+s]))))
        # doigts souples : flexion progressive
        for f,deg in((2,7),(3,10),(4,13),(5,15)):
            for q,m in((1,1.),(2,1.5),(3,1.1)):
                P[f'finger{f}-{q}.{s}']=('flex',k*deg*m*arms*FLEX,f)
        P[f'finger1-2.{s}']=('flex1',k*8*arms,1); P[f'finger1-1.{s}']=('pouce',k*THUMB*arms,1)
    # doigts : flexion vers la paume, écart refermé, pouce ramené vers l'index
    dirb=lambda n:(lambda v:v/np.linalg.norm(v))(r.tail[r.ix[n]]-r.head[r.ix[n]])
    for n in list(P):
        if isinstance(P[n],tuple):
            kind,deg,f=P[n]; s=n[-1]; d=dirb(n); m3=dirb(f'finger3-1.{s}'); i1=r.head[r.ix[f'finger2-1.{s}']]; i4=r.head[r.ix[f'finger5-1.{s}']]; across=(i4-i1)/np.linalg.norm(i4-i1)
            palm=np.cross(m3,across); ax=np.cross(palm,d); ax/=np.linalg.norm(ax); S=np.eye(3)
            if kind=='pouce':
                t=dirb(f'finger2-1.{s}'); q=np.cross(d,t); P[n]=rot(q/np.linalg.norm(q),THUMB); continue
            if kind=='flex' and n[8]=='1' and f!=3: q=np.cross(d,m3); S=rot(q/np.linalg.norm(q),SERRE.get(f,0))
            P[n]=S@rot(ax,deg)
    return r.pose(P),r
if __name__=='__main__':
    import bl,bpy
    arm=np.load('/home/claude/w3d/out/arm.npy'); V0=rest(); V,r=posed(V0)
    bl.reset(); bl.world((.8,.8,.8),.25); bl.area((-2.2,-2.6,2.0),(0,0,.1),1.6,130); bl.area((3,-2,1),(0,0,0),3,18); bl.area((0,3,1.5),(0,0,0),2.5,70)
    skin=bl.clay('sk',(.55,.33,.22),.5); fab=bl.clay('fb',(.10,.045,.035),.6)
    o=bl.mesh('b',V,M.F,mat=skin); o.data.materials.append(fab); c=V0[M.F].mean(1); a=arm[M.F].max(1)
    zt=.47-.10*np.clip(1-np.abs(c[:,0])/.10,0,1)*(c[:,1]<0)-.10*(c[:,1]>0.0); g=(a<.45)&(c[:,2]<zt)&(c[:,2]>-.22)&(np.abs(c[:,0])<.4)
    o.data.polygons.foreach_set('material_index',g.astype(int)); o.modifiers.new('s','SUBSURF').render_levels=1
    print(bl.views('/home/claude/w3d/out/p1',-.03,1.42,460,820,10,('front','side','back','q')))
