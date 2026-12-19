"""Tissu tendu des modèles : lissage implicite, contact avec la couche du dessous, mise à plat."""
import sys,time; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.spatial import cKDTree
import garment,relax,param,cc
g3=relax.g3
def sigma(G,sp_):
    """raideur par zone : celle du héros, plus les réglages du modèle"""
    s=relax.sigma(G)*sp_.get('raideur',1.); x=np.abs(G['R'][:,0]); t=(G['zst']-G['R'][:,2])/G['L']; fr=G['R'][:,1]<G['yc']
    for (cx,wx,ct,wt,face,val) in sp_.get('tensions',[]): w=g3(x,cx,wx)*g3(t,ct,wt)*(fr if face=='av' else ~fr if face=='ar' else 1.); s=s*(1-w)+val*w
    return s
def tendre(G,BP,BN,ok,sp_,n=26,h0=.0011,coins=None,sb=.012):
    """BP, BN : surface du dessous (corps, ou corps habillé) ; coins : positions de repos à tenir"""
    T,P,N=G['T'],G['P'].copy(),G['N']; nv=len(P); s=sigma(G,sp_); ok=ok&np.isfinite(BN).all(1)&(np.abs(BN).sum(1)>0); tree=cKDTree(BP[ok]); bp,bn=BP[ok],BN[ok]
    X=P+N*h0; Ma=garment.areas(T,X,nv); Lc=garment.lap(T,nv,X); isb=np.zeros(nv,bool); rows=[];cols=[];vals=[]; pin=np.zeros(nv,bool)
    for l in G['loops'][:G.get('nb',3)]:
        isb[l]=True; h=np.linalg.norm(X[np.roll(l,-1)]-X[l],axis=1); hm=(h+np.roll(h,1))/2; w1=1/np.maximum(h,1e-5)/np.maximum(hm,1e-5); w0=1/np.maximum(np.roll(h,1),1e-5)/np.maximum(hm,1e-5); rows+=[l,l,l]; cols+=[l,np.roll(l,-1),np.roll(l,1)]; vals+=[w1+w0,-w1,-w0]
    Lb=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),(nv,nv)); bd=np.where(isb)[0]
    if coins is not None and len(coins): d,i=cKDTree(G['R'][bd]).query(np.asarray(coins)); pin[bd[i]]=True; G['pin']=bd[i]
    dt=s**2/(2*n); sb2=sb**2/(2*n); Ai=sp.diags(np.where(isb,0,dt/np.maximum(Ma,1e-12)))@Lc+sp.diags(np.where(isb&~pin,sb2,0.))@Lb+sp.identity(nv); lu=sl.splu(Ai.tocsc())
    for it in range(n):
        Y=np.column_stack([lu.solve(X[:,k]) for k in range(3)]); d=Y-X; d[isb]=N[isb]*np.einsum('ij,ij->i',d[isb],N[isb])[:,None]; Y=X+d
        for _ in range(2):
            dd,ix=tree.query(Y,k=3); q=bp[ix]; nn=bn[ix]; sd=np.einsum('nkj,nkj->nk',Y[:,None]-q,nn); w=1/np.maximum(dd,1e-6)**2; w/=w.sum(1,keepdims=True); sdm=(sd*w).sum(1); nm=(nn*w[...,None]).sum(1); nm/=np.linalg.norm(nm,axis=1,keepdims=True); Y=Y+nm*np.clip(h0-sdm,0,.02)[:,None]
        X=Y
    return X
def habiller(B,BP,G):
    """remonte la surface tendue dans la couche du dessous : la pièce suivante se posera dessus"""
    P=BP.copy(); k=G['orig']>=0; P[G['orig'][k]]=G['X'][k]; return P,cc.vnormals(P,B.F3)
