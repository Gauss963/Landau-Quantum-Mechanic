from pathlib import Path
q=Path('tmp/pdfs')
def edit(f,*pairs):
 p=Path(f)
 s=p.read_text()
 for x,y in pairs:
  assert x in s,x
  s=s.replace(x,y)
 p.write_text(s)
edit(q/'proofs.py',
 ('range(1,10)]+[toc[-1][-1]]','range(1,19)]+[toc[-8][-1],toc[-1][-1]]'),
 ('[0]*398','[0]*695'),('range(p,395)','range(p,688)'),
 ("('library',1,19),('imprint',3,66)","('imprint',4,47),('bookaid',5,84)"),
 ('for c in range(1,10):',r'''tables=[]
tp=[272,280,292,293,295,295,396,412,456,466,599]
tdest={int(i):target(k) for i,k in re.findall(r'\\newlabel\{tab:(\d+)\}.*?\{(table\.caption\.\d+)\}',aux)}
def sid(i):return i if i<=152 else chr(96+i-152)
for c in range(1,20):'''),
 ('n-10','n-17'),('m-10','m-17'),
 ('sec.append([s,','sec.append([sid(s),'),("target(f'section.{c}.{s}')","target(f'section.{c}.{s}' if c<19 else 'section.appendix.'+sid(s))"),
 ("if '.' in t:assert int(t.split('.')[0])==s","if '.' in t:assert t.split('.')[0]==str(sid(s))"),
 ('eq.append([t,s,','eq.append([t,sid(s),'),
 ('  for stem in',r'''  for num in re.findall(r'\\label\{tab:(\d+)\}',l):
   i=int(num);p=tdest[i];m=tp[i-1];extra=int(i in (7,9))
   tables.append([i,m,m+extra,p,p+extra,file,j,l.split(r'\caption{')[1].split(r'}\label')[0]])
   for z in range(extra+1):drawings[m+z].append([f'Table {i}',p+z])
  for stem in'''),
 ("{11:'TikZ (calculated)'}","dict.fromkeys([23,49,55],'TikZ (calculated)')"),
 ("p=target('graph.'+x);m=n;", "p=target('original.'+str(n-17));m=n;"),
 ("assert f'§{start}.' in part[0].get_text()","assert f'§{sid(start)}.' in part[0].get_text(),c"),
 ("file,start,s,","file,sid(start),sid(s),"),
 ("write('chapters'", "write('tables','number scan last_scan pdf last_pdf file line title',tables)\nwrite('chapters'"),
 ('range(1,398)','range(1,695)'),('elif n<=394','elif n<=687'),('or [secids[n]]','or [sid(secids[n])]'),
 ('if n==394','if n==687'),('if n<397','if n<694'))
p=q/'proofs.py';s=p.read_text();s=s[:s.index('front=[')]+'''front=['Cover','Half title','Series','Title','Copyright']+['Contents']*5+['Blank']+['Preface']*4+['Notation','Blank']
'''+s[s.index('pages=[]\nfor n'):];s=s[:s.index(' if n<=10:')]+r''' if n<=17:
  title=front[n-1];a=b=k=n if n>=11 else n+1
  folio='- i ii iii iv v vi vii viii ix x xi xii xiii xiv xv'.split()[n-1]
  if n==1:a=k=1;folio=''
  f='cover.tex' if n==1 else 'publication.tex' if n<=5 else 'main.tex' if n<=11 or n==17 else 'notation.tex' if n==16 else 'preface.tex'
  if 6<=n<=10:a=k=[7,7,8,9,10][n-6];b=min(a+1,10) if n>6 else 7
  j=next((j for j,l in enumerate(Path(f).read_text().splitlines(),1) if l=='% Source PDF '+str(n) or (f=='main.tex' and ((n<=10 and l==r'\tableofcontents') or (n>10 and 'intentionally left' in l and l.startswith(r'\clearpage')==(n==17))))),1)
  if n in (4,5):drawings[n]=[[fig[n-4][0],k]]
'''+s[s.index(' elif n<=687'):];p.write_text(s)
edit(q/'bundle.py',('statistical-physics-2','quantum-mechanics'),(" if p.name!='appendix.tex'",''))
for p in [q/'allpages.py','tools/render.py',q/'compare.tpl']:
 edit(p,('Statistical-Physics-2.pdf','Quantum-Mechanic-Non-Relativistic-Theory.pdf'))
p=Path('tools/render.py');s=p.read_text();p.write_text(s[:s.index('            # The original')]+s[s.index('            zoom'):])
for p in ['tools/render.py',q/'compare.tpl']:
 edit(p,('397','694'),('316','565'))
