from base import *
line(180,lambda s:s.replace(r'\begin',r'\left.\begin',1).replace(r'\quad \left. \begin{array}{l} ',''))

for n in [150,155]:
 pages[n]=re.sub(r'(?<![a-zA-Z{])H(?![a-zA-Z])',r'\\hat{H}',pages[n])
edit(150,(r'\S{}38, 39',r'\S{}\S{}38, 39'))
edit(152,(r"\sum' ",r"\sum_m' "))
for i in (75,77,78,84):
 line(i,lambda s:s.replace('^{(1)}','^{(3)}' if i==84 else '^{(2)}') if i!=77 else s.replace('c_k^{(1)}','c_k^{(2)}').replace('c_n^{(1)}','c_n^{(2)}'))
line(81,lambda s:s+'.')
line(86,lambda s:s.replace(r'\dot{x}','x'))
line(88,r'\[(x^3)_{n-3,n}=(x^3)_{n,n-3}=(\hbar/m\omega)^{3/2}\sqrt{\tfrac18 n(n-1)(n-2)},\]')
line(89,r'\[(x^3)_{n-1,n}=(x^3)_{n,n-1}=(\hbar/m\omega)^{3/2}\sqrt{9n^3/8}.\]')
line(91,lambda s:s.replace(r'\frac{1}{2}',r'\frac{3}{4}'))
line(93,lambda s:s.replace(r'\right)^2',r'\right)^3',1))
line(103,lambda s:s.replace(r'x^2} \right].',r'z^2} \right].'))
line(105,r'\[a\approx R(1-\tfrac13\beta),\quad c\approx R(1+\tfrac23\beta),\]')
line(117,lambda s:s.replace(r'\frac{1}{2}',r'\frac{2}{3}').replace(r'\left| \frac',r'\langle nl0 \left| \frac').replace(r'\right| nl0',r'\right| nl0\rangle').replace('partial x','partial z'))
edit(154,('cx/R','cz/R'),(r'\hbar^2/\Delta',r'\hbar^2\Delta'),('(a^2 c)^{1/2}','(a^2 c)^{1/3}'),('$xz$','$zz$'),(r'\hat{p}^2',r'\hat{\mathbf{p}}^2'),(r'\delta_{lk}',r'\delta_{ik}'),(r'\hat{p}_l',r'\hat{p}_i'),('3j-symbols','3$j$-symbols'))
line(122,lambda s:s.replace('partial x','partial z').replace('i(l+1)',r'\ii(l+1)').replace('{il}',r'{\ii l}').replace(r' + \\',r' \\'))
line(138,lambda s:s.replace('+ c_n^{(0)} '+r'\psi_n',r"+ c_{n'}^{(0)} \psi_{n'}"))
edit(155,(r'\psi_n^{(0)}, \psi_n^{(0)}',r"\psi_n^{(0)}, \psi_{n'}^{(0)}"),("R_{nl'}^2",r"R_{nl}^{\prime 2}"),("R_{nl'}","R_{nl}'"),("R_{nl''}","R_{nl}''"),(r'\sum_{n=-l}',r'\sum_{m=-l}'))
for n in pages:pages[n]=pages[n].replace(r'\mathcal{V}',r'\hat{V}')


