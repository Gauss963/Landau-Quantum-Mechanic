from config import *
from PIL import Image,ImageDraw
import csv,math
d=fitz.open("main.pdf")
rows=[r for r in csv.DictReader(open('proof/figures.tsv'),delimiter='\t') if r['label'].startswith('Fig.')]
for j in range(0,len(rows),20):
 pic=Image.new('RGB',(4*363,5*278),'#ccd0d6')
 for i,row in enumerate(rows[j:j+20]):
  p=int(row['pdf']);a=d[p-1];l=row['label'];k=int(l.split()[-1])
  blocks=a.get_text('words')
  lines=[(q[0],q[1],q[2]) for q,r in zip(blocks,blocks[1:]) if q[4]=='Fig.' and r[4]==str(k)]
  if not lines:print(l,p);continue
  x,y,_=min(lines,key=lambda b:abs(b[0]-289))
  b=[q['rect'] for q in a.get_drawings() if q['color'] and q['color'][0]!=q['color'][1] and q['rect'].y0<y and q['rect'].y1>y-435]
  if not b:print(k);continue
  last=max(t.y1 for t in b)
  top=last
  for r in sorted(b,key=lambda r:r.y1,reverse=True):
   if r.y1>=top-45:top=min(top,r.y0)
  rect=fitz.Rect(67,max(43,top-26),530,y+16)
  f=Image.open('proof/new/%03d.png'%p).crop(tuple(round(c*1400/a.rect.height) for c in rect))
  f.thumbnail((360,275))
  px=(i%4)*363;py=(i//4)*278
  pic.paste(f,(px,py));ImageDraw.Draw(pic).text((px+2,py+2),str(k),fill='#bb2413')
 pic.save(root/f'final{j}.jpg',quality=92)
