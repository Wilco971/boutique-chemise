"""Relief et zones de maille, dessinés sur le déroulé à plat (atlas W x H). Hauteurs en millimètres."""
import sys,pickle,time; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, cv2
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
import param
PAD=.010
def atlas_uv(G):
    lo,hi=G['vrange']; uv=G['uvc'].copy(); uv[:,:,0]=uv[:,:,0]*.5+.5; uv[:,:,1]=(uv[:,:,1]-lo+PAD)/(hi-lo+2*PAD)
    # dessous d'entrejambe : pièce séparée (gousset), pour qu'aucun triangle ne recouvre le patron
    if 'ilot' not in G or len(G['ilot'])!=len(G['T']):
        X,T,R=G['X'],G['T'],G['R']; c=R[T].mean(1); e=np.linalg.norm(X[T]-np.roll(X[T],1,1),axis=2).max(1); du=np.ptp(uv[:,:,0],axis=1); ratio=du/np.maximum(e,1e-6); bas=(np.abs(c[:,0])<.06)&(c[:,2]<G['zcr']+.05)
        k=(du==0)|(bas&(np.abs(c[:,2]-G['zcr'])<.035)&(np.abs(c[:,0])<.05)&(ratio>4.5)); au=np.abs(uv[:,:,0].mean(1)*2-1); k|=(np.abs(c[:,0])<.032)&(np.abs(c[:,2]-G['zcr'])<.034)&(au>.17)&(au<.87)
        W_,H_=3072,2304
        for it in range(12):   # recouvrements : on écarte à chaque fois le triangle le plus étiré
            i=np.where(~k)[0]; sh=uv[i]; cen=sh.mean(1,keepdims=True); sh=cen+(sh-cen)*.82; ida=np.repeat(i.astype(np.float32)[:,None,None],3,1)
            A,m1=param.raster(sh,ida,W_,H_); B,_=param.raster(sh[::-1].copy(),ida[::-1].copy(),W_,H_); d=m1&(np.abs(A[...,0]-B[...,0])>.5)
            if d.sum()<2: break
            p=np.unique(np.column_stack([A[d][:,0],B[d][:,0]]).round().astype(int),axis=0); far=np.linalg.norm(c[p[:,0]]-c[p[:,1]],axis=1)>.004; p=p[far]
            if len(p)==0: break
            k[np.where(ratio[p[:,0]]>ratio[p[:,1]],p[:,0],p[:,1])]=True
        # gousset d'un seul tenant : bouche les trous et lisse le contour
        E=np.sort(np.vstack([T[:,[0,1]],T[:,[1,2]],T[:,[2,0]]]),1); _,inv=np.unique(E,axis=0,return_inverse=True); nt=len(T); import scipy.sparse as sp; J=sp.csr_matrix((np.ones(3*nt),(inv.ravel(),np.tile(np.arange(nt),3)))); Q=(J.T@J).tocsr(); Q.setdiag(0)
        pres=(np.linalg.norm(c-np.array([0,-.012,G['zcr']]),axis=1)<.07)
        for _ in range(5): nb=np.asarray(Q@k.astype(float)).ravel(); k=k|(pres&(nb>=2))
        for _ in range(3): nb=np.asarray(Q@k.astype(float)).ravel(); k=k&~(pres&(nb<=.5))
        G['ilot']=k; print('gousset :',int(k.sum()),'triangles, passes',it+1)
    k=G['ilot']; R,T=G['R'],G['T']; uv[k]=np.stack([G.get('ilot_x',.050)+R[T[k]][:,:,0]*.40,.945+R[T[k]][:,:,1]*.40],2); return uv
def sm(a,b,x): t=np.clip((x-a)/(b-a),0,1); return t*t*(3-2*t)
def noise(W,H,cell,seed,ax=1.,ay=1.):
    r=np.random.default_rng(seed); a=r.normal(size=(max(int(H/cell/ay)+3,4),max(int(W/cell/ax)+3,4))).astype(np.float32); n=cv2.resize(a,(W,H),interpolation=cv2.INTER_CUBIC); return n/n.std()
