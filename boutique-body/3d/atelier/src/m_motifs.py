"""Dessin de la maille sur le patron à plat, modèle par modèle. Hauteurs en millimètres."""
import sys,pickle,time,types; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np, cv2
from scipy.spatial import cKDTree
from scipy.interpolate import CubicSpline
from scipy.ndimage import gaussian_filter1d
import param,features
from features import PAD,atlas_uv,sm,noise,dilate
def toile(G,W=4096,H=3072):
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
    def resamp(c,n,lis=7):
        '''contour fermé régulier, angles adoucis'''
        from scipy.ndimage import gaussian_filter1d
        e=np.vstack([c,c[:1]]); d=np.r_[0,np.cumsum(np.hypot(*np.diff(e,axis=0).T))]; k=np.r_[True,np.diff(d)>1e-6]; q_=np.linspace(0,d[-1],n,endpoint=False); return gaussian_filter1d(np.column_stack([np.interp(q_,d[k],e[k,j]) for j in(0,1)]),lis,axis=0,mode='wrap')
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
    def along(pts,dmax):
        '''abscisse curviligne (mm) du point le plus proche d'une ligne, sur une bande'''
        out=np.zeros((H,W),np.float32); tr_=cKDTree(pts); sm_=np.r_[0,np.cumsum(np.hypot(np.diff(pts[:,0])*SU[np.clip(pts[:-1,1].astype(int),0,H-1),np.clip(pts[:-1,0].astype(int),0,W-1)],np.diff(pts[:,1])*SV[np.clip(pts[:-1,1].astype(int),0,H-1),np.clip(pts[:-1,0].astype(int),0,W-1)]))]; iy,ix=np.where(dmax); dd,ii=tr_.query(np.column_stack([ix+.5,iy+.5]),k=2); w=1/(dd+1e-3); out[iy,ix]=(sm_[ii]*w).sum(1)/w.sum(1); return out
    zm=lambda mask: float(np.median(SU[mask])) if mask.any() else .2
    Z=lambda: np.zeros((H,W),np.float32)
    return types.SimpleNamespace(**{k:v for k,v in locals().items() if k not in('G','T','R','X','uv','img','at','t0')},h=Z(),sheer=Z(),rib=Z(),dark=Z(),lisse=Z(),zcr=G['zcr'],G=G)
# =====================================================================  motifs
UB=[(.0185,.338),(.024,.372),(.032,.386),(.04,.398),(.048,.407),(.056,.4135),(.064,.418),(.072,.419),(.08,.4175),(.088,.414),(.096,.408),(.104,.399),(.112,.386),(.120,.370),(.128,.350),(.136,.325),(.143,.296),(.149,.262)]
PAN=[(.0185,.19),(.0180,.22),(.0175,.25),(.0172,.28),(.0178,.31),(.0188,.335)]
FLANC=[(.385,.395),(.403,.47),(.412,.55),(.400,.65),(.378,.765),(.45,.762),(.53,.737),(.600,.695),(.640,.640),(.650,.580),(.649,.520),(.655,.462),(.676,.412),(.716,.368),(.780,.338),(.868,.319),(.800,.318),(.700,.332),(.600,.350),(.500,.370)]
def moitie(c,sd): return c.u*sd>=0
def lignes_buste(c):
    """pli sous le buste, relevé sur le relief et rendu symétrique"""
    CR={sd:c.crease(sd) for sd in(1,-1)}; q=np.linspace(0,1,420); nm={}
    for sd,k in CR.items(): w=np.abs(k[:,0]-k[0,0]); w=w/w[-1]; nm[sd]=np.interp(q,w,k[:,1]-(k[0,1]+(k[-1,1]-k[0,1])*w))
    dv=(nm[1]+nm[-1])/2; return {sd:np.column_stack([k[0,0]+(k[-1,0]-k[0,0])*q,k[0,1]+(k[-1,1]-k[0,1])*q+dv]) for sd,k in CR.items()}
