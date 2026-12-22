from base import *

line(2,r'''\frontchapter{Mathematical Appendices}
\setcounter{section}{0}
\renewcommand{\thesection}{\alph{section}}
\renewcommand{\theHsection}{appendix.\alph{section}}
\runningtitle{f}{Integrals containing confluent hypergeometric functions}''')
line(333,'')
for n,t in pages.items():
 pages[n]=re.sub(r'\\quad\s*\((?:\\text\{)?([a-f]\.\d+[a-z]?)\}?\)\s*((?:\\end\{(?:aligned|gathered)\}\s*)?)\\\]',r'\2\\tag{\1}\\]',t)


for n in (681,682):
 lines=pages[n].splitlines()
 for i,v in enumerate(lines):
  if any(r'\tag{e.'+str(q)+'}' in v for q in [6,7,8,9,11]):
   v=v.replace(r'\[',r'\[\begin{gathered}').replace(r'\tag',r'\end{gathered}\tag')
   v=v.replace(r' + \frac{\Gamma',r'\\ {}+ \frac{\Gamma').replace(r' = \frac{(-1)',r'\\ = \frac{(-1)')
   if 'e.9}' in v:v=v.replace(r'z^{\beta-\gamma} F',r'z^{\beta-\gamma}\\ {}\times F')
   lines[i]=v
 pages[n]='\n'.join(lines)+'\n'
edit(684,(r'\frac{d^n}{\dd \lambda^n}',r'\\ &{}\times\frac{\dd^n}{\dd \lambda^n}'),(r'e^{-\lambda z z^\nu - 1}',r'\e^{-\lambda z}z^{\nu-1}'),(r'e^{-(\lambda-kt)z z^\nu - 1}',r'\e^{-(\lambda-kt)z}z^{\nu-1}'))

save()
