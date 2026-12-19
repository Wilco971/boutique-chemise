"""Pose par squelette (mélange linéaire) sur la cage de base, dans le repère Blender (m, Z haut, face -Y)."""
import numpy as np, sys
sys.path.insert(0,'/home/claude/w3d/src')
import body
def rot(ax,deg):
    a=np.radians(deg); ax=np.asarray(ax,float); ax=ax/np.linalg.norm(ax); K=np.array([[0,-ax[2],ax[1]],[ax[2],0,-ax[0]],[-ax[1],ax[0],0]])
    return np.eye(3)+np.sin(a)*K+(1-np.cos(a))*K@K
X,Y,Z=(1,0,0),(0,1,0),(0,0,1)
class Rig:
    def __init__(s,M,Vrest):
        s.M=M; s.V=Vrest; s.b=M.meta['bones']; s.ix={b['name']:i for i,b in enumerate(s.b)}
        j=M.meta['joints']; s.head=np.array([Vrest[j[b['head']]].mean(0) for b in s.b]); s.tail=np.array([Vrest[j[b['tail']]].mean(0) for b in s.b])
        s.par=[s.ix.get(b['parent'],-1) if b['parent'] else -1 for b in s.b]
        off=M.a['wOff'].astype(int); n=len(off)-1; cnt=np.diff(off)
        s.row=np.repeat(np.arange(n),cnt); s.col=M.a['wBone'].astype(int); s.w=M.a['wVal'].astype(float)
        tot=np.zeros(n); np.add.at(tot,s.row,s.w); s.w/=tot[s.row]; s.n=n
    def order(s):
        out=[]; seen=set()
        def go(i):
            if i in seen: return
            if s.par[i]>=0: go(s.par[i])
            seen.add(i); out.append(i)
        for i in range(len(s.b)): go(i)
        return out
    def pose(s,P,root_t=(0,0,0)):
        """P: {os: matrice 3x3 (axes monde de repos)}"""
        nb=len(s.b); R=np.zeros((nb,3,3)); T=np.zeros((nb,3))
        for i in s.order():
            L=P.get(s.b[i]['name'],np.eye(3)); h=s.head[i]
            if s.par[i]>=0: Rp,Tp=R[s.par[i]],T[s.par[i]]
            else: Rp,Tp=np.eye(3),np.asarray(root_t,float)
            if callable(L): L=L(Rp,i)
            R[i]=Rp@L; T[i]=Rp@(h-L@h)+Tp
        s.R,s.T=R,T
        out=np.zeros((s.n,3)); v=s.V[s.row]
        p=np.einsum('nij,nj->ni',R[s.col],v)+T[s.col]
        np.add.at(out,s.row,p*s.w[:,None]); return out
    def aim(s,a,b,target,twist=0.,sub=1.):
        '''oriente l'os a (direction repos a.head->b.tail) vers target (monde), puis vrille autour de son axe'''
        d=s.tail[s.ix[b]]-s.head[s.ix[a]]; d=d/np.linalg.norm(d); t=np.asarray(target,float); t=t/np.linalg.norm(t)
        def f(Rp,i):
            c=Rp@d; v=np.cross(c,t); n=np.linalg.norm(v); ang=np.degrees(np.arctan2(n,c@t))*sub
            S=rot(v/n,ang) if n>1e-9 else np.eye(3)
            return Rp.T@S@Rp@rot(d,twist)
        return f
    def jpos(s,name,end='head'):
        i=s.ix[name]; p=(s.head if end=='head' else s.tail)[i]; return s.R[i]@p+s.T[i]
