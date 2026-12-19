"""GLB web d'un modèle : toutes les couleurs (KHR_materials_variants), peau, dessous, finitions. m_glb.py modele[,modele]"""
import sys,json,pickle,ctypes,time,os; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, cv2
from PIL import Image
from scipy.spatial import cKDTree
import glb,features,cc,garment,shape,param, m_scene, m_modeles as mm, m_couleurs as mc, m_finitions as mf, m_fermetures as fx
from glb import Glb,Yup,split,nrm,g8,l2s,s2l
TX='/home/claude/w3d/tex/'; WEB='/home/claude/w3d/web/m/'
_l=ctypes.CDLL('/home/claude/w3d/src/ao.so')
def occlusion(tri,P,N,nr=96,D=.26,ecart=.0012):
    a=np.ascontiguousarray(tri,np.float32); p=np.ascontiguousarray(P,np.float32); n=np.ascontiguousarray(N,np.float32); o=np.zeros(len(p),np.float32); c=lambda x:x.ctypes.data_as(ctypes.c_void_p); _l.ao(len(a),c(a),len(p),c(p),c(n),nr,ctypes.c_float(D),ctypes.c_float(ecart),c(o)); return o
def lisser(P,o,k=14,s=.0055): d,q=cKDTree(P).query(P,k=k); w=np.exp(-(d/s)**2)+1e-9; return (o[q]*w).sum(1)/w.sum(1)
def lisser_vers(P,o,Q,k=6): d,q=cKDTree(P).query(Q,k=k); w=1/(d+1e-4)**2; return (o[q]*w).sum(1)/w.sum(1)
class G2(Glb):
    def __init__(s,nom,ORD):
        super().__init__(); s.nv=len(ORD); s.j['scenes'][0]['name']=nom; s.j['extensions']['KHR_materials_variants']['variants']=[dict(name=n) for n in ORD]
    def tex(s,im,name,q=None): return super().tex(im,name,q)
    def mesh(s,name,V,N,UV,T,mats,col=None,uv2=None):
        at=dict(POSITION=s.acc(V.astype(np.float32),'VEC3',5126,34962,True),NORMAL=s.acc(N.astype(np.float32),'VEC3',5126,34962),TEXCOORD_0=s.acc(UV.astype(np.float32),'VEC2',5126,34962))
        if uv2 is not None: at['TEXCOORD_1']=s.acc(uv2.astype(np.float32),'VEC2',5126,34962)
        if col is not None: at['COLOR_0']=s.acc(col.astype(np.float32),'VEC3',5126,34962)
        p=dict(attributes=at,indices=s.acc(T.reshape(-1).astype(np.uint32),'SCALAR',5125,34963),mode=4)
        if isinstance(mats,list): p['material']=mats[0]; p['extensions']=dict(KHR_materials_variants=dict(mappings=[dict(material=m,variants=[i]) for i,m in enumerate(mats)]))
        else: p['material']=mats
        s.j['meshes'].append(dict(name=name,primitives=[p])); s.j['nodes'].append(dict(name=name,mesh=len(s.j['meshes'])-1)); s.j['scenes'][0]['nodes'].append(len(s.j['nodes'])-1)
def split2(F,U0,U1,*attr):
    k=np.column_stack([F.reshape(-1),np.round(np.hstack([U0.reshape(-1,2)*65536,U1.reshape(-1,2)*8192])).astype(np.int64)]); u,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); return inv.reshape(F.shape),U0.reshape(-1,2)[ix],U1.reshape(-1,2)[ix],[a[u[:,0]] for a in attr]
