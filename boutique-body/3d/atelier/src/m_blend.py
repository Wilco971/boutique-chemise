"""Fichier Blender propre d'un modèle : collections, objets nommés, coloris, caméras, studio, fond #E7DFD5. m_blend.py modele sortie.blend"""
import sys,os,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, bpy, bl, scene, m_scene, m_modeles as mm, m_couleurs as mc, m_matieres
nom,OUT=sys.argv[1:3]; sp=mm.MODELES[nom]; ORD=mc.COLORIS[nom]; G,info=m_scene.build(nom,ORD[0],2,{}); s=bpy.context.scene; s.name='Studio CurveSonnet'
PI=dict(maille='Maille',biais='Biais',ourlets='Ourlet',bord_cru='Bord',bretelles='Bretelles',boucles='Boucles',pattes='Pattes',piqures='Piqûres',rabat='Rabat',pressions='Pressions',agrafes='Agrafes et œillets',patte_agrafes='Patte à agrafes',galon='Galon',dentelle='Dentelle',ruban_zip='Ruban de glissière',dents='Dents de glissière',curseur='Curseur et tirette',arche='Couture entrejambe')
FIXES={'pressions','agrafes'}; col=bpy.data.collections[sp['nom']]; sub={n:bpy.data.collections.new(n) for n in('Body','Silhouette','Présentation','Studio')}
for n in('Body','Silhouette','Présentation'): col.children.link(sub[n])
s.collection.children.link(sub['Studio']); B={}
for o in list(col.objects):
    k=o.name[5:] if o.name.startswith('Body_') else None; c='Body' if k else 'Silhouette' if o.name=='Corps' else 'Présentation'; sub[c].objects.link(o); col.objects.unlink(o)
    if k: B[k]=o; o['piece']=k; o.name=o.data.name='Body '+PI.get(k,k).lower()
    elif c=='Silhouette': o.name=o.data.name='Silhouette sans tête'
    else: o.name=o.data.name=o.name.replace('Dessous_bord_','Bord du dessous ').replace('Dessous_','Dessous ').replace('soutien_b','soutien').replace('_',' ')
# ---- un jeu de matières par coloris
jeu={}; scene.TX=m_scene.dossier(nom)
for c in ORD:
    v=mc.cycles(c if c not in mc.IMPRIMES else 'Cocoa',nom); m={}
    for k,o in B.items():
        if k in FIXES: continue
        if k=='maille': x=m_scene.tissu(v,G,sp)
        elif k in('biais','pattes','arche'): x=scene.trim('b',v['biais'],'biais16.png',(1/.0075,1/.0075),.055,v['rug']-.02,v['velours']*.8,v['spec'])
        elif k in('ourlets','rabat'): x=scene.trim('o',v['ourlet'],'maille16.png',(1/.0072,1/.0062),.075,v['rug'],v['velours'],v['spec'])
        elif k=='bretelles': x=scene.trim('s',v['bretelle'],'satin16.png',(1/.004,1/.004),.030,.40,.18,.5)
        elif k=='boucles': x=scene.enamel(v['boucle'])
        elif k=='piqures': x=scene.trim('p',[min(1,q*1.22+.004) for q in v['biais']] if nom!='fullbody' else [q*.93 for q in v['galon']],'satin16.png',(1/.001,1/.001),.01,.5,.1,.4)
        elif k=='dentelle': x=m_matieres.dentelle(v)
        else: x=m_matieres.finition(k,v,G,sp)
        x.name=f'{PI.get(k,k)} {c}'; x.use_fake_user=True; m[k]=x
    if c in mc.IMPRIMES:
        import m_glb; f=f'/home/claude/w3d/tex/{c}.png'.replace(' ','_'); import cv2; cv2.imwrite(f,m_glb.imprime(c)[...,::-1]); o=B['maille']; l=o.data.uv_layers.get('Imprime') or o.data.uv_layers.new(name='Imprime'); l.data.foreach_set('uv',m_glb.uv_imprime(G).reshape(-1).astype(np.float32)); nt=m['maille'].node_tree; b=nt.nodes['Principled BSDF']; nt.links.new(scene.img(nt,f,'sRGB',uv='Imprime').outputs[0],b.inputs['Base Color'])
    jeu[c]=m
