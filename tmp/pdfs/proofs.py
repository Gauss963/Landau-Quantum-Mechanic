from config import *
from collections import defaultdict
import csv
d=fitz.open(root/'verified/main.pdf')
ns=d.resolve_names()
def target(name):return ns[name]['page']+1
def write(table,header,rows):
 with open('proof/'+table+'.tsv','w') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header.split());w.writerows(rows)
toc=d.get_toc()
titles_pdf=[t for level,t,page in toc if level==2]
def clean(x):return re.sub(r'\\texorpdfstring\{[^}]*\}\{([^}]*)\}',r'\1',x).replace('--','–')
assert titles_pdf==list(map(clean,sections))
titles=list(map(clean,titles))
chstart=[0]+[target(f'chapter.{i}') for i in range(1,19)]+[toc[-8][-1],toc[-1][-1]]
secids=[0]*695
for i,p in enumerate(sp,1):
 for n in range(p,688):secids[n]=i
chapters=[];eq=[];sec=[];fig=[[x.title(),m,'',target('graph.'+x),'figures/'+x+'.tex','publication.tex',j,'TikZ'] for x,m,j in [('imprint',4,47),('bookaid',5,84)]]
am=iter(sorted((int(k[4:]),v) for k,v in ns.items() if k.startswith('AMS.')))
aux=(root/'verified/main.aux').read_text()
figdest={int(i):target(k) for i,k in re.findall(r'\\newlabel\{fig:(\d+)\}.*?\{(figure\.caption\.\d+)\}',aux)}
eqpages=defaultdict(set);tags=defaultdict(list);drawings=defaultdict(list)
body={};s=0;checklogs=[]
def checklog(l):
 txt=l.read_text()
 assert not re.search('Overfull|Underfull|Missing character|Warning:|^!',txt,re.M),l
 checklogs.append(l)
checklog(root/'verified/main.log')
tables=[]
tp=[272,280,292,293,295,295,396,412,456,466,599]
tdest={int(i):target(k) for i,k in re.findall(r'\\newlabel\{tab:(\d+)\}.*?\{(table\.caption\.\d+)\}',aux)}
def sid(i):return i if i<=152 else chr(96+i-152)
for c in range(1,20):
 file=texfile(c);src=Path(file).read_text()
 start=s+1;ne=len(eq);nf=len(fig)
 parsed=[]
 for j,l in enumerate(src.splitlines(),1):
  if '% Source PDF' in l:
   n=int(l.split()[-1]);parsed.append(n);body[n]=(c,j)
  if l.startswith(r'\section'):
   s+=1
   assert n==sp[s-1],(n,s,sp[s-1])
   sec.append([sid(s),titles_pdf[s-1],c,n,n-17,target(f'section.{c}.{s}' if c<19 else 'section.appendix.'+sid(s)),file,j])
  for t in re.findall(r'\\tag\{([^}]+)\}',l):
   _,a=next(am);p=a['page']+1
   if '.' in t:assert t.split('.')[0]==str(sid(s)),(n,s,t)
   eq.append([t,sid(s),n,n-17,p,file,j]);tags[n].append(t);eqpages[n].add(p)
  for num in re.findall(r'\\label\{tab:(\d+)\}',l):
   i=int(num);p=tdest[i];m=tp[i-1];extra=int(i in (7,9))
   tables.append([i,m,m+extra,p,p+extra,file,j,l.split(r'\caption{')[1].split(r'}\label')[0]])
   for z in range(extra+1):drawings[m+z].append([f'Table {i}',p+z])
  for stem in re.findall(r'\\qedgraph\{([^}]+)\}|\\input\{figures/([^}]+)\}',l):
   x=''.join(stem)
   if x.startswith('fig'):
    i=int(x[3:]);p=figdest[i];m=figpages[i-1];label='Fig. '+str(i)
    method=dict.fromkeys([23,49,55],'TikZ (calculated)').get(i,'TikZ')
   else:
    p=target('original.'+str(n-17));m=n;label=x;method='TikZ'
   fig.append([label,m,m-17,p,'figures/'+x+'.tex',file,j,method])
   drawings[m].append([label,p])
 assert parsed==list(range(starts[c],starts[c+1]))
 nch=len(eq)-ne;ng=len(fig)-nf
 apart=''
 if c:
  filepart=root/f'independent/build/part-{c}.pdf'
  checklog(filepart.with_suffix('.log'))
  part=fitz.open(filepart)
  apart=len(part)
  assert [a[1] for a in part.get_toc()]==[titles[c]]+titles_pdf[start-1:s]
  assert {k for k in part.resolve_names() if k.startswith('original.')}=={f'original.{n-17}' for n in parsed}
  assert len([k for k in part.resolve_names() if k.startswith('AMS.')])==nch
  assert sum(len(re.findall(r'Fig\.\s*\d+',p.get_text())) for p in part)>=src.count(r'\label{fig:')
  assert f'§{sid(start)}.' in part[0].get_text(),c
 chapters.append([c,titles[c],file,sid(start),sid(s),starts[c],starts[c+1]-1,chstart[c],chstart[c+1]-1,nch,ng,len(re.findall(r'\\solution\b',src)),apart])
