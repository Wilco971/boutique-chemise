"""GLB web du MT000459 : 4 coloris (KHR_materials_variants), peau, finitions."""
import sys,json,struct,pickle,io; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, cv2
from PIL import Image
import features,cc,garment,shape,scene,trims
TX='/home/claude/w3d/tex/'; OUT='/home/claude/w3d/web/brut.glb'
l2s=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055); s2l=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4)
ORD=[('noir','Black'),('cocoa','Cocoa'),('jasper','Jasper'),('khaki','Khaki')]
class Glb:
    def __init__(s): s.bin=bytearray(); s.j=dict(asset=dict(version='2.0',generator='CurveSonnet Blender pipeline'),scene=0,scenes=[dict(name='MT000459 Mid-Thigh Sculpt',nodes=[])],nodes=[],meshes=[],materials=[],accessors=[],bufferViews=[],textures=[],images=[],samplers=[dict(magFilter=9729,minFilter=9987,wrapS=10497,wrapT=10497)],extensionsUsed=['KHR_materials_variants','KHR_materials_sheen','KHR_materials_specular','KHR_texture_transform'],extensions=dict(KHR_materials_variants=dict(variants=[dict(name=n) for _,n in ORD])))
    def view(s,b,t=None):
        while len(s.bin)%4: s.bin+=b'\0'
        v=dict(buffer=0,byteOffset=len(s.bin),byteLength=len(b)); 
        if t: v['target']=t
        s.bin+=b; s.j['bufferViews'].append(v); return len(s.j['bufferViews'])-1
    def acc(s,a,ty,ct,tg,mm=False):
        d=dict(bufferView=s.view(a.tobytes(),tg),componentType=ct,count=len(a) if ty!='SCALAR' else a.size,type=ty)
        if mm: d['min']=a.min(0).astype(float).tolist(); d['max']=a.max(0).astype(float).tolist()
        s.j['accessors'].append(d); return len(s.j['accessors'])-1
    def tex(s,im,name,q=None):
        b=io.BytesIO(); im.save(b,'PNG'); s.j['images'].append(dict(name=name,mimeType='image/png',bufferView=s.view(b.getvalue()))); s.j['textures'].append(dict(source=len(s.j['images'])-1,sampler=0,name=name)); return len(s.j['textures'])-1
    def mat(s,**k): s.j['materials'].append(k); return len(s.j['materials'])-1
    def mesh(s,name,V,N,UV,T,mats,col=None,node=True):
        at=dict(POSITION=s.acc(V.astype(np.float32),'VEC3',5126,34962,True),NORMAL=s.acc(N.astype(np.float32),'VEC3',5126,34962),TEXCOORD_0=s.acc(UV.astype(np.float32),'VEC2',5126,34962))
        if col is not None: at['COLOR_0']=s.acc(col.astype(np.float32),'VEC4',5126,34962)
        p=dict(attributes=at,indices=s.acc(T.reshape(-1).astype(np.uint32),'SCALAR',5125,34963),mode=4)
        if isinstance(mats,list): p['material']=mats[1]; p['extensions']=dict(KHR_materials_variants=dict(mappings=[dict(material=m,variants=[i]) for i,m in enumerate(mats)]))
        else: p['material']=mats
        s.j['meshes'].append(dict(name=name,primitives=[p])); s.j['nodes'].append(dict(name=name,mesh=len(s.j['meshes'])-1)); s.j['scenes'][0]['nodes'].append(len(s.j['nodes'])-1)
    def save(s,p):
        while len(s.bin)%4: s.bin+=b'\0'
        s.j['buffers']=[dict(byteLength=len(s.bin))]; J=json.dumps(s.j,separators=(',',':')).encode(); J+=b' '*((4-len(J)%4)%4); open(p,'wb').write(struct.pack('<4sII',b'glTF',2,12+8+len(J)+8+len(s.bin))+struct.pack('<I4s',len(J),b'JSON')+J+struct.pack('<I4s',len(s.bin),b'BIN\0')+bytes(s.bin))
