"""Scène studio CurveSonnet (Blender 4.5) : corps, body, finitions, matières, lumière douce avant-gauche, fond #E7DFD5."""
import sys,pickle,time,os,json; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, bpy, bl
from mathutils import Vector
from scipy.spatial import cKDTree
import shape,cc,garment,trims,features
MM=.001; TX='/home/claude/w3d/tex/'
s2l=lambda h: tuple((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4) for c in [int(h[i:i+2],16)/255 for i in(1,3,5)])
# albédo (linéaire) de chaque coloris : maille pleine, maille légère, finitions, boucles
COL=json.load(open('/home/claude/w3d/src/couleurs.json'))
def skin_mesh(G,info,level=3):
    M=shape.M; V0,VP=G['V0'],G['VP']; F=M.F; c=V0[F].mean(1); bd=G['loops']; X=G['X']; S1,F1=cc.subdiv(F,len(V0),1)
    # faces de cage visibles
    hip=V0[M.meta['joints']['foot.L____head']].mean(0)[2]; arm=np.load('/home/claude/w3d/out/arm.npy')
    edge=np.vstack([X[l] for l in bd]); te=cKDTree(edge); tg=cKDTree(X); Ng=cc.vnormals(X,G['T'])
    q=VP[F].mean(1); de=te.query(q)[0]; dg,ig=tg.query(q); under=(dg<.028)&(np.einsum('ij,ij->i',X[ig]-q,Ng[ig])>-.001)&(arm[F].max(1)<.5); hide=under&(de>.032)
    keep=(~hide)&(c[:,2]>hip+.02)&(c[:,2]<G['zst']+.205)
    vk=np.zeros(len(V0),bool); vk[F[keep].reshape(-1)]=True; k2=vk[F].any(1); vk[F[k2].reshape(-1)]=True; k2=vk[F].any(1); idx=np.where(k2)[0]; S,FL,FT,UV=cc.subdiv(F[k2],len(V0),level,M.FT[k2],M.UV); ch=np.repeat(keep[idx],4**level); FL=FL[ch]; FT=FT[ch]; P=S@VP; u=np.unique(FL); P_=P[u]; inv=np.zeros(len(P),int); inv[u]=np.arange(len(u)); FL=inv[FL]; N=cc.vnormals(P_,FL)
    # léger marquage du tissu sur la peau : bourrelet doux au bord, creux sous le biais et les bretelles
    d,i=te.query(P_); dg,ig=tg.query(P_); isb=np.zeros(len(X),bool)
    for l in bd: isb[l]=True
    ins=(~isb[ig])&(dg<.02)&(np.einsum('ij,ij->i',X[ig]-P_,Ng[ig])>-.0015); out=~ins
    top=np.zeros(len(edge),bool); top[:len(bd[0])]=True; amp=np.where(top[i],.00085,.0013); near=d<.06
    b=np.where(out,amp*(d/.0085)*np.exp(1-np.clip(d/.0085,0,20)),-.0005*np.clip(d/.004,0,1)-.0026*np.clip((d-.006)/.012,0,1)); b=np.where(near,b,0)
    for k in 'LR':
        st=info['bretelles'][k]; ds,_=cKDTree(st['P'][4:-14]).query(P_); b+=np.where(ds<.05,.00055*np.exp(-((ds-.0125)/.0042)**2)-.0005*np.exp(-(ds/.0068)**4),0)
    return P_+N*b[:,None],FL,FT,UV
# ---------- nœuds
def N_(nt,t,**k):
    n=nt.nodes.new(t)
    for a,b in k.items(): setattr(n,a,b)
    return n
def img(nt,p,cs='Non-Color',uv=None,scale=None,interp='Cubic',ext='REPEAT'):
    n=N_(nt,'ShaderNodeTexImage'); n.image=bpy.data.images.load(p,check_existing=True); n.image.colorspace_settings.name=cs; n.interpolation=interp; n.extension=ext
    if uv:
        u=N_(nt,'ShaderNodeUVMap'); u.uv_map=uv; s=u.outputs[0]
        if scale: m=N_(nt,'ShaderNodeVectorMath',operation='MULTIPLY'); nt.links.new(s,m.inputs[0]); m.inputs[1].default_value=(*scale,1); s=m.outputs[0]
        nt.links.new(s,n.inputs[0])
    return n
def mix(nt,f,a,b,mode='MIX'):
    m=N_(nt,'ShaderNodeMix',data_type='RGBA',blend_type=mode); L=nt.links
    for s,v in((0,f),(6,a),(7,b)):
        if hasattr(v,'links'): L.new(v,m.inputs[s])
        else: m.inputs[s].default_value=v if s==0 else (*v[:3],1)
    return m.outputs[2]
