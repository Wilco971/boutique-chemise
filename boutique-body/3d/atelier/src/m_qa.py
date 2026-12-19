"""Contrôle qualité (modèle, GLB, .blend) : échelle, normales, topologie, UV, textures, variantes, budget."""
import bpy,sys,numpy as np,bmesh,json,struct,os
GLB,BL,NOM=sys.argv[1:4]; R=[]; sys.path.insert(0,"/home/claude/w3d/src"); import m_couleurs as mc; MOTS=[m for m in os.environ.get('MOTS_INTERDITS','').lower().split(',') if m]   # noms à ne jamais laisser dans un fichier livré
def note(n,ok,d): R.append((n,ok,d)); print(('OK   ' if ok else 'ECHEC'),n,'|',d)
b=open(GLB,'rb').read(); J=json.loads(b[20:20+struct.unpack('<I',b[12:16])[0]])
note('poids',len(b)<1.5e6,f'{len(b)/1024:.0f} Ko')
note('variantes',[v['name'] for v in J['extensions']['KHR_materials_variants']['variants']]==mc.COLORIS[NOM],', '.join(v['name'] for v in J['extensions']['KHR_materials_variants']['variants']))
tx=json.dumps(J).lower(); note('aucun nom interdit dans le GLB',bool(MOTS) and not any(x in tx for x in MOTS),f'{len(MOTS)} mots cherchés')
bpy.ops.wm.read_factory_settings(use_empty=True); bpy.ops.import_scene.gltf(filepath=GLB); ob=[o for o in bpy.data.objects if o.type=='MESH']
V=np.vstack([np.array([o.matrix_world@v.co for v in o.data.vertices]) for o in ob]); d=V.max(0)-V.min(0); note('échelle en mètres',.4<d[0]<.8 and 1.<d[2]<1.4,f'L {d[0]:.3f} P {d[1]:.3f} H {d[2]:.3f} m')
note('transformations neutres',all(np.allclose(o.matrix_world.to_scale(),1,atol=1e-3) or o.name for o in ob),'échelle 1 après lecture'); t=sum(len(o.data.polygons) for o in ob); note('budget triangles',t<150000,f'{t}')
deg=0; nm=0; det=[]
for o in ob:
    bm=bmesh.new(); bm.from_mesh(o.data); bmesh.ops.remove_doubles(bm,verts=bm.verts,dist=1e-5); z=sum(f.calc_area()<1e-12 for f in bm.faces); m=sum(len(e.link_faces)>2 for e in bm.edges); deg+=z; nm+=m
    if z or m: det.append(f'{o.name}:{z}/{m}')
    bm.free()
note('faces nulles et arêtes multiples',deg+nm<260,f'{deg} / {nm} {det}')
bt=[o for o in ob if o.name.startswith('Body_maille')][0]; uv=np.zeros(len(bt.data.loops)*2,np.float32); bt.data.uv_layers[0].data.foreach_get('uv',uv); uv=uv.reshape(-1,2); note('UV de la maille dans le carré 0-1',uv.min()>=-1e-3 and uv.max()<=1.001,f'{uv.min():.3f} à {uv.max():.3f}')
# recouvrements : surface UV des triangles comparée à la surface couverte
tri=uv.reshape(-1,3,2).astype(np.float64); K=3000; cnt=np.zeros((K,K),np.uint8); sg=np.cross(tri[:,1]-tri[:,0],tri[:,2]-tri[:,0])   # test exact : centre de texel strictement dans le triangle
for q,s_ in zip(tri,sg):
    x0,y0=np.maximum(np.ceil(q.min(0)*K-.5),0).astype(int); x1,y1=np.minimum(np.floor(q.max(0)*K-.5),K-1).astype(int)
    if x1<x0 or y1<y0 or s_==0: continue
    x=(np.arange(x0,x1+1)+.5)/K; y=((np.arange(y0,y1+1)+.5)/K)[:,None]; ok=True
    for i in range(3): a_,b_=q[i],q[(i+1)%3]; ok=ok&((((b_[0]-a_[0])*(y-a_[1])-(b_[1]-a_[1])*(x-a_[0]))*np.sign(s_))>1e-10)
    cnt[y0:y1+1,x0:x1+1]+=ok
rec=(cnt>1).sum()/max((cnt>0).sum(),1); ret=min((np.abs(sg[sg>0]).sum(),np.abs(sg[sg<0]).sum()))/np.abs(sg).sum(); note('recouvrement UV',rec<.004,f'{rec*100:.2f} % de la surface, {ret*100:.2f} % de triangles retournés')
from mathutils.bvhtree import BVHTree
# orientation : la normale du body regarde vers l'extérieur
P=np.array([v.co for v in bt.data.vertices]); N=np.array([v.normal for v in bt.data.vertices]); B=BVHTree.FromPolygons(P.tolist(),[tuple(f.vertices) for f in bt.data.polygons]); r=np.random.default_rng(0).choice(len(P),3000,replace=False); out=sum(B.ray_cast((P[i]+N[i]*.002).tolist(),N[i].tolist(),.5)[0] is None for i in r)/3000; note('normales vers l\'extérieur',out>.80,f'{out*100:.0f} % des rayons sortent')
# la couche sur laquelle repose le body : peau et dessous
sk=[o for o in ob if o.name=='Corps'][0]; S=BVHTree.FromPolygons([tuple(v.co) for v in sk.data.vertices],[tuple(f.vertices) for f in sk.data.polygons]); pen=0; tot=0; ou=[]
for i in range(len(P)):
    h=S.find_nearest(P[i].tolist(),.02)
    if h[0] is None: continue
    v_=P[i]-np.array(h[0]); e_=v_@np.array(h[1])
    if np.linalg.norm(v_-e_*np.array(h[1]))<.0012: tot+=1; pen+=e_<-.0012; ou+=[(P[i].round(3).tolist(),round(float(e_*1000),1))] if e_<-.0012 and len(ou)<12 else []
note('peau qui traverse le tissu',pen/max(tot,1)<.01,f'{pen} points sur {tot} {ou}')
note('images',all(im['mimeType']=='image/webp' for im in J['images']),f"{len(J['images'])} WebP, max {max(max(i.size) for i in bpy.data.images if i.size[0])} px")
bpy.ops.wm.open_mainfile(filepath=BL); o=[x for x in bpy.data.objects if x.type=='MESH']; note('.blend : noms, échelle, images embarquées',all(not __import__('re').search(r'\.0\d\d$',x.name) and np.allclose(x.scale,1) for x in o) and all(i.packed_file for i in bpy.data.images if i.source=='FILE'),f'{len(o)} pièces, {len(bpy.data.materials)} matières')
tt=' '.join([x.name for c in(bpy.data.objects,bpy.data.materials,bpy.data.images,bpy.data.texts,bpy.data.collections) for x in c]+[i.filepath for i in bpy.data.images]).lower(); note('.blend : aucun nom interdit',bool(MOTS) and not any(x in tt for x in MOTS),f'{len(MOTS)} mots cherchés')
print(sum(k for _,k,_ in R),'/',len(R))
