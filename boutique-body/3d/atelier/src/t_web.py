import sys,pickle; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np,trims,shape,cc,garment
G=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); S2,F2=cc.subdiv(shape.M.F,len(G['VP']),2); PB=S2@G['VP']; bs=trims.Surf(PB,garment.tri_of_quads(PB,F2))
trims.WEB=True; out,info,S=trims.build(G,bs,.0030); print({k:(len(v[0]),2*len(v[1])) for k,v in out.items()},'triangles',sum(2*len(v[1]) for v in out.values())); pickle.dump(out,open('/home/claude/w3d/out/t2w.pkl','wb'))
