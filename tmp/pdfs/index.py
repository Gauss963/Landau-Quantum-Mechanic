from config import *
s=(root/'index-head').read_text()
def link(m):
 a,b=m.groups()
 assert 1<=int(a)<=670,(a,b)
 if not b:return r'\iref{'+a+'}'
 end=int(a[:-len(b)]+b)
 assert int(a)<end<=670,(a,b)
 return r'\mbox{\iref{%s}--\hyperlink{original.%s}{%s}}'%(a,end,b)
last=''
count=0
for n in range(688,695):
 p=root/f'ix{n}'
 if not p.exists():break
 t=p.read_text().strip()
 s+=r'\hypertarget{indexpage.%s}{}'%n+'%\n'
 for l in t.splitlines():
  if not l.strip():continue
  sub=int(l[0].islower())
  if l.startswith('>'):sub=len(l)-len(l.lstrip('>'));l=l[sub:]
  if not sub:
   initial=l.lstrip(chr(96))[0]
   initial={'$S$':'S','$s$':'S',r'$\psi$':'P','$jj$':'J','$LS$':'L','$9j$':'N','$6j$':'S','$3j$':'T'}.get(l.split('-')[0].split()[0],initial)
   if initial!=last and last:s+='\\smallskip\\needspace{3\\baselineskip}\n'
   last=initial
   if not re.search(r'\d',l) and 'see' not in l:s+='\\needspace{2\\baselineskip}\n'
  l=re.sub(r'(?<=\d)\s*[-~–]\s*(?=\d)','-',l)
  l=re.sub(r'(?<![a-zA-Z_$])(\d+)(?:-(\d+))?',link,l)
  l=l.replace('Notation xiv',r'Notation \hyperlink{notation.start}{xiv}').replace(r'$\iref{9}j$',r'$9j$').replace(r'$\iref{6}j$',r'$6j$').replace(r'$\iref{3}j$',r'$3j$')
  l=l.replace('see also ',r'\emph{see also} ').replace('see ',r'\emph{see} ').replace(' n.',r'~n.').replace(' ff.',r'~ff.')
  s+=r'\entry{%d}{%s}'%(sub,l)+'\n'
  count+=1
s+='\\end{multicols}\n\\endgroup\n'
Path('index.tex').write_text(s)
print(count,s.count(r'\iref{'),s.count('original.'))
