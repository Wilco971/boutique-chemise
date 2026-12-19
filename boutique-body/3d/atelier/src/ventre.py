from PIL import Image; import numpy as np
T=dict(Cocoa='#5B3A33',Khaki='#C9A58C',Black='#1D1B1D',Jasper='#855F50')
for i,n in enumerate(('Cocoa','Khaki','Black','Jasper')):
    im=np.asarray(Image.open(f'/home/claude/w3d/out/w_{i}.png').convert('RGB')); h,w=im.shape[:2]; a=im[int(.44*h):int(.50*h),int(.485*w):int(.525*w)].reshape(-1,3); p=im[int(.60*h):int(.64*h),int(.38*w):int(.42*w)].reshape(-1,3); print(n,'ventre #%02X%02X%02X'%tuple(np.median(a,0).astype(int)),'cible',T[n],'max image',im.reshape(-1,3).max(0))