def math(nt,op,a,b=None,c=None):
    m=N_(nt,'ShaderNodeMath',operation=op)
    for i,v in enumerate((a,b,c)):
        if v is None: continue
        if hasattr(v,'links'): nt.links.new(v,m.inputs[i])
        else: m.inputs[i].default_value=v
    return m.outputs[0]
def bump(nt,h,dist,nrm=None,strength=1.):
    b=N_(nt,'ShaderNodeBump'); b.inputs['Strength'].default_value=strength; b.inputs['Distance'].default_value=dist; nt.links.new(h,b.inputs['Height'])
    if nrm: nt.links.new(nrm,b.inputs['Normal'])
    return b.outputs[0]
def mat(name):
    m=bpy.data.materials.new(name); m.use_nodes=True; nt=m.node_tree; return m,nt,nt.nodes['Principled BSDF']
def fabric(c,G,knit_amp=.085,tex='maille16.png',tuile=(150.,.00624)):
    m,nt,b=mat('Maille'); L=nt.links; rl=img(nt,TX+'relief16.png',uv='Patron'); z=img(nt,TX+'zones.png',uv='Patron',interp='Linear'); sp=N_(nt,'ShaderNodeSeparateColor'); L.new(z.outputs[0],sp.inputs[0]); sh,dk,ls=sp.outputs
    lo,hi=G['vrange']; hv=hi-lo+2*features.PAD; uv=N_(nt,'ShaderNodeUVMap'); uv.uv_map='Patron'
    st=N_(nt,'ShaderNodeTexNoise'); mp=N_(nt,'ShaderNodeVectorMath',operation='MULTIPLY'); L.new(uv.outputs[0],mp.inputs[0]); mp.inputs[1].default_value=(620,9,1); L.new(mp.outputs[0],st.inputs['Vector']); st.inputs['Detail'].default_value=2
    br=N_(nt,'ShaderNodeTexNoise'); mq=N_(nt,'ShaderNodeVectorMath',operation='MULTIPLY'); L.new(uv.outputs[0],mq.inputs[0]); mq.inputs[1].default_value=(26,420,1); L.new(mq.outputs[0],br.inputs['Vector']); br.inputs['Detail'].default_value=2
    sx=N_(nt,'ShaderNodeSeparateXYZ'); L.new(uv.outputs[0],sx.inputs[0]); rac=math(nt,'SUBTRACT',1.,math(nt,'POWER',math(nt,'ABSOLUTE',math(nt,'SUBTRACT',math(nt,'MULTIPLY',sx.outputs[0],2.),1.)),36.))
    col=mix(nt,math(nt,'MULTIPLY',sh,c.get('voile',1.)),c['plein'],c['leger']); g=math(nt,'ADD',1.,math(nt,'MULTIPLY',rac,math(nt,'ADD',math(nt,'MULTIPLY',math(nt,'SUBTRACT',st.outputs[0],.5),c['stries']),math(nt,'MULTIPLY',math(nt,'SUBTRACT',br.outputs[0],.5),math(nt,'MULTIPLY',c['stries']*1.1,math(nt,'ADD',.25,sh))))))
    g=math(nt,'MULTIPLY',g,math(nt,'SUBTRACT',1.,math(nt,'MULTIPLY',dk,.42))); cc_=N_(nt,'ShaderNodeCombineColor'); [L.new(g,cc_.inputs[i]) for i in range(3)]; L.new(mix(nt,1.,col,cc_.outputs[0],'MULTIPLY'),b.inputs['Base Color'])
    L.new(math(nt,'SUBTRACT',c['rug'],math(nt,'MULTIPLY',ls,.05)),b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=c['spec']; b.inputs['Sheen Weight'].default_value=c['velours']; b.inputs['Sheen Roughness'].default_value=.38; b.inputs['Sheen Tint'].default_value=(*c['velours_teinte'],1)
    kn=img(nt,TX+tex,uv='Patron',scale=(tuile[0],hv/tuile[1]),interp='Linear'); n1=bump(nt,kn.outputs[0],knit_amp*MM); n2=bump(nt,rl.outputs[0],2*MM,n1); L.new(n2,b.inputs['Normal']); return m
def trim(name,c,tex,sc,amp,rough,sheen,spec,noise=True):
    m,nt,b=mat(name); L=nt.links; b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=rough; b.inputs['Specular IOR Level'].default_value=spec; b.inputs['Sheen Weight'].default_value=sheen; b.inputs['Sheen Roughness'].default_value=.35; b.inputs['Sheen Tint'].default_value=(*[min(1,x*2+.15) for x in c],1)
    t=img(nt,TX+tex,uv='UVMap',scale=sc,interp='Linear'); L.new(bump(nt,t.outputs[0],amp*MM),b.inputs['Normal']); return m
def enamel(c):
    m,nt,b=mat('Boucles'); b.inputs['Base Color'].default_value=(*c,1); b.inputs['Roughness'].default_value=.28; b.inputs['Specular IOR Level'].default_value=.6; b.inputs['Coat Weight'].default_value=.5; b.inputs['Coat Roughness'].default_value=.12; return m
def skin(cfg):
    m,nt,b=mat('Peau'); L=nt.links; t=img(nt,TX+'peau.png','sRGB',uv='UVMap',interp='Cubic'); tc=N_(nt,'ShaderNodeTexCoord'); ob=tc.outputs['Object']
    def ns(scale,detail=3.,rough=.55): n=N_(nt,'ShaderNodeTexNoise'); n.inputs['Scale'].default_value=scale; n.inputs['Detail'].default_value=detail; n.inputs['Roughness'].default_value=rough; L.new(ob,n.inputs['Vector']); return n.outputs[0]
    a=ns(14.,3.); f=ns(260.,2.); g=math(nt,'ADD',1.,math(nt,'ADD',math(nt,'MULTIPLY',math(nt,'SUBTRACT',a,.5),.16),math(nt,'MULTIPLY',math(nt,'SUBTRACT',f,.5),.11)))
    mo=N_(nt,'ShaderNodeTexVoronoi',feature='F1'); mo.inputs['Scale'].default_value=21.; mo.inputs['Randomness'].default_value=1.; L.new(ob,mo.inputs['Vector']); se=N_(nt,'ShaderNodeSeparateColor'); L.new(mo.outputs['Color'],se.inputs[0]); dot=math(nt,'MULTIPLY',math(nt,'LESS_THAN',mo.outputs['Distance'],math(nt,'MULTIPLY',se.outputs[1],.030)),math(nt,'GREATER_THAN',se.outputs[0],.80)); fr=N_(nt,'ShaderNodeTexVoronoi',feature='F1'); fr.inputs['Scale'].default_value=120.; L.new(ob,fr.inputs['Vector']); sf=N_(nt,'ShaderNodeSeparateColor'); L.new(fr.outputs['Color'],sf.inputs[0]); fk=math(nt,'MULTIPLY',math(nt,'SUBTRACT',1.,math(nt,'MINIMUM',math(nt,'MULTIPLY',fr.outputs['Distance'],4.2),1.)),math(nt,'GREATER_THAN',sf.outputs[0],.72)); g=math(nt,'SUBTRACT',g,math(nt,'ADD',math(nt,'MULTIPLY',dot,.38),math(nt,'MULTIPLY',fk,.10)))
    cm=N_(nt,'ShaderNodeCombineColor'); L.new(g,cm.inputs[0]); L.new(math(nt,'POWER',g,1.25),cm.inputs[1]); L.new(math(nt,'POWER',g,1.4),cm.inputs[2]); L.new(mix(nt,1.,t.outputs[0],cm.outputs[0],'MULTIPLY'),b.inputs['Base Color'])
    b.inputs['Subsurface Weight'].default_value=cfg.get('sss',.85); b.inputs['Subsurface Radius'].default_value=(1.,.36,.20); b.inputs['Subsurface Scale'].default_value=cfg.get('sss_mm',2.6)*MM; b.subsurface_method='RANDOM_WALK'
    L.new(math(nt,'ADD',.50,math(nt,'MULTIPLY',math(nt,'SUBTRACT',ns(38.,3.),.5),.22)),b.inputs['Roughness']); b.inputs['Specular IOR Level'].default_value=.36
    vo=N_(nt,'ShaderNodeTexVoronoi',feature='DISTANCE_TO_EDGE'); vo.inputs['Scale'].default_value=950.; wv=N_(nt,'ShaderNodeVectorMath',operation='ADD'); L.new(ob,wv.inputs[0]); nw=N_(nt,'ShaderNodeTexNoise'); nw.inputs['Scale'].default_value=420.; L.new(ob,nw.inputs['Vector']); sc=N_(nt,'ShaderNodeVectorMath',operation='SCALE'); sc.inputs['Scale'].default_value=.0016; L.new(nw.outputs[1],sc.inputs[0]); L.new(sc.outputs[0],wv.inputs[1]); L.new(wv.outputs[0],vo.inputs['Vector'])
    n1=bump(nt,math(nt,'MINIMUM',vo.outputs[0],.25),.11*MM); n2=bump(nt,ns(210.,3.),.10*MM,n1); L.new(n2,b.inputs['Normal']); return m
def lights(k=1.,cfg={}):
    t=(0,0,.12); a=cfg; n0=set(bpy.data.objects)
    bl.area(a.get('key',(-1.75,-2.35,1.55)),t,1.7,a.get('kp',112)*k,(1,.972,.938),2.1,'Cle_avant_gauche'); bl.area((2.6,-1.9,.55),t,2.6,a.get('fp',11)*k,(1,.975,.95),2.6,'Debouche_droite')
    bl.area((1.75,2.1,1.25),(0,0,.15),1.1,a.get('rp',26)*k,(1,.98,.96),1.9,'Contour_droit'); bl.area((-2.1,1.7,.75),(0,0,.1),1.0,a.get('lp',13)*k,(1,.98,.96),1.9,'Contour_gauche'); bl.area((0,-.4,2.7),(0,0,.1),1.8,a.get('tp',14)*k,(1,.98,.95),1.8,'Plafond')
    w=bl.world((.93,.905,.88),a.get('wp',.30)*k)
    piv=bpy.data.objects.new('Studio_lumieres',None); bpy.context.scene.collection.objects.link(piv)
    for o in set(bpy.data.objects)-n0-{piv}: o.parent=piv
    return piv
def build(color='khaki',level=3,cfg={}):
    s=bl.reset(); G=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); out,info=pickle.load(open('/home/claude/w3d/out/t2.pkl','rb')); c={k:(tuple(v) if isinstance(v,list) else v) for k,v in COL[color].items()}
    co=bpy.data.collections.new('MT000459_MidThighSculpt'); s.collection.children.link(co)
    P,F,FT,UV=skin_mesh(G,info,level); sk=bl.mesh('Corps',P,F,mat=skin(cfg),uv=UV,FT=FT,coll=co)
    uv=features.atlas_uv(G); g=bl.mesh('Body_maille',G['X'],G['T'],mat=fabric(c,G),coll=co); l=g.data.uv_layers.new(name='Patron'); l.data.foreach_set('uv',uv.reshape(-1).astype(np.float32))
    MT={'biais':trim('Biais',c['biais'],'biais16.png',(1/.0075,1/.0075),.055,c['rug']-.02,c['velours']*.8,c['spec']),'piqures':trim('Piqures',[min(1,x*1.22+.004) for x in c['biais']],'satin16.png',(1/.001,1/.001),.01,.5,.1,.4),'bretelles':trim('Bretelle_satin',c['bretelle'],'satin16.png',(1/.004,1/.004),.030,.40,.18,.5),'boucles':enamel(c['boucle'])}
    MT['ourlets']=trim('Ourlet',c['ourlet'],'maille16.png',(1/.0072,1/.0062),.075,c['rug'],c['velours'],c['spec']); MT['pattes']=MT['biais']; MT['arche']=MT['biais']
    for k,(v,f,u) in out.items():
        o=bl.mesh('Body_'+k,v,f,mat=MT[k],coll=co); l=o.data.uv_layers.new(name='UVMap'); l.data.foreach_set('uv',u.reshape(-1).astype(np.float32))
    lights(1.,cfg); s.view_settings.view_transform='Standard'; s.view_settings.look='None'; s.view_settings.exposure=cfg.get('expo',0.); s.render.film_transparent=True
    s.cycles.max_bounces=8; s.cycles.diffuse_bounces=3; s.cycles.glossy_bounces=3; s.cycles.transmission_bounces=2; s.cycles.sample_clamp_indirect=6.; s.cycles.caustics_reflective=False; s.cycles.caustics_refractive=False; s.cycles.adaptive_threshold=cfg.get('seuil',.02); s.cycles.use_light_tree=True
    return G,info
