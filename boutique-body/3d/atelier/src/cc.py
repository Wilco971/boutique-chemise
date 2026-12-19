"""Subdivision Catmull-Clark avec opérateur creux (mêmes indices pour la pose de repos et la pose finale)."""
import numpy as np, scipy.sparse as sp
def edges_of(F):
    E=np.stack([F,np.roll(F,-1,1)],2).reshape(-1,2); Es=np.sort(E,1)
    U,inv=np.unique(Es,axis=0,return_inverse=True); return U,inv.reshape(F.shape)
def step(F,n,FT=None,UV=None):
    nf=len(F); U,FE=edges_of(F); ne=len(U)
    rf=np.repeat(np.arange(nf),4); FP=sp.csr_matrix((np.full(nf*4,.25),(rf,F.reshape(-1))),(nf,n))
    ecount=np.zeros(ne); np.add.at(ecount,FE.reshape(-1),1)
    EM=sp.csr_matrix((np.full(ne*2,.5),(np.repeat(np.arange(ne),2),U.reshape(-1))),(ne,n))
    EF=sp.csr_matrix((np.ones(nf*4),(FE.reshape(-1),rf)),(ne,nf))
    inner=ecount==2
    Di=sp.diags(np.where(inner,.5,0)); D1=sp.diags(np.where(inner,.5,1.))
    EP=D1@EM+Di@sp.diags(1/np.maximum(ecount,1))@EF@FP
    # sommets
    VF=sp.csr_matrix((np.ones(nf*4),(F.reshape(-1),rf)),(n,nf)); vf=np.asarray(VF.sum(1)).ravel()
    VE=sp.csr_matrix((np.ones(ne*2),(U.reshape(-1),np.repeat(np.arange(ne),2))),(n,ne)); ve=np.asarray(VE.sum(1)).ravel()
    bE=~inner; VEb=VE@sp.diags(bE.astype(float)); vb=np.asarray(VEb.sum(1)).ravel(); isb=vb>0
    k=np.maximum(ve,1); I=sp.identity(n,format='csr')
    Q=sp.diags(1/np.maximum(vf,1))@VF@FP; R=sp.diags(1/k)@VE@EM
    VPi=sp.diags(1/k)@Q+sp.diags(2/k)@R+sp.diags((k-3)/k)@I
    VPb=.5*I+sp.diags(.5/np.maximum(vb,1))@VEb@EM
    VP=sp.diags((~isb).astype(float))@VPi+sp.diags(isb.astype(float))@VPb
    S=sp.vstack([VP,EP,FP]).tocsr()
    a=F; e=FE+n; f=(np.arange(nf)+n+ne)[:,None]; ep=np.roll(e,1,1)
    NF=np.stack([np.stack([a[:,i],e[:,i],f[:,0],ep[:,i]],1) for i in range(4)],1).reshape(-1,4)
    out=[S,NF]
    if FT is not None:
        c=UV[FT]; m=(c+np.roll(c,-1,1))/2; mp=np.roll(m,1,1); ce=c.mean(1,keepdims=True)
        NU=np.stack([np.stack([c[:,i],m[:,i],ce[:,0],mp[:,i]],1) for i in range(4)],1).reshape(-1,2)
        out+= [np.arange(len(NU)).reshape(-1,4),NU]
    return out
def subdiv(F,n,levels,FT=None,UV=None):
    S=sp.identity(n,format='csr')
    for _ in range(levels):
        r=step(F,n,FT,UV); S=(r[0]@S).tocsr(); F=r[1]; n=S.shape[0]
        if FT is not None: FT,UV=r[2],r[3]
    return (S,F,FT,UV) if FT is not None else (S,F)
def vnormals(V,F):
    if F.shape[1]==4: fn=np.cross(V[F[:,2]]-V[F[:,0]],V[F[:,3]]-V[F[:,1]])
    else: fn=np.cross(V[F[:,1]]-V[F[:,0]],V[F[:,2]]-V[F[:,0]])
    n=np.zeros_like(V)
    for i in range(F.shape[1]): np.add.at(n,F[:,i],fn)
    return n/np.maximum(np.linalg.norm(n,axis=1,keepdims=True),1e-12)