tq_=lambda F: np.vstack([F[:,[0,1,2]],F[:,[0,2,3]]])
E=lambda c:[round(float(x),4) for x in np.clip(c,0,1)]
def lin(h): return s2l(np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.)
def orienter(v,f,u,massif,tg,X,Ng):
    """tous les morceaux tournés vers l'extérieur ; normales lissées"""
    tq=tq_(f); uq=np.vstack([u[:,[0,1,2]],u[:,[0,2,3]]]); uu,iv=np.unique(np.round(v/2e-7).astype(np.int64),axis=0,return_inverse=True); iv=iv.ravel(); vw=np.zeros((len(uu),3)); vw[iv]=v; cp=garment.components(iv[tq],len(uu)); ct=cp[iv[tq[:,0]]]; fc=v[tq].mean(1); fn=np.cross(v[tq[:,1]]-v[tq[:,0]],v[tq[:,2]]-v[tq[:,0]]); nc=cp.max()+1
    if massif: cnt=np.bincount(ct,minlength=nc); cen=np.column_stack([np.bincount(ct,fc[:,k],nc) for k in range(3)])/np.maximum(cnt,1)[:,None]; s=np.bincount(ct,np.einsum('ij,ij->i',fc-cen[ct],fn),nc)
    else:
        dd,ii=tg.query(fc); h=np.einsum('ij,ij->i',fc-X[ii],Ng[ii]); med=np.zeros(nc)
        for q in range(nc): k=ct==q; med[q]=np.median(h[k]) if k.any() else 0
        s=np.bincount(ct,np.clip(h-med[ct],0,None)*np.einsum('ij,ij->i',fn,Ng[ii]),nc)
    inv=s[ct]<0; tq[inv]=tq[inv][:,[0,2,1]]; uq[inv]=uq[inv][:,[0,2,1]]; return tq,uq,cc.vnormals(vw,iv[tq])[iv]
def imprime(nom,S=1024):
    """léopard répétable : taches fendues autour d'un cœur plus clair ; tuile de 0,1139 m"""
    p=mc.IMPRIMES[nom]; h2=lambda h:np.array([int(h[i:i+2],16) for i in(1,3,5)],np.float32); r=np.random.default_rng(5 if 'Brown' in nom else 11); mm_=S/113.9; im=np.zeros((S,S,3),np.float32)+h2(p['fond']); n=int(round(113.9/p['pas'])); pa=113.9/n
    def forme(a,pts,v):
        for dx in(-S,0,S):
            for dy in(-S,0,S): cv2.fillPoly(a,[np.round((pts+[dx,dy])*16).astype(np.int32).reshape(-1,1,2)],v,cv2.LINE_AA,4)
    co=np.zeros((S,S),np.float32); ta=np.zeros((S,S),np.float32)
    for j in range(n):
        for i in range(n):
            c=np.array([(i+.5+(j%2)*.5+r.uniform(-.2,.2))*pa,(j+.5+r.uniform(-.2,.2))*pa])*mm_; R=pa*p.get('r',.37)*mm_*r.uniform(.85,1.12); el=r.uniform(.72,1.); an=r.uniform(0,np.pi); t=np.linspace(0,2*np.pi,40,endpoint=False); ph=r.uniform(0,6.28,3); rr=R*(1+.10*np.cos(2*t+ph[0])+.08*np.cos(3*t+ph[1])); M=np.array([[np.cos(an),-np.sin(an)],[np.sin(an),np.cos(an)]]); f=lambda q,tt:c+(np.column_stack([q*np.cos(tt),q*el*np.sin(tt)]))@M.T
            forme(co,f(rr*.80,t),1.); k=r.integers(2,4); a0=r.uniform(0,6.28)
            for s_ in range(k):
                w=2*np.pi/k; t2=np.linspace(a0+s_*w+.22,a0+(s_+1)*w-.22,22); e=np.sin(np.linspace(0,np.pi,22))**.45; q=np.interp(t2%(2*np.pi),t,rr,period=2*np.pi); ep=R*p.get('ep',.40)*e*r.uniform(.8,1.15); forme(ta,np.vstack([f(q+ep*.45,t2),f(q-ep*.55,t2)[::-1]]),1.)
            c2=c+np.array([pa*.5,pa*.48])*mm_+r.uniform(-.1,.1,2)*pa*mm_; q=pa*.10*mm_*(1+.3*np.cos(2*t+ph[2])); forme(ta,c2+np.column_stack([q*np.cos(t),q*.7*np.sin(t)]),1.)
    co=cv2.GaussianBlur(co,(0,0),1.)[...,None]; ta=cv2.GaussianBlur(ta,(0,0),1.)[...,None]; im=im*(1-co)+h2(p['coeur'])*co; im=im*(1-ta)+h2(p['tache'])*ta; return np.clip(im,0,255)
