"""Cuissons pour le GLB : occlusion du body et de la peau, couleur de peau."""
import sys,time; sys.path.insert(0,'/home/claude/w3d/src')
import bpy,numpy as np,scene,bl
t=time.time(); G,info=scene.build('cocoa',2,{}); s=bpy.context.scene; s.render.bake.margin=12; s.world.light_settings.distance=.22
for o in bpy.data.objects: o.select_set(False)
def target(o,name,w,h,uv,cs='Non-Color'):
    im=bpy.data.images.new(name,w,h,float_buffer=False); im.colorspace_settings.name=cs
    for m in o.data.materials:
        n=m.node_tree.nodes.new('ShaderNodeTexImage'); n.image=im; n.name='CIBLE'; m.node_tree.nodes.active=n
    o.data.uv_layers.active=o.data.uv_layers[uv]; bpy.context.view_layer.objects.active=o; o.select_set(True); return im
def clean(o):
    for m in o.data.materials:
        m.node_tree.nodes.remove(m.node_tree.nodes['CIBLE'])
    o.select_set(False)
def save(im,p): im.filepath_raw=p; im.file_format='PNG'; im.save()
body=bpy.data.objects['Body_maille']; sk=bpy.data.objects['Corps']
s.cycles.samples=48; im=target(body,'ao_body',1024,768,'Patron'); bpy.ops.object.bake(type='AO'); save(im,'/home/claude/w3d/tex/ao_body.png'); clean(body); print('ao body',round(time.time()-t))
if 'body' in sys.argv: sys.exit()

im=target(sk,'ao_peau',1024,1024,'UVMap'); bpy.ops.object.bake(type='AO'); save(im,'/home/claude/w3d/tex/ao_peau.png'); clean(sk); print('ao peau',round(time.time()-t))
m=sk.data.materials[0]; nt=m.node_tree; b=nt.nodes['Principled BSDF']; e=nt.nodes.new('ShaderNodeEmission'); nt.links.new(b.inputs['Base Color'].links[0].from_socket,e.inputs[0]); out=[n for n in nt.nodes if n.type=='OUTPUT_MATERIAL'][0]; nt.links.new(e.outputs[0],out.inputs[0])
s.cycles.samples=4; im=target(sk,'coul_peau',2048,2048,'UVMap','sRGB'); bpy.ops.object.bake(type='EMIT'); save(im,'/home/claude/w3d/tex/coul_peau.png'); print('couleur peau',round(time.time()-t))
