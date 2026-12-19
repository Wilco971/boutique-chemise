"""Finitions : biais, ourlets, bretelles, boucles. Toutes les cotes en mètres."""
import sys,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
import bpy
from mathutils.bvhtree import BVHTree
from mathutils import Vector
import cc, garment
MM=.001
class Surf:
    def __init__(s,V,T):
        s.V,s.T=V,T; s.N=cc.vnormals(V,T); s.b=BVHTree.FromPolygons([tuple(v) for v in V],[tuple(int(i) for i in t) for t in T])
    def near(s,P):
        q=np.zeros_like(P); n=np.zeros_like(P)
        for i,p in enumerate(P):
            h=s.b.find_nearest(Vector(p)); f=s.T[h[2]]; a,b,c=s.V[f]; x=np.array(h[0]); v0,v1,v2=b-a,c-a,x-a; d00,d01,d11,d20,d21=v0@v0,v0@v1,v1@v1,v2@v0,v2@v1; de=max(d00*d11-d01*d01,1e-20); v=(d11*d20-d01*d21)/de; w=(d00*d21-d01*d20)/de
            m=s.N[f[0]]*(1-v-w)+s.N[f[1]]*v+s.N[f[2]]*w; q[i]=x; n[i]=m/max(np.linalg.norm(m),1e-9)
        return q,n
def resample(P,step,closed=False):
    Q=np.vstack([P,P[:1]]) if closed else P; d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(Q,axis=0),axis=1))]; n=max(int(round(d[-1]/step)),4); s=np.linspace(0,d[-1],n+1); 
    if closed: s=s[:-1]
    return np.column_stack([np.interp(s,d,Q[:,k]) for k in range(Q.shape[1])])
def smooth(P,sig,step,closed=False,it=1):
    for _ in range(it):
        if closed: P=gaussian_filter1d(P,sig/step,axis=0,mode='wrap')
        else:
            a,b=P[0],P[-1]; n=len(P); ext=np.vstack([2*a-P[1:n][::-1],P,2*b-P[:n-1][::-1]]); P=gaussian_filter1d(ext,sig/step,axis=0)[n-1:2*n-1]; P=P.copy(); P[0],P[-1]=a,b
    return P
def tang(P,closed=False):
    t=(np.roll(P,-1,0)-np.roll(P,1,0)) if closed else np.gradient(P,axis=0); return t/np.linalg.norm(t,axis=1,keepdims=True)
