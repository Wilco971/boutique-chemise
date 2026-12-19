"""Fiches des modèles : tracé des bords, finitions, matière, couleurs. Repère t : 0 = épaule, 1 = entrejambe."""
# ---- lignes de jambe (cuisse côté gauche de la personne, en miroir pour l'autre)
AVANT=[('cy',95,.684),('cy',82,.695),('cy',70,.721),('cy',60,.752),('cy',50,.792),('cy',40,.834),('cy',30,.876),('av',.042,.915)]      # du flanc à l'aine, droite à 45 degrés vue de face
CULOTTE=AVANT+[('en',-.074,.035),('en',-.050,.033),('en',-.024,.031),('en',.004,.027),('en',.024,.022),('ar',.040,.994),('ar',.066,.984),('ar',.092,.964),('cy',134,.930),('cy',125,.884),('cy',118,.828),('cy',113,.776),('cy',108,.728),('cy',102,.695)]
STRING=AVANT+[('en',-.078,.030),('en',-.056,.026),('en',-.032,.020),('en',-.008,.0135),('en',.014,.0090),('ar',.0068,.985),('ar',.0066,.940),('ar',.0075,.895),('ar',.0125,.852),('ar',.026,.812),('ar',.048,.778),('ar',.076,.752),('cy',132,.728),('cy',122,.709),('cy',110,.693)]
# ---- hauts en V à larges bretelles prises dans le corsage, dos en U (Boyshort, Strong-Support, Plunge Thong)
def haut_v(tv=.235,x0=.092,x1=.126,y=.018,bas=.262,dos=.300,xc=.099,tc=.168):
    return [('av',0,tv,'coin'),('av',.026,tv-.052),('av',.050,tv-.108),('av',.070,tv-.166),('ep',x0-.002,-.034),('ep',x0,y,'coin'),('ep',x1,y,'coin'),('av',x1+.008,.060),('av',x1+.016,.105),('av',.139,.155),('cy',80,.222),('cy',92,bas),('cy',108,bas-.018),('ar',.128,.212),('ar',xc+.007,tc,'coin'),('ar',xc-.007,tc+.002,'coin'),('ar',.077,.226),('ar',.052,.272),('ar',.026,dos-.006),('ar',0,dos)]
def brt(x0,x1,y=.018,xc=.099,tc=.168,**k):
    d=dict(av=(('ep',x0,y),('ep',x1,y)),ar=(('ar',xc-.006,tc+.003),('ar',xc+.006,tc+.001)),W=.021,regl=.034); d.update(k); return d
