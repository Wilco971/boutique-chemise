"""Finitions des coupes autres que celle du héros : bords à cru, biais fins, bretelles réglables, pattes."""
import sys; sys.path.insert(0,'/home/claude/w3d/src')
import numpy as np
from scipy.ndimage import gaussian_filter1d
from scipy.spatial import cKDTree
import trims as tr, cc, garment, m_base as mb, m_modeles as mm
from trims import Surf,band,grid_mesh,merge,tube,stadium,ribbon,stitches,unit,tang,resample,smooth,strap_path
MM=.001; mm_=lambda p:[(a*MM,b*MM) for a,b in p]
CRU=[(-1.9,-.25),(-1.8,.06),(-1.3,.17),(-.6,.21),(0.,.18),(.28,.05),(.36,-.18),(.26,-.45),(-.1,-.66),(-.9,-.80)]
CRU_W=[(-1.8,-.2),(-1.1,.18),(0.,.18),(.34,-.15),(-.1,-.7)]
FIN=[(-5.2,-.3),(-5.3,.15),(-5.0,.46),(-4.4,.58),(-3.6,.50),(-2.4,.66),(-1.2,.72),(-.2,.66),(.5,.40),(.75,-.05),(.55,-.55),(-.1,-.9),(-1.1,-1.1)]          # biais fin plié, 5 mm
FIN_W=[(-5.2,-.3),(-4.8,.52),(-2.6,.66),(-.3,.66),(.7,0.),(.1,-.9)]
PROFILS=dict(cru=(CRU,CRU_W),fin=(FIN,FIN_W),biais=(tr.BIAIS,tr.BIAIS_W),ourlet=(tr.OURLET,tr.OURLET_W))
def nommer(G,sp):
    """repère les boucles : haut, jambes, encolure, emmanchures, bas"""
    R=G['R']; L=G['loops'][:G['nb']]; z=[R[l][:,2].mean() for l in L]; x=[R[l][:,0].mean() for l in L]; o=np.argsort(z)[::-1]; d={}
    if sp.get('col'):
        c=[i for i in o if abs(x[i])<.02 and z[i]>.2][0]; d['encolure']=L[c]; r=[i for i in o if i!=c and abs(x[i])>.05 and z[i]>.15][:2]
        for i in r: d['emmG' if x[i]>0 else 'emmD']=L[i]
        o=[i for i in o if i!=c and i not in r]
    else: d['haut']=L[o[0]]; o=o[1:]
    if sp.get('bas'): d['bas']=L[o[0]]
    else:
        for i in o[:2]: d['jG' if x[i]>0 else 'jD']=L[i]
    return d
def bord(S,G,l,prof,step,sig=.0016):
    P=resample(G['X'][l],step,True); P=resample(smooth(P,sig,step,True),step,True); sg=tr.outward(S,G,P,True); A,b,n,t=band(S,P,mm_(prof),True,sg,step=step,nsm=.003); return A,b,n,t
def lisieres(bs,P,n,W,step,fin0=.004,fin1=.030):
    """les deux lisières de la bretelle épousent l'arrondi de l'épaule"""
    tp=tang(P); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; bl=unit(np.cross(tp,n)); L=[]
    for sg in(1,-1):
        e=P+bl*sg*W/2; q,_=bs.near(e); h=np.einsum('ij,ij->i',e-q,n); h=np.where(np.linalg.norm(e-q,axis=1)<.02,h,0.)-.0004; L.append(gaussian_filter1d(-np.clip(h,-.0015,.0070),.006/step,mode='nearest'))
    L=np.column_stack(L); f=np.clip(np.minimum(s-fin0,s[-1]-fin1-s)/.014,0,1); return L*(f*f*(3-2*f))[:,None]