def build(G,W=4096,H=3072,dbg=False):
    t0=time.time(); uv=atlas_uv(G); T,R,X=G['T'],G['R'],G['X']; nt=len(T)
    e1=X[T[:,1]]-X[T[:,0]]; e2=X[T[:,2]]-X[T[:,0]]; d1=uv[:,1]-uv[:,0]; d2=uv[:,2]-uv[:,0]; det=d1[:,0]*d2[:,1]-d2[:,0]*d1[:,1]; det=np.where(np.abs(det)<1e-12,1e-12,det)
    Tu=(e1*d2[:,1:2]-e2*d1[:,1:2])/det[:,None]; Tv=(e2*d1[:,0:1]-e1*d2[:,0:1])/det[:,None]; su=np.clip(np.linalg.norm(Tu,axis=1)/W*1000,.04,.7); sv=np.clip(np.linalg.norm(Tv,axis=1)/H*1000,.1,.8)
    import garment,cc
    n=len(X); ny=cc.vnormals(R,T)[:,1]; Lc=garment.lap(T,n,X); Ma=garment.areas(T,X,n); Hc=-((Lc@X)/Ma[:,None]*cc.vnormals(X,T)).sum(1); A1=garment.lap(T,n); dg=np.maximum(A1.diagonal(),1e-9)
    for _ in range(10): Hc=Hc-.5*(A1@Hc)/dg
    at=np.concatenate([R[T],np.repeat(np.stack([su,sv],1)[:,None],3,1),G['phi'][T][:,:,None],ny[T][:,:,None],Hc[T][:,:,None]],2); img,m=param.raster(uv,at,W,H)
    m=cv2.morphologyEx(m.astype(np.uint8),cv2.MORPH_CLOSE,np.ones((5,5)))>0
    xr,yr,zr,SU,SV,PH,NY,HC=[img[...,i] for i in range(8)]; mf=m.astype(np.float32); bl=lambda a,s: cv2.GaussianBlur(a*mf,(0,0),s)/np.maximum(cv2.GaussianBlur(mf,(0,0),s),1e-3); SU=bl(SU,12); SV=bl(SV,12)
    px=(np.arange(W)+.5)[None].repeat(H,0).astype(np.float32); py=(np.arange(H)+.5)[:,None].repeat(W,1).astype(np.float32); u=px/W*2-1; tt=(G['zst']-zr)/G['L']; Lm=G['L']
    vm=(py/H*(G['vrange'][1]-G['vrange'][0]+2*PAD))*1000.
    # recherche (côté, x, t, face) -> pixel
    q=4; sub=m[::q,::q]; tr={}
    for sd in(1,-1):
        for fr in(1,0):
            k=sub&((u[::q,::q]*sd)>=0)&((NY[::q,::q]<.12) if fr else (NY[::q,::q]>-.12))&((np.abs(u[::q,::q])<.72) if fr else (np.abs(u[::q,::q])>.28)); iy,ix=np.where(k); tr[sd,fr]=(cKDTree(np.column_stack([np.abs(xr[::q,::q][k]),tt[::q,::q][k]*Lm])),ix*q+q/2,iy*q+q/2)
    def P(sd,fr,pts,n=0,closed=False):
        t,ix,iy=tr[sd,fr]; a=np.array(pts,float); 
        if n:
            s=np.r_[0,np.cumsum(np.hypot(np.diff(a[:,0]),np.diff(a[:,1])*Lm))]; cs=CubicSpline(s,a); a=cs(np.linspace(0,s[-1],n))
        d,i=t.query(np.column_stack([a[:,0],a[:,1]*Lm]),k=6); w=1/(d+1e-4); w/=w.sum(1,keepdims=True); p=np.column_stack([(ix[i]*w).sum(1),(iy[i]*w).sum(1)])
        c0=a[:,0]<.0005
        if fr: p[c0,0]=W/2
        if n>20:
            k=np.ones(5)/5; e=np.vstack([p[:1].repeat(2,0),p,p[-1:].repeat(2,0)]); p=np.column_stack([np.convolve(e[:,j],k,'valid') for j in(0,1)])
        return p
    def Q(sd,pts,n=0,lis=0):
        '''(part d'angle depuis le devant 0..1, hauteur t) -> pixel du patron'''
        a=np.array(pts,float)
        if n:
            s=np.r_[0,np.cumsum(np.hypot(np.diff(a[:,0])*.5,np.diff(a[:,1])*Lm))]; q_=np.linspace(0,s[-1],n); a=np.column_stack([np.interp(q_,s,a[:,j]) for j in(0,1)])
            if lis:
                from scipy.ndimage import gaussian_filter1d
                a=gaussian_filter1d(a,lis,axis=0,mode='nearest')
        out=[]
        for au_,t_ in a:
            ix=int(np.clip(W/2+sd*au_*W/2,0,W-1)); col=np.where(m[:,ix],np.abs(tt[:,ix]-t_),9.); out.append((ix+.5,int(np.argmin(col))+.5))
        return np.array(out)
    S=8
    def poly(pts): a=np.zeros((H,W),np.uint8); cv2.fillPoly(a,[np.round(pts*2**4).astype(np.int32)],255,cv2.LINE_AA,4); return a
    def sdf(a): """>0 dedans, mm"""; b=(a>127).astype(np.uint8); return (cv2.distanceTransform(b,cv2.DIST_L2,5)-cv2.distanceTransform(1-b,cv2.DIST_L2,5))*.5*(SU+SV)
    def line(pts): a=np.full((H,W),255,np.uint8); cv2.polylines(a,[np.round(pts*16).astype(np.int32)],False,0,1,cv2.LINE_8,4); return cv2.distanceTransform(a,cv2.DIST_L2,5)*.5*(SU+SV)
    def crease(sd):
        p0=P(sd,1,[(.0188,.336)])[0]; pe=P(sd,1,[(.150,.255)])[0]; q=8; hc=cv2.GaussianBlur(HC,(0,0),6)[::q,::q].copy(); ts=tt[::q,::q]; hc[(ts<.30)|(ts>.445)|~m[::q,::q]]=-30
        x0,x1=p0[0]/q,pe[0]/q; nx=int(abs(x1-x0)); xs=np.round(np.linspace(x0,x1,nx)).astype(int); HH=hc.shape[0]; yy=np.arange(HH); cost=np.full((nx,HH),1e9); bk=np.zeros((nx,HH),int); cost[0]=np.abs(yy-p0[1]/q)*40
        E=-np.clip(hc,-10,45)
        for i in range(1,nx):
            best=np.full(HH,1e9); arg=np.zeros(HH,int)
            for dy in range(-4,5):
                c=np.full(HH,1e9); lo,hi=max(0,-dy),min(HH,HH-dy); c[lo:hi]=cost[i-1][lo+dy:hi+dy]+abs(dy)*2.2; k=c<best; best[k]=c[k]; arg[k]=dy
            cost[i]=best+E[:,xs[i]]; bk[i]=arg
        j=int(np.argmin(cost[-1]+np.abs(yy-pe[1]/q)*30)); pa=[j]
        for i in range(nx-1,0,-1): j=j+bk[i][j]; pa.append(j)
        pa=np.array(pa[::-1],float); c=np.column_stack([xs*q+q/2,pa*q+q/2]); from scipy.ndimage import gaussian_filter1d
        e=np.vstack([2*c[0]-c[1:30][::-1],c,2*c[-1]-c[-30:-1][::-1]]); c=gaussian_filter1d(e,5,axis=0)[29:29+len(c)]; d=np.r_[0,np.cumsum(np.hypot(*np.diff(c,axis=0).T))]; s_=np.linspace(0,d[-1],420); return np.column_stack([np.interp(s_,d,c[:,0]),np.interp(s_,d,c[:,1])])
    def resamp(c,n,lis=7):
        '''contour fermé régulier, angles adoucis'''
        from scipy.ndimage import gaussian_filter1d
        e=np.vstack([c,c[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(e,axis=0).T))]; k=np.r_[True,np.diff(d)>1e-6]; q_=np.linspace(0,d[-1],n,endpoint=False); return gaussian_filter1d(np.column_stack([np.interp(q_,d[k],e[k,j]) for j in(0,1)]),lis,axis=0,mode='wrap')
    def along(pts,dmax):
        '''abscisse curviligne (mm) du point le plus proche d'une ligne, sur une bande'''
        out=np.zeros((H,W),np.float32); tr_=cKDTree(pts); sm_=np.r_[0,np.cumsum(np.hypot(np.diff(pts[:,0])*SU[np.clip(pts[:-1,1].astype(int),0,H-1),np.clip(pts[:-1,0].astype(int),0,W-1)],np.diff(pts[:,1])*SV[np.clip(pts[:-1,1].astype(int),0,H-1),np.clip(pts[:-1,0].astype(int),0,W-1)]))]; iy,ix=np.where(dmax); dd,ii=tr_.query(np.column_stack([ix+.5,iy+.5]),k=2); w=1/(dd+1e-3); out[iy,ix]=(sm_[ii]*w).sum(1)/w.sum(1); return out
    zm=lambda mask: float(np.median(SU[mask])) if mask.any() else .2
    h=np.zeros((H,W),np.float32); sheer=np.zeros((H,W),np.float32); rib=np.zeros((H,W),np.float32); dark=np.zeros((H,W),np.float32); lisse=np.zeros((H,W),np.float32)
    UB=[(.0185,.338),(.024,.372),(.032,.386),(.04,.398),(.048,.407),(.056,.4135),(.064,.418),(.072,.419),(.08,.4175),(.088,.414),(.096,.408),(.104,.399),(.112,.386),(.120,.370),(.128,.350),(.136,.325),(.143,.296),(.149,.262)]
    kx=1.09
    LOB=[(.0115,.712),(.018,.684),(.033,.655),(.055,.640),(.080,.6375),(.105,.648),(.128,.674),(.147,.716),(.160,.775),(.165,.835),(.162,.895),(.150,.945),(.130,.980),(.105,1.002),(.080,1.012),(.055,1.010),(.034,1.000),(.018,.985),(.0115,.965)]
    LOB=[(x*kx if x>.03 else x,t) for x,t in LOB]
    FLANC=[(.385,.395),(.403,.47),(.412,.55),(.400,.65),(.378,.765),(.45,.762),(.53,.737),(.600,.695),(.640,.640),(.650,.580),(.649,.520),(.655,.462),(.676,.412),(.716,.368),(.780,.338),(.868,.319),(.800,.318),(.700,.332),(.600,.350),(.500,.370)]
    ARC=[(.015,.992),(.025,.980),(.043,.957),(.062,.942),(.084,.934),(.108,.935),(.132,.944),(.152,.957),(.170,.972)]
    COT=[(.170,.972),(.172,1.05),(.168,1.15),(.160,1.24),(.152,1.33)]
    HAUT=[(.170,.972),(.180,.90),(.188,.82),(.190,.74)]
    CR={sd:crease(sd) for sd in(1,-1)}   # même tracé des deux côtés : on moyenne l'écart à la corde
    q_=np.linspace(0,1,420); nrm={}
    for sd,c in CR.items():
        w=np.abs(c[:,0]-c[0,0]); w=w/w[-1]; nrm[sd]=np.interp(q_,w,c[:,1]-(c[0,1]+(c[-1,1]-c[0,1])*w))
    dv=(nrm[1]+nrm[-1])/2; CR={sd:np.column_stack([c[0,0]+(c[-1,0]-c[0,0])*q_,c[0,1]+(c[-1,1]-c[0,1])*q_+dv]) for sd,c in CR.items()}
    for sd in(1,-1):
        half=(u*sd>=0)
        # --- bonnet et ligne ajourée sous le buste
        ub=CR[sd]; top=P(sd,1,[(.150,.22),(.135,.10),(.118,.05),(.07,.10),(.0185,.15)]); top=np.vstack([[ub[-1,0]+sd*10,ub[-1,1]+260],top]); cup=sdf(poly(np.vstack([ub,top]))); cup=np.where(half,cup,-50); dl=line(ub); dl=np.where(half,dl,99); sg=np.where(cup>0,1,-1)*dl
        fade=np.ones_like(h); lisse=np.maximum(lisse,sm(0,3,cup)); h-=.10*sm(-1,2,cup); sheer=np.maximum(sheer,.34*sm(0,5,cup)*(1-.0*fade))
        bd=np.exp(-((sg+1.0)/3.4)**6); row=(sg+4.4)/1.75; ang=np.arange(H*0+1); s_al=along(ub,(np.abs(sg+1)<5)&half)   # trous réguliers le long de la ligne
        dots=(.5+.5*np.cos(2*np.pi*row))**2*(.5+.5*np.cos(2*np.pi*(s_al/1.9+.5*(np.floor(row+.5)%2))))**2
        h+=bd*(.17-.62*dots); dark=np.maximum(dark,bd*(.10+.9*dots))
        # --- fronces de part et d'autre du panneau central
        pe=P(sd,1,[(.0185,.19),(.0180,.22),(.0175,.25),(.0172,.28),(.0178,.31),(.0188,.335)],80); ex=np.interp(py,pe[np.argsort(pe[:,1]),1],pe[np.argsort(pe[:,1]),0]); dp=(px-ex)*sd*SU; y0,y1=pe[:,1].min(),pe[:,1].max(); yn=(py-(y0+y1)/2)*SV; env=sm(y0-25,y0+45,py)*(1-sm(y1-45,y1+10,py))
        fan=yn/(1+np.clip(dp,0,60)/42.); n1=noise(W,H,60,11+sd); n2=noise(W,H,150,21+sd); ph=2*np.pi*(fan/4.6+.16*n2); ln=13+5*n1; g=np.exp(-np.clip(dp,0,99)/np.clip(ln,7,24))*(dp>-.4)*half
        rid=np.sin(ph)+.35*np.sin(2.1*ph+1.3); h+=.46*env*g*rid*sm(-.4,1.4,dp); 
        # petites fronces sous l'attache latérale du bonnet
        # --- zone côtelée sous la bretelle
        az=sdf(poly(P(sd,1,[(.118,.06),(.150,.17),(.150,.205),(.138,.200),(.122,.186),(.104,.168),(.088,.150),(.080,.12)]))); az=np.where(half,az,-50); a=sm(0,3,az); rib=np.maximum(rib,a); h+=a*.20*(np.cos(2*np.pi*(px*zm(a>.5)-.22*vm*sd)/2.5)); lisse*=1-a; sheer*=1-.8*a
        # --- arche de cuisse et panneau avant plus léger
        arc=P(sd,1,ARC,120); cot=P(sd,1,COT,60); inn=np.array([[W/2+sd*1,0.],[W/2+sd*1,arc[0,1]-25]]); th=sdf(poly(np.vstack([arc,cot,[[cot[-1,0],0]],inn]))); th=np.where(half,th,-50); dA=line(arc); dC=line(cot); w=sm(0,3.5,th); sheer=np.maximum(sheer,.42*w); h-=.13*w; lisse=np.maximum(lisse,.6*w)
        h-=.10*np.exp(-(dA/1.1)**2)*half; 
        up=P(sd,1,HAUT,50); dU=line(up); fu=sm(up[-1,1],up[0,1],py); fu=1-np.clip((py-up[0,1])/(up[-1,1]-up[0,1]+1e-6),0,1); h-=.07*np.exp(-(dU/1.3)**2)*fu*half*(py>up[0,1]-5)
        hz=sdf(poly(P(sd,1,[(.112,.932),(.168,.968),(.180,.90),(.184,.83),(.165,.855),(.140,.890)]))); a=sm(0,9,np.where(half,hz,-50)); h+=a*.055*np.cos(2*np.pi*px*zm(a>.5)/2.6); rib=np.maximum(rib,.4*a)
        # --- flancs : côtes fines 1x1 au pas de 2 mm, limites nettes
        fl=resamp(Q(sd,FLANC+FLANC[:1],700),900,5); fz=np.where(half,sdf(poly(fl)),-50); a=sm(-.2,1.2,fz); rr=.5+.5*np.cos(2*np.pi*(px-W/2)*zm(a>.5)/2.0); h+=a*(.17*(rr**.8)-.13); rib=np.maximum(rib,.8*a); sheer=np.maximum(sheer,.20*a); dark=np.maximum(dark,a*(1-rr)*.16); h+=.06*np.exp(-((fz+.7)/.9)**2)*half
        # --- dos : deux galbes en maille légère
        lb=P(sd,0,LOB[2:-2],220); inn_=[]
        for t_ in np.linspace(.958,.712,40):
            ix=int(W/2+sd*(W/2-30)); col=np.where(m[:,ix],np.abs(tt[:,ix]-t_),9.); iy=int(np.argmin(col)); inn_.append((W/2+sd*(W/2-12.4/SU[iy,ix]),iy+.5))
        lb=np.vstack([lb,np.array(inn_)]); lb=resamp(lb,900,11); lo=sdf(poly(lb)); lo=np.where(half,lo,-50); w=sm(-.2,3.2,lo); sheer=np.maximum(sheer,w); h-=.24*w; lisse=np.maximum(lisse,w); h+=.05*np.exp(-((lo+.6)/1.2)**2)
    # --- panneau central entre les bonnets
    cl,cr=P(-1,1,[(.0185,.19),(.0180,.22),(.0175,.25),(.0172,.28),(.0178,.31),(.0188,.335)],80),P(1,1,[(.0185,.19),(.0180,.22),(.0175,.25),(.0172,.28),(.0178,.31),(.0188,.335)],80)
    o=np.argsort(cl[:,1]); xl=np.interp(py,cl[o,1],cl[o,0]); o=np.argsort(cr[:,1]); xr_=np.interp(py,cr[o,1],cr[o,0]); ybot=min(cl[:,1].min(),cr[:,1].min()); dm=np.minimum(px-xl,xr_-px)*SU; arch=ybot+(1-np.clip(np.abs(px-(xl+xr_)/2)/np.maximum((xr_-xl)/2,1),0,1)**2)*(9/.27); a=sm(-.3,.9,dm)*sm(arch-4,arch+6,py); w=xr_-xl; nr=24
    ph=(px-xl)/np.maximum(w,1)*nr; h=h*(1-a)+a*(.16*np.cos(2*np.pi*ph)+.04); pt=(.5+.5*np.cos(2*np.pi*ph))**2*(.5+.5*np.cos(2*np.pi*(vm/1.75+.5*(np.floor(ph+.5)%2))))**2; h-=a*.26*pt*(1-sm(ybot+60,ybot+190,py)*.55); dark=np.maximum(dark,a*pt*.55); rib=np.maximum(rib,a); sheer*=1-a; lisse*=1-a
    h-=.30*np.exp(-(np.abs(dm)/.8)**2)*sm(ybot-10,ybot+20,py)*(np.abs(u)<.2)*(tt<.36)
    # --- bande côtelée au creux du dos
    au=np.abs(u); ds=(1-au)*W/2*SU; t0_,t1_=.700,.985; a=(1-sm(8.2,9.2,ds))*(1-sm(t1_-.01,t1_+.004,tt))*sm(t0_-.012,t0_+.004,tt)*(au>.5); h=h*(1-a)+a*(.06+.21*np.cos(2*np.pi*ds/3.15)); rib=np.maximum(rib,a); sheer*=1-.9*a; lisse*=1-a
    pr=np.exp(-np.clip(ds-9,0,50)/6.)*(ds>9)*(tt>.74)*(tt<.97)*(au>.5); h+=.10*pr*np.sin(2*np.pi*vm/6.3+1.2*noise(W,H,120,5))
    # --- arche d'entrejambe (superposition, sans pression) et couture intérieure de jambe
    leg=tt>1.0
    for sd in(1,-1):
        pass
    # --- vie du tissu : ondulations lentes, barres de tricot, petites fronces sous le biais
    edge=cv2.distanceTransform(m.astype(np.uint8),cv2.DIST_L2,5)*.5*(SU+SV); topz=(tt<.36); dbi=np.where(topz,edge,99)
    h+=.075*np.exp(-np.clip(dbi-9.5,0,50)/4.5)*(dbi>9)*np.sin(2*np.pi*px*.24/5.4+1.5*noise(W,H,170,8))*(au>.03)
    h+=.035*noise(W,H,46,1)+.06*noise(W,H,130,2)*(1-.5*rib)+.02*noise(W,H,9,3,ax=7.,ay=1.)*(.4+.8*np.clip(sheer,0,1))
    # plis de tension très doux
    def fold(sd,fr,pts,amp,wid):
        nonlocal h
        p=P(sd,fr,pts,60); d=line(p); L_=np.exp(-(d/wid)**2); a0,a1=p[0],p[-1]; ax=a1-a0; s=((px-a0[0])*ax[0]+(py-a0[1])*ax[1])/(ax@ax); h+=amp*(L_-.5*np.exp(-((d)/(2.1*wid))**2))*sm(-.02,.25,s)*(1-sm(.6,1.0,s))*(u*sd>=0)
    for sd,k in((1,1.),(-1,.75)):
        fold(sd,1,[(.010,.985),(.030,.955),(.058,.925),(.090,.905)],-.42*k,4.2); fold(sd,1,[(.016,.972),(.034,.938),(.058,.905),(.080,.885)],-.26*k,3.6)
    fold(1,1,[(.140,.500),(.118,.512),(.088,.516)],.30,8.); fold(1,0,[(.140,.500),(.112,.514),(.080,.518)],.32,8.5)
    d3=np.sqrt((xr/1.)**2+((yr+.015)/1.6)**2+((zr-G['zcr'])/1.15)**2); wc=sm(.030,.058,d3); wl=1-(1-sm(.030,.075,au))*(tt>.985)-(1-sm(.030,.070,1-au))*(tt>1.0); wl=np.clip(wl,0,1); w_=wc*(.02+.98*wl); h*=w_; dark*=w_; sheer*=.35+.65*wc
    # le patron se referme au milieu du dos : même relief des deux côtés, sans trace de raccord
    nb=150; k_=np.arange(nb)/nb; rp=(.5+.5*np.cos(np.pi*k_))[None].astype(np.float32)
    for a_ in (h,sheer,dark,lisse,rib):
        gl=cv2.GaussianBlur(a_[:,:3].mean(1,keepdims=True),(1,9),0).reshape(-1,1); gr=cv2.GaussianBlur(a_[:,-3:].mean(1,keepdims=True),(1,9),0).reshape(-1,1); d_=(gr-gl)/2*(m[:,1:2]&m[:,-2:-1]); a_[:,:nb]+=d_*rp; a_[:,-nb:]-=d_*rp[:,::-1]
    out=dict(h=h*mf,sheer=np.clip(sheer,0,1)*mf,rib=np.clip(rib,0,1)*mf,dark=np.clip(dark,0,1)*mf,lisse=np.clip(lisse,0,1)*mf,mask=m,SU=SU,SV=SV,tt=tt,xr=xr,yr=yr,u=u)
    print('zones',round(time.time()-t0,1),'s ; relief mm',h[m].min().round(2),h[m].max().round(2)); return out
def dilate(a,m,n=24):
    """étend les valeurs hors du contour pour éviter les liserés"""
    a=a.copy(); a=a if a.ndim==3 else a[...,None]; m=m.copy()
    for _ in range(n):
        w=cv2.blur(m.astype(np.float32),(3,3)); b=np.stack([cv2.blur(a[...,i]*m,(3,3)) for i in range(a.shape[2])],2); k=(~m)&(w>0); a[k]=b[k]/w[k][:,None]; m=m|k
    return a if a.shape[2]>1 else a[...,0]
if __name__=='__main__':
    G=pickle.load(open('/home/claude/w3d/out/g2.pkl','rb')); A=build(G); np.savez('/home/claude/w3d/out/feat.npz',**{k:(v.astype(np.float32) if v.dtype!=bool else v) for k,v in A.items()})
    v=np.clip(.5+A['h']*.6,0,1); v=np.dstack([v,v*(1-.35*A['sheer']),v*(1-.35*A['rib'])]); v[~A['mask']]=1; cv2.imwrite('/home/claude/w3d/out/feat.jpg',(v[::-1]*255).astype(np.uint8)[::2,::2])
