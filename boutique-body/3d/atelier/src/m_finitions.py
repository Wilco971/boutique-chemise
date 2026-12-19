"""Finitions des modèles : biais, bords de jambe, bretelles, boucles, pressions, dessous."""
import sys,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, bpy
from scipy.spatial import cKDTree
from scipy.ndimage import gaussian_filter1d
import trims as tr, cc, garment, shape, m_base as mb, m_modeles as mm
from trims import Surf,band,grid_mesh,merge,tube,stadium,ribbon,stitches,unit,tang,resample,smooth
MM=.001; mm_=lambda p:[(a*MM,b*MM) for a,b in p]
SURJET=[(-5.5,-.30),(-5.6,.10),(-5.3,.36),(-4.6,.48),(-3.9,.36),(-3.2,.50),(-2.2,.62),(-1.0,.68),(0.,.60),(.6,.30),(.8,-.12),(.6,-.60),(0.,-.95),(-1.1,-1.15)]
SURJET_W=[(-5.6,-.30),(-5.2,.40),(-3.0,.52),(-.8,.68),(.5,.45),(.8,-.2),(0.,-1.05)]
def sur_tissu(G,Q):
    """positions de repos -> positions sur le tissu tendu et normale"""
    d,i=cKDTree(G['R']).query(Q,k=4); w=1/(d+1e-5); w/=w.sum(1,keepdims=True); N=cc.vnormals(G['X'],G['T']); return (G['X'][i]*w[...,None]).sum(1),unit((N[i]*w[...,None]).sum(1))
def pressions(G,S,step,web,y=(-.034,),x=(-.0115,.0115),pli=-.010,w=.026):
    """pressions annulaires du rabat avant et bord du rabat, sous l'entrejambe"""
    B=mb.base(); out=[]; bord=[]
    for yy in y:
        for xx in x:
            q=B.entre(yy,abs(xx)); q[0]*=np.sign(xx); p,n=sur_tissu(G,q[None]); a=unit(np.cross(n[0],[0,1,0.])); b=np.cross(n[0],a); ph=np.linspace(0,2*np.pi,18 if web else 40,endpoint=False); C=p[0]+n[0]*.0007+.0042*(np.cos(ph)[:,None]*a+np.sin(ph)[:,None]*b); out.append(tube(C,.00075,True,10,n[0]))
    ws=np.linspace(-w,w,24); Q=[]
    for v in ws: q=B.entre(pli,abs(v)); q[0]*=np.sign(v) if v else 1; Q.append(q)
    P,_=sur_tissu(G,np.array(Q)); P=resample(P,step); P=smooth(P,.003,step); A,_,_,_=band(S,P,mm_([(-2.6,-.2),(-2.4,.5),(0,.68),(1.2,.6),(1.5,0.),(1.3,-.4)]),False,1.,step=step); bord.append(grid_mesh(A)); return merge(out),merge(bord)
def plat_uv(G,k=1.):
    """UV en mètres réels, enroulés autour du corps"""
    X=G['X'][G['T']]; R=G['R'][G['T']]; th=np.arctan2(R[:,:,0],-(R[:,:,1]-G['yc'])); w=np.ptp(th,axis=1)>np.pi; th[w]=np.where(th[w]<0,th[w]+2*np.pi,th[w]); return np.stack([th*.145,X[:,:,2]],2)*k
def dessous(g,nom,step,web,bs=None):
    """bords finis des pièces de présentation"""
    S=Surf(g['X'],g['T']); L=[]; info=[]
    for i,l in enumerate(g['loops'][:g['nb']]):
        if nom=='short' and i==np.argmax([g['R'][q][:,2].mean() for q in g['loops'][:g['nb']]]): continue     # taille cachée sous le body
        P=resample(g['X'][l],step,True); P=resample(smooth(P,.004,step,True,2),step,True); sg=tr.outward(S,g,P,True); pr=SURJET_W if web else SURJET
        if nom=='short': pr=[(a*2.1,b*.62) for a,b in pr]
        A,_,_,_=band(S,P,mm_(pr),True,sg,step=step); L.append(grid_mesh(A,True))
    b=mm.DESSOUS[nom].get('bretelle')
    if b:
        import m_coupes as mc; o=dict(b); a0=o.pop('av'); b0=o.pop('ar')
        for sd in(1,-1): r,_p,_i=mc.bretelle(bs,S,mc.coin(g,a0,sd),mc.coin(g,b0,sd),step,**o); L+=[v for q in r.values() for v in q]
    return merge(L)
def construire(G,web=False):
    sp=mm.MODELES[G['nom']]; step=.0030 if web else .0015; tr.WEB=web; B=mb.base(); S2,F2=cc.subdiv(shape.M.F,len(G['VP']),2); PB=S2@G['VP']; bs=Surf(PB,garment.tri_of_quads(PB,F2)); bd=bs
    if any('soutien' in k for k in G['sous']):
        import m_tissu as mt; BP=B.P
        for g in G['sous'].values(): BP,_=mt.habiller(B,BP,g)
        bd=Surf(BP,B.T)
    if sp.get('haut')=='heros':
        jb=SURJET_W if web else SURJET; out,info,S=tr.build(G,bs,step,jambe=jb,avec_arche=False)
        if not web:
            st=[]
            for k in('ourA','ourB'): A,b,n,t=info[k]; st.append((A[:,4],n))
            out['piqures']=merge([out['piqures']]+[stitches(q,m_) for q,m_ in st])
        if sp.get('pressions',True): out['pressions'],out['rabat']=pressions(G,S,step,web,**sp.get('gousset',{}))
    else: import m_coupes; out,info,S=m_coupes.construire(G,bd,step,web)
    for k,g in G['sous'].items(): out['sous_'+k]=dessous(g,k,step,web,bs)
    tr.WEB=False; return out,info
if __name__=='__main__':
    import time
    for n in sys.argv[1:]:
        t=time.time(); G=pickle.load(open(f'/home/claude/w3d/out/m_{n}.pkl','rb'))
        for web in(False,True): o,info=construire(G,web); pickle.dump((o,info),open(f'/home/claude/w3d/out/mt_{n}{"_w" if web else ""}.pkl','wb')); print(n,'web' if web else 'rendu',{k:len(v[1]) for k,v in o.items()},round(time.time()-t,1),'s')