for k,o in B.items():
    if k not in FIXES: o.data.materials.clear(); o.data.materials.append(jeu[ORD[0]][k])
for o in list(s.collection.objects): sub['Studio'].objects.link(o); s.collection.objects.unlink(o)
rig=bpy.data.objects['Studio_lumieres']; V=[('face','Face'),('trois_quarts','Trois-quarts'),('dos','Dos'),('profil','Profil')]
for i,(v,n) in enumerate(V,1): c=scene.camera(v); c.name=c.data.name='Caméra '+n; s.collection.objects.unlink(c); sub['Studio'].objects.link(c); scene.eclairer(v); rig.keyframe_insert('rotation_euler',frame=i); mk=s.timeline_markers.new(n,frame=i); mk.camera=c
for f in rig.animation_data.action.fcurves:
    for p in f.keyframe_points: p.interpolation='CONSTANT'
s.frame_start,s.frame_end=1,len(V); s.frame_set(1); s.camera=bpy.data.objects['Caméra Face']; r=s.render; r.resolution_x,r.resolution_y,r.resolution_percentage=1200,1500,100; r.image_settings.file_format='PNG'; r.filepath='//rendus/'; s.cycles.samples=64; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.adaptive_threshold=.025
s.use_nodes=True; nt=s.node_tree; nt.nodes.clear(); a=nt.nodes.new('CompositorNodeRLayers'); b=nt.nodes.new('CompositorNodeAlphaOver'); d=nt.nodes.new('CompositorNodeComposite'); b.inputs[1].default_value=(*scene.s2l('#E7DFD5'),1); nt.links.new(a.outputs['Image'],b.inputs[2]); nt.links.new(b.outputs[0],d.inputs[0]); b.label='Fond #E7DFD5'
t=bpy.data.texts.new('Changer la couleur.py'); t.write(f"# Choisir parmi : {', '.join(ORD)}, puis Exécuter (Alt+P)\nCOULEUR = '{ORD[0]}'\n\nimport bpy\nT = {({k:PI.get(k,k) for k in B if k not in FIXES})!r}\nfor o in bpy.data.collections['Body'].objects:\n    if o['piece'] in T:\n        o.data.materials[0] = bpy.data.materials[f\"{{T[o['piece']]}} {{COULEUR}}\"]\n")
for m in list(bpy.data.materials):
    if m.users==0 or (m.users==1 and m.use_fake_user and not any(m.name.endswith(n) for n in ORD)): bpy.data.materials.remove(m)
for q in[m for m in bpy.data.materials]:
    if '.0' in q.name: q.name=q.name.split('.')[0]+' '+str(int(q.name.split('.')[1]))
NI={'relief16.png':'Relief du patron','zones.png':'Zones de matière','maille16.png':'Maille fine','satin16.png':'Satin','biais16.png':'Biais','peau.png':'Peau','filet16.png':'Filet','dentelle16.png':'Relief de dentelle','dentelle_op.png':'Dessin de dentelle'}
for im in list(bpy.data.images):
    f=os.path.basename(im.filepath)
    if im.users==0: bpy.data.images.remove(im); continue
    if im.source=='FILE': im.pack(); im.name=NI.get(f,f.split('.')[0].replace('_',' ')); im.filepath_raw='//textures/'+f
bpy.ops.wm.save_as_mainfile(filepath=OUT,compress=True); print('ENREGISTRE',nom,round(os.path.getsize(OUT)/1e6,1),'Mo',len(bpy.data.objects),'objets',len(bpy.data.materials),'matières')
