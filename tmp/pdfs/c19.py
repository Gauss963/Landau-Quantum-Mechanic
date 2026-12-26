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


edit(668,('t^{1/4}','t^2/4'))
for j in (669,670):page(j,lambda s:s.replace("x'}",'x^2}').replace("u'}",'u^2}'))
edit(670,(r'{n!}{2^n n!}',r'{n!}{2\pi\ii}'),('{1.2}',r'{1\cdot2}'))
edit(671,('t^2/3','t^3/3'),(r'\operatorname{re}',r'\operatorname{Re}'),('= iu',r'= \ii u'),(r'\frac{1}{2}u^3',r'\tfrac13 u^3'))
edit(672,('Tabletsy funktsii Etri','Tablitsy funktsii Éĭri'),('Ai(x)',r'\operatorname{Ai}(x)'),('O.A','OA'),(r'\sqrt{x+iu}',r'\sqrt x+\ii u'),('-i/',r'-\ii/'),(r'i\sqrt',r'\ii\sqrt'),(r'\frac{1}{2}\pi',r'\tfrac14\pi'),(r'\frac{1}{2}|x|',r'\tfrac23|x|'),(r'order $\frac{1}{2}',r'order $\tfrac13'),(r'\frac{1}{2}x^{3/2}',r'\tfrac23 x^{3/2}'),(r'i^{-\nu}',r'\ii^{-\nu}'),('(ix)',r'(\ii x)'))
pages[672]=re.sub(r'(?m)^\\\[.*?\\tag\{b\.6\}\\\]$',lambda m:r'''\[\left.\begin{aligned}
\Phi(x)&=\tfrac13\sqrt{\pi x}\,[I_{-1/3}(\tfrac23 x^{3/2})-I_{1/3}(\tfrac23 x^{3/2})]\\
&\equiv\sqrt{x/(3\pi)}\,K_{1/3}(\tfrac23 x^{3/2})\quad\text{for }x>0,\\
\Phi(x)&=\tfrac13\sqrt{\pi|x|}\,[J_{-1/3}(\tfrac23 |x|^{3/2})+J_{1/3}(\tfrac23 |x|^{3/2})]\quad\text{for }x<0,
\end{aligned}\right\}\tag{b.6}\]''',pages[672])
edit(673,('K_{v',r'K_{\nu'),('K_v',r'K_\nu'),(r'\frac{x}{2}',r'\tfrac23'))
pages[673]=movenote(pages[673],'are defined by the formula','There are in the mathematical')
for j in range(668,674):
 page(j,lambda s:re.sub(r'(?<![a-zA-Z\\])([ed])\^',lambda m:'\\'+('dd' if m[1]=='d' else 'e')+'^',s))

save()
