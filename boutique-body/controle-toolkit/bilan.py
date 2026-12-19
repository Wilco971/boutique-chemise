"""Bilan final : copie contre dépôt, thème en ligne contre son état connu."""
import json,glob,hashlib,subprocess,os
R={'copie':{},'enLigne':{}}
for f in glob.glob('/tmp/etat2/*.txt'):
    for l in open(f).read().split('\n'):
        if l.startswith('{"data"'):
            d=json.loads(l)['data']
            for k in R:
                for n in d[k]['files']['nodes']: R[k][n['filename']]=n
os.chdir('/home/claude/boutique-chemise'); b='boutique-body/theme-silhouette/'; M=[x[len(b):] for x in subprocess.check_output(['git','ls-files',b],text=True).split()]
md=lambda f:hashlib.md5(open(b+f,'rb').read()).hexdigest(); ok=0
for f in M:
    c=R['copie'].get(f)
    if not c: print('ABSENT DE LA COPIE',f)
    elif c['checksumMd5']==md(f): ok+=1
    else: print('DIFFÉRENT',f,c['size'],os.path.getsize(b+f),c['updatedAt'])
print('copie :',ok,'identiques sur',len(M),'| fichiers dans la copie',len(R['copie']),'| en ligne',len(R['enLigne']))
av=json.load(open('/home/claude/controle-toolkit/etat.json'))['enLigne']; ch=[f for f,n in R['enLigne'].items() if f not in av or av[f]['checksumMd5']!=n['checksumMd5']]; print('thème en ligne modifié depuis mon relevé de 17 h 30 :',ch or 'non')
print('dernière modification en ligne',max((n['updatedAt'],f) for f,n in R['enLigne'].items()))
