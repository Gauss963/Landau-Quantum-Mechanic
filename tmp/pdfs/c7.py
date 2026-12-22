from base import *
line(368,lambda s:s.replace(r'\right)\right]',r'\right)}\right]'))
line(379,lambda s:s.replace(r'\begin',r'\left.\begin',1).replace(r'\quad \left. \begin{array}{l} ',''))

line(567,lambda s:s.replace('∥',r'\fn{'+raw.splitlines()[564][2:]))
line(565,'}')


edit(181,('If the de',r'\lead{If the} de'),(r'ik/\hbar \sigma',r'(\ii/\hbar)\sigma'),(r'\hbar/i',r'\hbar/\ii'))
line(57,r'\[\psi=C_1p^{-1/2}\e^{(\ii/\hbar)\int p\,\dd x}+C_2p^{-1/2}\e^{-(\ii/\hbar)\int p\,\dd x},\tag{46.9}\]')
edit(183,(r' e^',r' \e^'))
line(73,r'\[\sigma_2=\tfrac14mF/p^3+\tfrac18m^2\int(F^2/p^5)\,\dd x.\]')
line(75,r'\[\psi=\e^{(\ii/\hbar)\sigma}=\e^{(\ii/\hbar)\sigma_0+\sigma_1}(1-\ii\hbar\sigma_2)\]')
line(77,r'\[\psi=\frac{\text{constant}}{\sqrt p}\left[1-\tfrac14\ii m\hbar F/p^3-\tfrac18\ii\hbar m^2\int(F^2/p^5)\,\dd x\right]\e^{(\ii/\hbar)\int p\,\dd x}.\tag{46.11}\]')
edit(184,(r'_{\mathbf{z}}','_2'),('int_a^z','int_a^x'))
edit(185,(r'\sqrt{(2mF_0)(x - a)^{3/2}}',r'\sqrt{2mF_0}\,(x-a)^{3/2}'),('^{3/4}','^{3/2}'),('upper half%','upper half-%'))
line(102,r'\[x-a=\rho\e^{\ii\phi},\qquad\int_a^x\sqrt{x-a}\,\dd x=\tfrac23\rho^{3/2}(\cos\tfrac32\phi+\ii\sin\tfrac32\phi),\]')
line(116,r'''\[\begin{array}{ccc}
\displaystyle\frac{C}{2\sqrt{|p|}}\exp\left\{-\frac{1}{\hbar}\left|\int_a^x p\,\dd x\right|\right\}&\longrightarrow&
\displaystyle\frac{C}{\sqrt p}\cos\left\{\frac{1}{\hbar}\left|\int_a^x p\,\dd x\right|-\frac{\pi}{4}\right\}\\[4pt]
\text{for }U(x)>E&&\text{for }U(x)<E
\end{array}\tag{47.5}\]''')
line(117,'')
line(119,'')
edit(186,(r'\frac{\pi}{2}',r'\tfrac23\pi'),(r'\frac{1}{2} \pi',r'\frac{1}{4} \pi'))


line(134,r'\[T=2\int_b^a\dd x/v=2m\int_b^a\dd x/p,\]')
edit(187,('int_a^z','int_a^x'),('int_0^z','int_b^x'),(r'\frac{1}{2} \pi',r'\frac{1}{4} \pi'))
for i in [142,153]:line(i,lambda s:s.replace(r'\frac{1}{2}',r'\frac{1}{4}'))
for i in [144,147]:line(i,lambda s:s.replace('int_x','int_b'))
edit(189,('int_0^a','int_b^a'),(r'int_0^{\frac{\pi}{2}}','int_b^x'))
edit(190,('mean value $f$',r'mean value $\bar f$'),(r'\[f =',r'\[\bar f ='),(r'\Psi^* f',r'\Psi^* \hat f'),(r'\sum_s a_m',r'\sum_m a_m'),(r'\omega_m t',r'\omega_{mn}t'),(r'\omega_s t',r'\omega st'))
edit(191,(r'\[f =',r'\[\bar f ='),('a_n *','a_n^*'),('}+i,','}+s,'),('Since $f$',r'Since $\bar f$'),('$x$-component','$z$-component'))
line(215,lambda s:s.replace('U(r)',r'U(\mathbf r)'))
line(217,lambda s:s.replace('U(r)',r'U(\mathbf r)').replace('given $r$',r'given $\mathbf r$').replace(r'\frac{1}{2}',r'\frac{4}{3}'))
line(218,r'\[\frac{\sqrt2\,m^{3/2}}{3\pi^2\hbar^3}\int(-U)^{3/2}\,\dd V,\]')
edit(192,(r'\frac{\dd r}{2\pi\hbar}',r'\frac{\dd r\,\dd p_r}{2\pi\hbar}'))