def haut_heros(c):
    """bonnets, ligne ajourée, fronces, côtes sous bretelle, panneau central : identiques au héros"""
    CR=lignes_buste(c); P,H,W,px,py,SU,SV,tt,u,vm=c.P,c.H,c.W,c.px,c.py,c.SU,c.SV,c.tt,c.u,c.vm
    for sd in(1,-1):
        half=moitie(c,sd); ub=CR[sd]; top=P(sd,1,[(.150,.22),(.135,.10),(.118,.05),(.07,.10),(.0185,.15)]); top=np.vstack([[ub[-1,0]+sd*10,ub[-1,1]+260],top]); cup=np.where(half,c.sdf(c.poly(np.vstack([ub,top]))),-50); dl=np.where(half,c.line(ub),99); sg=np.where(cup>0,1,-1)*dl
        c.lisse=np.maximum(c.lisse,sm(0,3,cup)); c.h-=.10*sm(-1,2,cup); c.sheer=np.maximum(c.sheer,.34*sm(0,5,cup)); bd=np.exp(-((sg+1.0)/3.4)**6); row=(sg+4.4)/1.75; sa=c.along(ub,(np.abs(sg+1)<5)&half)
        dots=(.5+.5*np.cos(2*np.pi*row))**2*(.5+.5*np.cos(2*np.pi*(sa/1.9+.5*(np.floor(row+.5)%2))))**2; c.h+=bd*(.17-.62*dots); c.dark=np.maximum(c.dark,bd*(.10+.9*dots))
        pe=P(sd,1,PAN,80); ex=np.interp(py,pe[np.argsort(pe[:,1]),1],pe[np.argsort(pe[:,1]),0]); dp=(px-ex)*sd*SU; y0,y1=pe[:,1].min(),pe[:,1].max(); yn=(py-(y0+y1)/2)*SV; env=sm(y0-25,y0+45,py)*(1-sm(y1-45,y1+10,py))
        fan=yn/(1+np.clip(dp,0,60)/42.); n1=noise(W,H,60,11+sd); n2=noise(W,H,150,21+sd); ph=2*np.pi*(fan/4.6+.16*n2); ln=13+5*n1; g=np.exp(-np.clip(dp,0,99)/np.clip(ln,7,24))*(dp>-.4)*half; c.h+=.46*env*g*(np.sin(ph)+.35*np.sin(2.1*ph+1.3))*sm(-.4,1.4,dp)
        az=np.where(half,c.sdf(c.poly(P(sd,1,[(.118,.06),(.150,.17),(.150,.205),(.138,.200),(.122,.186),(.104,.168),(.088,.150),(.080,.12)]))),-50); a=sm(0,3,az); c.rib=np.maximum(c.rib,a); c.h+=a*.20*(np.cos(2*np.pi*(px*c.zm(a>.5)-.22*vm*sd)/2.5)); c.lisse*=1-a; c.sheer*=1-.8*a
    cl,cr=P(-1,1,PAN,80),P(1,1,PAN,80); o=np.argsort(cl[:,1]); xl=np.interp(py,cl[o,1],cl[o,0]); o=np.argsort(cr[:,1]); xr_=np.interp(py,cr[o,1],cr[o,0]); ybot=min(cl[:,1].min(),cr[:,1].min()); dm=np.minimum(px-xl,xr_-px)*SU; arch=ybot+(1-np.clip(np.abs(px-(xl+xr_)/2)/np.maximum((xr_-xl)/2,1),0,1)**2)*(9/.27); a=sm(-.3,.9,dm)*sm(arch-4,arch+6,py); w=xr_-xl
    ph=(px-xl)/np.maximum(w,1)*24; c.h=c.h*(1-a)+a*(.16*np.cos(2*np.pi*ph)+.04); pt=(.5+.5*np.cos(2*np.pi*ph))**2*(.5+.5*np.cos(2*np.pi*(vm/1.75+.5*(np.floor(ph+.5)%2))))**2; c.h-=a*.26*pt*(1-sm(ybot+60,ybot+190,py)*.55); c.dark=np.maximum(c.dark,a*pt*.55); c.rib=np.maximum(c.rib,a); c.sheer*=1-a; c.lisse*=1-a
    c.h-=.30*np.exp(-(np.abs(dm)/.8)**2)*sm(ybot-10,ybot+20,py)*(np.abs(u)<.2)*(tt<.36)