def unit(v): return v/np.maximum(np.linalg.norm(v,axis=-1,keepdims=True),1e-12)
def grid_mesh(A,closed=False,capu=False):
    """A (n,m,3) -> sommets, quads, uv (longueur réelle, largeur réelle)"""
    n,m=A.shape[:2]; V=A.reshape(-1,3); id=lambda i,j:(i%n)*m+j; F=[]
    for i in range(n if closed else n-1):
        for j in range(m-1): F.append((id(i,j),id(i+1,j),id(i+1,j+1),id(i,j+1)))
    ds=np.r_[0,np.cumsum(np.linalg.norm(np.diff(A[:,m//2],axis=0),axis=1))]; per=ds[-1]+np.linalg.norm(A[0,m//2]-A[-1,m//2]); dw=np.zeros((m,)); dw[1:]=np.cumsum(np.linalg.norm(np.diff(A.mean(0)*0+A[n//2],axis=0),axis=1))
    uv=[]
    for i in range(n if closed else n-1):
        u0=ds[i]; u1=ds[i+1] if i+1<n else per
        for j in range(m-1): uv+=[(u0,dw[j]),(u1,dw[j]),(u1,dw[j+1]),(u0,dw[j+1])]
    return V,np.array(F),np.array(uv).reshape(-1,4,2)
def band(S,C,prof,closed=False,sign=None,nsm=.006,step=.0015):
    """ruban posé sur la surface S le long de C ; prof=[(w,h)], w>0 : vers l'extérieur du vêtement"""
    q,n=S.near(C); n=unit(gaussian_filter1d(n,nsm/step,axis=0,mode='wrap' if closed else 'nearest')); t=tang(C,closed); b=unit(np.cross(t,n)); b*=sign
    prof=np.array(prof); A=np.zeros((len(C),len(prof),3)); cache={}
    for j,(w,h) in enumerate(prof):
        k=round(min(w,0.)*1e5)
        if k not in cache:
            base=C+b*min(w,0.); qq,nn=S.near(base); lim=np.linalg.norm(qq-base,axis=1)>.004; qq[lim]=base[lim]; nn=unit(gaussian_filter1d(nn,nsm/step,axis=0,mode='wrap' if closed else 'nearest')); cache[k]=(gaussian_filter1d(qq,.002/step,axis=0,mode='wrap' if closed else 'nearest') if closed else qq,nn)
        qq,nn=cache[k]; A[:,j]=qq+b*max(w,0.)+nn*h
    return A,b,n,t
BIAIS=[(-9.6,-.35),(-9.7,.35),(-9.5,.72),(-9.0,.90),(-8.2,.98),(-7.6,.80),(-7.0,1.02),(-6.0,1.12),(-5.0,1.14),(-4.0,1.08),(-3.3,.86),(-2.7,1.14),(-1.6,1.32),(-.6,1.30),(.4,1.12),(1.1,.70),(1.35,.12),(1.1,-.50),(.4,-.95),(-.6,-1.25)]
OURLET=[(-19.6,-.30),(-19.7,.12),(-19.4,.42),(-18.6,.56),(-17.6,.46),(-16.6,.60),(-14,.64),(-10,.66),(-6,.68),(-3,.72),(-1.2,.74),(0.,.66),(.8,.36),(1.1,-.10),(.9,-.62),(.2,-1.0),(-1.2,-1.25)]
mm=lambda p:[(a*MM,b*MM) for a,b in p]
WEB=False   # version allégée pour le GLB
BIAIS_W=[(-9.6,-.35),(-9.6,.62),(-8.7,.95),(-7.4,.90),(-5.0,1.12),(-3.0,.98),(-.9,1.30),(.8,.95),(1.3,.0),(.2,-1.1)]
OURLET_W=[(-19.7,-.30),(-19.5,.40),(-18.3,.56),(-10,.66),(-1.6,.74),(.5,.50),(1.1,-.20),(.1,-1.1)]
ARCHE_W=[(-3.2,-.2),(-2.8,.56),(-1.4,.55),(0,.70),(1.4,.55),(2.8,.56),(3.3,-.3)]
def curves(G,S,step=.0015):
    l=G['loops'][0]; X=G['X'][l]; R=G['R'][l]; th=G['th'][l]; out={}
    ix={}
    for nm,a in(('av',G['thc'][0]),('ar',G['thc'][1])):
        for sd,k in((1,'L'),(-1,'R')):
            c=np.where(np.sign(R[:,0])==sd)[0]; zz=R[c,2]+(0 if nm=='av' else 0); cand=c[np.abs(th[c]-a)<.09]; ix[nm+k]=cand[np.argmax(R[cand,2])]
    n=len(l)
    def seg(i,j,test):
        a=np.arange(i,j if j>i else j+n)%n; a=np.r_[a,j]; b=np.arange(j,i if i>j else i+n)%n; b=np.r_[b,i][::-1]
        ta=test(R[a]); tb=test(R[b]); return X[a] if ta>tb else X[b]
    out['encolure']=seg(ix['avL'],ix['avR'],lambda r:-np.abs(r[:,0]).min()-(r[np.argmin(np.abs(r[:,0])),1]>0)*9)
    out['dos']=seg(ix['arL'],ix['arR'],lambda r:-np.abs(r[:,0]).min()-(r[np.argmin(np.abs(r[:,0])),1]<0)*9)
    for k in 'LR': out['emm'+k]=seg(ix['av'+k],ix['ar'+k],lambda r:-len(r))
    C={}
    for k,P in out.items(): P=resample(P,step); P=smooth(P,.0035,step,it=2); C[k]=resample(P,step)
    for i,nm in((1,'ourA'),(2,'ourB')): P=resample(G['X'][G['loops'][i]],step,True); C[nm]=resample(smooth(P,.004,step,True,2),step,True)
    return C
def outward(S,G,C,closed):
    """signe pour que b pointe hors du vêtement"""
    tr=cKDTree(G['X']); i=len(C)//2; q,n=S.near(C[i:i+1]); t=tang(C,closed)[i]; b=np.cross(t,n[0]); b/=np.linalg.norm(b); d1=tr.query(C[i]+b*.02)[0]; d2=tr.query(C[i]-b*.02)[0]; return 1. if d1>d2 else -1.
def tube(P,r,closed=True,m=10,up=None):
    if WEB: m=6
    t=tang(P,closed); up=np.array([0,0,1.]) if up is None else np.asarray(up); a=unit(np.cross(t,up)); b=np.cross(t,a); ph=np.linspace(0,2*np.pi,m+1); A=P[:,None]+r*(np.cos(ph)[None,:,None]*a[:,None]+np.sin(ph)[None,:,None]*b[:,None]); return grid_mesh(A,closed)
def stadium(w,h,r,n=48):
    if WEB: n=26
    """rectangle arrondi centré, périmètre régulier (plan x,y)"""
    c=[(w/2-r,h/2-r),(-w/2+r,h/2-r),(-w/2+r,-h/2+r),(w/2-r,-h/2+r)]; P=[]
    for k,(x,y) in enumerate(c):
        for a in np.linspace(k*np.pi/2,(k+1)*np.pi/2,8): P.append((x+r*np.cos(a),y+r*np.sin(a)))
    return resample(np.array(P),(2*(w+h)-8*r+2*np.pi*r)/n,True)
def stitches(P,N,L=.0023,gap=.0007,r=.00019,m=6):
    '''points de piqûre : petits fils bombés, posés dans la gorge du biais'''
    d=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; k=int(d[-1]/(L+gap)); out=[]
    at=lambda s,A:np.column_stack([np.interp(s,d,A[:,j]) for j in range(3)])
    for i in range(k):
        s=np.linspace(0,L,6)+i*(L+gap)+gap/2; c=at(s,P); n=unit(at(s,N)); pr=np.sin(np.linspace(.12,np.pi-.12,6)); c=c+n*(pr*.00020-.00004)[:,None]; t=unit(np.gradient(c,axis=0)); b=unit(np.cross(t,n)); a=np.linspace(0,2*np.pi,m+1); R=(r*np.clip(pr*1.6,0,1))[:,None,None]; out.append(grid_mesh(c[:,None]+R*(np.cos(a)[None,:,None]*b[:,None]+np.sin(a)[None,:,None]*n[:,None])))
    return merge(out)
def strap_path(body,A,B,side,step=.0015,off=.0004):
    """bretelle tendue sur l'épaule entre l'attache avant A et l'angle arrière B"""
    mid=(A+B)/2; top=np.array([mid[0],mid[1],max(A[2],B[2])+.16]); t=np.linspace(0,1,141)[:,None]; P=(1-t)**2*A+2*t*(1-t)*(top+np.array([0,0,.10]))+t**2*B
    x0=P[:,0].copy()
    for it in range(1400):
        Q=P.copy(); Q[1:-1]+=.5*((P[:-2]+P[2:])/2-P[1:-1])*1.9
        if it%4==0 or it>1380:
            q,n=body.near(Q[1:-1]); sd=np.einsum('ij,ij->i',Q[1:-1]-q,n); far=np.linalg.norm(Q[1:-1]-q,axis=1); pen=(sd<off)&(far<.05); Q[1:-1][pen]+=0; k=np.where(pen)[0]+1; Q[k]=q[pen]+n[pen]*off
        Q[:,0]=.97*Q[:,0]+.03*x0 if it<900 else Q[:,0]
        P=Q; P[0],P[-1]=A,B
        if it%50==0: P=resample(P,np.linalg.norm(np.diff(P,axis=0),axis=1).sum()/140)
    P=resample(P,step); return P
def ribbon(P,n,w,th,step=.0015,crown=.00015,edge=.0004,bomb=None):
    """ruban plat à bords arrondis ; n : normale (dessus)"""
    t=tang(P); b=unit(np.cross(t,n)); n=unit(np.cross(b,t)); h=th/2; W=w/2
    if WEB: prof=[(-W+edge,-h),(-W,0),(-W+edge,h),(-W*.45,h+crown*.8),(0,h+crown),(W*.45,h+crown*.8),(W-edge,h),(W,0),(W-edge,-h),(-W+edge,-h)]
    else: prof=[(-W+edge,-h),(-W+.0001,-h*.6),(-W,0),(-W+.0001,h*.6),(-W+edge,h)]+[(x,h+crown*(1-(x/W)**2)) for x in np.linspace(-W+3*edge,W-3*edge,7)]+[(W-edge,h),(W-.0001,h*.6),(W,0),(W-.0001,-h*.6),(W-edge,-h)]+[(x,-h) for x in np.linspace(W-3*edge,-W+3*edge,3)]+[(-W+edge,-h)]
    k=np.zeros(len(P)) if bomb is None else bomb
    A=np.stack([P+b*x+n*(y+k*(x/W)*abs(x/W) if False else y+(k if k.ndim==1 else np.where(x>0,k[:,0],k[:,1]))[:,None]*(abs(x)/W)**2) for x,y in prof],1); return grid_mesh(A),b,n,t
def merge(L):
    V=[];F=[];U=[];o=0
    for v,f,u in L: V.append(v);F.append(f+o);U.append(u);o+=len(v)
    return np.vstack(V),np.vstack(F),np.vstack(U)
ARCHE=[(-3.1,-.25),(-3.2,.30),(-2.9,.55),(-2.2,.62),(-1.5,.46),(-.8,.66),(0,.70),(.8,.66),(1.5,.46),(2.2,.62),(2.9,.52),(3.3,.20),(3.3,-.4)]
def arche(G,S,step):
    '''bord du dos au-dessus de la superposition d'entrejambe : arc posé entre les cuisses, vu de dos'''
    R,X=G['R'],G['X']; n=cc.vnormals(R,G['T']); zc=G['zcr']; k=np.where((np.abs(R[:,0])<.045)&(R[:,2]<zc+.05)&(R[:,2]>zc-.09)&(R[:,1]>-.01))[0]; t=cKDTree(R[k])
    arc=[(-.0255,.036,-.034),(-.0165,.032,-.012),(-.008,.030,.001),(0,.030,.004),(.008,.030,.001),(.0165,.032,-.012),(.0255,.036,-.034)]; A0=[]
    for x,y,z in arc: d,i=t.query(np.array([x,y,zc+z])); A0.append(X[k[i]])
    def jambe(sd):
        out=[]; zh=G['zst']-1.30*G['L']
        for z in np.arange(zc-.060,zh-.004,-.012):
            ph=np.interp(z,[zh,zc-.10,zc-.05],[26,30,40]); q=np.where((R[:,0]*sd>0)&(np.abs(R[:,2]-z)<.006)&(np.abs(G['phi']-ph)<7))[0]
            if len(q)<3: continue
            w=np.exp(-((G['phi'][q]-ph)/3.)**2-((R[q,2]-z)/.003)**2)+1e-9; out.append((X[q]*w[:,None]).sum(0)/w.sum())
        return out
    P=jambe(-1)[::-1]+A0+jambe(1)
    P=resample(np.array(P),step); P=smooth(P,.006,step,it=3); P=resample(P,step); P,_=S.near(P); P=smooth(P,.004,step,it=2); A,b,nn,tt=band(S,P,mm(ARCHE_W if WEB else ARCHE),False,1.,step=step); return grid_mesh(A)
def build(G,bodyS,step=.0015,jambe=None,avec_arche=True,bretelles=True):
    S=Surf(G['X'],G['T']); C=curves(G,S,step); out={}; info={'C':C}
    # biais
    L=[]; st=[]
    for k in('encolure','emmL','emmR','dos'):
        sg=outward(S,G,C[k],False); A,b,n,t=band(S,C[k],mm(BIAIS_W if WEB else BIAIS),False,sg,step=step)
        # bouts du biais rentrés sous la boucle textile du dos
        ce=A[:,[4 if WEB else 8]]; ne_=max(int(.0060/step),2); r_=np.zeros(len(A)); q_=.62*(1-np.arange(ne_)/ne_)
        if k=='dos': r_[:ne_]=q_
        if k in('dos','emmL','emmR'): r_[-ne_:]=np.maximum(r_[-ne_:],q_[::-1])
        A=A+(ce-A)*r_[:,None,None]; L.append(grid_mesh(A)); st.append((A,b,n,t))
    out['biais']=merge(L); info['biais']=st
    L=[]
    for k in('ourA','ourB'):
        sg=outward(S,G,C[k],True); A,b,n,t=band(S,C[k],mm(jambe if jambe else (OURLET_W if WEB else OURLET)),True,sg,step=step); L.append(grid_mesh(A,True)); info[k]=(A,b,n,t)
    out['ourlets']=merge(L)
    if avec_arche: out['arche']=arche(G,S,step)
    if not bretelles: info['bretelles']={}; return out,info,S
    # bretelles
    W=.0145; strap=[];metal=[];tabs=[]; stl=[]
    for A_,b_,n_,t_ in ([] if WEB else info['biais']):
        for j in(5,10): stl.append((A_[:,j],n_))
    info['bretelles']={}
    for k,sd in(('L',1),('R',-1)):
        A=C['encolure'][0] if np.linalg.norm(C['encolure'][0]-C['emm'+k][0])<.02 else C['encolure'][-1]; B=C['dos'][0] if np.linalg.norm(C['dos'][0]-C['emm'+k][-1])<.02 else C['dos'][-1]
        qa,na=S.near(A[None]); qb,nb=S.near(B[None]); P=strap_path(bodyS,A+na[0]*.0012,B+nb[0]*.0012,sd,step)
        q,n=bodyS.near(P); n=unit(gaussian_filter1d(n,.010/step,axis=0,mode='nearest')); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; Ltot=s[-1]
        tp=tang(P); n=unit(n-np.einsum('ij,ij->i',n,tp)[:,None]*tp)
        info['bretelles'][k]=dict(P=P,n=n,s=s,A=A,B=B)
        # écart peau/ruban à chaque lisière : la bretelle élastique se plaque sur l'arrondi
        bl_=unit(np.cross(tp,n)); lis=[]
        for sg_ in(1,-1):
            e=P+bl_*sg_*W/2; qe,ne_=bodyS.near(e); h=np.einsum('ij,ij->i',e-qe,n); h=np.where(np.linalg.norm(e-qe,axis=1)<.02,h,0.)-.0004; lis.append(gaussian_filter1d(-np.clip(h,-.0015,.0070),.006/step,mode='nearest'))
        lis=np.column_stack(lis); fin=np.clip(np.minimum(s-.004,s[-1]-.030-s)/.014,0,1); lis*=(fin*fin*(3-2*fin))[:,None]
        at=lambda d:(np.array([np.interp(d,s,P[:,j]) for j in range(3)]),unit(np.array([np.interp(d,s,n[:,j]) for j in range(3)])),unit(np.array([np.interp(d,s,tp[:,j]) for j in range(3)])))
        ring=Ltot-.0135; slid=ring-.043      # anneau près de l'angle du dos, régleur 43 mm plus haut
        # bande principale : de l'attache avant jusqu'au régleur, puis double épaisseur jusqu'à l'anneau
        e0=-.004; i0=s>=0; m1=s<=slid+.002; Pm=P[m1]+n[m1]*.0006; pre=np.array([P[0]-tp[0]*x+n[0]*.0006 for x in np.arange(.0030,0,-step)]); nm_=np.vstack([np.repeat(n[:1],len(pre),0),n[m1]]); r,_,_,_=ribbon(np.vstack([pre,Pm]),nm_,W,.0011,step,bomb=np.vstack([np.zeros((len(pre),2)),lis[m1]])); strap.append(r)
        m2=(s>=slid-.004)&(s<=ring+.0012); lift=np.interp(s[m2],[slid-.004,slid+.003,slid+.012,ring-.006,ring+.0012],[.0030,.0032,.0024,.0024,.0015]); r,_,_,_=ribbon(P[m2]+n[m2]*lift[:,None],n[m2],W,.0011,step); strap.append(r)
        m3=(s>=slid)&(s<=ring+.0012); r,_,_,_=ribbon(P[m3]+n[m3]*.0006,n[m3],W,.0011,step); strap.append(r)
        # pli autour de l'anneau
        p0,n0,t0=at(ring+.0012); ar=np.array([[np.cos(a),np.sin(a)] for a in np.linspace(np.pi/2,-np.pi/2,9)]); Pf=p0+n0*.00105+t0*(ar[:,0:1]*.0011)+n0*(ar[:,1:2]*.00095); nf=unit(t0*ar[:,0:1]+n0*ar[:,1:2]); r,_,_,_=ribbon(Pf,nf,W,.0011,step); strap.append(r)
        # anneau en 8
        p0,n0,t0=at(ring); b0=np.cross(t0,n0); fr=lambda Q,lift=.0011:p0+Q[:,0:1]*b0+Q[:,1:2]*t0+n0*lift
        up=stadium(.0178,.0062,.0030); lo=stadium(.0140,.0072,.0035); metal.append(tube(fr(up),.00085,True,12,n0)); metal.append(tube(fr(lo+np.array([0,.0066])),.00085,True,12,n0))
        # boucle textile de l'angle du dos
        pe,ne,te=at(min(ring+.0155,Ltot)); Pl=np.array([p0+t0*d+n0*h for d,h in((.0062,.0024),(.0072,.0027),(.0086,.0026),(.0105,.0022),(.0130,.0018),(.0165,.0016),(.0205,.0013))]); Pl=resample(Pl,step); r,_,_,_=ribbon(Pl,np.repeat(n0[None],len(Pl),0),.0112,.0016,step); tabs.append(r)
        Pl=np.array([p0+t0*d+n0*h for d,h in((.0062,-.0001),(.0086,-.0003),(.0130,.0002),(.0190,.0004))]); Pl=resample(Pl,step); r,_,_,_=ribbon(Pl,np.repeat(n0[None],len(Pl),0),.0112,.0012,step); tabs.append(r)
        ar2=np.array([[np.cos(a),np.sin(a)] for a in np.linspace(np.pi/2,3*np.pi/2,9)]); Pf=p0+t0*.0062+n0*.00115+t0*(ar2[:,0:1]*.0011)+n0*(ar2[:,1:2]*.00125); nf=unit(t0*ar2[:,0:1]+n0*ar2[:,1:2]); r,_,_,_=ribbon(Pf,nf,.0112,.0013,step); tabs.append(r)
        # régleur
        p1,n1,t1=at(slid); b1=np.cross(t1,n1); fr1=lambda Q,lift:p1+Q[:,0:1]*b1+Q[:,1:2]*t1+n1*lift; o=stadium(.0186,.0094,.0022); metal.append(tube(fr1(o,.0021),.00085,True,12,n1)); bar=np.array([(x,0.) for x in np.linspace(-.0088,.0088,14)]); metal.append(tube(fr1(bar,.0021),.00080,False,12,n1))
        # patte d'attache avant : haut du bonnet replié et piqué, la bretelle passe dessous
        ta=unit(P[10]-P[0]); nt_=unit(n[0]-(n[0]@ta)*ta); Pl=np.array([A-ta*d+nt_*h for d,h in((.0092,.00015),(.0078,.00075),(.0060,.00095),(.0030,.00110),(-.0010,.00120),(-.0030,.00115),(-.0041,.00090),(-.0046,.00030))]); Pl=resample(Pl,.0006); r,bb,nn_,tt_=ribbon(Pl,np.repeat(nt_[None],len(Pl),0),.0176,.0030,step,crown=.0002,edge=.0009); tabs.append(r)
        j=int(len(Pl)*.60); L0=Pl[j]+nn_[j]*.0016; stl.append((np.array([L0+bb[j]*x for x in np.linspace(-.0072,.0072,60)]),np.repeat(nn_[j][None],60,0)))
    if not WEB: out['piqures']=merge([stitches(q,m_) for q,m_ in stl])
    out['bretelles']=merge(strap); out['boucles']=merge(metal); out['pattes']=merge(tabs); return out,info,S
if __name__=='__main__':
    import shape,time,bl,bpy
    t0=time.time(); G=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); S2,F2=cc.subdiv(shape.M.F,len(G['VP']),2); PB=S2@G['VP']; tb=garment.tri_of_quads(PB,F2); bs=Surf(PB,tb)
    out,info,S=build(G,bs); print({k:(len(v[0]),len(v[1])) for k,v in out.items()},round(time.time()-t0,1),'s'); pickle.dump((out,{k:v for k,v in info.items()}),open('/home/claude/w3d/out/t2.pkl','wb'))
    bl.reset(); bl.world((.8,.8,.8),.3); bl.area((-2.2,-2.6,2.0),(0,0,.1),1.4,130); bl.area((3,-2,1),(0,0,0),3,18); bl.area((0,3,1.5),(0,0,0),2.5,70)
    sk=bl.clay('sk',(.55,.33,.22),.5); fb=bl.clay('fb',(.10,.045,.035),.6); f2=bl.clay('f2',(.13,.06,.047),.5); me=bl.clay('me',(.16,.08,.065),.25)
    o=bl.mesh('b',G['VP'],shape.M.F,mat=sk); o.modifiers.new('s','SUBSURF').render_levels=2; bl.mesh('g',G['X'],G['T'],mat=fb)
    for k,(v,f,u) in out.items(): bl.mesh(k,v,f,mat=me if k=='boucles' else f2)
    print(bl.views('/home/claude/w3d/out/t2',.13,.95,520,820,12,('front','side','back','q')))
    from PIL import Image
    ims=[]; Vb=info['bretelles']
    for nm,tg,d,o in(('a',Vb['L']['A'],(.2,-1,.25),.14),('b',Vb['L']['P'][-30],(.25,1,.2),.13),('c',G['X'][np.argmin(np.linalg.norm(G['R']-np.array([0,.02,G['zcr']]),axis=1))],(0,.9,-.45),.20),('d',info['C']['ourA'][0],(.2,-1,-.1),.12)):
        d=Vector(d).normalized(); c=bl.cam(Vector(tg)+d*2,tg,ortho=o); bl.render('out/z.png',520,520,14,c); ims.append(Image.open('out/z.png').convert('RGB').copy())
    Wm=Image.new('RGB',(2080,520)); [Wm.paste(i,(520*k,0)) for k,i in enumerate(ims)]; Wm.save('out/t2z.jpg',quality=88)
