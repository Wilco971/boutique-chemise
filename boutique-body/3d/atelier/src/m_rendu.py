"""Rendus finaux : pour chaque vue, Black puis la teinte la plus claire (fichiers linéaires) ; les autres couleurs s'en déduisent exactement.
m_rendu.py modele[,modele] [vues] [hauteur] [échantillons]"""
import sys,time,os; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, bpy, bl, scene, m_scene, m_couleurs as mc
from bpy_extras.object_utils import world_to_camera_view
OUT='/home/claude/w3d/passes/'
def exr(f,W,H,spp,cam,bord=None):
    s=bpy.context.scene; s.camera=cam; r=s.render; r.resolution_x,r.resolution_y,r.resolution_percentage=W,H,100; s.cycles.samples=spp; s.cycles.use_denoising=True; s.cycles.denoiser='OPENIMAGEDENOISE'; s.cycles.use_adaptive_sampling=True; r.film_transparent=True; r.image_settings.file_format='OPEN_EXR'; r.image_settings.color_mode='RGBA'; r.image_settings.color_depth='16'; r.image_settings.exr_codec='ZIP'
    r.use_border=bord is not None; r.use_crop_to_border=False
    if bord is not None: r.border_min_x,r.border_max_x,r.border_min_y,r.border_max_y=bord
    r.filepath=f; bpy.ops.render.render(write_still=True)
def cadre(cam,m=.030):
    """rectangle qui contient le body dans l'image"""
    s=bpy.context.scene; bpy.context.view_layer.update(); L=[]
    for o in bpy.data.objects:
        if o.type=='MESH' and o.name.startswith('Body'): v=o.data.vertices; k=max(len(v)//4000,1); L+=[world_to_camera_view(s,cam,v[i].co)[:2] for i in range(0,len(v),k)]
    a=np.array(L); x0,y0=a.min(0)-m; x1,y1=a.max(0)+m; return tuple(float(np.clip(q,0,1)) for q in(x0,x1,y0,y1))
def rendre(nom,vues,H,spp):
    d=OUT+nom+'/'; os.makedirs(d,exist_ok=True); W=H*4//5
    for i,col in enumerate(('Black',mc.CLAIRE[nom])):
        if all(os.path.exists(f'{d}{i}_{v}.exr') for v in vues): continue
        if nom=='hero': bpy_=scene.build(mc.HEROS[col],3,{'seuil':.025}); bpy.context.scene.render.use_persistent_data=True
        else: m_scene.build(nom,col,3,{'seuil':.025})
        for v in vues:
            f=f'{d}{i}_{v}.exr'
            if os.path.exists(f): continue
            t=time.time(); c=scene.camera(v); scene.eclairer(v); q=bpy.context.scene; q.camera=c; q.render.resolution_x,q.render.resolution_y,q.render.resolution_percentage=W,H,100; b=cadre(c); exr(f,W,H,spp,c,b if i else None); open(OUT+'journal.txt','a').write(f'{nom} {col} {v} {time.time()-t:.0f}s\n'); np.save(f'{d}cadre_{v}.npy',np.array(b))
def albedo(nom,vues,H):
    """couleur propre de l'imprimé vue par la caméra, sans lumière"""
    if all(os.path.exists(f"{OUT}{nom}/a_{k.replace(' ','_')}_{v}.exr") for k in mc.COLORIS[nom] if k in mc.IMPRIMES for v in vues): return  # reprise : déjà fait
    import pickle,cv2,m_glb; d=OUT+nom+'/'; W=H*4//5; G,info=m_scene.build(nom,'Black',3,{}); s=bpy.context.scene; U=m_glb.uv_imprime(G); o=bpy.data.objects['Body_maille']; l=o.data.uv_layers.new(name='Imprime'); l.data.foreach_set('uv',U.reshape(-1).astype(np.float32))
    for q in bpy.data.objects:
        if q.type=='MESH' and not q.name.startswith('Body'): q.is_holdout=True
    for k in [c for c in mc.COLORIS[nom] if c in mc.IMPRIMES]:
        f=OUT+nom+'/'+k.replace(' ','_')+'.png'; cv2.imwrite(f,m_glb.imprime(k)[...,::-1]); te=m_glb.lin(mc.IMPRIMES[k]['tache' if 'Brown' in k else 'fond'])
        for q in bpy.data.objects:
            if q.type!='MESH' or not q.name.startswith('Body'): continue
            m,nt,b=scene.mat('e'); e=nt.nodes.new('ShaderNodeEmission'); ou=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]; nt.links.new(e.outputs[0],ou.inputs[0])
            if q.name=='Body_maille': nt.links.new(scene.img(nt,f,'sRGB',uv='Imprime').outputs[0],e.inputs[0])
            else: e.inputs[0].default_value=(*te,1)
            q.data.materials.clear(); q.data.materials.append(m)
        for v in vues: c=scene.camera(v); exr(f"{d}a_{k.replace(' ','_')}_{v}.exr",W,H,24,c); 
if __name__=='__main__':
    vs=(sys.argv[2] if len(sys.argv)>2 else 'face,trois_quarts,dos').split(','); H=int(sys.argv[3]) if len(sys.argv)>3 else 1500; spp=int(sys.argv[4]) if len(sys.argv)>4 else 56
    for n in sys.argv[1].split(','):
        rendre(n,vs,H,spp)
        if any(c in mc.IMPRIMES for c in mc.COLORIS[n]): albedo(n,vs,H)
