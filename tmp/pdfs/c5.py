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

save()
