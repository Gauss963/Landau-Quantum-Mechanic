from base import *

def tabblock(k,rows):
 h=r'''\begin{tabular}{cc@{\qquad}c}
\toprule
$m_3$ & $j_1$ & $\displaystyle (-1)^{j-mPHASE}\begin{pmatrix} j_1 & j & THIRD \\ m & -m-m_3 & m_3\end{pmatrix}$\\[3pt]
\midrule
'''.replace('PHASE','-1/2' if k==3 else '').replace('THIRD',r'\tfrac32' if k==3 else str(k))
 prev=None
 for q,ell,coef,num,low in rows:
  den=''.join('(2j%+d)'%i if i else '2j' for i in range(low,low+(4 if k==3 else 2*k+1)))
  frac=(r'\frac{'+num+r'}{\sqrt{'+den+'}}' if coef=='/' else coef+r'\sqrt{\frac{'+num+'}{'+den+'}}')
  if prev!=q and prev!=None:h+='\\midrule\n'
  prev=q
  h+=('$'+str(q)+'$ & $j'+ell+r'$ & $\displaystyle '+frac+r'$\\[5pt]'+'\n')
 return h+r'\bottomrule'+'\n'+r'\end{tabular}'
a,b=r'\tfrac12',r'\tfrac32'
one=tabblock(1,[(0,'','/','2m',0),(0,'+1','-','2(j+m+1)(j-m+1)',1),(1,'','','2(j-m)(j+m+1)',0),(1,'+1','-','(j-m)(j-m+1)',1)])
half=[(a,'+'+a,r'-(j+3m+\tfrac32)',r'j-m+\tfrac12',0),(a,'+'+b,'',r'3(j-m+\tfrac12)(j-m+\tfrac32)(j+m+\tfrac12)',1),(b,'+'+a,'-',r'3(j-m-\tfrac12)(j-m+\tfrac12)(j+m+\tfrac32)',0),(b,'+'+b,'',r'(j-m-\tfrac12)(j-m+\tfrac12)(j-m+\tfrac32)',1)]
two=tabblock(2,[(0,'','/','2[3m^2-j(j+1)]',-1),(0,'+1','-2m','6(j+m+1)(j-m+1)',0),(0,'+2','','6(j+m+2)(j+m+1)(j-m+2)(j-m+1)',1),(1,'','(1+2m)','6(j+m+1)(j-m)',-1),(1,'+1','-2(j+2m+2)','(j-m+1)(j-m)',0),(1,'+2','2','(j+m+2)(j-m+2)(j-m+1)(j-m)',1),(2,'','','6(j-m-1)(j-m)(j+m+1)(j+m+2)',-1),(2,'+1','-2','(j-m-1)(j-m)(j-m+1)(j+m+2)',0),(2,'+2','','(j-m-1)(j-m)(j-m+1)(j-m+2)',1)])
pages[456]=pages[456].split('\n\\[\\begin{pmatrix} j+')[0]+r'''
\begin{table}[H]\centering\small
\caption{Formulae for $3j$-symbols}\label{tab:9}
\[\begin{pmatrix} j+\tfrac12& j &\tfrac12\\ m&-m-\tfrac12&\tfrac12\end{pmatrix}
=(-1)^{j-m-1/2}\sqrt{\frac{j-m+\tfrac12}{(2j+1)(2j+2)}}\]
'''+one+'\n\\par\\bigskip\n'+tabblock(3,half[:2])+'\n\\end{table}\n'
pages[457]=r'''% Source PDF 457
\origpage{440}%
\begin{table}[H]\centering\small
\caption*{Table 9 (continued). Formulae for $3j$-symbols}
'''+tabblock(3,half[2:])+'\n\\par\\bigskip\n'+two+'\n\\end{table}\n\\par\\medskip'+pages[457].split(r'\par\medskip',1)[1]
edit(456,('calculations; then',r"calculations;\fn{See Edmonds's book already quoted.} when"))


