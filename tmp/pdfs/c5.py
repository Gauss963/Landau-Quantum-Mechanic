from base import *

edit(120,(r'\hat{l}^2',r'\hat{\mathbf l}^2'),(r'\frac{\hbar^2}{r^2} \psi',r'\frac{\hat{\mathbf l}^2}{r^2}\psi'),(r'\hbar^2 Y_',r'\hat{\mathbf l}^2 Y_'))
line(57,r'\[\begin{array}{r*{9}{c}}l={}&0&1&2&3&4&5&6&7&\dots\\&s&p&d&f&g&h&i&k&\dots\end{array}\tag{32.13}\]')
edit(121,(r'\hbar^2 l^2/2',r'\hbar^2\mathbf l^2/2'))
line(77,r'\[\psi_{\mathbf p} = \text{constant}\times\e^{(\ii/\hbar)\mathbf p\cdot\mathbf r}\]')
edit(122,('definite momentum $p$',r'definite momentum $\mathbf p$'))
line(91,r'If we normalize the wave functions, not on the '+chr(96)*2+r"$k/2\pi$ scale'', but on the "+chr(96)*2+"energy scale'', i.e.~by the condition")
edit(123,(r'\psi_{klm} \cdot *',r"\psi_{k'l'm'}^*"),(r'\delta_{ll} \delta_{mm}',r"\delta_{ll'}\delta_{mm'}"),('R_{kl} R_{kl}',"R_{k'l} R_{kl}"),('R_{El} R_{El}',"R_{E'l} R_{El}"),(r'\sqrt{(m/2\pi k) R_{kl}}',r'\sqrt{m/2\pi k}\,R_{kl}'),(r'\dd^3(r',r'\dd^2(r'),(r'\dd r^3',r'\dd r^2'))
edit(124,(r'\sqrt{(2\pi k/r) J_{l+1/2}(kr)}',r'\sqrt{2\pi k/r}\,J_{l+1/2}(kr)'),(r'\sqrt{(\pi/2x) J_{l+1/2}(x)}',r'\sqrt{\pi/2x}\,J_{l+1/2}(x)'))


edit(125,(r'\pm iA',r'\pm \ii A'))
line(149,r'\[R_{kl}^\pm \approx A\e^{\pm\ii(kr-l\pi/2)}/r.\tag{33.17}\]')
edit(126,(r'\[R_{kl} \approx A',r'\[R_{kl}^\pm \approx A'),(r'j = v\psi^*',r'j = v\psi^*\psi'),(r'\dd^3(rR_',r'\dd^2(rR_'),(r'\dd r^3',r'\dd r^2'),(r'within $2\pi$',r'within $n\pi$'),(r'"$k/2\pi$ scale"',chr(96)*2+r"$k/2\pi$ scale''"))
edit(127,(r'e^{-\alpha r}',r'\e^{-\kappa r}'),(r'\sqrt{(\hbar^2/2ma^2U_0)ka}',r'\sqrt{\hbar^2/2ma^2U_0}\,ka'),('of a $e$ equation','of an equation'))
line(214,lambda s:s.replace('frac{1}','frac{3}'))
edit(128,('_{0,min}',r'_{0,\min}'),('J_{l-1/2}(ka)','J_{l+1/2}(ka)'),("R_{l'}","R_l'"),(r'\sqrt{(2mU_0)/\hbar}',r'\sqrt{2mU_0}/\hbar'),(r"r^{-l}R_{l+1})'",r"r^{-l}R_l)'"),('\nif In other',r'}\fn{In other'),('numbers; if this is','numbers; this is'))
pages[128]=movenote(pages[128],'the function $R_{l-1}$ to vanish','According to')
pages[128]=movenote(pages[128],'numbers;','In other')
line(222,r'\[\psi_{n_1 n_2 n_3} = \text{constant}\times\e^{-\alpha^2 r^2/2} H_{n_1}(\alpha x) H_{n_2}(\alpha y) H_{n_3}(\alpha z),\tag{1}\]')
line(224,r'''\[\begin{aligned}
\psi_{nlm} &= \text{constant}\times \e^{-\alpha^2r^2/2} r^l(1+c_2r^2+\dots+c_{n-l}r^{n-l})\\
&\qquad{}\times Y_{lm}(\theta,\phi)F(-\tfrac12 n+\tfrac12 l,l+\tfrac32,\alpha^2 r^2),\end{aligned}\tag{2}\]''')
edit(130,(r'e^{\ii kr} =',r'\e^{\ii\mathbf k\cdot\mathbf r} ='),('(-i)^l',r'(-\ii)^l'),('{ik}',r'{\ii k}'))