def cotes_zone(c,contour,pas=2.,amp=.17,sh=.20,som=.16,lis=5):
    """zone en côtes fines délimitée par un contour (part d'angle, hauteur), des deux côtés"""
    for sd in(1,-1):
        fl=c.resamp(c.Q(sd,contour+contour[:1],700),900,lis); fz=np.where(moitie(c,sd),c.sdf(c.poly(fl)),-50); a=sm(-.2,1.2,fz); rr=.5+.5*np.cos(2*np.pi*(c.px-c.W/2)*c.zm(a>.5)/pas); c.h+=a*(amp*(rr**.8)-amp*.75); c.rib=np.maximum(c.rib,.8*a); c.sheer=np.maximum(c.sheer,sh*a); c.dark=np.maximum(c.dark,a*(1-rr)*som); c.h+=.06*np.exp(-((fz+.7)/.9)**2)*moitie(c,sd)
def bande_dos(c,demi,t0,t1,pas=3.15):
    """bande côtelée dans le creux du dos"""
    au=np.abs(c.u); ds=(1-au)*c.W/2*c.SU; dl=demi*(.45+.55*sm(t0,t0+.11,c.tt)); a=(1-sm(-.8,.2,ds-dl))*(1-sm(t1-.01,t1+.004,c.tt))*sm(t0-.012,t0+.055,c.tt)*(au>.5); c.h=c.h*(1-a)+a*(.05+.18*np.cos(2*np.pi*ds/pas)); c.rib=np.maximum(c.rib,a); c.sheer*=1-.9*a; c.lisse*=1-a
def plis_bord(c,larg=9.5,amp=.075,haut=True,jambe=0.):
    """petites fronces le long des bords finis"""
    e=cv2.distanceTransform(c.m.astype(np.uint8),cv2.DIST_L2,5)*.5*(c.SU+c.SV); au=np.abs(c.u); bas=c.tt>.55
    if haut: d=np.where(c.tt<.50,e,99); c.h+=amp*np.exp(-np.clip(d-larg,0,50)/4.5)*(d>larg-.5)*np.sin(2*np.pi*c.px*.24/5.4+1.5*noise(c.W,c.H,170,8))*(au>.03)
    if jambe: d=np.where(bas,e,99); c.h+=jambe*np.exp(-np.clip(d-5,0,50)/7.)*(d>4.5)*np.sin(2*np.pi*(c.px*.24+c.py*.24)/6.2+2.2*noise(c.W,c.H,120,9))*(au>.06)*(au<.94)
def vie(c,k=1.):
    c.h+=k*(.035*noise(c.W,c.H,46,1)+.06*noise(c.W,c.H,130,2)*(1-.5*c.rib)+.02*noise(c.W,c.H,9,3,ax=7.,ay=1.)*(.4+.8*np.clip(c.sheer,0,1)))
def fondre_entrejambe(c):
    """le dessin s'efface sur le gousset pour éviter toute cassure"""
    au=np.abs(c.u); d3=np.sqrt(c.xr**2+((c.yr+.015)/1.6)**2+((c.zr-c.zcr)/1.15)**2); wc=sm(.030,.058,d3); wl=1-(1-sm(.030,.075,au))*(c.tt>.985)-(1-sm(.030,.070,1-au))*(c.tt>1.0); w=wc*(.02+.98*np.clip(wl,0,1)); c.h*=w; c.dark*=w; c.sheer*=.35+.65*wc
def finir(c):
    m=c.m; mf=m.astype(np.float32)
    for a,nb in((c.h,150),(c.sheer,8),(c.dark,8),(c.lisse,8),(c.rib,8)):
        k_=np.arange(nb)/nb; rp=(.5+.5*np.cos(np.pi*k_))[None].astype(np.float32)
        gl=cv2.GaussianBlur(a[:,:3].mean(1,keepdims=True).astype(np.float32),(1,9),0).reshape(-1,1); gr=cv2.GaussianBlur(a[:,-3:].mean(1,keepdims=True).astype(np.float32),(1,9),0).reshape(-1,1); d=(gr-gl)/2*(m[:,1:2]&m[:,-2:-1]); a[:,:nb]+=d*rp; a[:,-nb:]-=d*rp[:,::-1]
    r=lambda a:(np.clip(a,0,1)*mf).astype(np.float32); return dict(h=(c.h*mf).astype(np.float32),sheer=r(c.sheer),rib=r(c.rib),dark=r(c.dark),lisse=r(c.lisse),mask=m,SU=c.SU,SV=c.SV,tt=c.tt,u=c.u)
