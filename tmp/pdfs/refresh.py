from config import *
from PIL import Image
d=fitz.open('main.pdf')
for i,p in enumerate(d,1):
 s=1400/p.rect.height
 f=Path('proof/new')/f'{i:03}.png'
 a=p.get_pixmap(matrix=fitz.Matrix(s,s))
 if Image.open(f).tobytes()!=a.samples:
  a.save(f);print('updated',i,flush=True)