edit(193,("P_l'","P_l^l"),(r'\frac{1}{2} \cos e^{2\theta}',r'\tfrac14\operatorname{cosec}^2\theta'),('argles','angles'),(r'\cos\theta \approx 1/\theta',r'\cot\theta \approx 1/\theta'),('l > 1,',r'l \gg 1,'))
edit(194,(r'\frac{l}{2}\pi',r'\tfrac14\pi'),('U_R','U_l'))
line(293,lambda s:s.replace('r^2','r^s'))
edit(196,(r'\hbar^{1/2}/\sqrt{(m)U}',r'\hbar/\sqrt{m|U|}'),('r^{1/2','r^{s/2'),('r^{1/4','r^{s/4'),('U_1','U_l'),('int_r^r','int_{r_0}^r'),('(r-2)','(s-2)'),('-(1/2-1)','-(s/2-1)'),(r'-\frac{i}{\hbar}',r'\frac{i}{\hbar}'),(r'\frac{1}{2} i \pi',r'\tfrac14\ii\pi'))
line(319,r'\[x-b=\rho\e^{\ii\phi},\quad\ii\int_b^x\sqrt{x-b}\,\dd x=\tfrac23\rho^{3/2}(-\sin\tfrac32\phi+\ii\cos\tfrac32\phi),\]')
line(323,r'''\[\begin{array}{ccc}
\displaystyle\frac{C}{\sqrt p}\exp\left\{\frac{\ii}{\hbar}\int_b^x p\,\dd x+\tfrac14\ii\pi\right\}&\longrightarrow&
\displaystyle\frac{C}{\sqrt{|p|}}\exp\left\{\frac{1}{\hbar}\left|\int_b^x p\,\dd x\right|\right\}.\\[4pt]
\text{for }x>b&&\text{for }x<b
\end{array}\tag{50.2}\]''')
line(324,'')
line(326,'')
edit(197,('int_0^x','int_b^x'),(r'\frac{i}{2} \ii \pi',r'\tfrac14\ii\pi'),('ix/4',r'\ii\pi/4'))


line(336,r'''\[\begin{aligned}
\psi&=\sqrt{\frac D{|v|}}\exp\left(\frac1\hbar\left|\int_x^b p\,\dd x\right|\right)\\
&=\sqrt{\frac D{|v|}}\exp\left(\frac1\hbar\left|\int_a^b p\,\dd x\right|-\frac1\hbar\left|\int_a^x p\,\dd x\right|\right).
\end{aligned}\tag{50.4}\]''')
for i in [338,342]:line(i,lambda s:s.replace(r'\frac{1}{2} \ii \pi',r'\tfrac14\pi',1))
edit(198,('int_0^x','int_b^x'),(r'\frac{1}{2} \ii \pi',r'\tfrac14\ii\pi'),('i(t/h)px',r'(\ii/\hbar)px'))
for i in range(352,356): pass
a=pages[199]
b=a[a.index(r'\begin{figure}'):a.index(r'\end{figure}')+12]
pages[199]=a.replace(b,'').replace(r'\begin{figure}',b+'\n'+r'\begin{figure}').replace(' (p. 182)','')
together(199,14,15)
edit(200,('^{a/E}',r'^{\alpha/E}'))
line(370,r'\[w\sim\e^{-(\pi\alpha/\hbar)\sqrt{2m/E}}=\e^{-2\pi\alpha/\hbar v}.\]')
edit(201,('2mv_0',r'2\pi v_0'),(r'int_0^\infty |p|','int_0^a |p|'),(r'int_{-\infty}^0 |p|','int_{-a}^a |p|'),(r'\sqrt{(m/k)}x',r'\sqrt{m/k}/x'),("i k'/2",r'\ii\xi^2/2'),(r'i \epsilon',r'\ii \epsilon'),(r' e^{\pm',r' \e^{\pm'))
line(414,r'\[A=B(\e^{\ii\pi})^{\ii\varepsilon-1/2}=-\ii B\e^{-\pi\varepsilon};\tag{3}\]')
edit(202,(r'e^{-2\pi i E}',r'\e^{-2\pi|\varepsilon|}'),(r'e^{-2\pi i}',r'\e^{-2\pi\varepsilon}'),(r'e^{2\pi i}',r'\e^{2\pi\varepsilon}'),(r'i \cos',r'\ii \cos'))


for j,i in enumerate((438,444),1):
 a=r'\int_{a_%d}^x p_%d \dd x'%(j,j)
 line(i,lambda s:s.replace(a,r'\left|'+a+r'\right|',1).replace(r'\frac{\pi}{4} \ii \pi',r'\tfrac14\ii\pi').replace('-iC',r'-\ii C'))