def brief(c): haut_heros(c); cotes_zone(c,FLANC); bande_dos(c,6.5,.700,1.02,2.6); plis_bord(c,jambe=.085); vie(c); fondre_entrejambe(c)
def thong(c): haut_heros(c); cotes_zone(c,FLANC); plis_bord(c,jambe=.085); vie(c); fondre_entrejambe(c)
# ---------------------------------------------------------------- microfibre : pièces cousues, pas de côtes
def spline(p,n,ferme=False):
    '''courbe lisse par les points, abscisse régulière'''
    if ferme: p=np.vstack([p,p[:1]])
    d=np.r_[0,np.cumsum(np.hypot(*np.diff(p,axis=0).T)**.6)]; k=np.r_[True,np.diff(d)>1e-6]; d,p=d[k],p[k]
    if len(p)<3: q=np.column_stack([np.interp(np.linspace(0,d[-1],6*n),d,p[:,j]) for j in(0,1)])
    else: q=CubicSpline(d,p,bc_type='periodic' if ferme else 'natural')(np.linspace(0,d[-1],6*n))
    e=np.r_[0,np.cumsum(np.hypot(*np.diff(q,axis=0).T))]; u=np.linspace(0,e[-1],n,endpoint=not ferme); return np.column_stack([np.interp(u,e,q[:,j]) for j in(0,1)])
def ligne_q(c,sd,av=(),q=(),ar=(),n=900,lis=9):
    '''ligne du patron : points de face (x,t), de flanc (part d'angle,t), de dos (x,t)'''
    L=[]
    if len(av): L.append(c.P(sd,1,av))
    if len(q): L.append(c.Q(sd,q))
    if len(ar): L.append(c.P(sd,0,ar))
    p=np.vstack(L); r=spline(p,n); e=np.vstack([2*r[0]-r[1:60][::-1],r,2*r[-1]-r[-60:-1][::-1]]); return gaussian_filter1d(e,lis,axis=0)[59:59+n]
def couture(c,sd,L,creux=.30,larg=.55,epaul=.10,ep=3.2,points=0.,som=.35,masque=None):
    '''couture fermée : sillon, deux épaulements, points éventuels'''
    d=np.where(moitie(c,sd),c.line(L),99.); w=1. if masque is None else masque; c.h+=w*(-creux*np.exp(-(d/larg)**2)+epaul*np.exp(-((d-ep*.55)/(ep*.42))**2)); c.dark=np.maximum(c.dark,w*som*np.exp(-(d/(larg*.9))**2))
    if points: sa=c.along(L,(d<ep+1.5)); c.h+=w*points*np.exp(-((d-ep)/.35)**2)*(np.cos(2*np.pi*sa/2.6)>-.3)
    return d
def dessous_ligne(c,L,sd,bas=True):
    '''masque signé (mm) : >0 sous la ligne, côté sd'''
    o=np.argsort(L[:,0]); y=np.interp(c.px[0],L[o,0],L[o,1]); s=np.where((y[None]>c.py) if bas else (y[None]<c.py),1.,-1.); return np.where(moitie(c,sd),s*np.minimum(c.line(L),60),0.)
def bande_collee(c,dist=11.,amp=.07,haut=True,jambe=True):
    '''bande thermocollée au revers du bord : petite marche à peine visible'''
    e=cv2.distanceTransform(c.m.astype(np.uint8),cv2.DIST_L2,5)*.5*(c.SU+c.SV); w=((c.tt<.50)&bool(haut))|((c.tt>=.50)&bool(jambe)); c.h+=w*amp*(1-sm(dist-.35,dist+.35,e)); return e