edit(131,('k10^-}','kl0}^-'),('k10^+}','kl0}^+'),(r'v^{-1}e^{\ii kx}',r'v^{-1/2}\e^{\ii kz}'),(r'ip_y l/',r'\ii p_y y/'),(r'ik\rho',r'\ii k\rho'),('i^m',r'\ii^m'),(r'\beta/r^3',r'\beta/r^2'))
line(305,r'\[\frac{A(s_1+1)r_0^{s_1} + B(s_2+1)r_0^{s_2}}{Ar_0^{s_1+1} + Br_0^{s_2+1}} = k\cot kr_0,\]')
edit(132,(r'\lambda(1+1)',r'l(l+1)'),(r'\sqrt{(\frac{1}{2} - \gamma)}',r'\sqrt{\tfrac14-\gamma}'),('Ar^s + Br^s','Ar^{s_1} + Br^{s_2}'),(r'\sqrt{\gamma/r_0}',r'\sqrt{\gamma}/r_0'))
line(319,r'\[R=\text{constant}\times r^{-1/2}\cos\left(\sqrt{\gamma-\tfrac14}\log(r/r_0)+\text{constant}\right).\tag{35.9}\]')
edit(133,(r'A/r^{s_1}',r'A/r^{|s_1|}'),(r'\gamma - \frac{1}{2}',r'\gamma - \frac{1}{4}'),('U_{cr}',r'U_{\mathrm{cr}}'))
for j in (132,133,134):pages[j]=re.sub(r'(\\gamma [=<>] \\frac\{1\}\{)2',r'\g<1>4',pages[j])
edit(134,('r^1$','r^l$'),('r^{1+s-1}','r^{s/4-1}'),(r'\frac{2 \dd R}{r}',r'\frac{2}{r}\frac{\dd R}{\dd r}'))
edit(135,(r'10^{-2}$ g',r'10^{-28}$ g'),(r'-\frac{1}{2} + \frac{n}',r'-\frac{1}{4} + \frac{n}'),(r"\frac{'(l+1)}{\rho^3}",r"\frac{l(l+1)}{\rho^2}"),(r'\frac{1}{2} R,',r'\frac{1}{4} R,'),(r'e^{\pm i\rho}',r'\e^{\pm\rho/2}'),(r'\e^{-i\rho}',r'\e^{-\rho/2}'),(r'e^{-\rho/2}',r'\e^{-\rho/2}'))
pages[135]=re.sub(r'(?<=\d) \\cdot (?=\d)',r'{\\cdot}',pages[135])
edit(136,(r'diverges as $\rho',r'diverges as $\rho^{-2l-1}$ as $\rho'),(r'$e^\rho',r'$\e^\rho'))


edit(137,(r'R_{nl} h^2 r^3',r'R_{nl}^2 r^2'),(r'\hbar^2/mx',r'\hbar^2/m\alpha'),(r'e^{-\rho',r'\e^{-\rho'),(r'e^{-r',r'\e^{-r'),(r'R_{21} &= (1/\sqrt{2})',r'R_{21} &= (1/2\sqrt{6})'),(r'R_{30} &= (2/\sqrt{3})',r'R_{30} &= (2/3\sqrt{3})'),(r'8/\sqrt{27}',r'8/27\sqrt{6}'),('R_{22}','R_{32}'))
a,b=pages[137].split(' We give the first')
pages[137]=movenote(a.rstrip()+'\\fn{We give the first'+b.rstrip()+'}\n\n','final form is','We give the first')
pages[137]=movenote(pages[137],'calculated by (f.6).','The normalization')
line(417,r'''\[\left.\begin{aligned}
\bar r&=\tfrac12[3n^2-l(l+1)], &\overline{r^2}&=\tfrac12 n^2[5n^2+1-3l(l+1)],\\
\overline{r^{-1}}&=1/n^2, &\overline{r^{-2}}&=1/n^3(l+\tfrac12).
\end{aligned}\right\}\tag{36.16}\]''')
line(418,'')
edit(138,(r'\bar{r}^k',r'\overline{r^k}'),('r^{k+k} R_{nl}^{-k}','r^{k+2} R_{nl}^2'),(r'\xi^{-u-k}',r'\xi^{-2l-2}'),(r'\pi i}',r'\pi \ii}'),(r' e^{\xi}',r' \e^{\xi}'),(r'-i/\sqrt',r'-\ii/\sqrt'))
pages[138]=movenote(movenote(pages[138],r'where $k = \sqrt{(2E)}$.','It would be'),'along the contour','Instead of this')
edit(139,(r'e^{2ikrt}',r'\e^{2\ii krt}'),(r'e^{-\pi',r'\e^{-\pi'),(r'e^{-\ii kr-\pi(l+1)/2+(1/k) \log 2kr}',r'\e^{-\ii[kr-\pi(l+1)/2+(1/k)\log 2kr]}'),(r'2ke^{',r'2k\e^{'),(r'"$k/2\pi$ scale"',chr(96)*2+r"$k/2\pi$ scale''"))
edit(140,('prod_{i=-1}',r'prod_{s=1}'),('prod_{i=1}',r'prod_{s=1}'),('1-e^{',r'1-\e^{'))
line(477,r'\[\left.\begin{aligned}R_{kl} &\approx \tfrac{2}{r}\sin(kr - k^{-1}\log 2kr -\tfrac12 l\pi+\delta_l),\\\delta_l &= \arg\Gamma(l+1+\ii/k).\end{aligned}\right\}\tag{36.28}\]')
line(478,'')
edit(141,(r'2 ke^{-r/',r'2 k\e^{-\pi/'),('prod_{i=1}','prod_{s=1}'),(r'(e^{2\pi',r'(\e^{2\pi'),(r'\mathbf{1}',r'\mathbf l'),(r'A_z, A_y, A_z',r'A_x, A_y, A_z'),('THE NATURE OF THE COULOMB DEGENERACY',r'\subsection*{The nature of the Coulomb degeneracy}'))
for n in range(138,142):pages[n]=re.sub(r'(?<![a-zA-Z\\])i/k',r'\\ii/k',pages[n])
edit(142,('}_t','}_i'),('e_{tk}',r'e_{ikl}'),('Here $l_x, l_y, l_z$',r'Here $\hat l_x, \hat l_y, \hat l_z$'),('the $xy$ and $xy$',r'the $yz$, $zx$ and $xy$'),('x, y, z, u, v','x, y, z, u'),(r'j_{1t}^2',r'\mathbf j_1^2'),(r'j_{2t}^2',r'\mathbf j_2^2'),(r'= r \times \hat{p}',r'= \mathbf r \times \hat{\mathbf p}'))
for k in (499,500,503,504):
 pass
