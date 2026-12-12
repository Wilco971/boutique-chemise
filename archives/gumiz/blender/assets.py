import os
from PIL import Image
R = '/home/claude/renders/'
A = '/home/claude/site/assets/'
os.makedirs(A, exist_ok=True)
for src, dst in [('hero', 'hero'), ('macro', 'macro'), ('pouch3q', 'pouch3q'),
                 ('card_trio', 'trio'), ('card_beach', 'beach'), ('card_burst', 'burst')]:
    p = R + src + '.png'
    if os.path.exists(p):
        Image.open(p).convert('RGB').save(A + dst + '.webp', quality=82, method=6)
for src in ['bear_yellow_a', 'bear_yellow_b', 'bear_red_a', 'bear_orange_a', 'bear_green_a']:
    im = Image.open(R + src + '.png').convert('RGBA')
    im = im.crop(im.getbbox())
    w = 240
    im = im.resize((w, round(im.height * w / im.width)), Image.LANCZOS)
    im.save(A + src.replace('_', '-') + '.webp', quality=85, method=6)
    print(src, im.size)
for f in sorted(os.listdir(A)):
    print(f, os.path.getsize(A + f) // 1024, 'KB')