def boyshort(c):
    '''corsage lisse ; panneau short superposé : diagonales devant, bord libre à la taille au dos, couture milieu dos'''
    for sd in(1,-1):
        L=ligne_q(c,sd,av=[(.004,.985),(.016,.972),(.034,.945),(.062,.895),(.095,.822),(.122,.755)],q=[(.46,.682),(.52,.655),(.60,.640),(.70,.640)],ar=[(.060,.648),(.030,.662),(.0,.676)],lis=16); s=dessous_ligne(c,L,sd); a=sm(-.22,.22,s); c.h+=.42*a*moitie(c,sd); c.dark=np.maximum(c.dark,moitie(c,sd)*.42*np.exp(-((s+.35)/.55)**2)); c.h+=moitie(c,sd)*.05*np.exp(-((s-6.5)/.5)**2); c.lisse=np.maximum(c.lisse,moitie(c,sd)*(1-a)*.6)
    couture_milieu(c,.676,.985,creux=.34,larg=.6,epaul=.13,ep=3.4)
    bande_collee(c); vie(c,.55); fondre_entrejambe(c)
def strong(c):
    '''microfibre lisse : couture milieu dos, coutures de côté, bords à cru'''
    for sd in(1,-1):
        couture(c,sd,ligne_q(c,sd,q=[(.545,.268),(.545,.45),(.54,.62),(.54,.80),(.545,1.0),(.55,1.295)],lis=12),creux=.20,larg=.5,epaul=.07,som=.25)
    couture_milieu(c,.305,.985); bande_collee(c); vie(c,.55); fondre_entrejambe(c)
def plunge(c):
    '''microfibre lisse : une couture par côté, bords à cru'''
    for sd in(1,-1): couture(c,sd,ligne_q(c,sd,q=[(.555,.262),(.553,.40),(.55,.55),(.55,.70)],lis=12),creux=.20,larg=.5,epaul=.07,som=.25)
    bande_collee(c); vie(c,.55); fondre_entrejambe(c)
def cotes_bande(c,t0,t1,pas=2.1,amp=.13,som=.16,maille=.35,w=.008):
    '''ceinture en côtes fines, tout autour'''
    a=sm(t0-w,t0+w,c.tt)*(1-sm(t1-w,t1+w,c.tt)); k=c.W*c.zm(a>.5); n_=max(round(k/pas/4)*4,8); rr=.5+.5*np.cos(2*np.pi*(c.px/c.W)*n_); hz=.5+.5*np.cos(2*np.pi*c.vm/pas*.9); c.h+=a*(amp*(rr**.8)*(1-maille*hz)-amp*.6); c.rib=np.maximum(c.rib,.8*a); c.sheer=np.maximum(c.sheer,.14*a); c.dark=np.maximum(c.dark,a*(1-rr*(1-maille*hz*.6))*som); c.h+=.05*(np.exp(-(((c.tt-t0)*c.Lm*1000)/1.1)**2)+np.exp(-(((c.tt-t1)*c.Lm*1000)/1.1)**2))
def fronce_centre(c,t0,t1,amp=.16,larg=.028):
    '''léger froncé vertical entre les seins'''
    e=sm(t0,t0+.02,c.tt)*(1-sm(t1-.05,t1,c.tt))*np.exp(-(c.xr/larg)**2*1.2)*(c.yr<0); n=noise(c.W,c.H,90,31); c.h+=amp*e*np.sin(2*np.pi*(c.vm/5.2+.22*n))*(.4+.6*np.exp(-(c.xr/.010)**2)); c.h-=.12*e*np.exp(-(c.xr/.0012)**2)
def backless(c):
    '''buste lisse légèrement froncé au milieu, taille côtelée, bas lisse'''
    c.lisse=np.maximum(c.lisse,(1-sm(.42,.45,c.tt))*.8); fronce_centre(c,.14,.36); cotes_bande(c,.438,.668); plis_bord(c,larg=5.2,amp=.05,haut=False,jambe=.06); vie(c,.9); fondre_entrejambe(c)
def arches(c,xc,t0,r0,r1,pas,amp=.28,ecart=((.60,.0),(.85,.006),(1.0,.016),(1.2,.026)),fin=(1.02,1.22)):
    '''deux arches concentriques côtelées sur le ventre, qui descendent sur le devant des cuisses'''
    t_,e_=np.array(ecart).T; x0=xc+np.interp(c.tt,t_,e_); dx=(np.abs(c.xr)-x0)*1000; dz=(t0-c.tt)*c.Lm*1000; d=np.where(dz>0,np.hypot(dx,dz),np.abs(dx)); a=sm(r0-1.2,r0+.8,d)*(1-sm(r1-.8,r1+1.2,d))*(1-sm(*fin,c.tt))*(c.yr<-.01)*(np.abs(c.u)<.49); w=.5+.5*np.cos(2*np.pi*(d-r0)/pas); c.h+=a*(amp*w**.8-amp*.55); c.rib=np.maximum(c.rib,.7*a); c.dark=np.maximum(c.dark,a*(1-w)*.72); c.sheer=np.maximum(c.sheer,.16*a)
