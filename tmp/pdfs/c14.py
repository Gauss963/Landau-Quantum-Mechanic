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

line(10,r'\[\psi^{(1)}\frac{\lambda\mu\ldots}{2j_1}\psi^{(2)}\frac{\rho\sigma\ldots}{2j_2}.\tag{106.1}\]')
line(17,r'\[D^{(j_1)}\times D^{(j_2)}=D^{(j_1+j_2)}+D^{(j_1+j_2-1)}+\dots+D^{(|j_1-j_2|)}.\]')
line(20,lambda s:s.replace('j_m','jm'))
line(21,lambda s:s.replace(r'\psi_{j_m} \psi_{j_{-m}}^{(2)}',r'\psi^{(1)}_{jm}\psi^{(2)}_{j,-m}'))
line(23,r'\[\psi^{(1)\lambda\mu\ldots}\psi^{(2)}_{\lambda\mu\ldots},\tag{106.3}\]')
line(35,lambda s:s.split(r' \psi_{j_1')[0]+r'\psi^{(1)}_{j_1 m_1}\psi^{(2)}_{j_2 m_2}\psi^{(3)}_{j_3 m_3},\tag{106.4}\]')
line(40,lambda s:s.replace(r'\psi_{(',r'\psi^{('))
def mat(s,k='p'):
 a,b=s.split(';')
 return r'\begin{'+k+'matrix}'+' & '.join(a.split())+r'\\'+' & '.join(b.split())+r'\end{'+k+'matrix}'
page(452,lambda s:re.sub(r'\\binom\{(j_[^{}]+)\}\{(-?m_[^{}]+)\}',lambda m:mat(';'.join(m.groups()).replace(r'\quad',' ')),s))
edit(453,('j_1-j_1+j_1','j_1-j_2+j_3'),('j_1-j_1+m','j_1-j_2+m'),(r'\binom{j_1}{m_1} \binom{j_2}{m_2} \binom{j}{-m}',mat('j_1 j_2 j;m_1 m_2 -m')),('j_1, m_1','j_1 m_1'),('j_2, m_2','j_2 m_2'))
edit(453,(r'C_{m_1, m_1}^{j_1} \text{ or } C_{j_1 m_1, j_2 m_2}^{j_2}',r'C_{m_1m_2}^{jm} \text{ or } C_{j_1m_1j_2m_2}^{jm}'))
line(71,lambda s:s.replace('j,m_1}','j_1m_1}').replace('j,m_2}','j_2m_2}').replace('j_1-j_1','j_2-j_1'))
line(80,lambda s:s.replace(r' \times',''))
line(83,lambda s:s.replace(r'\times \\',r'\\'))
line(93,lambda s:s.replace(r' \times \\',r' \\'))
line(94,lambda s:s.replace(r' \times',''))
edit(457,(r'\binom{l}{m-\sigma} \binom{\frac{1}{2}}{\sigma} \binom{j}{-m}',mat(r'l \tfrac12 j;m-\sigma \sigma -m')),(r'\chi^{(\frac{1}{2})}',r'\chi(\tfrac12)'),(r'\chi^{(-\frac{1}{2})}',r'\chi(-\tfrac12)'))
line(145,lambda s:s.replace('ia_',r'\ii a_'))
line(147,r'\[\left.\begin{gathered}f_{20}=-\sqrt{\tfrac32}a_{zz},\qquad f_{2,\pm1}=\pm(a_{xz}\pm\ii a_{yz}),\\ f_{2,\pm2}=-\tfrac12(a_{xx}-a_{yy}\pm2\ii a_{xy}),\end{gathered}\right\}\tag{107.2}\]')
edit(458,('with $a_{zz}','with $a_{xx}'),('f_{k_2q_2}','g_{k_2q_2}'),('g_{k_1})','g_{k_2})'),(r'\binom{k_1}{q_1} \binom{k_2}{q_2} \frac{K}{Q}',mat('k_1 k_2 K;q_1 q_2 -Q')),('f_{kq}g_k)','f_kg_k)'))
line(158,r'\[(f_k g_k)_{00}=\sum_q f_{kq} g_{kq}^*\]')
edit(459,("j' = j + k",r"\mathbf j'=\mathbf j+\mathbf k"),('= i^k',r'= \ii^k'))
for p in (459,460):
 page(p,lambda s:s.replace('| f_k |',r'\| f_k \|').replace('| g_k |',r'\| g_k \|'))
line(177,lambda s:s.replace('f_',r'\hat f_'))
line(183,lambda s:s.replace('g_k, -q','g_{k,-q}').replace(r'\times \\',r'\\'))
edit(461,(r'Y_{l,m} * Y_{lm} Y_{l,m}',r'Y_{l_1 m_1}^* Y_{lm} Y_{l_2 m_2}'),('l+l_2=l_1',r'\mathbf l+\mathbf l_2=\mathbf l_1'),('m_1 i - l_1',r'm_1}\ii^{-l_1'),(r'\times \\',r'\\'))
def symbol(s):
 return re.sub(r'\\binom\{((?:[^{}]|\{\d+\})+)\}\{((?:[^{}]|\{\d+\})+)\}',lambda m:mat(';'.join(m.groups()).replace(r'\quad',' '),'p' if 'm' in m[2] or 'M' in m[2] else 'B'),s)
