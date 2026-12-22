from base import *

edit(67,('_e^2','_x^2'),('_v^2','_y^2'),('_s^2','_z^2'))
edit(68,(r'e^{-(i/\hbar)Et + (i/\hbar)',r'\e^{-(\ii/\hbar)Et + (\ii/\hbar)'),(r'ae^{i/\hbar S}',r'a\e^{(\ii/\hbar) S}'),(r'\[\frac{\partial S}',r'\[a\frac{\partial S}'))
edit(69,(r'i(i/\hbar)',r'(\ii/\hbar)'),(r'\left[ -\frac{i}',r'\left[ \frac{i}'),(r"\Psi'(\mathbf{r},",r"\Psi(\mathbf{r},"),(r"\Psi''",r"\Psi'"),('Hamilton-Jacobi','Hamilton--Jacobi'))


edit(70,('mean value $E$',r'mean value $\bar E$'),(r'\hat{T} +',r'\bar T +'),(r'\hat{T} \geq',r'\bar T \geq'),(r'$E > U_{\min}',r'$\bar E > U_{\min}'))
edit(72,('1/r^*','1/r^s'),('coefficients $i$',r'coefficients $\ii$'),(r'\hat{\mathbf{r}}',r'\widehat{\dot{\mathbf r}}'),(r'(i/\hbar)',r'(\ii/\hbar)'),(r'- r\hat',r'- \mathbf r\hat'))


edit(73,(r'\hat{f}',r'\widehat{\dot f}'),(r'\hat{v} = (i',r'\widehat{\dot{\mathbf v}} = (i'),(r'm\hat{v} =',r'm\widehat{\dot{\mathbf v}} ='),(r'\hat{v}',r'\hat{\mathbf v}'),(r'\hat{p}',r'\hat{\mathbf p}'),(r'(i/',r'(\ii/'),(r'\Psi \hat{H} \Psi^*',r'\Psi \hat{H}^* \Psi^*'),(r'U(\mathbf{x}, \mathbf{y}, \mathbf{z})',r'U(x,y,z)'))
edit(74,(r'\e^{i\alpha}',r'\e^{\ii\alpha}'),(r'e^{-(i/\hbar)',r'\e^{-(\ii/\hbar)'))


edit(76,(r'\psi \Delta \psi',r'\psi \Delta_a \psi'),(r'\nabla\cdot _a',r'\nabla_a\cdot '),(r'\nabla \psi',r'\nabla_a \psi'))
edit(77,(r'\nabla\cdot _a',r'\nabla_a\cdot'))
edit(78,(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),(r'be^{\ii \pi x}',r'b\e^{\kappa x}'),(r'\sqrt{[2m(U_0 - E)]/\hbar}',r'\sqrt{2m(U_0-E)}/\hbar'))


pages[79]=movenote(pages[79],r"-\psi(x)]$.","In this discussion").rstrip().removesuffix('corre-')+'corre%\n'
edit(79,(r'\psi_p * \psi_p \cdot',r"\psi_p^* \psi_{p'}"))
edit(80,(r'\psi_p^* \psi_p ',r"\psi_p^* \psi_{p'} "),(r'e^{\pm i(',r'\e^{\pm\ii ('),(r'\sqrt{(2\pi\hbar v)}',r'\sqrt{2\pi\hbar v}'))
edit(81,(r'e^{\mp \kappa x}',r'\e^{\mp \kappa x}'),('the signs --- and +','the signs $-$ and $+$'))

