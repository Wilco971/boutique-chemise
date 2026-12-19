"""Silhouette féminine : mélange des formes paramétrables CC0 + pose."""
import numpy as np, sys
sys.path.insert(0,'/home/claude/w3d/src')
import mh
NPZ='/home/claude/w3d/dl/mh/x/makehuman/data/targets.npz'
class Morph:
    def __init__(s):
        s.meta,s.a=mh.load_pack(mh.ROOT+'base.pack')
        s.base=s.a['positions'].reshape(-1,3).astype(np.float64)
        s.z=np.load(NPZ)
        s.F=s.a['faceVerts'].reshape(-1,4).astype(int); s.FT=s.a['faceUVs'].reshape(-1,4).astype(int)
        s.UV=s.a['uvs'].reshape(-1,2)
    def tgt(s,n):
        return s.z['targets/'+n+'.index'].astype(int), s.z['targets/'+n+'.vector'].astype(np.float64)*1e-3
    def build(s,muscle=.5,weight=.5,height=.5,cup=.5,firm=.5,prop=.5,race=(1,0,0),extra={}):
        def tri(v,a,b,c):  # min, average, max
            lo=max(0,1-2*v); hi=max(0,2*v-1); return {a:lo,b:1-lo-hi,c:hi}
        M=tri(muscle,'minmuscle','averagemuscle','maxmuscle'); W=tri(weight,'minweight','averageweight','maxweight')
        H=tri(height,'minheight','averageheight','maxheight'); C=tri(cup,'mincup','averagecup','maxcup')
        R=tri(firm,'minfirmness','averagefirmness','maxfirmness'); P=tri(prop,'uncommonproportions','regularproportions','idealproportions')
        L={}
        for r,w in zip(('caucasian','african','asian'),race): L[f'macrodetails/{r}-female-young']=w
        for m,mw in M.items():
            for w,ww in W.items():
                L[f'macrodetails/universal-female-young-{m}-{w}']=mw*ww
                for h,hw in H.items(): L[f'macrodetails/height/female-young-{m}-{w}-{h}']=mw*ww*hw
                for p,pw in P.items(): L[f'macrodetails/proportions/female-young-{m}-{w}-{p}']=mw*ww*pw
                for c,cw in C.items():
                    for f,fw in R.items(): L[f'breast/female-young-{m}-{w}-{c}-{f}']=mw*ww*cw*fw
        L.update(extra)
        V=s.base.copy(); miss=[]
        for n,w in L.items():
            if abs(w)<1e-6: continue
            if 'targets/'+n+'.index' not in s.z.files: miss.append(n); continue
            i,v=s.tgt(n); np.add.at(V,i,w*v)
        if miss: s.miss=miss
        return V
    def joint(s,V,n): return V[s.meta['joints'][n]].mean(0)
def to_blender(V):  # Y haut, dm -> Z haut, m ; face vers -Y
    o=np.empty_like(V); o[:,0]=V[:,0]*.1; o[:,1]=-V[:,2]*.1; o[:,2]=V[:,1]*.1; return o
def slice_circ(V,F,z,side=None):
    """périmètre convexe / largeur / profondeur d'une tranche horizontale (repère Blender)"""
    E=np.vstack([F[:,[0,1]],F[:,[1,2]],F[:,[2,3]],F[:,[3,0]]]); a,b=V[E[:,0]],V[E[:,1]]
    m=(a[:,2]-z)*(b[:,2]-z)<0; a,b=a[m],b[m]; t=((z-a[:,2])/(b[:,2]-a[:,2]))[:,None]; p=(a+t*(b-a))[:,:2]
    return p
def hull_len(p):
    from scipy.spatial import ConvexHull
    h=ConvexHull(p); return h.area
if __name__=='__main__':
    M=Morph(); V=to_blender(M.build()); print(V.min(0),V.max(0)); print(getattr(M,'miss',None))