def bretelle(bs,S,A,B,step,W=.021,ep=.0012,regl=None,patte=None,long=.0105,anneau=True,recul=.0135,axe=None,via=None):
    """bretelle réglable de A (avant ou dessus d'épaule) à B (angle du dos) : ruban, régleur, anneau, pattes cousues"""
    sat=[];met=[];tis=[];pts=[]; qa,na=S.near(A[None]); qb,nb=S.near(B[None]); A_=A+na[0]*(.0001 if patte else .0012)
    if axe is not None:
        # départ dans l'axe de la languette, puis ligne tendue jusqu'au dos
        ax=unit(axe-(axe@na[0])*na[0]); q2,n2=bs.near((A+ax*.015)[None]); P=strap_path(bs,q2[0]+n2[0]*.0012,B+nb[0]*.0012,1,step); P=resample(np.vstack([A_[None],A_[None]*.5+(q2+n2*.0012)*.5,P]),step); P=resample(smooth(P,.006,step),step); q,n=bs.near(P); h=np.einsum('ij,ij->i',P-q,n); P=P+n*np.clip(.0006-h,0,.004)[:,None]
    elif via is not None:
        # passage imposé par-dessus l'épaule : deux lignes tendues raccordées
        qv,nv=bs.near(via[None]); V=qv[0]+nv[0]*.0012; P=np.vstack([strap_path(bs,A_,V,1,step)[:-1],strap_path(bs,V,B+nb[0]*.0012,1,step)]); P=resample(smooth(P,.008,step,it=2),step); q,n=bs.near(P); h=np.einsum('ij,ij->i',P-q,n); P=P+n*np.clip(.0006-h,0,.006)[:,None]
    else: P=strap_path(bs,A_,B+nb[0]*.0012,1,step)
    q,n=bs.near(P); n=unit(gaussian_filter1d(n,.010/step,axis=0,mode='nearest')); s=np.r_[0,np.cumsum(np.linalg.norm(np.diff(P,axis=0),axis=1))]; Lt=s[-1]; tp=tang(P); n=unit(n-np.einsum('ij,ij->i',n,tp)[:,None]*tp); info=dict(P=P,n=n,s=s,A=A,B=B,larg=W)
    lis=lisieres(bs,P,n,W,step); at=lambda d:(np.array([np.interp(d,s,P[:,j]) for j in range(3)]),unit(np.array([np.interp(d,s,n[:,j]) for j in range(3)])),unit(np.array([np.interp(d,s,tp[:,j]) for j in range(3)])))
    ring=Lt-recul if anneau else Lt; slid=(regl if regl is not None else ring-.043) if anneau else Lt+1
    h=ep/2; m1=s<=slid+.002
    if not anneau:
        # bretelle simple : les deux bouts sont cousus à plat sur l'étoffe
        def pose(E,dr,nn,k=.0085):
            x=np.arange(k,0,-step); q,m=S.near(np.array([E+dr*v for v in x])); return q+m*.0007,m
        f0=tp[0]*-1 if axe is None else -unit(axe); f1=tp[-1]; a,na_=pose(A,f0,na[0]); b,nb_=pose(B,f1,nb[0]); Q=np.vstack([a,P[2:-2],b[::-1]]); M_=np.vstack([na_,n[2:-2],nb_[::-1]]); Q=resample(smooth(Q,.0022,step),step); M_=resample(M_,1.)if False else np.column_stack([np.interp(np.linspace(0,1,len(Q)),np.linspace(0,1,len(M_)),M_[:,j]) for j in range(3)]); M_=unit(gaussian_filter1d(M_,.004/step,axis=0,mode='nearest')); lz=lisieres(bs,Q,M_,W,step,.012,.012); r,bb_,nn_,_=ribbon(Q+M_*h,M_,W,ep,step,bomb=lz); sat.append(r)
        for j in(int(.0022/step),int(.0062/step)):
            for i in(j,len(Q)-1-j): pts.append((np.array([Q[i]+M_[i]*(ep+.00016)+bb_[i]*x for x in np.linspace(-W*.42,W*.42,30)]),np.repeat(M_[i][None],30,0)))
        return dict(bretelles=sat,boucles=met,pattes=tis),pts,info
    pre=np.array([P[0]-tp[0]*x+n[0]*h for x in np.arange(.0030,0,-step)]); nm=np.vstack([np.repeat(n[:1],len(pre),0),n[m1]]); r,_,_,_=ribbon(np.vstack([pre,P[m1]+n[m1]*h]),nm,W,ep,step,bomb=np.vstack([np.zeros((len(pre),2)),lis[m1]])); sat.append(r)
    if anneau:
        m2=(s>=slid-.004)&(s<=ring+.0012); lift=np.interp(s[m2],[slid-.004,slid+.003,slid+.012,ring-.006,ring+.0012],[.0031,.0034,.0026,.0026,.0016]); r,_,_,_=ribbon(P[m2]+n[m2]*lift[:,None],n[m2],W,ep,step,bomb=lis[m2]); sat.append(r)
        m3=(s>=slid)&(s<=ring+.0012); r,_,_,_=ribbon(P[m3]+n[m3]*h,n[m3],W,ep,step,bomb=lis[m3]); sat.append(r)
        p0,n0,t0=at(ring+.0012); ar=np.array([[np.cos(a),np.sin(a)] for a in np.linspace(np.pi/2,-np.pi/2,9)]); r,_,_,_=ribbon(p0+n0*.00105+t0*(ar[:,0:1]*.0011)+n0*(ar[:,1:2]*.00095),unit(t0*ar[:,0:1]+n0*ar[:,1:2]),W,ep,step); sat.append(r)
        p0,n0,t0=at(ring); b0=np.cross(t0,n0); fr=lambda Q,l=.0011:p0+Q[:,0:1]*b0+Q[:,1:2]*t0+n0*l; e=W+.0033; up=stadium(e,.0062,.0030); lo=stadium(e*.84,.0072,.0035); met.append(tube(fr(up),.00085,True,12,n0)); met.append(tube(fr(lo+np.array([0,.0066])),.00085,True,12,n0)); lp=min(W*.82,.0165)
        Pl=resample(np.array([p0+t0*d+n0*k for d,k in((.0062,.0024),(.0072,.0027),(.0086,.0026),(.0105,.0022),(.0130,.0018),(.0165,.0016),(.0205,.0013))]),step); r,_,_,_=ribbon(Pl,np.repeat(n0[None],len(Pl),0),lp,.0016,step); tis.append(r)
        Pl=resample(np.array([p0+t0*d+n0*k for d,k in((.0062,-.0001),(.0086,-.0003),(.0130,.0002),(.0190,.0004))]),step); r,_,_,_=ribbon(Pl,np.repeat(n0[None],len(Pl),0),lp,.0012,step); tis.append(r)
        ar2=np.array([[np.cos(a),np.sin(a)] for a in np.linspace(np.pi/2,3*np.pi/2,9)]); r,_,_,_=ribbon(p0+t0*.0062+n0*.00115+t0*(ar2[:,0:1]*.0011)+n0*(ar2[:,1:2]*.00125),unit(t0*ar2[:,0:1]+n0*ar2[:,1:2]),lp,.0013,step); tis.append(r)
        p1,n1,t1=at(slid); b1=np.cross(t1,n1); fr1=lambda Q,l:p1+Q[:,0:1]*b1+Q[:,1:2]*t1+n1*l; met.append(tube(fr1(stadium(W+.0041,.0094,.0022),.0021),.00085,True,12,n1)); bar=np.array([(x,0.) for x in np.linspace(-W/2-.0015,W/2+.0015,14)]); met.append(tube(fr1(bar,.0021),.00080,False,12,n1))
    if patte:
        # bout du corsage replié et piqué : la bretelle en sort ; la patte épouse l'étoffe
        ta=unit(P[10]-P[0]) if axe is None else unit(unit(P[5]-P[0])*.4+ax*.6); g,bb,nn=patte_tissu(S,A,ta,na[0],patte,long,tr.WEB); tis.append(g); w=patte*.43; pts.append((np.array([bb(x) for x in np.linspace(-w,w,50)]),np.repeat(nn[None],50,0)))
    return dict(bretelles=sat,boucles=met,pattes=tis),pts,info
