import sys
from PIL import Image
Image.MAX_IMAGE_PIXELS=None
# usage: out W H  path:x0,y0,x1,y1(fractions) ...
out=sys.argv[1]; H=int(sys.argv[2]); ims=[]
for a in sys.argv[3:]:
    p,b=a.rsplit(':',1) if ':' in a else (a,'0,0,1,1')
    x0,y0,x1,y1=map(float,b.split(','))
    im=Image.open(p).convert('RGB'); w,h=im.size
    im=im.crop((int(x0*w),int(y0*h),int(x1*w),int(y1*h)))
    im=im.resize((int(im.size[0]*H/im.size[1]),H),Image.LANCZOS); ims.append(im)
W=sum(i.size[0] for i in ims)+6*(len(ims)-1)
o=Image.new('RGB',(W,H),'white'); x=0
for i in ims: o.paste(i,(x,0)); x+=i.size[0]+6
o.save(out,quality=90); print(o.size)
