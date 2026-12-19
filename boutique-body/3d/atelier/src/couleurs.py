import json
h=lambda s:[round((c/12.92 if c<=.04045 else ((c+.055)/1.055)**2.4),5) for c in [int(s[i:i+2],16)/255 for i in(1,3,5)]]
C={
 'noir':  dict(plein=h('#17161A'),leger=h('#262021'),biais=h('#18171B'),bretelle=h('#1B1A1E'),ourlet=h('#18171A'),boucle=h('#151417'),rug=.60,spec=.42,velours=.10,velours_teinte=[.5,.48,.50],stries=.30),
 'cocoa': dict(plein=h('#553630'),leger=h('#5F3C34'),biais=h('#563731'),bretelle=h('#5C3C36'),ourlet=h('#533530'),boucle=h('#553A34'),rug=.60,spec=.36,velours=.14,velours_teinte=[.75,.55,.48],stries=.13),
 'jasper':dict(plein=h('#80594A'),leger=h('#8A5F4F'),biais=h('#815B4D'),bretelle=h('#886253'),ourlet=h('#7E584A'),boucle=h('#876456'),rug=.60,spec=.34,velours=.14,velours_teinte=[.85,.68,.60],stries=.10),
 'khaki': dict(plein=h('#C4A083'),leger=h('#CCA488'),biais=h('#C7A387'),bretelle=h('#CDAA8F'),ourlet=h('#C29E82'),boucle=h('#CBAE98'),rug=.60,spec=.32,velours=.14,velours_teinte=[1,.90,.80],stries=.07)}
json.dump(C,open('/home/claude/w3d/src/couleurs.json','w'),indent=1)