def patte_tissu(S,A,ta,n0,larg,long,web,hs=((1.,-.0001),(.93,.00045),(.80,.00062),(.45,.00078),(.20,.00105),(.0,.00135))):
    """ourlet replié au bout d'une languette : nappe posée sur l'étoffe, rabattue au bout"""
    n0=unit(n0-(n0@ta)*ta); b=np.cross(ta,n0); ws=np.linspace(-.5,.5,7 if web else 17); e=np.clip((.5-np.abs(ws))*larg/.0009,0,1); rows=[]; d=np.array([q[0] for q in hs]); h=np.array([q[1] for q in hs]); dd=np.interp(np.linspace(0,1,6 if web else 14),np.linspace(0,1,len(d)),d); hh=np.interp(dd[::-1],d[::-1],h[::-1])[::-1]
    base=lambda x,y:A-ta*y+b*x; fin,_n=S.near(np.array([base(w*larg,.0004) for w in ws]))
    for y,k in zip(dd,hh): q,n=S.near(np.array([base(w*larg,max(y*long,.0004)) for w in ws])); rows.append(q+n*(k*(.25+.75*np.sqrt(e)))[:,None]+b*(ws*0)[:,None])
    for o,k in((.0009,.00115),(.0014,.0006),(.0014,-.0001),(.0008,-.0005)): rows.append(fin+_n*(k*(.3+.7*np.sqrt(e)) if k>0 else np.full(len(ws),k))[:,None]+ta*o)
    g=grid_mesh(np.array(rows)); j=int(len(dd)*.55); L=rows[j]; return g,(lambda x: np.array([np.interp(x,ws*larg,L[:,k]) for k in range(3)])+n0*.00012),n0
