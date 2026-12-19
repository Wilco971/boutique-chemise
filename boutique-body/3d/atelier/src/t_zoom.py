import sys,time,json; sys.path.insert(0,'/home/claude/w3d/src')
import scene,bl,numpy as np,bpy
from mathutils import Vector
from PIL import Image
col=sys.argv[1]; names=sys.argv[2].split(','); px=int(sys.argv[3]); spp=int(sys.argv[4]); cfg=json.loads(sys.argv[5]) if len(sys.argv)>5 else {}
G,info=scene.build(col,cfg.get('niveau',3),cfg); R,X=G['R'],G['X']
near=lambda p:X[np.argmin(np.linalg.norm(R-np.array(p),axis=1))]
zt=lambda t:G['zst']-t*G['L']; br=info['bretelles']
Z=dict(milieudos=(near((0,.10,zt(.50))),(0,1,.06),.30),flancdos=(near((-.10,.07,zt(.45))),(-.45,1,.12),.34),flanc=(near((-.14,-.01,zt(.52))),(-1,-.25,.05),.36),epauleR=(br['R']['P'][len(br['R']['P'])//2],(-.59,-.81,.035),.16),epauleL=(br['L']['P'][len(br['L']['P'])//2],(-.59,-.81,.035),.16),boucleR=(br['R']['P'][-14],(-.35,1,.1),.07),arriereL=(near((.145,.02,.38)),(.6,1,-.25),.14),arriereR=(near((-.145,.02,.38)),(-.6,1,-.25),.14),dessous=(near((.147,-.04,.39)),(.75,-1,-.05),.12),dessousR=(near((-.147,-.04,.39)),(-.75,-1,-.05),.12),busteF=(near((0,-.12,zt(.26))),(0,-1,.10),.50),aisselle=(near((.155,-.05,.415)),(.45,-1,.10),.16),aisselleR=(near((-.155,-.05,.415)),(-.45,-1,.10),.16),panneau=(near((0,-.12,zt(.26))),(-.15,-1,.08),.17),attache=(br['R']['A'],(-.35,-1,.15),.13),regleur=(br['L']['P'][-38],(.25,1,.12),.12),ourlet=(info['C']['ourB'][0],(-.25,-1,-.05),.16),ourletL=(near((.10,-.10,zt(1.26))),(-.45,-1,.0),.20),dos=(near((0,.10,zt(.84))),(.1,1,.12),.36),buste=(near((0,-.14,zt(.28))),(-.55,-1,.12),.42),entre=(near((0,-.06,zt(.97))),(-.1,-1,.0),.26),bras=(near((-.15,0,zt(.5))),(-.8,-1,.1),.34),epaule=(br['R']['P'][len(br['R']['P'])//2],(-.6,-1,.5),.30))
ims=[]
for n in names:
    p,d,o=Z[n]; d=Vector(d).normalized(); p=Vector(p); scene.eclairer('dos') if n=='milieudos' else None; c=bl.cam(p+d*2.2,p,name='z'); c.data.sensor_width=36; c.data.lens=36*2.2/o; f=f'/home/claude/w3d/out/z_{n}.png'; t=time.time(); bl.render(f,px,px,spp,c,True); scene.compose(f,f[:-3]+'jpg'); ims.append(Image.open(f[:-3]+'jpg')); print(n,round(time.time()-t,1),'s')
W=Image.new('RGB',(px*len(ims),px)); [W.paste(i,(px*k,0)) for k,i in enumerate(ims)]; W.save('/home/claude/w3d/out/zooms.jpg',quality=92)
