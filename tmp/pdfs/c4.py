from base import *

edit(99,(r'\delta\varphi',r'\delta\bm{\phi}'),('r_',r'\mathbf r_'))
line(25,r'\[\hbar l_x = y\hat p_z-z\hat p_y,\quad \hbar l_y=z\hat p_x-x\hat p_z,\quad \hbar l_z=x\hat p_y-y\hat p_x.\]')
for n in (28,29,30):line(n,lambda s:s.replace(r'\mathbf{L}',r'\bar{\mathbf L}').replace(r'\psi^* \bar{\mathbf L}',r'\psi^* \hat{\mathbf L}'))
line(33,lambda s:s.replace('l_z','l_x',3))
line(37,lambda s:s.replace('l_z','l_x'))
line(46,r'''\[\begin{aligned}
\hbar(l_x l_y-l_y l_x)&= l_x(z\hat p_x-x\hat p_z)-(z\hat p_x-x\hat p_z)l_x\\
&=(l_x z-zl_x)\hat p_x-x(l_x\hat p_z-\hat p_z l_x)\\
&=-\ii y\hat p_x+\ii x\hat p_y=\ii\hbar l_z.\end{aligned}\]''')
edit(101,('e_{ijk}',r'e_{123}'),(r'2\delta_{im}',r'2\delta_{lm}'),('operators $l_z$',r'operators $l_x$'),('operators $L_z$',r'operators $L_x$'),(r'= i \sum_a l_{az}',r'= \ii \sum_a l_{ax}'))
for n in (48,54):line(n,lambda s:re.sub('([lL])_z',lambda m:m[1]+'_'+next(seq),s) if (seq:=iter('zxzx xz'.replace(' ',''))) else s)
line(62,lambda s:s.replace('L_z','L_x',1))
line(64,lambda s:s.replace(r'L_z, L_z\}',r'L_x, L_z\}').replace(r'\}L_z',r'\}L_x').replace('L_y L_z','L_y L_x'))
line(70,r'\[\{L_+, L_-\}=2L_z,\quad \{L_z,L_+\}=L_+,\quad \{L_z,L_-\}=-L_-.\tag{26.12}\]')
for n in (100,101,102):
 pages[n]=re.sub(r'(?<![\\A-Za-z_])i(?=(?:[xyz(]| *[lLe]_| *\\cot))',r'\\ii ',pages[n])
 pages[n]=re.sub(r'(?<![\\\w])([lL])_',r'\\hat{\1}_',pages[n])
 pages[n]=pages[n].replace(r'\{L^2',r'\{\hat{\mathbf L}^2').replace(r'\hat{L}^2',r'\hat{\mathbf L}^2')
line(239,lambda s:s.replace('{ll}','{lll}').replace('= A_z','= A_x').replace('iA_y',r'\ii A_y'))
t=pages[117];pages[117]=t[:t.index('$M_1$\n')]+r'''\[
\renewcommand{\arraystretch}{1.16}
\begin{array}{@{}c@{\qquad\qquad}c@{\;}c@{\qquad}c@{}}
 M_1&M_2&&M\\\midrule
 L_1 & L_2 && L_1+L_2\\
 L_1 & L_2-1 &\multirow{2}{*}{$\bigg\}$}&\multirow{2}{*}{$L_1+L_2-1$}\\
 L_1-1 &L_2\\
 L_1 &L_2-2 &\multirow{3}{*}{$\left.\vphantom{\begin{matrix}1\\2\\3\end{matrix}}\right\}$}&\multirow{3}{*}{$L_1+L_2-2$}\\
 L_1-1 &L_2-1\\
 L_1-2 &L_2\\
 \vdots&\vdots&&\vdots
\end{array}\]
'''+t[t.index('We see that the greatest'):]