def coin(G,q,sd=1):
    """point de l'étoffe tendue correspondant à un point de contrôle du repos"""
    B=mb.base(); B.large(True); p=B.pt(q,sd); B.large(False); i=np.argmin(np.linalg.norm(G['R']-p,axis=1)); return G['X'][i]
def construire(G,bs,step,web):
    sp=mm.MODELES[G['nom']]; S=Surf(G['X'],G['T']); L=nommer(G,sp); st=sp.get('bords',{}); out={}; info={'bretelles':{},'boucles':L}; pq=[]; gr={}
    for k,l in L.items():
        t=st.get(k,st.get('jambe' if k in('jG','jD') else 'haut' if k in('haut','encolure','emmG','emmD') else 'bas','cru'))
        if t=='aucun': continue
        pr=PROFILS[t][1 if web else 0]; A,b,n,tg=bord(S,G,l,pr,step); gr.setdefault('bord_cru' if t=='cru' else 'ourlets' if t in('ourlet','fin') else 'biais',[]).append(grid_mesh(A,True))
        if not web and t in('fin','ourlet'): pq.append((A[:,{'fin':4,'ourlet':4}[t]],n))
    for nm,fn in(('bretelle',bretelle),):
        b=sp.get(nm)
        if not b: continue
        o=dict(b); a0,a1=o.pop('av'); b0,b1=o.pop('ar')
        for k,sd in(('L',1),('R',-1)):
            A=(coin(G,a0,sd)+coin(G,a1,sd))/2; Bq=(coin(G,b0,sd)+coin(G,b1,sd))/2; v_=o.pop('via',None) if sd==1 else v_; B_=mb.base(); B_.large(True); vv=None if v_ is None else B_.P[np.argmin(np.linalg.norm(B_.R-B_.pt(v_,sd),axis=1))]; B_.large(False); d=np.linalg.norm(G['X']-A,axis=1); m=(d>.014)&(d<.022); r,pt,inf=fn(bs,S,A,Bq,step,axe=A-G['X'][m].mean(0) if o.get('patte') else None,via=vv,**o); pq+=pt; info['bretelles'][k]=inf
            for q,v in r.items(): gr.setdefault(q,[]).extend(v)
    for k,v in gr.items():
        if v: out[k]=merge(v)
    if sp.get('gousset'): import m_finitions as mf; out['pressions'],out['rabat']=mf.pressions(G,S,step,web,**sp['gousset'])
    for nm in sp.get('extras',[]):
        import m_fermetures as fx; r=getattr(fx,nm if nm!='zip' else 'zip_')(G,S,bs,step,web,sp,info)
        for k,v in r.items(): out[k]=merge([out[k],v]) if k in out else v
    if pq and not web: out['piqures']=merge(([out['piqures']] if 'piqures' in out else [])+[stitches(q,m) for q,m in pq])
    return out,info,S