line(212,symbol)
line(223,lambda s:symbol(s.replace('j_1 - j_2 - j_3 - j_4','j_1+j_2+j_4+j_5')))
line(229,lambda s:s.replace('pmatrix','Bmatrix'))
edit(463,(r'\times \\ \times',r'\\ \times'))
def rep(s,*ls):
 for k in ls:s=s.replace('j_1, JM','j_{'+k+'}JM',1)
 return s
line(243,lambda s:rep(s,'12','23'))
line(244,lambda s:rep(s,'23','12').replace(r'\sum_{j_1}',r'\sum_{j_{12}}'))
line(248,lambda s:rep(s,'23','12').replace(r'\psi_{j_1, m_1} \psi_{j_1, m_1} \psi_{j_1, m_1}',r'\psi_{j_1m_1}\psi_{j_2m_2}\psi_{j_3m_3}').replace(r'\psi_{j_1, m_1} \psi_{j_1, m_1}',r'\psi_{j_1m_1}\psi_{j_{23}m_{23}}'))
line(249,lambda s:s.replace('j_m','jm'))
line(250,lambda s:rep(s,'12','23'))
line(252,lambda s:symbol(s.replace('j_1+j_1+j_1','j_1+j_2+j_3')))
edit(465,("j,j'","j'j''"),('j_m','j_{23}'),('j+j_1+j_2','j+j_3+j_6'),(r'j+\sum_1^j (2j+1)}',r'j+\sum_i j_i}(2j+1)'),('j j j_8 j','j_7 j_8 j'),("L.' C.","L. C."),(r'\epsilon','z'),(r'\times \\',r'\\'))
page(465,symbol)
edit(466,('18 numbers j','18 numbers $j$'))
edit(467,('i^k',r'\ii^k'),(r'j_1 + \dots + m_1',r"j_{1,\max}-m_1'"),(r'J + \dots + M',r"J_{\max}-M'"))
page(467,symbol)
line(313,lambda s:s.replace(r'J \cdot M \cdot} *',"J'M'}^*").replace(r"\binom{j_1'}{m_1'} \binom{j_2}{m_2 - M'} \times",mat("j_1' j_2 J';m_1' m_2 -M'")).replace(r'\binom{j_1}{m_1} \binom{j_2}{m_2 - M}',mat('j_1 j_2 J;m_1 m_2 -M')).replace('aligned','gathered').replace('&','&').replace('&=','=').replace(r'&\quad',''))
for i,k,phase in [(315,1,r'j_{1,\max}+j_2+J_{\min}+k'),(317,2,r'j_1+j_{2,\min}+J_{\max}+k')]:
 s=src[i-1]
 line(i,s.split('(-1)')[0]+'(-1)^{'+phase+r"}\sqrt{[(2J+1)(2J'+1)]}\\ &{}\times"+mat(f"j_{k}' J' j_{3-k};J j_{k} k",'B')+s[s.rindex(r'\langle'):].split(r'\quad')[0]+r'\end{aligned}\tag{109.'+str(k+2)+r'}\]')
edit(468,("sum_{J'}","sum_{J''}"))
line(326,lambda s:s.split('(-1)')[0]+r'(-1)^{j_{1,\min}+j_{2,\max}+J}'+mat("J j_2' j_1';k j_1 j_2",'B')+s[s.index(r"\langle n_1' j_1'"):].replace('|',r'\|'))
line(332,lambda s:s.replace('j,m_1','j_1m_1').replace('j,m_2','j_2m_2'))
for i in (334,335):line(i,lambda s:s.replace(r'\cdot','').replace('j_1, m_1}',"j_1m_1'}").replace('j_2, m_2}',"j_2m_2'}").replace('psi_{jm}',"psi_{jm'}"))
line(338,lambda s:s.split(r'\binom')[0]+mat("j_1 j_2 j;m_1' m_2' -m'")+mat('j_1 j_2 j;m_1 m_2 -m')+' D_{-m'+s.split(' D_{-m')[1])
line(342,lambda s:s.replace(r"D_{m_1', m_1}^{(j_1)}(\omega) \frac",r"D_{m_3', m_3}^{(j_3)}(\omega) \frac"))
line(348,lambda s:s.replace('f_{kq}',"f_{kq'}",1))
line(349,r"\[f_{kq}=\sum_{q'}D_{q'q}^{(k)}(\omega)f_{kq'}.\tag{110.4}\]")
edit(470,('0m}^{(0)}','0m}^{(l)}'),('= i^',r'= \ii^'),(r'\times \\',r'\\'),('| f_{kj} |',r'\| f_k \|'),(r'j \max',r'j_{\max}'))
edit(471,("m' - jm","m' - m"),(r"\binom{j'}{-\mu'} \binom{k}{q'} \binom{j}{\mu}",mat(r"j' k j;-\mu' q' \mu")),('| f_k |',r'\| f_k \|'),("f_k, -q'","f_{k,-q'}"),(r'\e^{i',r'\e^{\ii '))
for i in (470,471):edit(i,(r"\mu' | f_{kq}",r"\mu' | f_{kq'}"))
for n in '123':edit(471,("m'm_"+n,"m_"+n+"'m_"+n))
save()
