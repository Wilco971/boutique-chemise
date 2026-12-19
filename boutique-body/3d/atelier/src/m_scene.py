"""Scène studio des modèles : corps, dessous, body, finitions ; mêmes lumières, même fond que le héros."""
import sys,os,pickle,time; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, bpy, bl, scene, cc, garment, shape, features
import m_modeles as mm, m_couleurs as mc, m_finitions as mf
from scipy.spatial import cKDTree
TX0='/home/claude/w3d/tex/'
def dossier(nom):
    d=TX0+'m_'+nom+'/'; os.makedirs(d,exist_ok=True)
    for f in('maille16.png','satin16.png','biais16.png','peau.png','filet16.png','dentelle16.png','dentelle_op.png'):
        if os.path.exists(TX0+f) and not os.path.exists(d+f): os.symlink(TX0+f,d+f)
    return d
def textures(nom):
    """relief et zones du patron -> images du modèle"""
    import cv2; d=dossier(nom); Z=np.load(f'/home/claude/w3d/out/mf_{nom}.npz'); m=Z['mask']; h=features.dilate(Z['h'],m,30); cv2.imwrite(d+'relief16.png',(np.clip((h/2+.5)[::-1],0,1)*65535+.5).astype(np.uint16)); A=np.dstack([features.dilate(Z[k],m,30) for k in('lisse','dark','sheer')]); cv2.imwrite(d+'zones.png',(np.clip(A,0,1)*255+.5).astype(np.uint8)[::-1])
def couches(G): return [g for g in G['sous'].values()]+[G]
def peau(G,info,level=3,H_=0.):
    """peau visible : faces cachées sous les pièces retirées, léger marquage aux bords"""
    M=shape.M; V0,VP=G['V0'],G['VP']; F=M.F; c=V0[F].mean(1); arm=np.load('/home/claude/w3d/out/arm.npy'); hip=V0[M.meta['joints']['foot.L____head']].mean(0)[2]; BA=None
    if H_: import m_fermetures as fx; BA=fx.bas(G)
    LC=couches(G); q=VP[F].mean(1); hide=np.zeros(len(F),bool); DD=[]
    for g in LC:
        X=g['X']; e=np.vstack([X[l] for l in g['loops'][:g['nb']]]); te=cKDTree(e); tg=cKDTree(X); Ng=cc.vnormals(X,g['T']); dg,ig=tg.query(q); bo=np.zeros(len(X),bool); bo[np.concatenate(g['loops'][:g['nb']])]=True; under=(~bo[ig])&(dg<.034)&(True if not(g is G and H_) else BA[ig]>H_+.036)&(np.einsum('ij,ij->i',X[ig]-q,Ng[ig])>-.001)&(arm[F].max(1)<.5); hide|=under&(te.query(q)[0]>.032); DD.append((X,e,te,tg,Ng,g))
    keep=(~hide)&(c[:,2]>hip+.02)&(c[:,2]<G['zst']+.205); vk=np.zeros(len(V0),bool); vk[F[keep].reshape(-1)]=True; k2=vk[F].any(1); vk[F[k2].reshape(-1)]=True; k2=vk[F].any(1); idx=np.where(k2)[0]; S,FL,FT,UV=cc.subdiv(F[k2],len(V0),level,M.FT[k2],M.UV); ch=np.repeat(keep[idx],4**level); FL=FL[ch]; FT=FT[ch]; P=S@VP
    if G.get('creux') is not None:      # bas du ventre : la peau suit le galbe adouci du tissu
        c0,c1=G['creux']; dc,ic=cKDTree(c0).query(P,k=4); wc=1/np.maximum(dc,1e-6)**2; wc/=wc.sum(1,keepdims=True); P=P+(c1[ic]*wc[...,None]).sum(1)*(1-np.clip((dc[:,0]-.002)/.004,0,1))[:,None]
    u=np.unique(FL); P_=P[u]; inv=np.zeros(len(P),int); inv[u]=np.arange(len(u)); FL=inv[FL]; N=cc.vnormals(P_,FL)
    b=np.zeros(len(P_)); inside=np.zeros(len(P_),bool); dmin=np.full(len(P_),9.)
    for X,e,te,tg,Ng,g in DD:
        d,i=te.query(P_); dg,ig=tg.query(P_); isb=np.zeros(len(X),bool)
        for l in g['loops'][:g['nb']]: isb[l]=True
        ins=(~isb[ig])&(dg<.03)&(np.einsum('ij,ij->i',X[ig]-P_,Ng[ig])>-.0015); inside|=ins; am=.00085 if g is G else .0004; near=d<.06; o=np.where(near&~ins,am*(d/.0085)*np.exp(1-np.clip(d/.0085,0,20)),0); b=np.maximum(b,o); dmin=np.where(ins,np.minimum(dmin,d),dmin)
    peau.dedans=inside.copy()
    b=np.where(inside,-.0005*np.clip(dmin/.004,0,1)-.0030*np.clip((dmin-.006)/.012,0,1),b)
    if H_:
        _,ig=cKDTree(G['X']).query(P_); w=(BA[ig]<H_+.012)&inside; b=np.where(w,np.maximum(b,-.0004),b)
    for k in info.get('bretelles',{}):
        st=info['bretelles'][k]; L=st.get('larg',.0145)/2; ds,_=cKDTree(st['P'][4:-14]).query(P_); b+=np.where((ds<.05)&~inside,.00055*np.exp(-((ds-L-.0053)/.0042)**2)-.0005*np.exp(-(ds/(L-.0005))**4),0)
    return P_+N*b[:,None],FL,FT,UV