# tension d'une microfibre gainante : franchit le sillon et le pli sous le buste, galbe continu
SILLON=(0,.030,.88,.12,'ar',.034)
BUSTE_LISSE=[(0,.034,.31,.070,'av',.040),(.084,.056,.442,.034,'av',.042),(.088,.036,.235,.050,'av',.030),(.10,.05,.36,.05,'av',.016)]
# ---- Backless : encolure douce, fines bretelles, dos ouvert jusqu'à la taille, jambe échancrée, fesse à demi couverte
HAUT_DOS_NU=[('av',0,.142),('av',.032,.134),('av',.070,.108),('av',.107,.072,'coin'),('av',.121,.118),('av',.140,.170),('cy',78,.232),('cy',92,.264),('cy',106,.246),('ar',.130,.200),('ar',.112,.160,'coin'),('ar',.099,.215),('ar',.081,.30),('ar',.060,.40),('ar',.036,.495),('ar',.017,.543),('ar',0,.555)]
TANGA=[('cy',98,.700),('cy',84,.706),('cy',71,.727),('cy',60,.757),('cy',50,.795),('cy',40,.836),('cy',30,.877),('av',.042,.916),('en',-.074,.035),('en',-.050,.032),('en',-.024,.029),('en',.004,.026),('en',.024,.026),('ar',.040,.978),('ar',.064,.943),('ar',.092,.897),('ar',.118,.845),('ar',.139,.797),('cy',117,.753),('cy',108,.722)]
# ---- High-Back : poitrine libre, encolure carrée sous le buste, dos haut, larges bretelles
HAUT_CARRE=[('av',0,.466),('av',.045,.463),('av',.086,.446),('av',.120,.398),('av',.134,.320),('av',.131,.235),('av',.119,.168),('av',.106,.122,'coin'),('av',.128,.114,'coin'),('av',.149,.185),('cy',74,.255),('cy',85,.326),('cy',97,.346),('cy',108,.316),('ar',.135,.262),('ar',.113,.212),('ar',.101,.186,'coin'),('ar',.079,.188,'coin'),('ar',.061,.232),('ar',.034,.264),('ar',0,.276)]
# ---- Fajas Firm Control : poitrine libre, larges bretelles prises dans le corsage, dos haut
COL_FIRM=[('av',0,.468),('av',.045,.465),('av',.086,.448),('av',.119,.400),('av',.132,.320),('av',.127,.235),('av',.110,.160),('av',.094,.092),('ep',.083,-.030),('ep',.079,.012),('ar',.078,.052),('ar',.070,.096),('ar',.048,.119),('ar',.022,.125),('ar',0,.126)]
EMM_FIRM=[('ep',.118,.004),('av',.130,.062),('av',.140,.115),('av',.149,.180),('cy',75,.238),('cy',88,.276),('cy',101,.262),('cy',111,.222),('ar',.140,.165),('ar',.133,.105),('ar',.124,.055)]
# ---- Fajas Full-Body : brassière couvrante à encolure ronde
COL_FULL=[('av',0,.172),('av',.030,.164),('av',.058,.134),('av',.074,.086),('ep',.076,-.030),('ep',.074,.012),('ar',.074,.052),('ar',.064,.104),('ar',.040,.134),('ar',.018,.143),('ar',0,.145)]
EMM_FULL=[('ep',.116,.004),('av',.127,.062),('av',.136,.115),('av',.148,.180),('cy',75,.232),('cy',88,.262),('cy',101,.250),('cy',111,.214),('ar',.139,.162),('ar',.131,.104),('ar',.122,.054)]
# ---- Waist Cincher : ceinture du dessous du buste aux hanches
HAUT_CEINT=[('av',0,.474),('av',.045,.476),('av',.092,.470),('cy',62,.458),('cy',80,.444),('cy',100,.436),('cy',125,.434),('ar',.055,.436),('ar',0,.438)]
BAS_CEINT=[('av',0,.820),('av',.036,.816),('av',.074,.802),('cy',52,.786),('cy',70,.772),('cy',90,.764),('cy',115,.766),('ar',.07,.774),('ar',0,.780)]
CULOTTE_BASSE=[('cy',95,.812),('cy',82,.818),('cy',70,.832),('cy',60,.850),('cy',50,.872),('cy',40,.898),('cy',30,.921),('av',.043,.942),('en',-.074,.035),('en',-.050,.033),('en',-.024,.031),('en',.004,.027),('en',.024,.022),('ar',.040,.996),('ar',.066,.990),('ar',.092,.976),('cy',134,.948),('cy',125,.914),('cy',118,.880),('cy',113,.850),('cy',108,.828),('cy',102,.816)]
# ---- dessous de présentation
DESSOUS={
 'culotte':dict(haut=[('av',0,.70),('av',.06,.70),('cy',60,.70),('cy',90,.70),('cy',120,.70),('ar',.06,.70),('ar',0,.70)],jambe=CULOTTE_BASSE,graine=(0,-.13,.05),jeu=.0007,tensions=[(0,.030,.88,.12,'ar',.034)]),
 'soutien':dict(haut=[('av',0,.292),('av',.022,.282),('av',.055,.222),('av',.092,.168),('av',.122,.160),('av',.146,.205),('cy',80,.300),('cy',95,.325),('cy',120,.330),('ar',.06,.335),('ar',0,.335)],bas=[('av',0,.478),('av',.04,.482),('av',.09,.486),('cy',60,.474),('cy',90,.425),('cy',120,.400),('ar',.06,.395),('ar',0,.395)],graine=(.085,-.16,.36),jeu=.0008,tensions=[(0,.030,.33,.05,'av',.026),(.084,.056,.442,.030,'av',.020)]),
 'short':dict(haut=[('av',0,.60),('av',.06,.60),('cy',60,.60),('cy',90,.60),('cy',120,.60),('ar',.06,.60),('ar',0,.60)],ourlet=1.115,graine=(0,-.13,.1),jeu=.0006,tensions=[(0,.030,.88,.12,'ar',.034)]),
}
DESSOUS['soutien_b']=dict(DESSOUS['soutien'],bretelle=dict(av=('av',.114,.168),ar=('ar',.078,.338),W=.0165,anneau=False))
MODELES={
 'firm':dict(ref='MT000152',nom='Sculpt Fajas Firm Control',col=COL_FIRM,emm=EMM_FIRM,epaule=True,ourlet=1.36,tissu='filet',tensions=[SILLON,(0,.06,.60,.12,'av',.022)],bords=dict(haut='fin',jambe='aucun'),sous=['soutien'],dentelle=.046,extras=['agrafes','dentelle'],agrafes=[dict(t=(.482,.950),n=20)]),
 'fullbody':dict(ref='MHW100215',nom='Sculpt Fajas Full Body',col=COL_FULL,emm=EMM_FULL,epaule=True,ourlet=1.37,tissu='filet',tensions=[SILLON]+BUSTE_LISSE,bords=dict(haut='fin',jambe='aucun'),dentelle=.060,extras=['sous_buste','agrafes','dentelle'],sous_buste=.4685,agrafes=[dict(t=(.191,.455),n=9),dict(t=(.484,.950),n=19)]),
 'cincher':dict(ref='MT000880',nom='Waist Cincher',haut=HAUT_CEINT,bas=BAS_CEINT,graine=(0,-.13,.1),tissu='lisse',rug=.56,spec=.36,raideur=1.3,bords=dict(haut='fin',bas='fin'),sous=['soutien_b','culotte'],extras=['zip'],zip=(.488,.808),bretelle=dict(av=(('av',.112,.468),('av',.112,.468)),ar=(('ar',.086,.437),('ar',.086,.437)),W=.0085,regl=.115,via=('ep',.126,.012))),
 'strong':dict(ref='MT000687',nom='Strong-Support Sculpt',haut=haut_v(tv=.215,x0=.081,x1=.114),epaule=True,ourlet=1.30,tissu='lisse',tensions=[SILLON]+BUSTE_LISSE,raideur=1.15,bretelle=brt(.081,.114,patte=.0350,regl=.056,W=.022)),
 'plunge':dict(ref='MT000637',nom='Plunge Thong Sculpt',haut=haut_v(tv=.232,x0=.088,x1=.112),epaule=True,jambe=STRING,tissu='lisse',tensions=BUSTE_LISSE,raideur=1.10,bretelle=brt(.088,.112,patte=.0262,regl=.056,W=.020),sous=['short'],gousset=dict(y=(-.046,),x=(-.0085,.0085),pli=-.026,w=.016)),
 'backless':dict(ref='Backless',nom='Backless Sculpt',haut=HAUT_DOS_NU,jambe=TANGA,bords=dict(haut='fin',jambe='fin'),tensions=BUSTE_LISSE,bretelle=dict(av=(('av',.107,.074),('av',.107,.074)),ar=(('ar',.112,.162),('ar',.112,.162)),W=.0105,anneau=False),sous=['short']),
 'highback':dict(ref='High-Back',nom='High-Back Sculpt',haut=HAUT_CARRE,epaule=True,ourlet=1.36,bords=dict(haut='fin',jambe='ourlet'),tensions=[SILLON],bretelle=dict(av=(('av',.107,.124),('av',.127,.116)),ar=(('ar',.100,.188),('ar',.080,.190)),W=.0205,anneau=False),sous=['soutien']),
 'boyshort':dict(ref='MT001335',nom='Boyshort Sculpt',haut=haut_v(tv=.245,x0=.086,x1=.112),epaule=True,ourlet=1.24,tissu='lisse',tensions=[SILLON]+BUSTE_LISSE,raideur=1.15,bretelle=brt(.086,.112,patte=.0285,regl=.062)),
 'brief':dict(ref='MT000460',nom='Brief Sculpt',haut='heros',jambe=CULOTTE),
 'thong':dict(ref='MT000494',nom='Thong Sculpt',haut='heros',jambe=STRING,sous=['short'],gousset=dict(y=(-.046,),x=(-.0085,.0085),pli=-.026,w=.016)),
}
LISSE_BAS=[(0,.040,.965,.060,'av',.046)]
for _q in list(MODELES.values())+[DESSOUS['culotte'],DESSOUS['short']]: _q['tensions']=list(_q.get('tensions',[]))+LISSE_BAS