Yup=lambda a: np.column_stack([a[:,0],a[:,2],-a[:,1]])   # Z haut -> Y haut, face vers +Z
def split(F,UVc,*attr):
    """sommets uniques par (sommet, uv)"""
    k=np.column_stack([F.reshape(-1),np.round(UVc.reshape(-1,2)*65536).astype(np.int64)]); u,ix,inv=np.unique(k,axis=0,return_index=True,return_inverse=True); return inv.reshape(F.shape),UVc.reshape(-1,2)[ix],[a[u[:,0]] for a in attr]
def nrm(h,su,sv,k=1.):
    """relief (mm) -> normale tangente ; ligne 0 = haut"""
    dx=cv2.Sobel(h,cv2.CV_32F,1,0,ksize=3)/8/su*k; dy=cv2.Sobel(h,cv2.CV_32F,0,1,ksize=3)/8/sv*k; n=np.dstack([-dx,dy,np.ones_like(h)]); n/=np.linalg.norm(n,axis=2,keepdims=True); return Image.fromarray((np.clip(n*.5+.5,0,1)*255+.5).astype(np.uint8))
g8=lambda a: (np.clip(a,0,1)*255+.5).astype(np.uint8)
def ombre(G,info,n=26000,nr=110,D=.26):
    """occlusion ambiante par sommet (lancer de rayons), continue d'une pièce à l'autre"""
    import bpy; from mathutils.bvhtree import BVHTree; from scipy.spatial import cKDTree
    X,T=G['X'],G['T']; N=cc.vnormals(X,T); P,F,_,_=scene.skin_mesh(G,info,1); tq=np.vstack([F[:,[0,1,2]],F[:,[0,2,3]]]); V=np.vstack([X,P]); B=BVHTree.FromPolygons(V.tolist(),np.vstack([T,tq+len(X)]).tolist())
    r=np.random.default_rng(1); near=np.where(np.linalg.norm(G['R']-np.array([0,-.015,G['zcr']]),axis=1)<.075)[0]; ix=np.unique(np.r_[r.choice(len(X),n,replace=False),r.choice(near,min(len(near),5000),replace=False)])
    g=(np.arange(nr)+.5)/nr; ph=np.arange(nr)*2.39996323; z=np.sqrt(1-g); rr=np.sqrt(g); H=np.column_stack([rr*np.cos(ph),rr*np.sin(ph),z]); o=np.zeros(len(ix)); rc=B.ray_cast
    for j,i in enumerate(ix):
        w=N[i]; t=np.cross(w,[0,0,1.] if abs(w[2])<.9 else [1.,0,0]); t/=np.linalg.norm(t); b=np.cross(w,t); dirs=(H[:,0:1]*t+H[:,1:2]*b+H[:,2:3]*w).tolist(); org=(X[i]+w*.0012).tolist(); s=0.
        for d in dirs:
            h=rc(org,d,D)
            if h[0] is not None: s+=1-h[3]/D
        o[j]=1-s/nr
    k=cKDTree(X[ix]); d,q=k.query(X,k=14); w=np.exp(-(d/.0055)**2)+1e-9; return (o[q]*w).sum(1)/w.sum(1)