write('tables','number scan last_scan pdf last_pdf file line title',tables)
write('chapters','chapter title file first_section last_section first_scan last_scan first_pdf last_pdf tags figures solutions standalone_pages',chapters)
write('equations','tag section scan folio pdf file line',eq)
write('sections','section title chapter scan folio pdf file line',sec)
write('figures','label scan folio pdf file parent line method',fig)
front=['Cover','Half title','Series','Title','Copyright']+['Contents']*5+['Blank']+['Preface']*4+['Notation','Blank']
pages=[]
for n in range(1,695):
 f='';j='';folio='';section='';y=0
 if n<=17:
  title=front[n-1];a=b=k=n if n>=11 else n+1
  folio='- i ii iii iv v vi vii viii ix x xi xii xiii xiv xv xvi'.split()[n-1]
  if n==1:a=k=1;folio=''
  f='cover.tex' if n==1 else 'publication.tex' if n<=5 else 'main.tex' if n<=11 or n==17 else 'notation.tex' if n==16 else 'preface.tex'
  if 6<=n<=10:a=k=[7,7,8,9,10][n-6];b=min(a+1,10) if n>6 else 7
  j=next((j for j,l in enumerate(Path(f).read_text().splitlines(),1) if l=='% Source PDF '+str(n) or (f=='main.tex' and ((n<=10 and l==r'\tableofcontents') or (n>10 and 'intentionally left' in l and l.startswith(r'\clearpage')==(n==17))))),1)
  if n in (4,5):drawings[n]=[[fig[n-4][0],k]]
 elif n<=687:
  c,j=body[n];f=texfile(c);title=titles[c];folio=n-17
  dest='original.'+str(folio);k=target(dest)
  y=round(d[k-1].rect.height-ns[dest]['to'][1],1)
  b=target('original.'+str(folio+1)) if n+1<starts[c+1] else chstart[c+1]-1
  here=[r[0] for r in sec if r[3]==n]
  section=' '.join(map(str,here or [sid(secids[n])]))
  if n==687:title="Blank";section=""
  if n+1<starts[c+1] and ns['original.'+str(folio+1)]['to'][1]>746 and b>k:b-=1
  a=k
 else:
  title='Index';f='index.tex';folio=n-17;k=a=target(f'indexpage.{n}')
  b=target(f'indexpage.{n+1}') if n<694 else len(d)
  j=next(j for j,l in enumerate(Path(f).read_text().splitlines(),1) if 'indexpage.'+str(n) in l)
 if k:
  q=[a,b]+list(eqpages[n])+[v for _,v in drawings[n]]
  a=min(q);b=max(q)
 pages.append([n,folio,title,section,k or '',a or '',b or '',f,j,','.join(tags[n]),','.join(l for l,p in drawings[n]),y])
write('pages','scan folio title section anchor_pdf first_pdf last_pdf file line tags drawings anchor_y_pt',pages)
print('compiled',len(checklogs),'logs OK')
print('coverage',set(range(1,len(d)+1))-{j for row in pages if row[4] for j in range(row[5],row[6]+1)})
print('equation tags',len(eq),'figures',len(fig),'sections',len(sec))
print('spreads',[(r[0],r[5],r[6]) for r in pages if r[4] and r[6]-r[5]>2])
print('sections',[(s,n,p) for s,t,c,n,f,p,r,l in sec if not pages[n-1][5]<=p<=pages[n-1][6]])
for f in list(Path('.').glob('*.tex'))+list(Path('figures').glob('*.tex'))+[Path('tools/chapter.py')]:
 assert f.read_bytes()==(root/'independent'/f).read_bytes(),f