edit(99,('In \\S{}15',r'\lead{In} \S{}15'))
edit(102,('2L_z',r'2\hat L_z'))
edit(103,(r'\[l^2',r'\[\hat{\mathbf l}^2'),('equation $l_z',r'equation $\hat l_z'),('singlevalued','single-valued'),('operator $l_z',r'operator $\hat l_z'),('operator $L_z',r'operator $\hat L_z'),('operators $l_z',r'operators $\hat l_z'),(r' \Phi_m(\phi) \dd',r" \Phi_{m'}(\phi) \dd"),('for $L_z$, $L_y$',r'for $\hat L_x$, $\hat L_y$'),(r'\e^{i ',r'\e^{\ii '))
edit(104,(r'\[L_z =',r'\[L_x ='),('operators $L_x, L_y, L_z$',r'operators $\hat L_x, \hat L_y, \hat L_z$'),('L^2 - L_z^2 = L_x^2 + L_y^2',r'\hat{\mathbf L}^2 - \hat L_z^2 = \hat L_x^2 + \hat L_y^2'),('$L^2$',r'$\mathbf L^2$'))
for n in (113,114,115,116):line(n,lambda s:s.replace('L_',r'\hat L_').replace(r'quantity $\hat L_z',r'quantity $L_z'))
edit(105,(r'= \hat{L}^2 \psi_L',r'= \mathbf L^2 \psi_L'),(r'\[\hat{L}^2 =',r'\[\mathbf L^2 ='),(r'\hat{L}^2',r'\hat{\mathbf L}^2'),(r'\hat{L} \psi',r'\hat{\mathbf L} \psi'),(r'\[l^2 =',r'\[\mathbf l^2 ='),('quantities $L_z','quantities $L_x'),(r'operators $\hat{L}_z$ and',r'operators $\hat{L}_x$ and'),('$L^2$',r'$\mathbf L^2$'))
edit(106,('operators $L_x$ and $L_y$',r'operators $\hat L_x$ and $\hat L_y$'),('values of $L_x$',r'values of $L_z$'),(r'vector $\bar{L}',r'vector $\bar{\mathbf L}'))
edit(107,(r'\hat{l}_*',r'\hat l_z'),(r'= \hat{l}^2',r'= \mathbf l^2'),(r'\hat{l}^2',r'\hat{\mathbf l}^2'),(r'\int_0^\infty',r'\int_0^\pi'),(r"Y_{l'm'} *",r"Y_{l'm'}^*"),(r'd\Theta',r'\dd\Theta'))
pages[108]=movenote(pages[108],r'e^{\pm i|m|\phi}$,','Each such')
edit(108,(r'P_l^{l+m}',r'P_l^{|m|}'),(r'e^{\pm i|',r'\e^{\pm\ii|'),('l_+',r'\hat l_+'),(r'^{-l} \e^{il\phi}',r'^{-1/2} \e^{\ii l\phi}'),(r'd\Theta',r'\dd\Theta'),(r'(-i)^l \sqrt{[\frac{1}{2}(2l+1)!]2^{-l}(1/l!)}',r'(-\ii)^l \sqrt{\tfrac{1}{2}(2l+1)!}\,2^{-l}(1/l!)'),('$l^2$',r'$\mathbf l^2$'))
edit(109,(r'\underline{l} \cdot',r'\hat l_-'),(r'\underline{l}',r'\hat l_-'),(r'\e^{im\theta}',r'\e^{\ii m\phi}'),(r'\e^{i(m-1)\theta}',r'\e^{\ii(m-1)\phi}'),(r'\e^{i\underline{m}\theta}',r'\e^{\ii l\phi}'),('d^{l-m}',r'\dd^{l-m}'),('(-i)^l',r'(-\ii)^l'),('2l! ',r'2^l l! '),('and $f$ the operator',r'and $\hat f$ the operator'),('operator $f$',r'operator $\hat f$'),(r'\{f,',r'\{\hat f,'))
edit(110,(r'operators $f$ and $L_+$',r'operators $\hat f$ and $\hat L_+$'),(r'fL_+ - L_+f',r'\hat f\hat L_+ - \hat L_+\hat f'),('operators $L_i',r'operators $\hat L_i'),(r'\{L_i',r'\{\hat L_i'),(r'\hat{A}_i$, we',r'\hat{A}_k$, we'),(r'\hat{A}_i$. The',r'\hat{A}_l$. The'))
edit(117,(r'\left.\vphantom{\begin{matrix}1\\2\\3\end{matrix}}\right\}',r'\Bigg\}'))