edit(156,("c_n' = c_n", "c_{n'} = c_{n'}"),("V_{nn'} c_n","V_{nn'} c_{n'}"),("nn'}) c_n","nn'}) c_{n'}"),("V_{nn'}c_n","V_{nn'}c_{n'}"),("V_{n'n},","V_{n'n'},"),("elements $V_{nn}$","elements $V_{nn'}$"),(" + E_n^{(1)}"," + E^{(1)}"))
edit(157,(r'& V_{11}',r'& V_{12}'),('& V_{21} -','& V_{22} -'),('matrix $V_{nn}$',"matrix $V_{nn'}$"))
line(189,lambda s:s.replace('- E_n^{(0)})c_n','- E_k^{(0)})c_k'))
line(191,lambda s:s.replace('- E_n','- E_k'))
line(193,lambda s:s.replace('c_n','c_{n\'}'))
line(195,lambda s:s.replace('c_n','c_{n\'}'))
line(199,lambda s:s.replace('^{(1)}','^{(2)}'))
line(211,r"\[\Psi_1=\frac{\e^{-(\ii/\hbar)Et}}{c_1c_2'-c_1'c_2}[c_2'\psi\e^{-(\ii/\hbar)E^{(1)}t}-c_2\psi'\e^{-(\ii/\hbar)E^{(1)\prime}t}]\]")
edit(158,('E_n^{(1)}, E_n','E_n^{(1)}, E_{n\'}'),(r'\psi_3',r'\psi_2'),(r'= \sum c_m',r'= \sum_m c_m'))
edit(159,('w_{11}','w_{21}'),('V_{11}','V_{12}'))
line(251,r'\[\hat F\e^{-\ii\omega t}+\hat G\e^{\ii\omega t}=\hat F^+\e^{\ii\omega t}+\hat G^+\e^{-\ii\omega t},\]')
edit(160,('^{(0)} *','^{(0)*}'),(r'(i/\hbar)',r'(\ii/\hbar)'),('Fe^',r'\hat F\e^'),('Ge^',r'\hat G\e^'),('$F$ and $G$',r'$\hat F$ and $\hat G$'),('$G = F^+',r'$\hat G = \hat F^+'),('F_{nn}^*','F_{mn}^*'))
edit(161,('F_{nk}*','F_{nk}^*'),('F_{mk}*','F_{mk}^*'),(r'\omega_k t',r'\omega t'),(r' + \right.',r' \right.'),(r'\sum_k \left[ \left[',r'\sum_k \left\{ \left['),(r'\right]. \end{aligned}',r'\right\}. \end{aligned}'),(r'*} f \Psi',r'*} \hat f \Psi'))


line(286,r'\[\ii\hbar\dot a_m=F_{mn}b_n,\quad\ii\hbar(\dot b_n-\ii\epsilon b_n)=F_{mn}^*a_m.\]')
line(288,r'\[\ddot b_n-\ii\epsilon\dot b_n+|F_{mn}|^2 b_n/\hbar^2=0.\]')
line(290,r'\[a_n=A\e^{\ii\alpha_1t},\quad a_m=-A\hbar\alpha_1\e^{\ii\alpha_2t}/F_{mn}^*\tag{1}\]')
line(292,r'\[a_n=B\e^{-\ii\alpha_2t},\quad a_m=B\hbar\alpha_2\e^{-\ii\alpha_1t}/F_{mn}^*,\tag{2}\]')
edit(162,('V_{mb}','V_{mk}'),('E_{min}',r'E_{\min}'),(r'\frac{1}{2}\epsilon^2',r'\frac{1}{4}\epsilon^2'),('e^{itt',r'\e^{\ii\epsilon t'),('e^{-itt',r'\e^{-\ii\epsilon t'),(r'i\eta',r'\ii\eta'))
line(356,r'\[\int_{-\infty}^\infty\psi_0^{(0)}\psi_k\dd x=\frac{(-1)^k}{\sqrt{2^k\pi k!}}\e^{-\xi_0^2/2}\int_{-\infty}^\infty\e^{-\xi\xi_0}\frac{\dd^k}{\dd\xi^k}\e^{-\xi^2+2\xi\xi_0}\dd\xi,\]')
line(358,r'\[\xi_0^k\int_{-\infty}^\infty\e^{-\xi^2+\xi\xi_0}\dd\xi=\xi_0^k\sqrt\pi\,\e^{\xi_0^2/4}.\]')
edit(166,(r' e^{-\bar',r' \e^{-\bar'),(r'\hbar\omega^2.',r'\hbar\omega^3.'),(r'iq \cdot',r'\ii\mathbf q \cdot'),(r'(q \cdot',r'(\mathbf q \cdot'),(r'\sum_a r_a',r'\sum_a \mathbf r_a'),('q = mv',r'\mathbf q = m\mathbf v'))
line(381,r'\[1-w_{00}=1-\left|\int\psi_0^2\e^{-\ii\mathbf q\cdot\mathbf r}\dd V\right|^2,\]')
line(391,r'\[\left(\frac1r\right)_{0k}=\frac{4\sqrt{2\pi k}}{\sqrt{1-\e^{-2\pi Z/k}}}\frac{(1+\ii k/Z)^{\ii Z/k}(1-\ii k/Z)^{-\ii Z/k}}{1+k^2/Z^2}\]')
edit(167,(r'\pi a^2',r'\pi a^3'),(r'\frac{1}{2} q^2',r'\frac{1}{4} q^2'),('(2/qa)^4','(2/qa)^8'),(r'R_{l0}',r'R_{10}'),(r'i\alpha)^{1/',r'\ii\alpha)^{\ii/'),(r'e^{-',r'\e^{-'))
pages[167]=movenote(movenote(pages[167],'Feinberg 1941).','In Problems 4'),'Appendices we find','In the calculation')
edit(172,('pass beneath it:',r'pass beneath it:'+'\n'+r'\[\input{figures/eq043-04}\tag{43.4}\]'))