edit(82,(r'\psi_p \cdot',r'\psi_p^*'),(r'e^{-(i/\hbar)p^2/2}',r'\e^{-(\ii/\hbar)px}'),(r'c_1 \e^{ix}',r'c_1 \e^{\kappa_1 x}'))
edit(83,(r'c e^{-ax}',r'c_2 \e^{-\kappa_2 x}'),('kh/',r'k\hbar/'),('(h/a)',r'(\hbar/a)'),(r'\sqrt{(2mU_1)/\hbar}',r'\sqrt{2mU_1}/\hbar'),(r'1/2\gamma^2',r'1/2\gamma^3'),(r'.\tag{4}',r',\tag{4}'))
line(373,r'\[p^{(x)} = \pi^2\hbar^2 n_1^2/ma^3bc.\]')
edit(84,(r'\[H =',r'\[\hat H ='),(r'\dot{p}',r'\hat p'),(r'\ddot{x} + \omega^2x',r'\widehat{\ddot x} + \omega^2x'),(r'\omega_{mn}(\ddot{x})',r'\omega_{mn}(\dot{x})'))
line(394,r'\[\widehat{\dot x}\hat x - \hat x\widehat{\dot x} = -\ii\hbar/m,\]')
edit(85,(r'i \sum_l',r'\ii \sum_l'))
edit(86,(r'\sqrt{(m\omega/\hbar)x}',r'\sqrt{m\omega/\hbar}\,x'),(r'e^{\pm it^2}',r'\e^{\pm \xi^2/2}'),(r'e^{-t^2',r'\e^{-\xi^2'),(r'- \xi^2 = 2n',r'- 1 = 2n'),(r"\[x''",r"\[\chi''"),(r'\e^{it^2} d^n',r'\e^{\xi^2} \dd^n'),(r'\sqrt{(n!)}',r'\sqrt{n!}'),(r'e^{-m\omega',r'\e^{-m\omega'))


edit(87,(r'e^{-m\omega',r'\e^{-m\omega'),(r'\int_0^\infty',r'\int_{-\infty}^\infty'),(r'\hat{x} \pm',r'\widehat{\dot x} \pm'),(r'(\hat{x} -',r'(\dot{x} -'),(r'(\hat{x} +',r'(\dot{x} +'),(r'(\dot{x} - \ii \omega x)\psi_0',r'(\widehat{\dot x} - \ii \omega x)\psi_0'),(r'(\dot{x} + \ii \omega\hat',r'(\widehat{\dot x} + \ii \omega\hat'),(r'\hat{x} = -i(',r'\widehat{\dot x} = -\ii('),(r'd/\dd ',r'\dd/\dd '),(r'\hbar^2/\dd^2',r'\hbar^2\dd^2'),(r'\frac{\dd }{\dd \xi} (e^{\xi^2/2}',r'\e^{\xi^2/2}\frac{\dd }{\dd \xi} (\e^{-\xi^2/2}'))
def means(s):return s.replace(r'\bar{x}^2',r'\overline{x^2}',1).replace(r'\bar{p}^2',r'\overline{p^2}',1)
for k in (468,469,494):line(k,means)
line(483,lambda s:s.replace(r'm^2 \bar{x}^2',r'm^2 \dot{\bar{x}}^2').replace(r'\phi(t)',r'\dot\phi(t)'))
line(485,lambda s:s.replace(r'\phi',r'\dot\phi').replace(r'(\bar{x}',r'(\dot{\bar{x}}'))
edit(88,(r'e^{-p^2/m\omega^2}',r'\e^{-p^2/m\omega\hbar}'),(r'i\bar{p}',r'\ii\bar{p}'),(r'm\bar{x}(t)',r'm\dot{\bar{x}}(t)'),(r'\bar{p} = -m\omega^2 x',r'\widehat{\dot p} = -m\omega^2 x'),(r'\bar{p} = -m',r'\dot{\bar p} = -m'),(r'\[\bar{x} +',r'\[\ddot{\bar{x}} +'),(r'\int_0^\infty',r'\int_{-\infty}^\infty'),(r'\partial^2 \Psi}{\partial t}',r'\partial \Psi}{\partial t}'))
edit(89,(r'i\bar{p}',r'\ii\bar{p}'),(r'ae^{-',r'a\e^{-'),(r"\Psi' &",r"\Psi &"),(r'\{-i(',r'\{-\ii('),(r'e^{-\bar{n}\bar{n}}',r'\e^{-\bar{n}}\bar{n}^{\,n}'),(r'\dd^4\psi',r'\dd^2\psi'),(r'A(e^{-\hbar\omega x}',r'A(\e^{-2\alpha x}'),(r'- Ae^{-\hbar\omega x}',r'- A\e^{-2\alpha x}'),(r'e^{-\hbar\omega x}',r'\e^{-\alpha x}'),(r'{a\hbar}',r'{\alpha\hbar}'))
edit(90,(r'\sqrt{(-2mE)/a\hbar}',r'\sqrt{-2mE}/\alpha\hbar'),(r'\sqrt{(2mA)/a\hbar}',r'\sqrt{2mA}/\alpha\hbar'),(r'-\frac{1}{2} + \frac{n',r'-\frac{1}{4} + \frac{n'),(r'e^{\pm it}',r'\e^{\pm\xi/2}'),(r'\e^{-it}',r'\e^{-\xi/2}'),(r'$\xi^2$ as',r'$\xi^s$ as'),(r'\e^{-i/2}',r'\e^{-\xi/2}'))