edit(111,('operator $A_z$',r'operator $\hat A_z$'),(r'\begin{array}{ll}',r'\begin{array}{ll}'),(r'\rangle, \\',r'\rangle, \\[5pt]'),(r'& = \sqrt',r'& = \displaystyle\sqrt'),(r'& = \frac',r'& = \displaystyle\frac'))
line(257,r'\[\hat{\mathbf A}\cdot\hat{\mathbf B}=\tfrac12(\hat A_+\hat B_-+\hat A_-\hat B_+)+\hat A_z\hat B_z.\tag{29.11}\]')
edit(112,(r"\sum_{n,L'}",r"\sum_{n'',L''}"),(r'A \cdot B',r'\mathbf A\cdot\mathbf B'),(r'quantities $A$ and $B$',r'quantities $\mathbf A$ and $\mathbf B$'),(r'\hat{A} \cdot \hat{B}',r'\hat{\mathbf A}\cdot\hat{\mathbf B}'),('vector $L$ itself',r'vector $\mathbf L$ itself'),('unit vector $n$',r'unit vector $\mathbf n$'))
for n in (111,112,113):pages[n]=re.sub(r'\| ([ABLn]) \|',r'\\Vert \1 \\Vert',pages[n])
line(278,r'\[\overline{n_i n_k} - \tfrac13 \delta_{ik} = a[\hat l_i\hat l_k + \hat l_k\hat l_i-\tfrac23\delta_{ik}\,l(l+1)];\]')
line(280,r'''\[\begin{aligned}
\hat l_i\hat l_k\hat l_i\hat l_k &= \hat l_i\hat l_i\hat l_k\hat l_k -\ii e_{ikl}\hat l_i\hat l_l\hat l_k\\
&=(\hat{\mathbf l}^2)^2-\tfrac12\ii e_{ikl}\hat l_i(\hat l_l\hat l_k-\hat l_k\hat l_l)\\
&=(\hat{\mathbf l}^2)^2+\tfrac12 e_{ikl}e_{lkm}\hat l_i\hat l_m\\
&=(\hat{\mathbf l}^2)^2-\hat{\mathbf l}^2\\
&=l^2(l+1)^2-l(l+1)
\end{aligned}\]''')
edit(113,('= il/',r'= \ii l/'),(r'\frac{1}{2} \delta_{ik}',r'\frac{1}{3} \delta_{ik}'),('where $n$',r'where $\mathbf n$'),('vector $l$',r'vector $\mathbf l$'),(r'vector $n$ is perpendicular to the vector $\hat{l}$ in $\hat{l} = \hat{l} \times \hat{p}$',r'vector $\mathbf n$ is perpendicular to the vector $\hbar\hat{\mathbf l}=\mathbf r\times\hat{\mathbf p}$'),(r'$l_i l_k l_k =',r'$l_i l_i l_k l_k ='),(r'\hat{l}',r'\hat{\mathbf l}'),('e_{ik} i e_{mk}',r'e_{ikl}e_{mkl}'))
pages[113]=re.sub(r'(?<![\w\\ ])l_([ik])',r'\\hat l_\1',pages[113])
pages[113]=pages[113].replace(' l_k l_i l_k',r' \hat l_k \hat l_i \hat l_k').replace(' l_i l_k l_k',r' \hat l_i \hat l_k \hat l_k').replace('n_i l_i',r'n_i \hat l_i')
pages[113]=movenote(pages[113],'evaluation of the integral','By $l-1')
edit(115,(r'L, \hat{P} - \hat{P}L,',r'\hat L_+ \hat{P} - \hat{P}\hat L_+'),(r'\hat{P}f = -f\hat{P}',r'\hat{P}\hat f = -\hat f\hat{P}'),(r'and $f$ \emph',r'and $\hat f$ \emph'),('scalar $f$ commutes',r'scalar $\hat f$ commutes'),(r'\psi_u^* f \psi_g',r'\psi_u^* \hat f \psi_g'))
edit(116,(r'\dot{L}',r'\hat{L}'),('$L^2$',r'$\mathbf L^2$'))
edit(118,(r'\{(L(L+1)',r'\{L(L+1)'),(r'L_2+1))\}',r'L_2+1)\}'))


edit(112,(r'\rangle \\ =',r'\rangle &='),(r'\rangle, \\ \langle',r'\rangle, \\[4pt] \langle'))
edit(117,(r'\Bigg\}',r'\left.\rule[-1.31em]{0pt}{3.22em}\right\}'))

save()
