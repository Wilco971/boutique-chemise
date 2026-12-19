"""Tissu sous tension : lissage implicite + contact avec le corps."""
import sys,time,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl
from scipy.spatial import cKDTree
import cc, garment
def g3(x,c,s): return np.exp(-((x-c)/s)**2/2)
def sigma(G):
    R=G['R']; x=np.abs(R[:,0]); z=R[:,2]; fr=R[:,1]<G['yc']; zt=lambda t:G['zst']-t*G['L']
    s=np.full(len(R),.009)
    def add(w,v):
        nonlocal s; s=s*(1-w)+v*w
    add(g3(x,0,.035)*g3(z,.20,.045)*fr,.034)                      # nombril
    add(g3(x,0,.06)*g3(z,G['zcr']+.035,.045)*fr,.030)             # bas du ventre
    add(np.clip(1.2-np.hypot(x/.07,0),0,1)*(z<G['zcr']+.05)*(z>G['zcr']-.06)*(x<.06),.020)
    add(g3(x,0,.03)*np.clip((z-.10)/.04,0,1)*(~fr),.026)          # colonne
    add(g3(x,0,.027)*np.clip((.13-z)/.04,0,1)*(z>G['zcr']-.02)*(~fr),.021)  # sillon du dos, tenu par la bande côtelée
    add(g3(x,0,.028)*g3(z,zt(.25),.045)*fr,.0215)                 # entre les bonnets
    add(g3(x,.088,.030)*g3(z,zt(.265),.030)*fr,.022)              # galbe du bonnet
    add(g3(x,.082,.048)*g3(z,zt(.432)+.10*(x-.072)**2/.048*2,.022)*fr,.026)   # pli sous le buste, franchi par le tissu tendu
    return s
def relax(G,n=26,h0=.0011,verbose=True):
    T,P,N=G['T'],G['P'].copy(),G['N']; nv=len(P); t0=time.time()
    s=sigma(G); ok=np.isfinite(G['bodyN']).all(1)&(np.abs(G['bodyN']).sum(1)>0)&(G['arm3']<.58);
    tree=cKDTree(G['bodyP'][ok]); BP,BN=G['bodyP'][ok],G['bodyN'][ok]
    X=P+N*h0; Ma=garment.areas(T,X,nv); Lc=garment.lap(T,nv,X)
    isb=np.zeros(nv,bool); rows=[];cols=[];vals=[]
    pin=np.zeros(nv,bool)
    for li,l in enumerate(G['loops'][:3]):
        isb[l]=True; h=np.linalg.norm(X[np.roll(l,-1)]-X[l],axis=1); hm=(h+np.roll(h,1))/2; w1=1/np.maximum(h,1e-5)/np.maximum(hm,1e-5); w0=1/np.maximum(np.roll(h,1),1e-5)/np.maximum(hm,1e-5)
        rows+=[l,l,l]; cols+=[l,np.roll(l,-1),np.roll(l,1)]; vals+=[w1+w0,-w1,-w0]
    Lb=sp.csr_matrix((np.concatenate(vals),(np.concatenate(rows),np.concatenate(cols))),(nv,nv))
    top=G['loops'][0]; th=G['th'][top]
    for a in G['thc']:
        for sg in (1,-1):
            k=top[np.where(np.sign(G['R'][top,0])==sg)[0]]; pin[k[np.argmin(np.abs(G['th'][k]-a))]]=True
    dt=s**2/(2*n); sb=.012**2/(2*n)
    Ai=sp.diags(np.where(isb,0,dt/np.maximum(Ma,1e-12)))@Lc+sp.diags(np.where(isb&~pin,sb,0.))@Lb+sp.identity(nv)
    lu=sl.splu(Ai.tocsc())
    Dn=N.copy()
    for it in range(n):
        Y=np.column_stack([lu.solve(X[:,k]) for k in range(3)])
        d=Y-X; d[isb]=N[isb]*np.einsum('ij,ij->i',d[isb],N[isb])[:,None]; Y=X+d
        for _ in range(2):
            dd,ix=tree.query(Y,k=3); q=BP[ix]; nn=BN[ix]; sd=np.einsum('nkj,nkj->nk',Y[:,None]-q,nn); w=1/np.maximum(dd,1e-6)**2; w/=w.sum(1,keepdims=True); sdm=(sd*w).sum(1); nm=(nn*w[...,None]).sum(1); nm/=np.linalg.norm(nm,axis=1,keepdims=True)
            push=np.clip(h0-sdm,0,.02); Y=Y+nm*push[:,None]
        X=Y
    if verbose: print('tension',round(time.time()-t0,1),'s ; ecart max peau-tissu',round(float(np.linalg.norm(X-P,axis=1).max())*1000,1),'mm')
    return X
if __name__=='__main__':
    import os
    G=garment.build(); X=relax(G); G['X']=X; pickle.dump({k:v for k,v in G.items() if k!='rig'},open('/home/claude/w3d/out/g1.pkl','wb'))
    import bl
    bl.reset(); bl.world((.8,.8,.8),.3); bl.area((-2.2,-2.6,2.0),(0,0,.1),1.4,130); bl.area((3,-2,1),(0,0,0),3,18); bl.area((0,3,1.5),(0,0,0),2.5,70)
    import shape
    o=bl.mesh('b',G['VP'],shape.M.F,mat=bl.clay('sk',(.55,.33,.22),.5)); o.modifiers.new('s','SUBSURF').render_levels=2
    g=bl.mesh('g',X,G['T'],mat=bl.clay('fb',(.10,.045,.035),.6))
    print(bl.views('/home/claude/w3d/out/g1',.13,.95,520,820,12,('front','side','back','q')))