edit(91,(r'\sqrt{(-2mE)/\hbar x}',r'\sqrt{-2mE}/\hbar\alpha'),(r'\hbar^2 x^2',r'\hbar^2 \alpha^2'),(r'^{1/2}.\tag{24.2}',r'^{1/3}.\tag{24.2}'))
edit(92,(r'\frac{1}{2}u^3',r'\frac{1}{3}u^3'),(r'\frac{1}{2}|\xi|',r'\frac{2}{3}|\xi|'),(r'\frac{3}{2}\xi',r'\frac{2}{3}\xi'),(r'\frac{1}{2}\pi',r'\frac{1}{4}\pi'),(r'/m](A/2\xi^{1/4})^2}',r'/m]}(A/2\xi^{1/4})^2'))
line(604,r'\[a_E(p) = (2\pi\hbar F)^{-1/2} \e^{(\ii/\hbar F)(Ep-p^3/6m)}\]')
line(606,r"\[\int_{-\infty}^{\infty} a_E^*(p) a_{E'}(p) \dd p = \delta(E'-E)\]")
edit(93,(r'\dot{H}',r'\hat{H}'),(r'F d/\dd',r'F \dd/\dd'),('k_x','k_2'),(r'\e^{ik_2',r'\e^{\ii k_2'))


edit(94,(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),('Be^{-',r'B\e^{-'),('B_2 = x^*',r'B_2 = \alpha^*'))
edit(95,('k^2(|A_2','k_2(|A_2'),('|x|^2',r'|\alpha|^2'))
carry=raw.splitlines()[686]
line(687,'')
edit(95,('that in which}', 'that in which '+carry+'}'))
edit(96,(r'Ae^{-',r'A\e^{-'),(r'Be^{ik_1x}',r'B\e^{ik_2x}'),(r"B'\e^{-ik_1x}",r"B'\e^{-ik_2x}"),(r'Ce^{',r'C\e^{'),(r'\sin^2 u',r'\sin^2 a'),(r'i\kappa',r'\ii\kappa'),(r'e^{-ax}',r'\e^{-\alpha x}'),(r'\times \e^{ik_1x}',r'\times \e^{ik_2x}'),(r'e^{-a\xi}',r'\e^{-\alpha x}'),(r'^{-ik_1/a}',r'^{-\ii k_2/\alpha}'))
line(692,r"\[\xi(1-\xi)w'' + (1-2\ii k_2/\alpha)(1-\xi)w' + (k_2^2-k_1^2)w/\alpha^2=0,\]")
line(698,r'''\[\begin{aligned}
\psi &\approx \xi^{-\ii k_2/\alpha} [C_1(-\xi)^{\ii(k_2-k_1)/\alpha} + C_2(-\xi)^{\ii(k_1+k_2)/\alpha}]\\
&= (-1)^{-\ii k_2/\alpha} [C_1 \e^{\ii k_1x} + C_2 \e^{-\ii k_1x}],\end{aligned}\]''')
edit(97,(r'e^{-4\pi\sqrt{(3mE)/\alpha \hbar}}',r'\e^{-4\pi\sqrt{2mE}/\alpha \hbar}'),('2ik_',r'2\ii k_'),('(-i(',r'(-\ii('),('(i(',r'(\ii('),('i[k',r'\ii[k'))


edit(98,('the rid of','the aid of'),('k/2a',r'k/2\alpha'),('k/a',r'k/\alpha'),(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),(r'x^2 \hbar',r'\alpha^2 \hbar'),(r'\hbar^2 x^2',r'\hbar^2 \alpha^2'),(r'e^{-2ax}',r'\e^{-2\alpha x}'),(r'v a_2',r'\nu a_2'),('$v$',r'$\nu$'),('/v',r'/\nu'),('ik',r'\ii k'))

save()