VUES=dict(face=(0.,0.),dos=(180.,0.),trois_quarts=(-36.,2.),profil=(-90.,0.),trois_quarts_dos=(146.,2.))
def camera(v,H=1.08,zc=.078,dist=4.2,ar=.8,lens=None):
    az,el=VUES[v] if isinstance(v,str) else v; a,e=np.radians(az),np.radians(el); d=np.array([np.sin(a)*np.cos(e),-np.cos(a)*np.cos(e),np.sin(e)]); t=np.array([0,0,zc]); c=bl.cam(t+d*dist,t,name='Camera_'+str(v)); c.data.sensor_fit='VERTICAL'; c.data.sensor_height=36; c.data.lens=36*dist/H; return c
def eclairer(v):
    '''la lumière suit la prise de vue : toujours avant-gauche de l'image'''
    bpy.data.objects['Studio_lumieres'].rotation_euler=(0,0,np.radians(VUES[v][0]) if isinstance(v,str) else np.radians(v[0]))
def compose(p,out,bg='#E7DFD5'):
    from PIL import Image
    a=np.asarray(Image.open(p).convert('RGBA')).astype(np.float32)/255; b=np.array([int(bg[i:i+2],16) for i in(1,3,5)],np.float32)/255; r=a[...,:3]*a[...,3:]+b*(1-a[...,3:]); Image.fromarray((r*255+.5).astype(np.uint8)).save(out,quality=94) if out.endswith('jpg') else Image.fromarray((r*255+.5).astype(np.uint8)).save(out)
