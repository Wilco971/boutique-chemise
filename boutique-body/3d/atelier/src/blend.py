"""Fichier Blender propre du MT000459 : collections, objets nommés, 4 coloris, 4 caméras, lumière studio, fond #E7DFD5."""
import sys; sys.path.insert(0,'/home/claude/w3d/src')
import bpy,numpy as np,scene,bl,os
OUT=sys.argv[1]
G,info=scene.build('cocoa',2,{}); s=bpy.context.scene; s.name='Studio CurveSonnet'
# ---- quatre coloris : un jeu complet de matières par couleur
NOMS=dict(noir='Black',cocoa='Cocoa',jasper='Jasper',khaki='Khaki'); jeu={}
for k,n in NOMS.items():
    c={a:(tuple(v) if isinstance(v,list) else v) for a,v in scene.COL[k].items()}
    m=dict(maille=scene.fabric(c,G),biais=scene.trim('Biais',c['biais'],'biais16.png',(1/.0075,1/.0075),.055,c['rug']-.02,c['velours']*.8,c['spec']),piqures=scene.trim('Piqures',[min(1,x*1.22+.004) for x in c['biais']],'satin16.png',(1/.001,1/.001),.01,.5,.1,.4),bretelles=scene.trim('Bretelle',c['bretelle'],'satin16.png',(1/.004,1/.004),.030,.40,.18,.5),boucles=scene.enamel(c['boucle']),ourlets=scene.trim('Ourlet',c['ourlet'],'maille16.png',(1/.0072,1/.0062),.075,c['rug'],c['velours'],c['spec']))
    T=dict(maille='Maille',biais='Biais',piqures='Piqûres',bretelles='Bretelles',boucles='Boucles',ourlets='Ourlets')
    for a,x in m.items(): x.name=f'{T[a]} {n}'; x.use_fake_user=True; x.diffuse_color=(*(c['plein'] if a=='maille' else c.get({'bretelles':'bretelle','boucles':'boucle','ourlets':'ourlet'}.get(a,'biais'))),1)
    m['pattes']=m['arche']=m['biais']; jeu[n]=m
col=bpy.data.collections['MT000459_MidThighSculpt']; col.name='MT000459 Mid-Thigh Sculpt'
sub={n:bpy.data.collections.new(n) for n in('Body','Silhouette','Studio')}
for n in('Body','Silhouette'): col.children.link(sub[n])
s.collection.children.link(sub['Studio'])
NO=dict(maille='Body maille',biais='Body biais',piqures='Body piqûres',bretelles='Body bretelles',boucles='Body boucles et régleurs',ourlets='Body ourlets',pattes='Body pattes de bretelle',arche='Body coutures entrejambe')
for o in list(col.objects):
    k=o.name.replace('Body_','') if o.name.startswith('Body_') else None
    (sub['Body'] if k else sub['Silhouette']).objects.link(o); col.objects.unlink(o)
    if k: o['piece']=k; o.data.materials.clear(); o.data.materials.append(jeu['Cocoa'][k]); o.name=o.data.name=NO[k]
    else: o.name=o.data.name='Silhouette sans tête'
for o in list(s.collection.objects): sub['Studio'].objects.link(o); s.collection.objects.unlink(o)
# ---- une image = un point de vue ; la lumière suit, toujours avant-gauche
rig=bpy.data.objects['Studio_lumieres']; V=[('face','Face'),('trois_quarts','Trois-quarts'),('dos','Dos'),('profil','Profil')]
for i,(v,n) in enumerate(V,1):
    c=scene.camera(v); c.name=c.data.name='Caméra '+n; s.collection.objects.unlink(c); sub['Studio'].objects.link(c); scene.eclairer(v); rig.keyframe_insert('rotation_euler',frame=i); mk=s.timeline_markers.new(n,frame=i); mk.camera=c
for f in rig.animation_data.action.fcurves:
    for p in f.keyframe_points: p.interpolation='CONSTANT'
s.frame_start,s.frame_end=1,len(V); s.frame_set(1); s.camera=bpy.data.objects['Caméra Face']
r=s.render; r.resolution_x,r.resolution_y,r.resolution_percentage=1600,2000,100; r.image_settings.file_format='PNG'; r.filepath='//rendus/'; s.cycles.samples=64; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.adaptive_threshold=.025
# ---- fond beige uniforme exact au compositing
s.use_nodes=True; nt=s.node_tree; nt.nodes.clear(); a=nt.nodes.new('CompositorNodeRLayers'); b=nt.nodes.new('CompositorNodeAlphaOver'); d=nt.nodes.new('CompositorNodeComposite'); b.inputs[1].default_value=(*scene.s2l('#E7DFD5'),1); nt.links.new(a.outputs['Image'],b.inputs[2]); nt.links.new(b.outputs[0],d.inputs[0]); b.label='Fond #E7DFD5'
a.location=(-300,0); d.location=(300,0)
t=bpy.data.texts.new('Changer la couleur.py'); t.write("# Choisir Black, Cocoa, Jasper ou Khaki, puis Exécuter (Alt+P)\nCOULEUR = 'Black'\n\nimport bpy\nT = dict(maille='Maille', biais='Biais', pattes='Biais', arche='Biais', piqures='Piqûres', bretelles='Bretelles', boucles='Boucles', ourlets='Ourlets')\nfor o in bpy.data.collections['Body'].objects:\n    o.data.materials[0] = bpy.data.materials[f\"{T[o['piece']]} {COULEUR}\"]\n")
# ---- ménage : matières inutiles, images embarquées
for m in list(bpy.data.materials):
    if m.users==0 or (m.users==1 and m.use_fake_user and not any(m.name.endswith(n) for n in NOMS.values())): bpy.data.materials.remove(m)
NI={'relief16.png':'Relief du patron','zones.png':'Zones de maille','maille16.png':'Maille fine','satin16.png':'Satin','biais16.png':'Biais','peau.png':'Peau'}
for im in list(bpy.data.images):
    f=os.path.basename(im.filepath)
    if im.users==0: bpy.data.images.remove(im); continue
    if f in NI: im.pack(); im.name=NI[f]; im.filepath_raw='//textures/'+f
bpy.ops.wm.save_as_mainfile(filepath=OUT,compress=True)
print('ENREGISTRE',round(os.path.getsize(OUT)/1e6,1),'Mo'); print('objets',[(o.name,o.type,len(o.data.polygons) if o.type=='MESH' else '') for o in bpy.data.objects]); print('matières',sorted(m.name for m in bpy.data.materials)); print('images',[(i.name,bool(i.packed_file)) for i in bpy.data.images])
