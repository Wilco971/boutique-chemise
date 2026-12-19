"""Lecture de la base anatomique CC0 (format MHP1) et des formes paramétrables."""
import gzip, json, struct
import numpy as np
ROOT='/home/claude/w3d/dl/ara/package/assets/'
TY={'Uint32Array':np.uint32,'Float32Array':np.float32,'Uint8Array':np.uint8,'Uint16Array':np.uint16,'Int16Array':np.int16,'Int32Array':np.int32,'Int8Array':np.int8}
def load_pack(p):
    b=gzip.decompress(open(p,'rb').read())
    assert b[:4]==b'MHP1'
    n=struct.unpack('<I',b[4:8])[0]
    h=json.loads(b[8:8+n].decode())
    base=8+n
    if base%4: base+=4-base%4
    out={}
    for a in h['arrays']:
        t=np.dtype(TY[a['type']])
        out[a['name']]=np.frombuffer(b,dtype=t,count=a['length'],offset=base+a['offset']).copy()
    return h['meta'],out
class Body:
    def __init__(s):
        s.meta,s.a=load_pack(ROOT+'base.pack')
        s.tm,s.ta=load_pack(ROOT+'targets.pack')
    def info(s):
        print({k:(v if not isinstance(v,(dict,list)) else type(v).__name__+str(len(v))) for k,v in s.meta.items()})
        for k,v in s.a.items(): print('  ',k,v.dtype,v.shape,v[:8])
        print({k:(v if not isinstance(v,(dict,list)) else type(v).__name__+str(len(v))) for k,v in s.tm.items()})
        for k,v in s.ta.items(): print('  ',k,v.dtype,v.shape,v[:12])
if __name__=='__main__':
    B=Body(); B.info()
    print(list(B.meta['joints'].keys()))
    for k,v in B.meta.items():
        if k not in('joints',): print(k,str(v)[:700])
    n=list(B.tm['targets'].keys()); print(len(n)); print([x for x in n if x.startswith('macro') and 'female' in x and 'young' in x]); print([x for x in n if x.startswith('breast') and 'young' in x][:60])
