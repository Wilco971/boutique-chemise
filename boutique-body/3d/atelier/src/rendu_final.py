import sys,time; sys.path.insert(0,'/home/claude/w3d/src')
import scene,bl
spp=64
for job in sys.argv[1:]:
    col,vs,*z=job.split(':'); H=int(z[0]) if z else 2000; W=H*4//5; scene.build(col,3,{'seuil':.025})
    for v in vs.split(','):
        t=time.time(); c=scene.camera(v); scene.eclairer(v); f=f'/home/claude/w3d/final/{col}_{v}'; bl.render(f+'_alpha.png',W,H,spp,c,True); scene.compose(f+'_alpha.png',f+'.png'); open('/home/claude/w3d/final/journal.txt','a').write(f'{col} {v} {time.time()-t:.0f}s\n')