line(456,r'''\[\left.\begin{aligned}
\psi_1&=\frac{C_1}{2[2m(U-E_1)]^{1/4}}\exp\left[\frac1\hbar\int_{a_1}^x\sqrt{2m(U-E_1)}\,\dd x\right],\\
\psi_2^+&=\frac{-\ii C_2}{2[2m(U-E_2)]^{1/4}}\exp\left[-\frac1\hbar\int_{a_2}^x\sqrt{2m(U-E_2)}\,\dd x\right],
\end{aligned}\right\}\tag{51.4}\]''')
line(458,r'''\[\begin{aligned}
f_{12}^+={}&\frac{-\ii C_1C_2}{4\sqrt{2m}}\int\exp\left[\frac1\hbar\int_{a_1}^x\sqrt{2m(U-E_1)}\,\dd x-\frac1\hbar\int_{a_2}^x\sqrt{2m(U-E_2)}\,\dd x\right]\\
&\qquad{}\times\frac{f(x)\,\dd x}{[(U-E_1)(U-E_2)]^{1/4}}
\end{aligned}\tag{51.5}\]''')
for j in [205,206]:pages[j]=pages[j].replace('int_{x_0}^','int^').replace('int_0^{x_0}','int^{x_0}').replace('int_0^{r_0}','int^{r_0}').replace(r'\text{ im }',r'\Imag ').replace(r'\text{im}',r'\Imag ')
line(503,r'\[f_{12}\sim \e^{-(\pi m/\alpha\hbar)(v_2-v_1)},\]')
line(523,r'\[f_{12}\sim\frac{n_2^{n_2/2}}{n_1^{n_1/2}}\left(\frac{\beta\hbar}{m\omega^3}\right)^{(n_2-n_1)/2}.\]')
edit(207,(r'U_0 e^',r'U_0 \e^'))


edit(209,(r'\frac{\psi_-^2}{\psi_+}',r'\left|\frac{\psi_-}{\psi_+}\right|^2'))
edit(210,(r'v_\dd','v_d'),(r'\int_0^\infty',r'\int_{x_1}^{x_0}'),(r'-i \exp',r'-\ii \exp'),('$-i$',r'$-\ii$'),(r'{2i}',r'{2\ii}'))
pages[210]=movenote(pages[210],'(see Problem 2).','An intermediate case')
pages[211]=movenote(pages[211],r'Near $E_n = 0$, we have','When $E_n')
for i in [593,599]:line(i,lambda s:s.replace(r'\cosh',r'\cos'))
line(597,r'\[\Imag S(E_n)-\Imag S(0)\approx E_n\left[\frac{\dd\Imag S}{\dd E_n}\right]_{E_n=0}.\]')
edit(211,(r'\int_0^\infty',r'\int_\infty^{q_0}'),(r'2i +',r'2\ii +'),(r'= i +',r'= \ii +'),(r'2iv_n',r'2\ii v_n'))
for n in range(209,212):pages[n]=re.sub(r'\\text\{im *\}',r'\\Imag ',pages[n])


edit(212,(r'\dd v =',r'\dd \nu ='),(r'\int_0^\infty',r'\int_{-\infty}^\infty'),(r'e^{2\ii \pi x',r'\e^{2\ii p x'),(r'Ua/\hbar ',r'Ua/\hbar v '),(r'pa/\hbar \leq',r'pa/\hbar \lesssim'),('$e^',r'$\e^'),('16 p_0^4','16 p_0^6'),('$H(t)',r'$\hat H(t)'),('$H$',r'$\hat H$'),(r'$\int E(t)',r'$-\int E(t)'))
edit(213,(r'\hat{H}^\dagger',r'\tilde{\hat H}'),(r'\hat{H}^*',r'\hat{H}^+'))
for i in [652,654]:line(i,lambda s:s.replace('-iE_1',r'-\ii E_2',1).replace('-iE_1',r'-\ii E_1'))
line(661,r'\[\int^{t_0^{(31)}}\omega_{31}(t)\,\dd t+\int^{t_0^{(23)}}\omega_{23}(t)\,\dd t,\]')
edit(214,(r'w_{21}(t)',r'\omega_{21}(t)'),(r'where $w_{21}',r'where $\omega_{21}'))
line(677,lambda s:s.replace('_2','_1'))
line(678,lambda s:s.replace('_1','_2'))
edit(215,('omega_1 x^2',r'omega_1\overline{x^2}'),('int_0^0','int_{t_1}^{t_0}'),('$I_0$','$t_0$'))

save()