edit(168,('$x$','$z$'),('results to','reduces to'),('-Zx/r','-Zz/r'),(r'\dd v',r'\dd w'),(r'\right| \dd k',r'\right|^2 \dd k'),(r'\frac{1}{2}',r'\frac{1}{3}'),('2^{1/2}','2^{11}'),('Z^2)^3','Z^2)^5'),(r'$e^{-\lambda',r'$\e^{-\lambda'),('\n\nand\n\\[','\n\\['))
edit(170,('V_{fi}(f)','V_{fi}(t)'),(r'$e^{\lambda',r'$\e^{\lambda'),(r'{e^{2\lambda',r'{\e^{2\lambda'))
edit(171,(r'\e^{it}',r'\e^{\lambda t}'),(r'(i/\hbar)',r'(\ii/\hbar)'))
edit(172,(r'\e^{i\lambda t}',r'\e^{\lambda t}'),('V_{fi}V_{vi}',r'V_{f\nu}V_{\nu i}'),('E_v',r'E_\nu'),(r'\times \right.',r'\right.'),(r'e^{-(i/',r'\e^{-(\ii/'))
line(504,r"\[\dd w_{fi}=\frac{2\pi}{\hbar}\left|\int\frac{V_{f\nu'}V_{\nu'\nu}V_{\nu i}}{(E_i-E_{\nu'})(E_i-E_\nu)}\dd\nu\,\dd\nu'\right|^2\delta(E_f-E_i)\dd\nu_f.\tag{43.8}\]")
for i in (498,500):
 line(i,lambda s:s.replace(r'\hbar} ',r'\hbar} \left| ').replace(r'\dd v^2',r'\dd\nu\right|^2'))
edit(173,('V_{fv}',r'V_{f\nu}'),('V_{vi}',r'V_{\nu i}'),('E_v',r'E_\nu'),(r'\dd v_f',r'\dd \nu_f'),('$v',r'$\nu'),(' v$',r' \nu$'))


edit(177,(r'\gtrsim 1',r'\lesssim 1'))
edit(178,(r'2mie^',r'2\pi\ii\e^'),(r'Ue^',r'U\e^'),('2ik',r'2\ii k'),('(im/',r'(\ii m/'))
line(598,r'\[\psi=\e^{\ii kx}F=\text{constant}\times\e^{\ii kx}\e^{-(\ii/\hbar v)\int U\dd x}.\tag{45.9}\]')
edit(179,(' kz}', ' kx}'),('2ik',r'2\ii k'),(r'\ll \hbar a^2',r'\ll ka^2'),(r'\int_{-x_1}^{x_1}',r'\int_{-\infty}^{\infty}'),(r'e^{\pm \kappa',r'\e^{\pm \kappa'))
line(630,r'\[|E|\sim\frac{\hbar^2}{ma^2}\exp\left\{-\frac{\hbar^2}{m}\left|\int_0^\infty U r\,\dd r\right|^{-1}\right\}.\]')
edit(180,(r'\right]^{1/2}',r'\right]^2'),(r'\int_0^r r',r'\int_0^\infty r'),("U'(r)","U(r)"),(r'(i\kappa',r'(\ii\kappa'))

save()