def build():
    hx=lambda h:[float(s2l(np.array(int(h[i:i+2],16)/255.))) for i in(1,3,5)]
    WEBCOL=dict(noir=('#1B1A1D','#2B2526','#1D1C1F','#201F23','#1B1A1D','#18171A'),cocoa=('#5B3A33','#64403A','#5D3C35','#65423B','#5A3932','#5E3F38'),jasper=('#855F50','#8E6758','#876152','#906A5B','#835D4F','#8C6859'),khaki=('#C9A58C','#D3AD94','#CBA88F','#D2B19A','#C7A38A','#D0B29D'))
    G=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); tr=pickle.load(open('/home/claude/w3d/out/t2w.pkl','rb')); _,info=pickle.load(open('/home/claude/w3d/out/t2.pkl','rb')); C=json.load(open('/home/claude/w3d/src/couleurs.json'))
    for k,v in WEBCOL.items(): C[k].update(dict(zip(('plein','leger','biais','bretelle','ourlet','boucle'),map(hx,v))))
    g=Glb(); Z=np.load('/home/claude/w3d/out/feat.npz'); m=Z['mask']
    # ---- textures du body
    W,H=2048,1536; R=lambda a,w=W,h=H,i=cv2.INTER_AREA: cv2.resize(a,(w,h),interpolation=i)
    hh=features.dilate(Z['h'],m,40)[::-1].copy(); SU=cv2.GaussianBlur(features.dilate(Z['SU'],m,40),(0,0),9)[::-1]; SV=cv2.GaussianBlur(features.dilate(Z['SV'],m,40),(0,0),9)[::-1]; n=nrm(R(hh),np.clip(R(SU.copy())*2,.12,2),np.clip(R(SV.copy())*2,.12,2),1.25); tn=g.tex(n,'maille_relief')
    av=np.clip(ombre(G,info),0,1); print('ombre',av.min().round(2),np.median(av).round(2)); oc=.16+.84*av**1.15; CO=np.column_stack([oc,oc,oc,np.ones_like(oc)])
    sh,dk=[R(features.dilate(Z[k],m,40)[::-1].copy()) for k in('sheer','dark')]; r=np.random.default_rng(4); st=cv2.resize(r.normal(size=(14,1024)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); ba=cv2.resize(r.normal(size=(560,36)).astype(np.float32),(W,H),interpolation=cv2.INTER_CUBIC); M=[];E=lambda c:[round(float(x),4) for x in c]
    sets={k:[] for k in('maille','biais','uni','satin','boucle','gousset')}
    # ---- petites textures de finition
    tw=256; y,x=np.mgrid[0:tw,0:128].astype(np.float32); xm=x/128*6; ym=y/tw*14.5      # tuile 6 mm x 14,5 mm : deux rangs de piqûre
    hb=.026*np.cos(2*np.pi*(xm/.75+ym/.75)); cb=np.ones_like(hb)
    for yc in(2.55,7.25): s_=((xm+.35)%3.0); on=(s_<2.35); d=np.abs(ym-yc); pr=np.sqrt(np.clip(np.sin(np.clip(s_/2.35,0,1)*np.pi),0,1)); hb+=-.16*np.exp(-(d/.55)**2)+on*pr*.30*np.exp(-(d/.24)**2); cb+=on*pr*.16*np.exp(-(d/.26)**2)-.14*np.exp(-(d/.6)**2)*(1-on*pr*np.exp(-(d/.26)**2))
    tbn=g.tex(nrm(hb,6/128,14.5/tw),'biais_relief'); tbc=g.tex(Image.fromarray(np.dstack([g8(l2s(cb/1.16))]*3)),'biais_piqure')
    sa=cv2.imread(TX+'satin16.png',-1).astype(np.float32)/65535*.05; tsn=g.tex(nrm(cv2.resize(sa,(128,128),interpolation=cv2.INTER_AREA),4/128,4/128),'satin_relief')
    kn=cv2.imread(TX+'maille16.png',-1).astype(np.float32)/65535*.085; tkn=g.tex(nrm(cv2.resize(kn,(256,256),interpolation=cv2.INTER_AREA),7.2/256,6.2/256),'maille_fine')
    tt=lambda i,sx,sy,**k: dict(index=i,extensions=dict(KHR_texture_transform=dict(scale=[sx,sy])),**k)
    for k,nm in ORD:
        c=C[k]; P,L=np.array(c['plein']),np.array(c['leger']); f=(sh*c['voile'])[...,None]; gr=1+c['stries']*.17*(st*.6+ba*.5*(.25+sh))*(1-np.abs((np.arange(W)+.5)/W*2-1)**36)[None].astype(np.float32); col=(P*(1-f)+L*f)*(gr*(1-.42*dk))[...,None]; bc=g.tex(Image.fromarray(g8(l2s(col))),'maille_'+nm.lower()); sheen=dict(sheenColorFactor=E(np.clip(P*.55+.035 if k!='noir' else P*.6+.012,0,1)),sheenRoughnessFactor=.45); sp=dict(specularFactor=round(min(1.,c['spec']*2),3))
        ex=lambda **q: dict(KHR_materials_sheen=sheen,KHR_materials_specular=sp,**q)
        sets['maille'].append(g.mat(name='Maille '+nm,pbrMetallicRoughness=dict(baseColorTexture=dict(index=bc),metallicFactor=0,roughnessFactor=.61),normalTexture=dict(index=tn,scale=1.),extensions=ex()))
        sets['biais'].append(g.mat(name='Biais '+nm,pbrMetallicRoughness=dict(baseColorFactor=E(np.clip(np.array(c['biais'])*1.16,0,1))+[1],baseColorTexture=tt(tbc,1/.006,1/.0145),metallicFactor=0,roughnessFactor=.6),normalTexture=tt(tbn,1/.006,1/.0145,scale=1.),extensions=ex()))
        sets['uni'].append(g.mat(name='Finition '+nm,pbrMetallicRoughness=dict(baseColorFactor=E(c['ourlet'])+[1],metallicFactor=0,roughnessFactor=.62),normalTexture=tt(tkn,1/.0072,1/.0062,scale=1.),extensions=ex()))
        sets['gousset'].append(g.mat(name='Gousset '+nm,pbrMetallicRoughness=dict(baseColorFactor=E(P)+[1],metallicFactor=0,roughnessFactor=.64),normalTexture=tt(tkn,1/.0072,1/.0062,scale=.6),extensions=ex()))
        sets['satin'].append(g.mat(name='Bretelle '+nm,pbrMetallicRoughness=dict(baseColorFactor=E(c['bretelle'])+[1],metallicFactor=0,roughnessFactor=.42),normalTexture=tt(tsn,1/.004,1/.004,scale=1.),extensions=dict(KHR_materials_sheen=sheen)))
        sets['boucle'].append(g.mat(name='Boucle '+nm,pbrMetallicRoughness=dict(baseColorFactor=E(c['boucle'])+[1],metallicFactor=0,roughnessFactor=.30)))
    # ---- géométrie body
    uv=features.atlas_uv(G); uvg=uv.copy(); uvg[:,:,1]=1-uvg[:,:,1]; N=cc.vnormals(G['X'],G['T']); gs=G['ilot']; T,U,(V,NN,cv)=split(G['T'][~gs],uvg[~gs],G['X'],N,CO); g.mesh('Body_maille',Yup(V),Yup(NN),U,T,sets['maille'],cv)
    gu=np.stack([G['R'][G['T'][gs]][:,:,0],G['R'][G['T'][gs]][:,:,1]],2); T,U,(V,NN,cv)=split(G['T'][gs],gu,G['X'],N,CO); g.mesh('Body_gousset',Yup(V),Yup(NN),U,T,sets['gousset'],cv)
    from scipy.spatial import cKDTree; tg=cKDTree(G['X']); Ng=cc.vnormals(G['X'],G['T'])
    for part,ms in(('biais','biais'),('ourlets','uni'),('arche','uni'),('pattes','uni'),('bretelles','satin'),('boucles','boucle')):
        v,f,u=tr[part]; tq=np.vstack([f[:,[0,1,2]],f[:,[0,2,3]]]); uq=np.vstack([u[:,[0,1,2]],u[:,[0,2,3]]]); uu,iv=np.unique(np.round(v/2e-7).astype(np.int64),axis=0,return_inverse=True); iv=iv.ravel(); vw=np.zeros((len(uu),3)); vw[iv]=v; cp=garment.components(iv[tq],len(uu)); ct=cp[iv[tq[:,0]]]; fc=v[tq].mean(1); fn=np.cross(v[tq[:,1]]-v[tq[:,0]],v[tq[:,2]]-v[tq[:,0]]); 
        for q_ in np.unique(ct):
            kk=ct==q_
            if part=='boucles': sgn=np.einsum('ij,ij->',fc[kk]-v[tq[kk]].reshape(-1,3).mean(0),fn[kk])
            else:
                dd,ii=tg.query(fc[kk]); hgt=np.einsum('ij,ij->i',fc[kk]-G['X'][ii],Ng[ii]); w_=np.clip(hgt-np.median(hgt),0,None); sgn=(w_*np.einsum('ij,ij->i',fn[kk],Ng[ii])).sum()
            if sgn<0: tq[kk]=tq[kk][:,[0,2,1]]; uq[kk]=uq[kk][:,[0,2,1]]
        nw=cc.vnormals(vw,iv[tq]); n_=nw[iv]; T,U,(V,NN)=split(tq,uq,v,n_); g.mesh('Body_'+part,Yup(V),Yup(NN),U,T,sets[ms])
    # ---- peau
    P,F,FT,UV=scene.skin_mesh(G,info,2); N=cc.vnormals(P,F); tq=np.vstack([F[:,[0,1,2]],F[:,[0,2,3]]]); uc=UV[FT]; uq=np.vstack([uc[:,[0,1,2]],uc[:,[0,2,3]]]).copy(); uq[:,:,1]=1-uq[:,:,1]
    ck=np.asarray(Image.open(TX+'coul_peau.png').convert('RGB')).astype(np.float32)/255; ap=np.asarray(Image.open(TX+'ao_peau.png').convert('L')).astype(np.float32)/255; msk=cv2.resize((ck.sum(2)>.02).astype(np.float32),(1024,1024),interpolation=cv2.INTER_AREA)>.9; ap=features.dilate(cv2.bilateralFilter(ap,7,.12,3.),msk,16); ap=np.clip(np.nan_to_num(ap,nan=1.),0,1); a2=cv2.resize(ap,(2048,2048),interpolation=cv2.INTER_CUBIC)[...,None]; lin=s2l(ck); warm=np.array([.34,.46,.54]); lin=lin*(1-warm*(1-np.clip(a2,0,1))); mk2=ck.sum(2)>.02; lin=features.dilate(lin.astype(np.float32),mk2,14); tsk=g.tex(Image.fromarray(g8(l2s(lin))),'peau_couleur'); tsa=g.tex(Image.fromarray(np.dstack([g8(.2+.8*ap**.8),np.full_like(g8(ap),255),np.zeros_like(g8(ap))])),'peau_occlusion')
    S=512; r=np.random.default_rng(2); q=r.random((2300,2))*S; yy,xx=np.mgrid[0:S,0:S]; from scipy.spatial import cKDTree; k=cKDTree(q,boxsize=S); d,_=k.query(np.column_stack([xx.ravel(),yy.ravel()]).astype(float),k=2); e=(d[:,1]-d[:,0]).reshape(S,S).astype(np.float32); hp=np.clip(e/5.,0,1)*.085; blur=cv2.GaussianBlur(np.tile(hp,(3,3)),(0,0),.9)[S:2*S,S:2*S]; tpn=g.tex(nrm(blur,.42,.42),'peau_grain')
    base=dict(baseColorTexture=dict(index=tsk),metallicFactor=0,roughnessFactor=.56); pe=lambda **q: g.mat(pbrMetallicRoughness=base,normalTexture=tt(tpn,15,15,scale=.8),occlusionTexture=dict(index=tsa,strength=1.),extensions=dict(KHR_materials_specular=dict(specularFactor=.75),KHR_materials_sheen=dict(sheenColorFactor=[.10,.055,.04],sheenRoughnessFactor=.5)),**q); mp=pe(name='Peau'); mf=pe(name='Peau fondu',alphaMode='BLEND')
    z=P[:,2]; zn0,zn1=.572,.618; zl0,zl1=-.455,-.575; al=np.clip((zn1-z)/(zn1-zn0),0,1)*np.clip((z-zl1)/(zl0-zl1),0,1); al=al*al*(3-2*al); zt=z[tq]; full=(al[tq]>.999).all(1); zero=(al[tq]<.002).all(1); cut=~full&~zero
    def put(nm,sel,ma,fade):
        T,U,(V,NN,a)=split(tq[sel],uq[sel],P,N,al); col=np.column_stack([np.ones((len(V),3)),a]) if fade else None; g.mesh(nm,Yup(V),Yup(NN),U,T,ma,col)
    put('Corps',full,mp,False); cx=P[tq].mean(1); put('Corps_cou',cut&(cx[:,2]>0),mf,True); put('Corps_jambe_G',cut&(cx[:,2]<0)&(cx[:,0]>0),mf,True); put('Corps_jambe_D',cut&(cx[:,2]<0)&(cx[:,0]<=0),mf,True)
    g.save(OUT); print('GLB brut',round(len(open(OUT,'rb').read())/1e6,1),'Mo ; triangles',{k['name']:g.j['accessors'][k['primitives'][0]['indices']]['count']//3 for k in g.j['meshes']})
if __name__=='__main__': build()
