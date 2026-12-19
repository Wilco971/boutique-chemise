"""Petites aides Blender (bpy 4.5) : scène vide, maillage numpy, caméras, rendus d'aperçu."""
import bpy, numpy as np, math, os
from mathutils import Vector
def reset():
    bpy.ops.wm.read_factory_settings(use_empty=True)
    s=bpy.context.scene; s.render.engine='CYCLES'; s.cycles.device='CPU'; s.render.threads_mode='AUTO'
    s.unit_settings.system='METRIC'
    return s
def mesh(name,V,F,smooth=True,mat=None,uv=None,FT=None,coll=None):
    me=bpy.data.meshes.new(name); F=[tuple(int(i) for i in f) for f in F]
    me.from_pydata([tuple(map(float,v)) for v in V],[],F); me.update()
    if uv is not None:
        l=me.uv_layers.new(name='UVMap'); ft=np.concatenate([np.asarray(f) for f in FT]) if not isinstance(FT,np.ndarray) else FT.reshape(-1)
        l.data.foreach_set('uv',np.asarray(uv)[ft].astype(np.float32).reshape(-1))
    if smooth: me.polygons.foreach_set('use_smooth',[True]*len(me.polygons))
    ob=bpy.data.objects.new(name,me); (coll or bpy.context.scene.collection).objects.link(ob)
    if mat: me.materials.append(mat)
    return ob
def clay(name='clay',col=(.62,.50,.43),rough=.55):
    m=bpy.data.materials.new(name); m.use_nodes=True; b=m.node_tree.nodes['Principled BSDF']
    b.inputs['Base Color'].default_value=(*col,1); b.inputs['Roughness'].default_value=rough; return m
def cam(loc,tgt,lens=85,ortho=None,name='Cam'):
    c=bpy.data.cameras.new(name); o=bpy.data.objects.new(name,c); bpy.context.scene.collection.objects.link(o)
    o.location=loc; d=Vector(tgt)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler()
    c.lens=lens
    if ortho: c.type='ORTHO'; c.ortho_scale=ortho
    return o
def area(loc,tgt,size,power,col=(1,1,1),sizey=None,name='L'):
    l=bpy.data.lights.new(name,'AREA'); l.energy=power; l.size=size; l.color=col
    if sizey: l.shape='RECTANGLE'; l.size_y=sizey
    o=bpy.data.objects.new(name,l); bpy.context.scene.collection.objects.link(o); o.location=loc
    d=Vector(tgt)-Vector(loc); o.rotation_euler=d.to_track_quat('-Z','Y').to_euler(); return o
def world(col=(.5,.5,.5),s=1.):
    w=bpy.data.worlds.new('W'); bpy.context.scene.world=w; w.use_nodes=True
    w.node_tree.nodes['Background'].inputs[0].default_value=(*col,1); w.node_tree.nodes['Background'].inputs[1].default_value=s; return w
def render(path,w,h,spp=16,cam=None,transparent=False,denoise=True):
    s=bpy.context.scene
    if cam: s.camera=cam
    s.render.resolution_x=w; s.render.resolution_y=h; s.render.resolution_percentage=100
    s.cycles.samples=spp; s.cycles.use_denoising=denoise; s.cycles.use_adaptive_sampling=True
    if denoise: s.cycles.denoiser='OPENIMAGEDENOISE'
    s.render.film_transparent=transparent; s.render.image_settings.file_format='PNG'; s.render.image_settings.color_mode='RGBA' if transparent else 'RGB'
    s.render.filepath=path; bpy.ops.render.render(write_still=True)
def views(prefix,zc,H,w,h,spp=12,names=('front','side','back'),dist=6,q=None):
    """vues orthographiques : face (-Y), profil (+X), dos (+Y), 3/4"""
    from PIL import Image
    D={'front':(0,-1,0),'side':(1,0,0),'back':(0,1,0),'q':(-.62,-.78,.05),'qb':(.62,.78,.05),'left':(-1,0,0),'top':(0,-.2,1),'under':(0,-.35,-1),'underb':(0,.55,-1)}
    out=[]
    for n in names:
        d=Vector(D[n]).normalized(); c=cam(Vector((0,0,zc))+d*dist,(0,0,zc),ortho=H,name='c_'+n); render(f'{prefix}_{n}.png',w,h,spp,c); out.append(f'{prefix}_{n}.png')
    ims=[Image.open(p).convert('RGB') for p in out]; W=Image.new('RGB',(sum(i.size[0] for i in ims),h))
    x=0
    for i in ims: W.paste(i,(x,0)); x+=i.size[0]
    W.save(prefix+'.jpg',quality=88); return prefix+'.jpg'