TUILE=.145*2*np.pi/8
def uv_imprime(G):
    """l'imprimé est coupé comme un vrai tissu : un panneau devant, un panneau dos, sans étirement, raccord sur les côtés"""
    import scipy.sparse as sp, scipy.sparse.linalg as sl
    T,X=G['T'],G['X']; au=np.abs(G['uvc'][:,:,0]).mean(1); out=np.zeros((len(T),3,2)); c=X[T].mean(1)
    for dos in(False,True):
        k=(au>.55)==dos; t0=T[k]; u_,inv=np.unique(t0,return_inverse=True); t=inv.reshape(-1,3); x=X[u_]; n=len(u_); tn=np.cross(x[t[:,1]]-x[t[:,0]],x[t[:,2]]-x[t[:,0]]); tn/=np.maximum(np.linalg.norm(tn,axis=1,keepdims=True),1e-14); th=np.column_stack([-tn[:,1],tn[:,0],np.zeros(len(t))]); ex=np.array([-1. if dos else 1.,0,0]); ex=ex-tn*(tn@ex)[:,None]; ac=th+.35*ex; ac/=np.maximum(np.linalg.norm(ac,axis=1,keepdims=True),1e-9); al=np.cross(tn,ac); L=garment.lap(t,n,x).tocsr(); lu=sl.splu((L+sp.identity(n)*1e-8).tocsc()); res=[]
        for dr in(ac,al):
            rhs=np.zeros(n)
            for i in range(3):
                a,b,d=t[:,i],t[:,(i+1)%3],t[:,(i+2)%3]; e1=x[a]-x[d]; e2=x[b]-x[d]; w=np.clip(.5*np.einsum('ij,ij->i',e1,e2)/np.maximum(np.linalg.norm(np.cross(e1,e2),axis=1),1e-14),1e-3,50); q=np.einsum('ij,ij->i',x[b]-x[a],dr)*w; np.add.at(rhs,b,q); np.add.at(rhs,a,-q)
            res.append(lu.solve(rhs))
        m=np.abs(x[:,0])<.004; res[0]-=res[0][m].mean(); res[1]+=(x[:,2]-res[1]).mean(); out[k]=np.stack([res[0][t],res[1][t]],2)
    return out/TUILE
def carte_imprime(G,nom,W,H):
    """imprimé ramené sur le patron"""
    uv=features.atlas_uv(G); m2=uv_imprime(G); img,m=param.raster(uv,m2.astype(np.float32),W,H); t=imprime(nom); S=len(t); q=np.where(m[...,None],img,0)%1.; r=cv2.remap(np.pad(t,((0,2),(0,2),(0,0)),'wrap'),(q[...,0]*S).astype(np.float32),((1-q[...,1])%1.*S).astype(np.float32),cv2.INTER_LINEAR); return features.dilate(r.astype(np.float32),m,24)[::-1],m