def seconde_peau():
    """matière du short de présentation : jersey mat, un ton au-dessus de la peau"""
    c=mc.s2l(np.array(mc.PEAU)/255.)*np.array([.91,.845,.835]); m=scene.trim('Short seconde peau',tuple(c),'maille16.png',(1/.0072,1/.0062),.06,.72,.20,.22); return m
def lingerie(): return scene.trim('Lingerie ivoire',mc.cycles('Ivory')['plein'],'maille16.png',(1/.0072,1/.0062),.045,.55,.12,.32)
def tissu(c,G,sp):
    k=sp.get('tissu','maille')
    if k=='maille': return scene.fabric(c,G)
    import m_matieres; return getattr(m_matieres,k)(c,G,sp)
def build(nom,couleur,level=3,cfg={}):
    s=bl.reset(); s.render.use_persistent_data=True; sp=mm.MODELES[nom]; G=pickle.load(open(f'/home/claude/w3d/out/m_{nom}.pkl','rb')); out,info=pickle.load(open(f'/home/claude/w3d/out/mt_{nom}.pkl','rb')); c=mc.cycles(couleur if couleur not in mc.IMPRIMES else 'Cocoa',nom); scene.TX=dossier(nom)
    co=bpy.data.collections.new(sp['nom']); s.collection.children.link(co); H_=sp.get('dentelle',0.); P,F,FT,UV=peau(G,info,level,H_); bl.mesh('Corps',P,F,mat=scene.skin(cfg),uv=UV,FT=FT,coll=co)
    for k,g in G['sous'].items():
        mt=seconde_peau() if k=='short' else lingerie(); o=bl.mesh('Dessous_'+k,g['X'],g['T'],mat=mt,coll=co); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',mf.plat_uv(g).reshape(-1).astype(np.float32)); v,f,u=out['sous_'+k]; o=bl.mesh('Dessous_bord_'+k,v,f,mat=mt,coll=co); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',u.reshape(-1).astype(np.float32))
    ga=np.ones(len(G['T']),bool)
    if H_:
        import m_fermetures as fx, m_matieres; ga,Td,Ud=fx.zone_dentelle(G,H_); d=bl.mesh('Body_dentelle',G['X']+cc.vnormals(G['X'],G['T'])*.0003,Td,mat=m_matieres.dentelle(c),coll=co); l=d.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',Ud.reshape(-1).astype(np.float32))
    g=bl.mesh('Body_maille',G['X'],G['T'][ga],mat=tissu(c,G,sp),coll=co); l=g.data.uv_layers.new(name='Patron'); l.data.foreach_set('uv',features.atlas_uv(G)[ga].reshape(-1).astype(np.float32)); l=g.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',mf.plat_uv(G)[ga].reshape(-1).astype(np.float32))
    bi=scene.trim('Biais',c['biais'],'biais16.png',(1/.0075,1/.0075),.055,c['rug']-.02,c['velours']*.8,c['spec']); ou=scene.trim('Ourlet',c['ourlet'],'maille16.png',(1/.0072,1/.0062),.075,c['rug'],c['velours'],c['spec']); sa=scene.trim('Bretelle',c['bretelle'],'satin16.png',(1/.004,1/.004),.030,.40,.18,.5)
    MT=dict(biais=bi,pattes=bi,arche=bi,rabat=ou,ourlets=ou,bretelles=sa,boucles=scene.enamel(c['boucle']),piqures=scene.trim('Piqures',[min(1,x*1.22+.004) for x in c['biais']] if nom!='fullbody' else [x*.93 for x in c['galon']],'satin16.png',(1/.001,1/.001),.01,.5,.1,.4))
    for k,(v,f,u) in out.items():
        if k.startswith('sous_'): continue
        if k in('pressions','agrafes'): m,nt,b=scene.mat('Métal'); b.inputs['Base Color'].default_value=(.62,.60,.58,1); b.inputs['Metallic'].default_value=1.; b.inputs['Roughness'].default_value=.28
        elif k in MT: m=MT[k]
        else: import m_matieres; m=m_matieres.finition(k,c,G,sp)
        o=bl.mesh('Body_'+k,v,f,mat=m,coll=co); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',u.reshape(-1).astype(np.float32))
    scene.lights(1.,cfg); s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.render.film_transparent=True; y=s.cycles
    y.max_bounces=8; y.diffuse_bounces=3; y.glossy_bounces=3; y.transmission_bounces=2; y.sample_clamp_indirect=6.; y.caustics_reflective=False; y.caustics_refractive=False; y.adaptive_threshold=cfg.get('seuil',.02); y.use_light_tree=True; return G,info
if __name__=='__main__':
    # aperçu : modele couleur vues hauteur échantillons [niveau]
    n,col,vs,H,spp=sys.argv[1],sys.argv[2],sys.argv[3].split(','),int(sys.argv[4]),int(sys.argv[5]); t=time.time(); build(n,col,int(sys.argv[6]) if len(sys.argv)>6 else 2,{'seuil':.03}); print('scene',round(time.time()-t,1),'s')
    for v in vs: t=time.time(); c=scene.camera(v); scene.eclairer(v); f=f'/home/claude/w3d/out/mr_{n}_{v}'; bl.render(f+'.png',int(H*.8),H,spp,c,True); scene.compose(f+'.png',f+'.jpg'); print(v,round(time.time()-t,1),'s')
