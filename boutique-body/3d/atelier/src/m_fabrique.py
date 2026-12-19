"""Fabrique un modèle : dessous, découpe, tension, mise à plat. Usage : m_fabrique.py modele"""
import sys,time,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, m_base as mb, m_modeles as mm, m_tissu as mt, param
miroir=lambda Q: Q*np.array([-1,1,1.])
def bords(B,sp):
    """tracés de bord au repos : {nom: (courbe, indices des coins)} et champ de découpe"""
    L={}; f=np.full(len(B.R),.05); B.large(bool(sp.get('epaule')))
    if sp.get('col'):
        D=np.array([B.pt(q) for q in sp['col']]); P=np.vstack([D,miroir(D[1:-1])[::-1]]); C,K=B.ligne(P); L['encolure']=(C,K); i0=np.argmin(np.linalg.norm(C-D[0],axis=1)); f=np.minimum(f,B.champ(C,(C[i0],C[i0]-np.array([0,0,.02]))))
        P=np.array([B.pt(q) for q in sp['emm']]); C1,_=B.ligne(P); L['emmG']=(C1,[]); L['emmD']=(miroir(C1),[])
        for k in('emmG','emmD'): c=L[k][0]; i=np.argmin(c[:,2]); f=np.minimum(f,B.champ(c,(c[i],c[i]-np.array([0,0,.02]))))
    elif sp['haut']=='heros':
        C=mb.haut_heros(B); L['haut']=(C,[]); f=np.minimum(f,B.champ(C,(np.array([0,-.13,B.zt(.227)]),np.array([0,-.13,.2]))))
    else:
        h=sp['haut']; D=np.array([B.pt(q) for q in h]); k=[i for i,q in enumerate(h) if len(q)>3 and q[3]=='coin']; n=len(D); a=1 if abs(D[0,0])<1e-3 else 0; b=n-1 if abs(D[-1,0])<1e-3 else n
        P=np.vstack([D,miroir(D[a:b])[::-1]]); m=len(P); kk=sorted(k+[m-i for i in k if a<=i<b] if a else k+[m-1-i for i in k]); C,K=B.ligne(P,kk); L['haut']=(C,K); i0=np.argmin(np.linalg.norm(C-D[0],axis=1)); f=np.minimum(f,B.champ(C,(C[i0],C[i0]-np.array([0,0,.02])),coins=K))
    if sp.get('jambe'):
        P=np.array([B.pt(q) for q in sp['jambe']]); C1,_=B.ligne(P,lis=.006); L['jG']=(C1,[]); L['jD']=(miroir(C1),[])
        for k in('jG','jD'): c=L[k][0]; i=np.argmax(c[:,2]); f=np.minimum(f,B.champ(c,(c[i],c[i]+np.array([0,0,.02]))))
    elif sp.get('ourlet'):
        for sd in(1,-1):
            h,kn,ax,inn,bk=B.leg[sd]; q=h+(kn-h)*((h[2]-B.zt(sp['ourlet']))/(h[2]-kn[2])); s=B.R[:,0]*sd>0; f[s]=np.minimum(f[s],((B.R-q)@(-ax))[s])
    elif sp.get('bas'):
        h=sp['bas']; D=np.array([B.pt(q) for q in h]); P=np.vstack([D,miroir(D[1:-1])[::-1]]); C,K=B.ligne(P); L['bas']=(C,K); f=np.minimum(f,B.champ(C,(C[0],C[0]+np.array([0,0,.02]))))
    return L,f
def piece(B,sp,BP,BN):
    L,f=bords(B,sp); G=mb.decoupe(B,f,BP,BN,graine=sp.get('graine',(0,-.13,.2))); G['nb']=len(L) if not sp.get('ourlet') else len(L)+2
    if sp.get('haut')=='heros':
        G0=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); l=G0['loops'][0]; co=[]
        for a in G0['thc']:
            for sg in(1,-1): k=l[np.sign(G0['R'][l,0])==sg]; co.append(G0['R'][k[np.argmin(np.abs(G0['th'][k]-a))]])
        G['thc']=G0['thc']; coins=np.array(co)
    elif sp.get('col'): coins=np.zeros((0,3))
    else: C,K=L['haut']; coins=C[K] if len(K) else np.zeros((0,3))
    G['ilot_x']=.50 if sp.get('col') else .050; G['tracés']=L; G['coins']=coins; hau=(B.zst-B.R[:,2])/B.L; ok=(B.aw<.58)|((B.aw<.94)&(hau<.15)&bool(sp.get('epaule'))); G['X']=mt.tendre(G,BP,BN,ok,sp,coins=coins,h0=sp.get('jeu',.0011)); B.large(False); return G
def adoucir(B,sg=.034):
    '''bas du ventre du corps porteur : galbe continu sous le tissu (la peau n'y est jamais visible)'''
    import scipy.sparse as ss, scipy.sparse.linalg as sl, garment, cc
    R,P=B.R,B.P; t=(B.zst-R[:,2])/B.L; x=np.abs(R[:,0]); z=(x<.11)&(t>.74)&(t<1.14)&(R[:,1]<.03)&(B.aw<.5); T=B.T[z[B.T].all(1)]; ids,inv=np.unique(T,return_inverse=True); T2=inv.reshape(-1,3); X=P[ids].copy(); n=len(ids)
    e=np.sort(np.vstack([T2[:,[0,1]],T2[:,[1,2]],T2[:,[2,0]]]),1); u,c=np.unique(e,axis=0,return_counts=True); bd=np.zeros(n,bool); bd[u[c==1].reshape(-1)]=True
    Ma=garment.areas(T2,X,n); Lc=garment.lap(T2,n,X); lu=sl.splu((ss.diags(np.where(bd,0,sg**2/2/np.maximum(Ma,1e-12)))@Lc+ss.identity(n)).tocsc()); Y=np.column_stack([lu.solve(X[:,k]) for k in range(3)])
    g=lambda v,a,b: np.clip((v-a)/(b-a),0,1)**2*(3-2*np.clip((v-a)/(b-a),0,1)); w=g(t[ids],.82,.90)*(1-g(t[ids],1.015,1.06))*(1-g(x[ids],.034,.066))*(1-g(R[ids,1],-.055,-.02)); Q=P.copy(); Q[ids]=X+(Y-X)*w[:,None]; k=ids[w>1e-4]; return Q,cc.vnormals(Q,B.F3),(P[k],Q[k]-P[k])
def construire(nom,verbeux=True):
    t=time.time(); B=mb.base(); sp=mm.MODELES[nom]; BP,BN,creux=adoucir(B); S={}
    for d in sp.get('sous',[]): g=piece(B,mm.DESSOUS[d],BP,BN); S[d]=g; BP,BN=mt.habiller(B,BP,g)
    G=piece(B,sp,BP,BN); G['sous']=S; G['nom']=nom; G['creux']=creux; param.param(G)
    if verbeux: print(nom,'sommets',len(G['R']),'boucles',[len(l) for l in G['loops']][:6],'dessous',list(S),round(time.time()-t,1),'s')
    return G
if __name__=='__main__':
    for n in sys.argv[1:]: G=construire(n); pickle.dump(G,open(f'/home/claude/w3d/out/m_{n}.pkl','wb'))
