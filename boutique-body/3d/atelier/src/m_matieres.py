"""Matières des modèles hors héros : microfibre lisse, filet gainant, dentelle, galons."""
import scene, numpy as np
def lisse(c,G,sp):
    """microfibre collée : surface presque unie, léger satiné"""
    d=dict(c); d['rug']=sp.get('rug',.66); d['spec']=sp.get('spec',.30); d['velours']=c['velours']*.9; d['stries']=c['stries']*.18; m=scene.fabric(d,G,.050); m.name='Microfibre'; return m
def filet(c,G,sp):
    """filet gainant (powernet) : alvéoles fines, mat ; la peau transparaît un peu sur les zones simples"""
    d=dict(c); P=np.array(c['plein']); pe=np.array([.60,.33,.22]); k=.075 if P.mean()<.08 else .20; d['leger']=tuple(P*(1-k)+pe*k); d['voile']=1.; d['rug']=.68; d['spec']=.26; d['stries']=c['stries']*.5; m=scene.fabric(d,G,.075,'filet16.png',(125.,.00640)); m.name='Filet gainant'; return m
def dentelle(c):
    m,nt,b=scene.mat('Dentelle'); L=nt.links; b.inputs['Base Color'].default_value=(*c['galon'],1); b.inputs['Roughness'].default_value=.62; b.inputs['Specular IOR Level'].default_value=.28; b.inputs['Sheen Weight'].default_value=.12
    o=scene.img(nt,scene.TX+'dentelle_op.png',uv='UVMap',interp='Linear'); L.new(o.outputs[0],b.inputs['Alpha']); h=scene.img(nt,scene.TX+'dentelle16.png',uv='UVMap',interp='Linear'); L.new(scene.bump(nt,h.outputs[0],.55*.001),b.inputs['Normal']); return m
def finition(k,c,G,sp):
    if k=='bord_cru': return scene.trim('Bord',c['plein'],'maille16.png',(1/.0072,1/.0062),.022,sp.get('rug',.66),c['velours']*.8,.30)
    if k in('patte_agrafes','galon'): return scene.trim('Galon',c['galon'],'satin16.png',(1/.004,1/.004),.030,.58,c['velours']*.8,.30)
    if k=='ruban_zip': return scene.trim('Ruban de glissière',c['plein'],'biais16.png',(1/.0075,1/.0075),.045,.62,c['velours']*.6,.30)
    if k in('dents','curseur'): m=scene.enamel(c['boucle']); m.name='Glissière'; return m
    raise KeyError(k)