def highback(c):
    '''maille fine côtelée, deux arches de maintien sur le ventre'''
    k=c.W*c.zm((c.tt>.5)&(c.tt<.7)&c.m); n_=round(k/2.6/4)*4; c.h+=.035*np.cos(2*np.pi*(c.px/c.W)*n_); c.dark=np.maximum(c.dark,.05*(1-np.cos(2*np.pi*(c.px/c.W)*n_))/2); arches(c,.058,.655,8.,40.,5.4); plis_bord(c,larg=5.2,amp=.05,haut=False); vie(c,.9); fondre_entrejambe(c)
# ---------------------------------------------------------------- filet gainant : rubans cousus, baleines, empiècements
def ruban(c,sd,L,larg=7.,ep=.30,pas=1.7,masque=None,som=.30):
    '''galon zigzag posé sur une couture : bords nets, échelle de points ajourée au milieu'''
    w=moitie(c,sd)*1. if masque is None else moitie(c,sd)*masque; d=np.where(moitie(c,sd),c.line(L),99.); a=(1-sm(larg/2-.25,larg/2+.25,d))*w; k=d<larg/2+1; sa=c.along(L,k); e=.5+.5*np.cos(2*np.pi*sa/pas); c.h=c.h*(1-a)+a*(ep+.10*(e-.5)*(1-np.exp(-(d/.6)**2))-.26*e*np.exp(-(d/.65)**2)); c.dark=np.maximum(c.dark*(1-a),a*(som*e*np.exp(-(d/.6)**2)*2.+.06*(1-e))); c.dark=np.maximum(c.dark,w*.30*np.exp(-((d-larg/2-.5)/.5)**2)); c.sheer*=1-a; c.rib=np.maximum(c.rib,a); return d
def baleine(c,sd,L,larg=9.,ep=.42):
    '''gaine de baleine : bande bombée, deux piqûres'''
    w=moitie(c,sd)*1.; d=np.where(moitie(c,sd),c.line(L),99.); a=(1-sm(larg/2-.3,larg/2+.3,d))*w; sa=c.along(L,d<larg/2+1); c.h=c.h*(1-a*.6)+a*(ep*(1-.30*(d/(larg/2))**2)); c.h+=a*(-.16*np.exp(-((d-larg/2+1.1)/.30)**2)+.12*np.exp(-((d-larg/2+1.1)/.22)**2)*(np.cos(2*np.pi*sa/2.6)>-.2)); c.dark=np.maximum(c.dark,w*.24*np.exp(-((d-larg/2-.4)/.5)**2)); c.sheer*=1-a; c.rib=np.maximum(c.rib,a)
def ferme(c,sd,ar,n=1100,lis=10):
    p=np.vstack([c.Q(sd,[q[1:]]) if q[0]=='q' else c.P(sd,0,[q]) for q in ar]); return gaussian_filter1d(spline(p,n,True),lis,axis=0,mode='wrap')
def milieu(c): return (1-np.abs(c.u))*c.W/2*c.SU          # distance au milieu du dos, mm
def ruban_milieu(c,t0,t1,larg=7.,ep=.30,pas=1.7,som=.30):
    '''galon zigzag sur la couture du milieu dos, symétrique par construction'''
    w=(np.abs(c.u)>.5)*sm(t0-.004,t0+.004,c.tt)*(1-sm(t1-.004,t1+.004,c.tt)); d=milieu(c); a=(1-sm(larg/2-.25,larg/2+.25,d))*w; e=.5+.5*np.cos(2*np.pi*c.vm/pas); c.h=c.h*(1-a)+a*(ep+.10*(e-.5)*(1-np.exp(-(d/.6)**2))-.26*e*np.exp(-(d/.65)**2)); c.dark=np.maximum(c.dark*(1-a),a*(som*e*np.exp(-(d/.6)**2)*2.+.06*(1-e))); c.dark=np.maximum(c.dark,w*.30*np.exp(-((d-larg/2-.5)/.5)**2)); c.sheer*=1-a; c.rib=np.maximum(c.rib,a)