def construire(nom):
    t0=time.time(); sp=mm.MODELES[nom]; ORD=mc.COLORIS[nom]; G=pickle.load(open(f'/home/claude/w3d/out/m_{nom}.pkl','rb')); tr,_=pickle.load(open(f'/home/claude/w3d/out/mt_{nom}_w.pkl','rb')); _,info=pickle.load(open(f'/home/claude/w3d/out/mt_{nom}.pkl','rb')); Z=np.load(f'/home/claude/w3d/out/mf_{nom}.npz'); m=Z['mask']; g=G2(sp['nom'],ORD); H_=sp.get('dentelle',0.); ti=sp.get('tissu','maille'); sous=G['sous']
    TE={c:[lin(h) for h in mc.teintes(c,nom)] for c in ORD if c not in mc.IMPRIMES}
    for c in mc.IMPRIMES:
        if c in ORD: q=lin(mc.IMPRIMES[c]['tache' if 'Brown' in c else 'fond']); TE[c]=[q,q*1.1,q,q*1.1,q,q]
    P,F,FT,UVs=m_scene.peau(G,info,2,H_); dedans=m_scene.peau.dedans; X,T=G['X'],G['T']; N=cc.vnormals(X,T); Np=cc.vnormals(P,F); tri=np.vstack([X[T],P[tq_(F)]]+[q['X'][q['T']] for q in sous.values()]); r=np.random.default_rng(1)
    def aos(V,Nn,n=30000,s=.0055):
        if len(V)<=n: return lisser(V,occlusion(tri,V,Nn),8,s)
        ix=r.choice(len(V),n,replace=False); o=occlusion(tri,V[ix],Nn[ix]); d,q=cKDTree(V[ix]).query(V,k=12); w=np.exp(-(d/s)**2)+1e-9; return (o[q]*w).sum(1)/w.sum(1)
    av=np.clip(aos(X,N),0,1); oc=.16+.84*av**1.15; CO=np.column_stack([oc]*3)
    # ---- textures du tissu
    W,H=2048,1536; R=lambda a,w=W,h=H,i=cv2.INTER_AREA: cv2.resize(a,(w,h),interpolation=i); dl=lambda k,n=40: features.dilate(Z[k],m,n)[::-1].copy(); SU=cv2.GaussianBlur(features.dilate(Z['SU'],m,40),(0,0),9)[::-1]; SV=cv2.GaussianBlur(features.dilate(Z['SV'],m,40),(0,0),9)[::-1]
    tn=g.tex(nrm(R(dl('h')),np.clip(R(SU.copy())*2,.12,2),np.clip(R(SV.copy())*2,.12,2),1.25),'maille_relief'); sh,dk=R(dl('sheer')),R(dl('dark')); tt=lambda i,sx,sy,**k: dict(index=i,extensions=dict(KHR_texture_transform=dict(scale=[sx,sy])),**k)
    rr=np.random.default_rng(4); st=cv2.resize(rr.normal(size=(14,1024)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); ba=cv2.resize(rr.normal(size=(560,36)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); ks=.016 if ti=='maille' else .006; gr=(1+ks*(st*.6+ba*.5*(.25+sh))*(1-np.abs((np.arange(W)+.5)/W*2-1)**36)[None].astype(np.float32))*(1-.42*dk)
    tex16=lambda f,w,amp: nrm(cv2.resize(cv2.imread(TX+f,-1).astype(np.float32)/65535*amp,(256,256),interpolation=cv2.INTER_AREA),w[0]/256,w[1]/256)
    fin=('filet16.png',(8*.92,8*.80),.075) if ti=='filet' else ('maille16.png',(7.2,6.2),.085); tkn=g.tex(tex16(*fin),'maille_fine'); need=set(tr); tsn=g.tex(tex16('satin16.png',(4,4),.05),'satin_relief') if need&{'bretelles','patte_agrafes','galon'} else None
    K=1.13; partage=ti!='filet'; tex_b={}
    if partage: f=(sh*.8)[...,None]; ton=(1+(K-1)*f)*gr[...,None]; mx=1.16; tb=g.tex(Image.fromarray(np.repeat(g8(l2s(ton/mx)),3,2)),'maille_ton')
    mat={k:[] for k in('maille','uni','biais','satin','boucle','gousset','galon','dentelle')}
    if need&{'biais'}:
        tw=256; y,x=np.mgrid[0:tw,0:128].astype(np.float32); xm=x/128*6; ym=y/tw*14.5; hb=.026*np.cos(2*np.pi*(xm/.75+ym/.75)); cb=np.ones_like(hb)
        for yc in(2.55,7.25): s_=((xm+.35)%3.0); on=(s_<2.35); d=np.abs(ym-yc); pr=np.sqrt(np.clip(np.sin(np.clip(s_/2.35,0,1)*np.pi),0,1)); hb+=-.16*np.exp(-(d/.55)**2)+on*pr*.30*np.exp(-(d/.24)**2); cb+=on*pr*.16*np.exp(-(d/.26)**2)-.14*np.exp(-(d/.6)**2)*(1-on*pr*np.exp(-(d/.26)**2))
        tbn=g.tex(nrm(hb,6/128,14.5/tw),'biais_relief'); tbc=g.tex(Image.fromarray(np.dstack([g8(l2s(cb/1.16))]*3)),'biais_piqure')
    if H_:
        op=cv2.resize(cv2.imread(TX+'dentelle_op.png',0),(1024,640),interpolation=cv2.INTER_AREA); hd=cv2.resize(cv2.imread(TX+'dentelle16.png',-1).astype(np.float32)/65535,(1024,640),interpolation=cv2.INTER_AREA); to=g.tex(Image.fromarray(np.dstack([g8(.80+.20*hd)]*3+[op])),'dentelle_dessin'); tdn=g.tex(nrm(hd*.55,96/1024,60/640),'dentelle_relief')
    ru={'maille':.61,'lisse':.60,'filet':.68}[ti]; amp={'maille':.44,'lisse':.24,'filet':.42}[ti]; pas={'maille':[150.,130.8],'lisse':[150.,130.8],'filet':[125.,127.5]}[ti]
    for k in ORD:
        pl,le,bi,br,ou,bo=TE[k]; noir=float(pl.mean())<.03; she=dict(sheenColorFactor=E(pl*.55+.035 if not noir else pl*.6+.012),sheenRoughnessFactor=.45); spe=dict(specularFactor=.66 if ti!='lisse' else .62); ex=lambda: dict(KHR_materials_sheen=she,KHR_materials_specular=spe); pbr=lambda c,rg,**q: dict(baseColorFactor=E(c)+[1],metallicFactor=0,roughnessFactor=rg,**q)
        if k in mc.IMPRIMES: bt=g.tex(Image.fromarray(cv2.resize(imprime(k),(640,640),interpolation=cv2.INTER_AREA).astype(np.uint8)),'imprime_'+k.lower().replace(' ','_')); fac=[1,1,1]
        elif partage: bt=tb; fac=pl*mx
        else: pe=np.array([.60,.33,.22]); kp=.075 if noir else .20; col=pl*(1-sh[...,None])+(pl*(1-kp)+pe*kp)*sh[...,None]; bt=g.tex(Image.fromarray(g8(l2s(col*gr[...,None]))),'maille_'+k.lower()); fac=[1,1,1]
        g.mat(name='Maille '+k,pbrMetallicRoughness=pbr(fac,ru,baseColorTexture=dict(index=bt,**(dict(texCoord=1) if k in mc.IMPRIMES else {}))),normalTexture=dict(index=tn,scale=1.),extensions=ex(),extras=dict(fine='maille_fine',pas=pas,amp=amp,**(dict(ton='maille_ton',gain=mx) if k in mc.IMPRIMES else {}))); mat['maille'].append(len(g.j['materials'])-1)
        gl=mc.GALON.get((nom,k)); ga=lin(gl) if gl else bi
        def add(q,**z): mat[q].append(g.mat(**z))
        if need&{'biais'}: add('biais',name='Biais '+k,pbrMetallicRoughness=dict(baseColorFactor=E(bi*1.16)+[1],baseColorTexture=tt(tbc,1/.006,1/.0145),metallicFactor=0,roughnessFactor=.6),normalTexture=tt(tbn,1/.006,1/.0145,scale=1.),extensions=ex())
        add('uni',name='Finition '+k,pbrMetallicRoughness=pbr(ou,.62 if ti!='lisse' else .60),normalTexture=tt(tkn,1/.0072,1/.0062,scale=1. if ti=='maille' else .5),extensions=ex())
        add('gousset',name='Gousset '+k,pbrMetallicRoughness=pbr(pl,.64),normalTexture=tt(tkn,1/.0072,1/.0062,scale=.5),extensions=ex())
        if 'bretelles' in need: add('satin',name='Bretelle '+k,pbrMetallicRoughness=pbr(br,.44),normalTexture=tt(tsn,1/.004,1/.004,scale=1.),extensions=dict(KHR_materials_sheen=she))
        if need&{'boucles','dents','curseur'}: add('boucle',name='Boucle '+k,pbrMetallicRoughness=pbr(bo,.30))
        if need&{'patte_agrafes','galon'}: add('galon',name='Galon '+k,pbrMetallicRoughness=pbr(ga,.58),normalTexture=tt(tsn,1/.004,1/.004,scale=1.),extensions=ex())
        if H_: add('dentelle',name='Dentelle '+k,pbrMetallicRoughness=dict(baseColorFactor=E(ga*1.1)+[1],baseColorTexture=dict(index=to),metallicFactor=0,roughnessFactor=.64),normalTexture=dict(index=tdn,scale=1.),alphaMode='BLEND',doubleSided=True,extensions=ex())
    # ---- géométrie du body
    uv=features.atlas_uv(G); uvg=uv.copy(); uvg[:,:,1]=1-uvg[:,:,1]; gs=G['ilot'].copy(); ga=np.ones(len(T),bool)
    if H_: ga,Td,Ud=fx.zone_dentelle(G,H_); Ud=Ud.copy(); Ud[:,:,1]=1-Ud[:,:,1]; t,u,(V,n_,c_)=split(Td,Ud,X+N*.0003,N,CO); g.mesh('Body_dentelle',Yup(V),Yup(n_),u,t,mat['dentelle'],c_)
    k=~gs&ga
    if any(c in mc.IMPRIMES for c in ORD): Ui=uv_imprime(G); Ui[:,:,1]*=-1; t,u,u1,(V,n_,c_)=split2(T[k],uvg[k],Ui[k],X,N,CO); g.mesh('Body_maille',Yup(V),Yup(n_),u,t,mat['maille'],c_,u1)
    else: t,u,(V,n_,c_)=split(T[k],uvg[k],X,N,CO); g.mesh('Body_maille',Yup(V),Yup(n_),u,t,mat['maille'],c_)
    k=gs&ga
    if k.any(): gu=np.stack([G['R'][T[k]][:,:,0],G['R'][T[k]][:,:,1]],2); t,u,(V,n_,c_)=split(T[k],gu,X,N,CO); g.mesh('Body_gousset',Yup(V),Yup(n_),u,t,mat['gousset'],c_)
    tg=cKDTree(X); GR=dict(biais='biais',ourlets='uni',bord_cru='uni',pattes='uni',rabat='uni',ruban_zip='uni',bretelles='satin',boucles='boucle',dents='boucle',curseur='boucle',patte_agrafes='galon',galon='galon'); metal=None; massif={'boucles','agrafes','pressions','dents','curseur'}
    for part,(v,f,u) in tr.items():
        if part.startswith('sous_') or part=='piqures': continue
        tq,uq,nv=orienter(v,f,u,part in massif,tg,X,N); t,u2,(V,n_)=split(tq,uq,v,nv)
        if part in('agrafes','pressions'):
            if metal is None: metal=g.mat(name='Métal',pbrMetallicRoughness=dict(baseColorFactor=[.62,.60,.58,1],metallicFactor=1.,roughnessFactor=.32))
            ms=metal
        else: ms=mat[GR[part]]
        g.mesh('Body_'+part,Yup(V),Yup(n_),u2,t,ms)
    # ---- dessous de présentation
    for k,q in sous.items():
        c=mc.s2l(np.array(mc.PEAU)/255.)*np.array([.91,.845,.835]) if k=='short' else lin('#EFE7DC'); ms=g.mat(name='Dessous '+k,pbrMetallicRoughness=dict(baseColorFactor=E(c)+[1],metallicFactor=0,roughnessFactor=.72 if k=='short' else .6),normalTexture=tt(tkn,1/.0072,1/.0062,scale=.5),extensions=dict(KHR_materials_sheen=dict(sheenColorFactor=E(c*.35),sheenRoughnessFactor=.5),KHR_materials_specular=dict(specularFactor=.5)))
        Xq,Tq=q['X'],q['T']; Nq=cc.vnormals(Xq,Tq); a=np.clip(aos(Xq,Nq,16000),0,1); co=.22+.78*a; CC=np.column_stack([co,co**1.12,co**1.2]); t,u,(V,n_,c_)=split(Tq,mf.plat_uv(q),Xq,Nq,CC); g.mesh('Dessous_'+k,Yup(V),Yup(n_),u,t,ms,c_); v,f,u=tr['sous_'+k]; tk=cKDTree(Xq); tq,uq,nv=orienter(v,f,u,False,tk,Xq,Nq); cv=CC[tk.query(v)[1]]; t,u2,(V,n_,c_)=split(tq,uq,v,nv,cv); g.mesh('Dessous_bord_'+k,Yup(V),Yup(n_),u2,t,ms,c_)
    # ---- peau
    tq=tq_(F); uc=UVs[FT]; uq=np.vstack([uc[:,[0,1,2]],uc[:,[0,2,3]]]).copy(); uq[:,:,1]=1-uq[:,:,1]; vis=np.where(~dedans)[0]; a=np.ones(len(P)); ov=np.clip(occlusion(tri,P[vis],Np[vis],nr=72),0,1); a[vis]=lisser(P[vis],ov,9,.006); a[dedans]=lisser_vers(P[vis],a[vis],P[dedans]); w=np.array([.34,.46,.54]); CP=(1-w*(1-a[:,None]))*(.30+.70*a[:,None]**.8)
    ck=np.asarray(Image.open(TX+'peau_entiere.png').convert('RGB')).astype(np.float32)/255; mk=ck.sum(2)>.02; lk=features.dilate(s2l(ck).astype(np.float32),mk,14); tsk=g.tex(Image.fromarray(g8(l2s(cv2.resize(lk,(1024,1024),interpolation=cv2.INTER_AREA)))),'peau_couleur')
    S=512; q=np.random.default_rng(2).random((2300,2))*S; yy,xx=np.mgrid[0:S,0:S]; d,_=cKDTree(q,boxsize=S).query(np.column_stack([xx.ravel(),yy.ravel()]).astype(float),k=2); e=(d[:,1]-d[:,0]).reshape(S,S).astype(np.float32); hp=np.clip(e/5.,0,1)*.085; tpn=g.tex(nrm(cv2.GaussianBlur(np.tile(hp,(3,3)),(0,0),.9)[S:2*S,S:2*S],.42,.42),'peau_grain')
    pe=lambda **q: g.mat(pbrMetallicRoughness=dict(baseColorTexture=dict(index=tsk),metallicFactor=0,roughnessFactor=.56),normalTexture=tt(tpn,15,15,scale=.8),extensions=dict(KHR_materials_specular=dict(specularFactor=.75),KHR_materials_sheen=dict(sheenColorFactor=[.10,.055,.04],sheenRoughnessFactor=.5)),**q); mp=pe(name='Peau'); mv=pe(name='Peau fondu',alphaMode='BLEND'); z=P[:,2]; zn0,zn1,zl0,zl1=.572,.618,-.455,-.575; al=np.clip((zn1-z)/(zn1-zn0),0,1)*np.clip((z-zl1)/(zl0-zl1),0,1); full=(al[tq]>.999).all(1); zero=(al[tq]<.002).all(1); cut=~full&~zero; cx=P[tq].mean(1)
    def put(nm,s_,ma): t,u,(V,n_,c_)=split(tq[s_],uq[s_],P,Np,CP); g.mesh(nm,Yup(V),Yup(n_),u,t,ma,c_)
    put('Corps',full,mp); put('Corps_cou',cut&(cx[:,2]>0),mv); put('Corps_jambe_G',cut&(cx[:,2]<0)&(cx[:,0]>0),mv); put('Corps_jambe_D',cut&(cx[:,2]<0)&(cx[:,0]<=0),mv)
    os.makedirs(WEB,exist_ok=True); g.save(WEB+nom+'.brut.glb'); print(nom,'brut',round(os.path.getsize(WEB+nom+'.brut.glb')/1e6,1),'Mo',len(ORD),'couleurs',round(time.time()-t0,1),'s')
if __name__=='__main__':
    for n in sys.argv[1].split(','): construire(n)
