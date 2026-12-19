import sys,time; sys.path.insert(0,'/home/claude/w3d/src')
import scene,bl,json
col=sys.argv[1]; vs=sys.argv[2].split(','); H=int(sys.argv[3]); spp=int(sys.argv[4]); cfg=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}
t=time.time(); G,info=scene.build(col,cfg.get('niveau',2),cfg); print('scene',round(time.time()-t,1),'s')
for v in vs:
    t=time.time(); c=scene.camera(v); scene.eclairer(v); bl.render(f'/home/claude/w3d/out/r_{col}_{v}.png',int(H*.8),H,spp,c,True); scene.compose(f'/home/claude/w3d/out/r_{col}_{v}.png',f'/home/claude/w3d/out/r_{col}_{v}.jpg'); print(v,round(time.time()-t,1),'s')