def couture_milieu(c,t0,t1,creux=.30,larg=.55,epaul=.11,ep=3.2,som=.35):
    w=(np.abs(c.u)>.5)*sm(t0-.006,t0+.006,c.tt)*(1-sm(t1-.02,t1,c.tt)); d=milieu(c); c.h+=w*(-creux*np.exp(-(d/larg)**2)+epaul*np.exp(-((d-ep*.55)/(ep*.42))**2)); c.dark=np.maximum(c.dark,w*som*np.exp(-(d/(larg*.9))**2))
def zone_ligne(c,contour,sd): return np.where(moitie(c,sd),c.sdf(c.poly(contour)),-60.)
def firm(c):
    '''filet gainant double : baleines devant, coupes princesse au dos, empiècements ronds aux fesses'''
    c.sheer+=.30
    for sd in(1,-1):
        # fesses : panneau rond, légèrement plus souple
        F_=[('q',.962,.665),('q',.925,.642),(.095,.643),(.137,.672),(.163,.735),(.170,.815),(.157,.900),(.122,.962),(.080,.986),('q',.880,.984),('q',.930,.955),('q',.958,.90),('q',.965,.80),('q',.965,.72)]; K=ferme(c,sd,F_); z=zone_ligne(c,K,sd); c.sheer*=1-.6*sm(0,3,z); ruban(c,sd,np.vstack([K,K[:1]]),larg=6.5)
        ruban(c,sd,ligne_q(c,sd,ar=[(.078,.642),(.088,.72),(.091,.81),(.085,.90),(.076,.985)],lis=6),larg=6.5)
        ruban(c,sd,ligne_q(c,sd,q=[(.503,.580),(.56,.588)],ar=[(.105,.602),(.060,.615),(.022,.626),(.0,.630)]),larg=6.5)
        ruban(c,sd,ligne_q(c,sd,ar=[(.058,.132),(.054,.22),(.049,.33),(.047,.44),(.050,.54),(.056,.612)],lis=6),larg=6.)
        for av in([(.050,.478),(.048,.56),(.051,.66),(.060,.76),(.068,.85)],[(.101,.462),(.097,.54),(.100,.62),(.112,.71),(.124,.78)]): baleine(c,sd,ligne_q(c,sd,av=av,lis=6))
        baleine(c,sd,ligne_q(c,sd,q=[(.47,.365),(.47,.45),(.472,.54)],lis=3)); ruban(c,sd,ligne_q(c,sd,q=[(.50,.585),(.50,.70),(.50,.85),(.50,1.0),(.50,1.15),(.50,1.278)],lis=6),larg=6.)
    ruban_milieu(c,.128,.955); vie(c,.8); fondre_entrejambe(c)
def ceinture_relief(c,t0,larg=13.,ep=.55):
    '''élastique rapporté tout autour'''
    ds=(c.tt-t0)*c.Lm*1000; d=np.abs(ds); a=1-sm(larg/2-.3,larg/2+.3,d); c.h=c.h*(1-a)+a*(ep+.05*np.cos(2*np.pi*c.vm/1.25)+.05*np.cos(2*np.pi*c.px*c.zm(a>.5)/1.9)); c.dark=np.maximum(c.dark*(1-a),.38*np.exp(-((ds-larg/2-.6)/.6)**2)+.18*np.exp(-((ds+larg/2+.5)/.5)**2)); c.sheer*=1-a; c.rib=np.maximum(c.rib,a)
