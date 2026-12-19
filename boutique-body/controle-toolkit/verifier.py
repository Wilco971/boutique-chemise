"""Compare les empreintes des fichiers reçus par Shopify avec celles du dépôt. verifier.py resultat.txt [liste.txt]"""
import json,sys,hashlib,os,re
R='/home/claude/boutique-chemise/boutique-body/theme-silhouette/'; t=open(sys.argv[1]).read(); d=[json.loads(l)['data'] for l in t.split('\n') if l.startswith('{"data"')][0]
print('tâche',d.get('job')); th=d['theme']; print('traitement',th.get('processing'),th.get('processingFailed')); N={n['filename']:n for n in th['files']['nodes']}
L=open(sys.argv[2]).read().split() if len(sys.argv)>2 else list(N); ok=0
for f in L:
    if f.startswith('config/'): continue
    m=hashlib.md5(open(R+f,'rb').read()).hexdigest() if os.path.exists(R+f) else None
    if f not in N: print('ABSENT DU RÉSULTAT',f)
    elif N[f]['checksumMd5']==m: ok+=1
    else: print('DIFFÉRENT',f,N[f]['size'],os.path.getsize(R+f),N[f]['updatedAt'])
print(ok,'identiques sur',len([f for f in L if not f.startswith('config/')]))
