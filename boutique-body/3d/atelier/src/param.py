"""Mise à plat : u = colonnes de mailles (autour), v = rangs (hauteur), en mètres réels pour v."""
import sys,time,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, scipy.sparse as sp, scipy.sparse.linalg as sl, ctypes
import garment, cc
_l=ctypes.CDLL('/home/claude/w3d/src/rast.so')
def raster(uvc,atc,W,H):
    """uvc (nt,3,2) ; atc (nt,3,K) -> image (H,W,K), masque ; v vers le haut => ligne 0 en bas"""
    K=atc.shape[2]; img=np.zeros((H,W,K),np.float32); m=np.zeros((H,W),np.uint8); a=np.ascontiguousarray(uvc,np.float32); b=np.ascontiguousarray(atc,np.float32)
    P=lambda x:x.ctypes.data_as(ctypes.c_void_p); _l.rast(len(a),P(a),P(b),K,W,H,P(img),P(m)); return img,m.astype(bool)
def solve_half(G,side):
    T,R,X=G['T'],G['R'],G['X']; V0=G['V0']; J=lambda a:V0[garment.M.meta['joints'][a]].mean(0); s='L' if side>0 else 'R'
    cx=R[T][:,:,0].mean(1); Tk=T[cx>=0] if side>0 else T[cx<0]; u_,inv=np.unique(Tk,return_inverse=True); t=inv.reshape(-1,3); r=R[u_]; x=X[u_]; n=len(u_)
    h,kn=J(f'upperleg01.{s}____head'),J(f'lowerleg01.{s}____head'); ax=(kn-h)/np.linalg.norm(kn-h); q=r-h; q=q-(q@ax)[:,None]*ax
    inn=np.array([-side,0,0.]); inn-=inn@ax*ax; inn/=np.linalg.norm(inn); bk=np.cross(ax,inn); bk*=np.sign(bk[1]); phi=np.degrees(np.arctan2(q@bk,q@inn))   # 0 = intérieur, + = arrière
    ph0=24.; leg=r[:,2]<G['zcr']+.012; g=phi-ph0
    gt=g[t]; cross=leg[t].any(1)&(gt.max(1)>0)&(gt.min(1)<0)&(np.abs(gt).max(1)<70)
    val=np.full(n,np.nan); cen=r[:,0]*side<1e-6; ycr=r[cen&(r[:,2]<G['zcr']+.004)][:,1].mean() if (cen&(r[:,2]<G['zcr']+.004)).any() else -.02
    val[cen&(r[:,1]<ycr)]=0.; val[cen&(r[:,1]>=ycr)]=1.
    cv=np.unique(t[cross]); val[cv]=np.where(g[cv]>0,1.,0.)
    tt=t[~cross]; L=garment.lap(tt,n,x).tocsr(); fx=~np.isnan(val); fr=np.where(~fx)[0]; fi=np.where(fx)[0]
    u=val.copy(); u[fr]=sl.splu((L[fr][:,fr]+sp.identity(len(fr))*1e-9).tocsc()).solve(-L[fr][:,fi]@val[fi])
    U=u[t].copy(); U[cross]=1.; w=np.ptp(U,axis=1)>.3; U[w]=1.; return Tk,U,u_,phi
def solve_v(G):
    t,x=G['T'],G['X']; n=len(x); tn=np.cross(x[t[:,1]]-x[t[:,0]],x[t[:,2]]-x[t[:,0]]); A2=np.linalg.norm(tn,axis=1); tn/=np.maximum(A2,1e-14)[:,None]; up=np.array([0,0,1.])-tn*tn[:,2:3]; up/=np.maximum(np.linalg.norm(up,axis=1),.35)[:,None]
    rhs=np.zeros(n); Lf=garment.lap(t,n,x).tocsr()
    for i in range(3):
        a,b,c=t[:,i],t[:,(i+1)%3],t[:,(i+2)%3]; e1=x[a]-x[c]; e2=x[b]-x[c]; w=np.clip(.5*np.einsum('ij,ij->i',e1,e2)/np.maximum(np.linalg.norm(np.cross(e1,e2),axis=1),1e-14),1e-3,50); d=np.einsum('ij,ij->i',x[b]-x[a],up)*w
        np.add.at(rhs,b,d); np.add.at(rhs,a,-d)
    v=sl.splu((Lf+sp.identity(n)*1e-8).tocsc()).solve(rhs); R=G['R']; cf=(np.abs(R[:,0])<1e-6)&(R[:,1]<-.05)&(np.abs(R[:,2]-.2)<.01); return v-v[cf].mean()
def param(G):
    t0=time.time(); v=solve_v(G); tri=[];uv=[];phi=np.zeros(len(v))
    for sd in (1,-1):
        Tk,U,ix,p=solve_half(G,sd); tri.append(Tk); uv.append(np.stack([U*sd,v[Tk]],2)); phi[ix]=p
    T=np.vstack(tri); uv=np.vstack(uv); lo,hi=v.min(),v.max(); print('u',uv[:,:,0].min().round(3),uv[:,:,0].max().round(3),'v',lo.round(3),hi.round(3),'triangles',len(T),'/',len(G['T']),round(time.time()-t0,1),'s')
    G['T']=T; G['uvc']=uv; G['vrange']=(lo,hi); G['phi']=phi; G['v']=v; return G
if __name__=='__main__':
    G=pickle.load(open('/home/claude/w3d/out/g1.pkl','rb')); param(G); pickle.dump(G,open('/home/claude/w3d/out/g2.pkl','wb'))
    lo,hi=G['vrange']; pad=.01; uv=G['uvc'].copy(); uv[:,:,0]=uv[:,:,0]*.5+.5; uv[:,:,1]=(uv[:,:,1]-lo+pad)/(hi-lo+2*pad)
    W,H=1600,1200; img,m=raster(uv,G['R'][G['T']],W,H)
    import cv2
    vis=np.zeros((H,W,3),np.float32); vis[...,0]=(np.abs(img[...,0])*50%1>.9); vis[...,1]=(img[...,2]*50%1>.9); vis[...,2]=(img[...,1]>-.02)*.4; vis[~m]=1; cv2.imwrite('/home/claude/w3d/out/flat.jpg',(vis[::-1]*255).astype(np.uint8))
    # densité réelle
    X=G['X'][G['T']]; a=.5*np.linalg.norm(np.cross(X[:,1]-X[:,0],X[:,2]-X[:,0]),axis=1); U=G['uvc']; ua=.5*np.abs(np.cross(U[:,1]-U[:,0],U[:,2]-U[:,0])); r=ua/np.maximum(a,1e-12); print('densité u·v/aire : p5,50,95',np.percentile(r,[5,50,95]).round(2))