def fullbody(c):
    '''brassière opaque froncée, élastique sous le buste, filet, empiècements opaques aux hanches et aux fesses'''
    c.sheer+=.85*sm(.470,.476,c.tt); c.lisse=np.maximum(c.lisse,1-sm(.44,.46,c.tt)); Lf={}
    for sd in(1,-1):
        # fronces des bonnets
        e=np.exp(-((np.abs(c.xr)-.080)/.036)**4)*sm(.375,.452,c.tt)*(1-sm(.460,.466,c.tt))*(c.yr<-.02)*moitie(c,sd); n=noise(c.W,c.H,110,41+sd,1.,5.); f_=c.px*c.zm((c.tt>.43)&(c.tt<.46)&c.m); ph=.5+.5*noise(c.W,c.H,46,61+sd,1.,6.); c.h+=e*ph*(.46*np.sin(2*np.pi*(f_/7.4+.10*n))+.14*np.sin(2*np.pi*(f_/4.1+.16*n)))
        # hanches et devant de cuisse : panneau opaque entre deux coutures
        A=ligne_q(c,sd,av=[(.004,.938),(.030,.934),(.070,.918),(.110,.892)],q=[(.44,.858),(.515,.838)]); Bq=ligne_q(c,sd,av=[(.022,1.02),(.050,1.066),(.085,1.104),(.118,1.112)],q=[(.43,1.098),(.515,1.060)]); z=zone_ligne(c,np.vstack([A,Bq[::-1]]),sd); c.sheer*=1-sm(-.5,1.,z)
        F_=[('q',.945,.680),('q',.905,.660),(.102,.664),(.143,.705),(.166,.772),(.164,.852),(.138,.922),(.095,.966),('q',.880,.972),('q',.925,.945),('q',.948,.88),('q',.950,.78)]; K=ferme(c,sd,F_); z=zone_ligne(c,K,sd); c.sheer*=1-sm(-.5,1.,z); ruban(c,sd,np.vstack([K,K[:1]]),larg=5.2)
        ruban(c,sd,A,larg=5.2); ruban(c,sd,Bq,larg=5.2); ruban(c,sd,ligne_q(c,sd,q=[(.515,.275),(.515,.45),(.515,.65),(.515,.85),(.515,1.05),(.515,1.262)],lis=6),larg=4.6)
        ruban(c,sd,ligne_q(c,sd,ar=[(.040,.150),(.038,.28),(.036,.42),(.037,.55),(.042,.652)],lis=6),larg=4.6)
    bande_dos(c,9.,.655,1.0,2.6); ceinture_relief(c,.4685); vie(c,.7); fondre_entrejambe(c)
def cincher(c):
    '''ceinture lisse : bande haute, gaines de baleines surpiquées'''
    for sd in(1,-1):
        for av in([(.047,.480),(.045,.55),(.049,.64),(.058,.73),(.066,.805)],[(.104,.470),(.100,.54),(.108,.63),(.126,.71),(.140,.765)]): couture(c,sd,ligne_q(c,sd,av=av,lis=5),creux=.30,epaul=.16,ep=3.6,points=.10)
        couture(c,sd,ligne_q(c,sd,q=[(.50,.440),(.50,.55),(.50,.65),(.50,.762)],lis=5),creux=.30,epaul=.16,ep=3.6,points=.10)
        for ar in([(.040,.438),(.038,.55),(.040,.65),(.045,.775)],[(.094,.437),(.088,.55),(.098,.65),(.115,.768)]): couture(c,sd,ligne_q(c,sd,ar=ar,lis=5),creux=.30,epaul=.16,ep=3.6,points=.10)
        couture(c,sd,ligne_q(c,sd,av=[(.0,.532),(.045,.533),(.090,.527)],q=[(.40,.508),(.50,.497),(.62,.492)],ar=[(.060,.494),(.0,.496)]),creux=.22,epaul=.08,points=.08)
    vie(c,.5)
def dessiner(G):
    t=time.time(); c=toile(G); globals()[G['nom'].replace('-','_')](c); A=finir(c); print('motif',G['nom'],round(time.time()-t,1),'s ; relief mm',A['h'][c.m].min().round(2),A['h'][c.m].max().round(2)); return A
if __name__=='__main__':
    for n in sys.argv[1:]:
        G=pickle.load(open(f'/home/claude/w3d/out/m_{n}.pkl','rb')); A=dessiner(G); pickle.dump(G,open(f'/home/claude/w3d/out/m_{n}.pkl','wb')); np.savez(f'/home/claude/w3d/out/mf_{n}.npz',**A)
        v=np.clip(.5+A['h']*.6,0,1); v=np.dstack([v,v*(1-.35*A['sheer']),v*(1-.35*A['rib'])]); v[~A['mask']]=1; v=np.ascontiguousarray(v); cv2.imwrite(f'/home/claude/w3d/out/mf_{n}.jpg',(v[::-1]*255).astype(np.uint8)[::3,::3])
