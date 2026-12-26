from config import *
from collections import Counter
d=fitz.open("main.pdf")
print(len(d),d.get_toc()[-2:])
ns=d.resolve_names()
print([(p,n) for p,n in zip(sections,[x[1] for x in d.get_toc() if x[0]==2]) if p!=n])
for i in range(1,20):
 q=Path(texfile(i)).read_text();print(i,len(re.findall(r'\\problem |\\scshape Problem\}',q)),len(re.findall(r'\\solution\b',q)),len(re.findall(r'\\tag\{[^}]*\.',q)),len(re.findall(r'\\tag',q)))
 for k in re.findall(r'% Source PDF (\d+)\n(?:(?!% Source PDF ).)*?\\input\{figures/(?!fig)([^}]+)',q,re.S):
  p=ns['original.'+str(int(k[0])-17)]['page']
  print(k,[(m+1,len([it for it in d[m].get_drawings() if it['color'] and it['color'][0]!=it['color'][1]])) for m in range(p,p+3)])
links=[a for p in d for a in p.get_links()]
print('links',len(links),Counter(a.get("nameddest","").split('.')[0] for a in links),len([a for a in links if not 0<=a.get('page',-1)<len(d)]))
print('tables',[(k,v['page']+1) for k,v in ns.items() if k.startswith('table.')])
print([i+1 for i,p in enumerate(d) if len(p.get_text())<100])