pages[142]=re.sub(r'\\hat\{([lu])\}(?!_)',r'\\hat{\\mathbf \1}',pages[142])
pages[142]=pages[142].replace(r'\hat{j}',r'\hat{\mathbf j}')
pages[142]=re.sub(r'j_\{(\d)([tlk])\}',lambda m:r'\hat j_{'+m[1]+m[2].replace('t','i')+'}',pages[142])
pages[142]=movenote(pages[142],r'\frac{3}{2}, \dots$.','Here we anticipate')


edit(143,(r'\mathbf{I}',r'\mathbf{l}'),(r'-\frac{1}{2} \left( 1',r'-\frac{1}{4} \left( 1'),(r'\hat{a}_i^*',r'\hat{a}_i^+'),(r'\hat{\mathbf{a}}^*',r'\hat{\mathbf{a}}^+'),(r'+ \frac{1}{2}].',r'+ \frac{3}{2}].'),(r')e^{-r}',r')\e^{-r}'))
a,b=pages[143].split(' The '+chr(96)*2+"accidental")
pages[143]=movenote(a.rstrip()+'\n\n','\n\\problems','In Problems').replace('2j = n-1$.','2j = n-1$.'+r'\fn{The '+chr(96)*2+'accidental'+b.strip()+'}')
edit(144,(r'(2\pi)^2',r'(2\pi)^3'),(r'-|\phi|^2',r'-|\psi|^2'),(r'e^{-2r}',r'\e^{-2r}'),(r'\sqrt{(-2mE)r/\hbar}',r'\sqrt{-2mE}\,r/\hbar'),(r'\sqrt{(m/-2E)/\hbar}',r'\sqrt{m/(-2E)}/\hbar'),(r'\frac{\pi}{\rho}',r'\frac{n}{\rho}'))
edit(145,(r'\rho^4 e^{-',r'\rho^s \e^{-'),('-E_s','-E_p'),('}]^{-1}.','}]^{-2}.'),(r'\frac{2 \dd R}{r}',r'\frac{2}{r}\frac{\dd R}{\dd r}'),(r'\sqrt{(2mB)r^2/\hbar}',r'\sqrt{2mB}\,r^2/\hbar'),(r'\sqrt{(2m/B)E/\hbar}',r'\sqrt{2m/B}\,E/\hbar'),(r'n+s+\frac{1}{2} - \frac{1}{2}\xi',r'n+s+\frac{3}{4} - \frac{1}{4}\xi'),(r'$\xi^2$',r'$\xi^s$'),(r's = \frac{1}{2} [',r's = \frac{1}{4} ['),(r'e^{-l/2}',r'\e^{-\xi/2}'),(r'e^{-\frac',r'\e^{-\frac'))
line(590,r'\[E_n=\hbar\sqrt{B/2m}\,[4n+2+\sqrt{(2l+1)^2+8mA/\hbar^2}],\quad n=0,1,2,\dots\]')
edit(146,(r'\dd V = \frac{1}{2}',r'\dd V = \frac{1}{4}'))
edit(147,(r'\frac{1}{2}(\xi+',r'\frac{1}{4}(\xi+'),(r'- \frac{1}{2} m^2',r'- \frac{1}{4} m^2'),(r'-\frac{1}{2} +',r'-\frac{1}{4} +'),(r'\e^{-i\rho_1}',r'\e^{-\rho_1/2}'),(r' e^{-\rho',r' \e^{-\rho'))
edit(148,(r'\frac{1}{2} \iint_{0,0}^{\infty}',r'\frac{1}{4} \int_0^\infty\!\int_0^\infty'),(r' e^{-\rho',r' \e^{-\rho'))
edit(149,(r'\mu_2 = n}',r'\mu_2 = m}'),('$1 = j_1 + j_2$',r'$\mathbf{l} = \mathbf{j}_1 + \mathbf{j}_2$'))

save()
