"""Couleurs réelles de la boutique. cible = teinte visée à l'écran ; l'albédo en découle (étalonnage fait sur les 4 teintes du héros)."""
import json,numpy as np
C0=json.load(open('/home/claude/w3d/src/couleurs.json'))
s2l=lambda c: np.where(c<=.04045,c/12.92,((c+.055)/1.055)**2.4); l2s=lambda c: np.where(c<=.0031308,c*12.92,1.055*np.clip(c,0,None)**(1/2.4)-.055)
hx=lambda h: np.array([int(h[i:i+2],16) for i in(1,3,5)])/255.; xh=lambda v:'#'+''.join('%02X'%int(round(float(np.clip(x,0,1))*255)) for x in v)
HEROS={'Black':'noir','Cocoa':'cocoa','Jasper':'jasper','Khaki':'khaki'}
WEB0=dict(noir=('#1B1A1D','#2B2526','#1D1C1F','#201F23','#1B1A1D','#18171A'),cocoa=('#5B3A33','#64403A','#5D3C35','#65423B','#5A3932','#5E3F38'),jasper=('#855F50','#8E6758','#876152','#906A5B','#835D4F','#8C6859'),khaki=('#C9A58C','#D3AD94','#CBA88F','#D2B19A','#C7A38A','#D0B29D'))
CIBLES={'Red':'#B3122B','White':'#EDEAE6','Espresso':'#42241D','Cappuccino':'#AC7350','Skin':'#D0AE93','Coffee':'#6B432F','Clay':'#DCB38E','Ivory':'#EFE7DC'}
NOMS=('plein','leger','biais','bretelle','ourlet','boucle')
def teintes(nom):
    """six teintes web (sRGB) d'un coloris"""
    if nom in HEROS and nom not in CIBLES: return WEB0[HEROS[nom]]
    b=s2l(hx(CIBLES[nom])); return tuple(xh(l2s(np.clip(b*k,0,.93))) for k in(1.,1.16,1.03,1.14,.97,1.10))
def cycles(nom):
    if nom in HEROS and nom not in CIBLES: return {k:(tuple(v) if isinstance(v,list) else v) for k,v in C0[HEROS[nom]].items()}
    d={}
    for k,h in zip(NOMS,teintes(nom)): T=s2l(hx(h)); d[k]=tuple(np.maximum((T-.0075)/.915,T*.60).clip(0,.86))
    lum=float(np.dot(s2l(hx(CIBLES[nom])),[.2126,.7152,.0722])); d.update(rug=.6,spec=.33,velours=.14 if lum>.03 else .10,velours_teinte=tuple(np.clip(l2s(s2l(hx(CIBLES[nom]))**.35),.45,1)),stries=float(np.interp(lum,[.01,.05,.15,.45],[.28,.17,.11,.06])),voile=.6); return d
PROPRES={('plunge','Khaki'):'#B98F7C',('strong','Khaki'):'#BE9484',('boyshort','Khaki'):'#C39E88',('cincher','Skin'):'#B68D7F',('cincher','Coffee'):'#74452F',('firm','Skin'):'#C6A387',('fullbody','Skin'):'#D3B59B'}
GALON={('fullbody','Skin'):'#EADBCB',('firm','Skin'):'#CDAD93'}
PEAU=(206,160,134)
_c,_t=cycles,teintes
def _avec(nom,mod,f):
    k=(mod,nom); a=CIBLES.get(nom)
    if k in PROPRES: CIBLES[nom]=PROPRES[k]
    try: return f(nom)
    finally:
        if a is not None: CIBLES[nom]=a
        else: CIBLES.pop(nom,None)
def teintes(nom,mod=None): return _avec(nom,mod,_t)
def cycles(nom,mod=None):
    d=_avec(nom,mod,_c); g=GALON.get((mod,nom)); d['galon']=tuple(np.clip((s2l(hx(g))-.0075)/.915,0,.86)) if g else d['biais']; return d

# coloris de chaque modèle, dans l'ordre de la boutique ; CLAIRE : teinte la plus claire, rendue avec Black pour obtenir les autres
COLORIS=dict(hero=['Black','Cocoa','Jasper','Khaki'],brief=['Black','Cocoa','Jasper','Khaki','Red'],thong=['Black','Cocoa','Khaki'],boyshort=['Black','Cocoa','White','Khaki','Red'],strong=['Black','Cocoa','Khaki'],plunge=['Black','Cocoa','Khaki','White','Brown Leopard','Pink Leopard','Red','Clay'],backless=['Black','Espresso','Cappuccino'],highback=['Black','Espresso','Cappuccino'],firm=['Black','Skin'],fullbody=['Black','Skin'],cincher=['Black','Skin','Coffee'])
CLAIRE=dict(hero='Khaki',brief='Khaki',thong='Khaki',boyshort='White',strong='Khaki',plunge='White',backless='Cappuccino',highback='Cappuccino',firm='Skin',fullbody='Skin',cincher='Skin')
IMPRIMES=dict(zip(('Brown Leopard','Pink Leopard'),(dict(fond='#80604A',tache='#251813',coeur='#5A3F30',pas=11.4,r=.40,ep=.46),dict(fond='#EBD6E6',tache='#97403A',coeur='#C98C93',pas=16.3,r=.41,ep=.52))))