splitmath(99,r'\times')
line(221,r'''\[\begin{gathered}
\begin{Bmatrix} j_1&j_2&j_3\\j_4&j_5&j_6\end{Bmatrix}=
\sum_{\text{all }m}(-1)^{\sum_i(j_i-m_i)}
\begin{pmatrix}j_1&j_2&j_3\\-m_1&-m_2&-m_3\end{pmatrix}\\
{}\times\begin{pmatrix}j_1&j_5&j_6\\m_1&-m_5&m_6\end{pmatrix}
\begin{pmatrix}j_4&j_2&j_6\\m_4&m_2&-m_6\end{pmatrix}
\begin{pmatrix}j_4&j_5&j_3\\-m_4&m_5&m_3\end{pmatrix}.
\end{gathered}\tag{108.2}\]''')
line(231,lambda s:s.replace(r'\[\sum',r'\[\begin{gathered}\sum').replace(r' = \begin',r'\\ = \begin').replace(r'\begin{pmatrix} j_1 & j_2 & j_3 \\ j_4 & j_5 & j_6 \end{pmatrix}.',r'\begin{Bmatrix} j_1 & j_2 & j_3 \\ j_4 & j_5 & j_6 \end{Bmatrix}.\end{gathered}'))
src=raw.splitlines()
t=r'''\begin{table}[htbp]\centering\small
\caption{Formulae for $6j$-symbols}\label{tab:10}
\begin{tabular}{@{}rl@{}}
\toprule
'''
for i,(a,b,c,f) in enumerate([
('0','c','b',r'\frac{(-1)^s}{\sqrt{(2b+1)(2c+1)}},\qquad s=a+b+c'),
(r'\tfrac12',r'c-\tfrac12',r'b+\tfrac12',r'(-1)^s\sqrt{\frac{(s-2b)(s-2c+1)}{(2b+1)(2b+2)2c(2c+1)}}'),
(r'\tfrac12',r'c-\tfrac12',r'b-\tfrac12',r'(-1)^s\sqrt{\frac{(s+1)(s-2a)}{2b(2b+1)2c(2c+1)}}'),
('1','c-1','b-1',r'(-1)^s\sqrt{\frac{s(s+1)(s-2a-1)(s-2a)}{(2b-1)2b(2b+1)(2c-1)2c(2c+1)}}'),
('1','c-1','b',r'(-1)^s\sqrt{\frac{2(s+1)(s-2a)(s-2b)(s-2c+1)}{2b(2b+1)(2b+2)(2c-1)2c(2c+1)}}'),
('1','c-1','b+1',r'(-1)^s\sqrt{\frac{(s-2b-1)(s-2b)(s-2c+1)(s-2c+2)}{(2b+1)(2b+2)(2b+3)(2c-1)2c(2c+1)}}'),
('1','c','b',r'(-1)^{s+1}\frac{2[b(b+1)+c(c+1)-a(a+1)]}{\sqrt{2b(2b+1)(2b+2)2c(2c+1)(2c+2)}}')]):
 if i in (1,3):t+='\\midrule\n'
 t+=r'$\begin{Bmatrix}a&b&c\\'+a+'&'+b+'&'+c+r'\end{Bmatrix}$ & $\displaystyle ='+f+r'$\\[6pt]'+'\n'
edit(466,('\n'.join(src[281:288]),t+r'''\bottomrule
\end{tabular}
\end{table}'''))
def nine(s,mat):
 s=s.replace(r'\left\{ \begin{array}{c}',r'\begin{Bmatrix}').replace(r'\end{array} \right\}',r'\end{Bmatrix}').replace(r' \ ', ' & ').replace(r'\sum_{a & l & m}',r'\sum_{\text{all }m}')
 s=re.sub(r'\\binom\{((?:[^{}]|\{\d+\})*)\}\{((?:[^{}]|\{\d+\})*)\}',lambda m:r'\begin{'+mat+'}'+m[1]+r'\\'+m[2]+r'\end{'+mat+'}',s)
 return r'{\setlength{\arraycolsep}{3pt}'+s.replace(r'\[',r'\[\begin{gathered}').replace(r'\times',r'\\ {}\times').replace(r'\tag',r'\end{gathered}\tag')+'}'
line(289,lambda s:nine(s,'pmatrix'))
line(291,lambda s:nine(s,'Bmatrix'))

save()
