from base import *

pages[599]=pages[599].split(r'\emph{The atomic form')[0]+r'''\begin{table}[htbp]
\centering
\caption{The atomic form factor on the Thomas--Fermi model}\label{tab:11}
\renewcommand{\arraystretch}{1.19}
\begin{tabular}{@{}rl@{\qquad}rl@{\qquad}rl@{}}
\toprule
$x$ & $\phi(x)$ & $x$ & $\phi(x)$ & $x$ & $\phi(x)$\\
\midrule
0&1.000&1.08&0.422&2.17&0.224\\
0.15&0.922&1.24&0.378&2.32&0.205\\
0.31&0.796&1.39&0.342&2.48&0.189\\
0.46&0.684&1.55&0.309&2.64&0.175\\
0.62&0.589&1.70&0.284&2.79&0.167\\
0.77&0.522&1.86&0.264&2.94&0.156\\
0.93&0.469&2.02&0.240&&\\
\bottomrule
\end{tabular}
\end{table}
With the atomic form factor'''+pages[599].split('With the atomic form factor')[1]
edit(599,(r'\pi r^2','nr^2'),(r'd\vartheta',r'\dd\vartheta'))


line(1510,lambda s:s.replace(r'\frac{1}{2}',r'\tfrac12'))
edit(593,(r'\Gamma(z)/',r"\Gamma'(z)/"),(r'\text{re } \psi(-i/k)',r'\operatorname{Re}\psi(-\ii/k)'))




edit(596,(r'\left[ \frac{1}{\sin^4',r'\biggl[ \frac{1}{\sin^4'),(r'\delta_0 \right].\tag{138.17}',r'\delta_0 \biggr].\tag{138.17}'),(r'+ 4(ka_c)^2',r'\\ &\quad {}+ 4(ka_c)^2'),(r'\[\frac{\dd \sigma}{\dd o} = |f(\theta)|^2 =',r'\[\begin{aligned}\frac{\dd \sigma}{\dd o} = |f(\theta)|^2 &='),(r'\biggr].\tag{138.17}',r'\biggr].\end{aligned}\tag{138.17}'))

edit(521,('positive direction of the $x$','positive direction of the $z$'))
edit(522,('axially $s_y$ ametric','axially symmetric'))
pages[522]=movenote(pages[522],r'\dd o$.','It is supposed')
line(39,lambda s:re.sub(r'(?<![a-z])i(?![a-z])|(?<=\{)i(?=r)',r'\\ii ',s))
line(47,lambda s:s.replace('2ik',r'2\ii k'))
edit(523,(r'\sqrt{(2m|E_n|)/\hbar}',r'\sqrt{2m|E_n|}/\hbar'))
line(66,lambda s:s.replace('2ik',r'2\ii k').replace(r'e^{2i\vartheta_l}',r'\e^{2\ii\delta_l}'))
edit(524,(r'-i\rho',r'-\ii\rho'))
edit(525,(r'-i = \exp',r'-\ii = \exp'))
line(82,r'\[Q_m(\rho) \approx \ii^m \sqrt{2/(\pi k\rho)} \sin[k\rho - \tfrac12\pi(m - \tfrac12) + \delta_m],\]')
line(86,r'\[f(\phi)=\frac{1}{\ii\sqrt{2\pi k}}\sum_{m=-\infty}^{\infty}(\e^{2\ii\delta_m}-1)\e^{\ii m\phi}.\tag{2}\]')
line(88,lambda s:s.replace(r'-\infty}^{2\pi}',r'-\infty}^{\infty}'))
line(90,r'\[\operatorname{Im} f(0)=\sqrt{h/(8\pi)}\,\sigma,\tag{3}\]')
for j in [98,100]:line(j,lambda s:s.replace(r'+ \frac{1}{2}\pi',r'+ \tfrac14\pi'))
line(104,r'\[\delta_l=-\int_{r_0}^{\infty}\frac{mU(r)\,\dd r}{\hbar^2\sqrt{k^2-(l+\tfrac12)^2/r^2}}\tag{124.1}\]')
line(106,r'\[\delta_l\sim mU(r_0)r_0/(k\hbar^2).\tag{124.2}\]')
line(109,lambda s:s.replace('$l/r^n','$1/r^n'))
edit(527,('formulat','formula'),(r'-2i\delta_l',r'-2\ii\delta_0'),('r_c,','r_0,'))
pages[527]=movenote(pages[527],'we notice that the formula','This formula is the expansion')
for j in (125,133):line(j,lambda s:s.replace('e^{2il',r'\e^{2\ii ').replace('2ik',r'2\ii k'))
line(139,lambda s:s.replace(r'\approx',r"\approx \e^{\ii kr\mathbf n\cdot\mathbf n'}+"))
line(175,lambda s:s.replace(r'\tau','r'))
for j in range(528,532):
 page(j,lambda s:re.sub(r'\\text\{im *\}',r'\\operatorname{Im}',s.replace(r'\pi i',r'\pi \ii').replace('2ik',r'2\ii k').replace('{ik}',r'{\ii k}').replace(' - ik)',r' - \ii k)').replace(r'e^{2i\delta_l}',r'\e^{2\ii\delta_l}')))
for j in (147,154,157,167,168,171,177):
 line(j,lambda s:re.sub(r'(?<!tilde\{)S(?![-c])',r'\\hat S',s).replace('ikf',r'ik\hat f'))
edit(529,(r"\[S = 1",r"\[\hat S = 1"),('and $f$ is the integral',r'and $\hat f$ is the integral'),(r'\[fF',r'\[\hat f F'),('f-f^+ = 2\\ii kff^+',r'\hat f-\hat f^+ = 2\ii k\hat f\hat f^+'),(r'\ii kf\tag',r'\ii k\hat f\tag'))
edit(532,(r'ik \cdot r',r'\ii\mathbf k \cdot\mathbf r'),('k = p/',r'\mathbf k = \mathbf p/'),(r'i(k \cdot r'+"'" +r' + k \cdot R)',r"\ii(\mathbf k\cdot\mathbf r'+kR)"))
line(225,lambda s:s.split('At large')[0].replace('R_0',r'\mathbf R_0').replace("n'$",r"\mathbf n'$").replace("r'$",r"\mathbf r'$").replace('$R =',r'$\mathbf R =')+'At large'+s.split('At large')[1])
line(226,r"\[R=|\mathbf R_0-\mathbf r'|\approx R_0-\mathbf r'\cdot\mathbf n'.\]")
edit(533,('R_*','R_0'),("i(k-k')",r"\ii(\mathbf k-\mathbf k')"),("k' = kn'",r"\mathbf k'=k\mathbf n'"),(r'-iq\cdot',r'-\ii\mathbf q\cdot'),('element do:',r'element $\dd o$:'))
line(258,r"\[\psi_{\mathbf p'}=\e^{(\ii/\hbar)\mathbf p'\cdot\mathbf r}.\tag{126.10}\]")
line(260,r"\[\psi_{\mathbf p}=\sqrt{m/p}\,\e^{(\ii/\hbar)\mathbf p\cdot\mathbf r}.\tag{126.11}\]")
line(264,r"\[\dd\sigma=\frac{mp}{4\pi^2\hbar^4}\left|\int\psi_{\mathbf p'}^*U\psi_{\mathbf p}\,\dd V\right|^2\dd o'.\]")
edit(534,(r"{p', \mathbf{p}}",r"{\mathbf p',\mathbf p}"),(r"\dd \phi'",r"\dd o'"),(r'-iq_x r',r'-\ii\mathbf q\cdot\mathbf r'),(r"r, \phi, \phi'",r"r,\vartheta,\phi"),(r'polar angle by $\phi',r'polar angle by $\vartheta'))
line(273,r'\[\int_0^\infty\int_0^{2\pi}\int_0^\pi U(r)\e^{\ii qr\cos\vartheta}r^2\sin\vartheta\,\dd\vartheta\,\dd\phi\,\dd r=4\pi\int_0^\infty U(r)\frac{\sin qr}{q}r\,\dd r.\]')
edit(535,(r'-iq\cdot r',r'-\ii\mathbf q\cdot\mathbf r'))
edit(536,(r'\dd a',r'\dd o'),(r'\frac{2\pi}{\hbar^2}',r'\frac{2\pi}{k^2}'),('_{tr}',r'_{\mathrm{tr}}'))
edit(537,(r'\chi^*',r"\chi''"),(r'\chi^{(0)r}',r'\chi^{(0)\prime\prime}'),(r'\frac{4\pi}{\hbar^2}',r'\frac{4\pi}{k^2}'))
line(357,r'\[H_0^{(1)}(u)\approx\sqrt{\frac2{\pi u}}\,\e^{\ii(u-\pi/4)}\quad\text{as }u\to\infty,\]')
line(361,r'\[f(\phi)=-\frac{m}{\hbar^2\sqrt{2\pi k}}\,\e^{\ii\pi/4}\int U(\bm\rho)\e^{-\ii\mathbf q\cdot\bm\rho}\,\dd^2\rho,\]')
edit(538,('{am}',r'{\alpha m}'),('{mak',r'{m\alpha k'),('{ma}',r'{m\alpha}'),('$ma/',r'$m\alpha/'),('k^{-1}','k^{-2}'),(r'$\rho = (x',r'$\bm\rho = (x'),('1/2ik',r'1/2\ii k'),(r'e^{2il\theta}',r'\e^{2\ii\delta_l}'))
edit(539,(r'\frac{1}{k} \pi',r'\tfrac14\pi'),(r'/r^2] - k}',r'/r^2]} - k'))
edit(540,(r'\int_r^\infty',r'\int_{r_0}^\infty'),(r'-\int_0^\infty',r'\int_{-\infty}^\infty'),('i[2',r'\ii[2'),(r'}i(\dd',r'}\ii(\dd'))
edit(541,(r'\Delta\rho/p',r'\Delta p/p'),(r'$\Delta\rho$ is',r'$\Delta p$ is'),(r'Since $\Delta\rho',r'Since $\Delta p'),('/pmv',r'/\rho mv'),('mvv',r'm\rho v'))
edit(542,('{mx',r'{m\alpha '),(r'\[mxk',r'\[m\alpha k'),(r'\frac{4\pi}{\hbar^2}',r'\frac{4\pi}{k^2}'),("2\\delta_{l'}",r'2\delta_{l_0}'),(r'\frac{1}{2}\alpha l',r'\tfrac13\alpha l'),(r'\{i(-',r'\{\ii(-'))
edit(543,('x^{2/3}',r'\alpha^{2/3}'),('x^{1/3}',r'\alpha^{1/3}'),('$x <',r'$\alpha <'),('$x >',r'$\alpha >'),('/ik)',r'/\ii k)'),(r'\dd \theta.\]',r'\dd o.\]'),('that shown\nThis type','that shown.}\n\\fn{This type'),('is ||','is'))
pages[543]=movenote(pages[543],'The result for the cross-section is','This type of scattering is called')
edit(544,(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),(r'\text{re }',r'\operatorname{Re}'))
edit(545,(r'\text{ re }',r'\operatorname{Re}'),(r'\text{re }',r'\operatorname{Re}'),(r'e^{-\sigma}',r'\e^{-cr}'),(r'2i\hbar',r'2\ii k'),(r'e^{2i\delta',r'\e^{2\ii\delta'))
line(526,r'\[\beta=-\frac{1}{A_0\hbar}\sqrt{\frac{m}{2|E_0|}}.\]')
edit(548,(r'(-1)^{\frac{A}{B}}',r'(-1)^l\frac{A}{B}'),(r'exp[i(',r'exp[\ii('),(r'exp[-i(',r'exp[-\ii('))
edit(549,('_{sc}',r'_{\mathrm{sc}}'))
edit(550,(r'\sqrt{(-2mE)/\hbar}',r'\sqrt{-2mE}/\hbar'),(r'\text{re}',r'\operatorname{Re}'),('$ik$',r'$\ii k$'),('[ik(',r'[\ii k('),('2iB',r'2\ii B'),(r'\pi i',r'\pi \ii'))
edit(551,("E_n - E'}","E_n - E}"),(r'\text{im}',r'\operatorname{Im}'),(r'i \text{ im}',r'\ii\operatorname{Im}'),('while the remain-','while the'))
edit(552,(r'\origpage{535}%',r'\origpage{535}%'+ '\nremaining integral from 0 to $\\infty$ must be taken as a principal value. The result is'),(r'\text{re }',r'\operatorname{Re}'),(r'\text{im }',r'\operatorname{Im}'),(r'\frac{1}{\pi} \int',r'\frac{1}{\pi} P\!\int'),(r'-\mathbf{q}^2','-q^2'))
edit(554,(r'large $\mathbf{r}$','large $r$'),(r'\mathbf{q}\mathbf{n}',r'q\mathbf{n}'),(r'\mathbf{q}\mathbf{r}','qr'),(r'\pi i',r'\pi \ii'),('{im}',r'{\ii m}'),('e^{-r im q}',r'\e^{-r\operatorname{Im} q}'))
edit(555,(r'\int_{-\infty}^{\mathbf{r}}',r'\int_{-\infty}^z'))
edit(556,(r'\hbar\nu',r'\hbar v'),(r'(\rho)',r'(\bm\rho)'),(r'$\rho$ being',r'$\bm\rho$ being'),(r'\cdot\rho',r'\cdot\bm\rho'),(r'\pi i',r'\pi \ii'),('2ik',r'2\ii k'))
edit(557,(r'\mathbf{q}\cdot x','qx'),(r'\frac{1}{i}',r'\frac{1}{\ii}'),(r'\pi i',r'\pi\ii'),(r'\cdot\rho',r'\cdot\bm\rho'),(r'\mathbf{z}','z'),(r'\operatorname{re}',r'\operatorname{Re}'),('x^2 + l^2','z^2 + l^2'),(r'\dd x,\]',r'\dd z,\]'))
edit(558,(r'\theta l} \cos \phi',r'\theta l\cos\phi}'),(r'\dd \phi \, \dd l',r'\dd \phi\, l\,\dd l'),(r'iq \cdot \rho',r'\ii\mathbf q\cdot\bm\rho'),(r'where $q$ and $\rho$',r'where $\mathbf q$ and $\bm\rho$'),('-ik ',r'-\ii k '),(r'2h\delta',r'2\hbar\delta'),('{h^2',r'{\hbar^2'))
pages[558]=movenote(pages[558],r'when $\rho = l/k$.','The quasi-classical function')
edit(559,(r'\operatorname{im}',r'\operatorname{Im}'),('part im $S$',r'part $\operatorname{Im} S$'))
line(787,r'''\[\begin{aligned}f(0)&=-\frac{\ii k}{2\pi}\int_0^a\left[\exp\left(\frac{2\ii U_0}{\hbar v}\sqrt{a^2-\rho^2}\right)-1\right]\cdot2\pi\rho\,\dd\rho\\
&=-\ii ka^2\int_0^1(\e^{2\ii\nu x}-1)x\,\dd x\\
&=\tfrac12 ka^2\left[\ii-\frac{\e^{2\ii\nu}}{\nu}-\frac{\ii}{2\nu^2}(\e^{2\ii\nu}-1)\right],\end{aligned}\]''')
line(789,lambda s:s.replace('v',r'\nu'))
edit(560,('$v = U_0',r'$\nu = U_0'),('$v \\',r'$\nu '+chr(92)),('a^2 v^2',r'a^2 \nu^2'),(r'\sqrt{\pi U_0}',r'\sqrt{\pi}U_0'),('ia\\sqrt',r'\ii a\sqrt'))
for j in (800,802,804):line(j,lambda s:s.replace(r'\int_0^{\infty}',r'\int_0^{\nu\sqrt{\pi}}',1).replace(' i k',r' \ii k').replace('-iu',r'-\ii u'))
edit(561,(r'U_{\sigma a}/\hbar \nu',r'U_0 a/\hbar v'),(r'\sqrt{\pi e C}',r'\sqrt{\pi}\e^C'),(r'[\Phi \phi/2\pi] \frac{\partial^2 \pi}{\partial z^2}',r'[\Phi\phi/2\pi]_{\phi=0}^{2\pi}'),(r'ie\Phi\phi/2\pi kc',r'\ii e\Phi\phi/2\pi\hbar c'))
line(824,r'\[\left.\begin{aligned}\psi&=\e^{\ii kz}F(x),\qquad F(x)=\exp(-\ii e\Phi/2\hbar c),&& x>0,\\ &\phantom{=\e^{\ii kz}F(x),\qquad F(x)}=\exp(\ii e\Phi/2\hbar c),&& x<0.\end{aligned}\right\}\tag{3}\]')
edit(562,(r'\frac{1}{i}',r'\frac{1}{\ii}'),(r'{ie\Phi',r'{\ii e\Phi'),('e^{-iqx}',r'\e^{-\ii qx}'))
edit(563,(r'\frac{d}',r'\frac{\dd}'),('r^{kl+1}','rk^{l+1}'),('2ik',r'2\ii k'),(r'e^{2i\delta_l}',r'\e^{2\ii\delta_l}'))
edit(564,(r'\hbar^3/me^3',r'\hbar^2/me^2'),('R_1','R_l'),('f_1','f_l'),('g_1','g_l'),(r'\delta_1',r'\delta_l'),('ik$',r'\ii k$'),('- ik)',r'- \ii k)'))
edit(566,(r'\sqrt{(2mU_0)/\hbar}',r'\sqrt{2mU_0}/\hbar'),(r'$1/\pi$',r'$\tfrac12\pi$'),(r'$i\kappa',r'$\ii\kappa'))
line(939,r"\[\chi''-\gamma^2\chi/r^n=0,\qquad\gamma=\sqrt{2m\alpha}/\hbar.\]")
line(945,r'\[\chi=\sqrt r\, H_{1/(n-2)}^{(1)}\bigl(2\ii\gamma r^{-(n-2)/2}/(n-2)\bigr).\]')
line(947,r'\[H_p^{(1)}(z)=\ii[\e^{-\ii p\pi}J_p(z)-J_{-p}(z)]/\sin p\pi,\]')
line(958,r'\[f_l=-\frac{\sqrt{\pi}m\beta}{2\hbar^2}\frac{\Gamma(\tfrac12 n-\tfrac12)\Gamma(l-\tfrac12 n+\tfrac32)}{\Gamma(\tfrac12 n)\Gamma(\tfrac12 n+\tfrac12+l)}k^{n-3}.\tag{3}\]')
edit(567,(r'\dd x} \left( 1',r'\dd x} - \left( 1'),('$ix$',r'$\ii x$'),(r'\Gamma[r-3]/(n-2)',r'\Gamma[(n-3)/(n-2)]'),('{h^2}',r'{\hbar^2}'),(r'\frac{\log \text{constant}}{q}',r'\log\frac{\text{constant}}{q}'),('h^{n-3}','k^{n-3}'),(r'\sqrt{(2mU_0)/h}',r'\sqrt{2mU_0}/\hbar'))
edit(568,(r'\frac{B^2}',r'\frac{2B}'),(r'2a^3\kappa^3',r'2a^3\kappa^2'),(r"ik'' \cdot r - r'",r"\ii\mathbf k''\cdot(\mathbf r-\mathbf r')"),(r"ik' \cdot",r"\ii\mathbf k \cdot"),("r - r'",r"\mathbf r - \mathbf r'"),("U_{-k''} U_{k''}",r"U_{-\mathbf k''} U_{\mathbf k''}"))
for j in [982,986]:
 pass
pages[568]=pages[568].replace("U(r) U(r')",r"U(\mathbf r) U(\mathbf r')",2)
line(1001,r'\[\psi\approx[1+f\sqrt{2k/\pi}\log(2\ii/\gamma k)]-f\sqrt{2k/\pi}\log \rho.\tag{2}\]')
edit(569,(r'\e^{i\rho}',r'\e^{\ii k\rho}'),(r'\ii kx',r'\ii kz'),('iH_0',r'\ii H_0'),('2i/',r'2\ii/'))
edit(570,(r'\sqrt{(2m|\epsilon|)/\hbar}',r'\sqrt{2m|\epsilon|}/\hbar'))
line(1048,r'\[\begin{aligned}f&\approx\frac{1}{2\ii k}(\e^{2\ii\delta_0}-1)\\')
line(1049,r'&=\frac1{k(\cot\delta_0-\ii)},\end{aligned}\]')
edit(571,(' ik',r' \ii k'),(r'\sqrt{(-2mE)/\hbar}',r'\sqrt{-2mE}/\hbar'))
edit(572,(' ik}',r' \ii k}'),(r'\hbar^2(1+r_0\kappa)',r'\hbar^2'))
edit(573,(r'\sqrt{(2\kappa)e^{-\kappa r}}',r'\sqrt{2\kappa}\e^{-\kappa r}'),(r'\sqrt{(4\pi)r}',r'\sqrt{4\pi}\,r'),(' ik}',r' \ii k}'),(r'|\epsilon|/b',r'|\epsilon|^l/b'))
pages[573]=movenote(pages[573],r'(with angular momentum $l$),',r'For $\epsilon < 0$')
edit(574,(r'i \cdot \frac{1}{2}\Gamma',r'\ii\cdot\tfrac12\Gamma'),('^{1+1/2}','^{l+1/2}'),(r'\epsilon^{-1/2}r',r'\e^{-2\kappa r}'))
edit(575,(r'\chi_i',r'\chi_l'),(r'\delta_i',r'\delta_l'),(r'\pi\pi',r'n\pi'),(r'\hbar^2 h^2',r'k\hbar^2'),(r'\sqrt{(2m|E_1|)/\hbar}',r'\sqrt{2m|E_1|}/\hbar'))
line(1153,r"\[\int_0^a\chi^2\,\dd r=\frac1{2k}\left[\chi'\frac{\partial\chi}{\partial k}-\chi\left(\frac{\partial\chi}{\partial k}\right)'\right]_{r=a}\]")
edit(576,(r'\int_0^a x^2',r'\int_0^a \chi^2'),(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'))
line(1174,r'\[\e^{-(\ii/\hbar)Et}=\e^{-(\ii/\hbar)E_0t}\e^{-(\Gamma/\hbar)t/2}.\]')
line(1178,r'\[\exp[\ii r\sqrt{2m(E_0-\tfrac12\ii\Gamma)}/\hbar],\]')
edit(577,(r'V_n|',r'V_{n\nu}|'),('-2 i m',r'-2\operatorname{Im}'),('t/2}$.','t}$.'))
pages[577]=movenote(pages[577],r'(\Gamma/\hbar)t}$.','We may note that this')
edit(578,(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),(r')b_l e^{\ii kr}',r')b_l^* e^{\ii kr}'),(r'\delta_l,(0)',r'\delta_l^{(0)}'))
edit(579,('distinguishing probability','disintegration probability'),(r'\delta_l(^{(0)})',r'\delta_l^{(0)}'),(r'\quad (1.54.12)',r'\tag{134.12}'),(r'2i\tan',r'2\ii\tan'),(r'i\tan',r'i\tan'))
edit(580,(r'\delta_0(0)',r'\delta_0^{(0)}'))
for j in range(577,581):
 page(j,lambda s:s.replace(r'e^{2i\delta',r'\e^{2\ii\delta').replace(r'i\Gamma',r'\ii\Gamma').replace(r'i\gamma',r'\ii\gamma').replace(r'\i\ii',r'\ii'))
line(1248,r'\[f=-\alpha-\frac{\hbar\gamma}{\sqrt{2m}(E-\epsilon_0+\ii\gamma\sqrt E)}\tag{134.17}\]')
edit(581,(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),(r'\sqrt{(2m)\epsilon_0/\hbar\gamma}',r'\sqrt{2m}\epsilon_0/(\hbar\gamma)'),('{ik -',r'{\ii k -'))
edit(582,(r'\frac{1}{2}k^2\xi',r'\tfrac14 k^2\xi'),(r'\frac{1}{2}k^2\eta',r'\tfrac14 k^2\eta'),('$x$','$z$'),('kx}','kz}'),('< x <','< z <'))
edit(583,('^{1/k}',r'^{\ii/k}'),('^{-1/k}',r'^{-\ii/k}'),(r'\log(k\eta)} \frac',r'\log(k\eta)} - \frac'),(r'\log \sin \theta / 2',r'\log\sin(\theta/2)'))
pages[583]=movenote(pages[583],'term in the amplitude.','The origin of this')
edit(584,('^2$ do the formula',r'^2\,\dd o$ the formula'),(r'\text{im }',r'\operatorname{Im}'))
edit(585,(r'\theta_l}',r'\delta_l}'),(r'R_{kl}(\mathbf{r})','R_{kl}(r)'),(r'\psi_{\mathbf{k}}^{(+)} *',r"\psi_{\mathbf{k}'}^{(+)*}"),(r"i(\theta_l/kk' - \theta_l/k')",r"\ii[\delta_l(k)-\delta_l(k')]"),("R_{kl}(r) R_{kl}(r)","R_{kl}(r) R_{k'l}(r)"),("R_{kl} R_{kl}","R_{kl} R_{k'l}"))
edit(586,(r"\psi_{k'}^{(+)*} \psi_{k'}",r"\psi_{\mathbf k'}^{(+)*} \psi_{\mathbf k}"),(r'\psi_k^',r'\psi_{\mathbf k}^'),(r'\psi_{-k}',r'\psi_{-\mathbf k}'),('e^{-ikl}',r'\e^{-\ii\delta_l}'),('kx =','kz ='),('k(r - x)','k(r - z)'),(r'ik \cdot r',r'\ii\mathbf k\cdot\mathbf r'),(r'k \cdot r',r'\mathbf k\cdot\mathbf r'),('replace $k$ by $-k$',r'replace $\mathbf k$ by $-\mathbf k$'))
for j in range(581,587):
 page(j,lambda s:re.sub(r'(?<![a-zA-Z\\])i(?=/k|k\b|k\\eta|\\gamma|\\Gamma)',r'\\ii ',s))
line(1366,r"\[\psi_i=\psi_{\mathbf k}^{(+)},\qquad\psi_f=\psi_{\mathbf k'}^{(-)}\tag{136.13}\]")
edit(587,(r'\psi_k',r'\psi_{\mathbf k}'),(r'\psi_t',r'\psi_i'),(r'\hbar k',r'\hbar\mathbf k'),(r'ik \cdot r',r'\ii\mathbf k\cdot\mathbf r'),(r'\pi/k \sinh(\pi/k)',r'\frac{\pi}{k\sinh(\pi/k)}'),(r'\mathcal{V}',r'\hat V'))
edit(588,(r'V_{\mathbf{k},',r"V_{\mathbf{k}',"),(r'-\ii \mathbf{k}\cdot',r"-\ii \mathbf{k}'\cdot"),(r'U_{\mathbf{k},\mathbf{k}_n}',r'U_{\mathbf{k}_n,\mathbf{k}}'),(r'\psi_{\mathbf{k}}^{(+)}$ as the final',r"\psi_{\mathbf{k}'}^{(-)}$ as the final"),(r'\mathcal{V}',r'\hat V'))
for j in [1426,1427]:
 line(j,lambda s:s.replace(r'\frac{1}{2}',r'\tfrac14').replace(r'\dd \sigma_a + 3',r'\dd \sigma_s + 3').replace(r'- \dd \sigma_a)',r'- \dd \sigma_s)').replace(r'_1 \bar{s}',r'_1\cdot\bar{s}').replace(r'\bar{s}',r'\bar{\mathbf s}'))
edit(591,(r'd\vartheta',r'\dd\vartheta'),(r'\bar{s}',r'\bar{\mathbf s}'))
edit(592,(r'\text{coul}',r'\mathrm{Coul}'),(r'\operatorname{im}',r'\operatorname{Im}'),(r'Ae^',r'A\e^'))
for j in (587,592):
 page(j,lambda s:re.sub(r'(?<![a-zA-Z\\])i/k',r'\\ii/k',s))
edit(593,(r'\delta_0, \text{coul}',r'\delta_{0,\mathrm{Coul}}'))
edit(594,('n^2 + k^2','n^2 + k^{-2}'),('1.2/k^3','1.2/k^2'))
a,b=pages[594].split(' To calculate the function')
pages[594]=a.rstrip().replace('function $h(x)$.',r'function $h(x)$.\fn{To calculate the function'+b.rstrip()+'}')+'\n'
edit(595,(r'2\hbar^3/msp^2',r'2\hbar^2/m_p e^2'),(r'\delta_l,\text{Coul}',r'\delta_{l,\mathrm{Coul}}'),(r'\delta_0,\text{Coul}',r'\delta_{0,\mathrm{Coul}}'),(r'2ik',r'2\ii k'),(r'e^{2i',r'\e^{2\ii '),(r'\frac{2i}',r'\frac{2\ii}'))
pages[595]=pages[595].replace(r'\delta_{l,\mathrm{Coul}}-\delta_l',r'\delta_{l,\mathrm{Coul}}+\delta_l')
pages[595]=re.sub(r'(?m)^.*\\tag\{138\.16\}.*$',lambda m:m[0].replace(r'\delta_l',r'\delta_0'),pages[595])
edit(596,(r'U_{\mathbf{p},\mathbf{p}}',r"U_{\mathbf{p}',\mathbf{p}}"))
edit(597,(r'\phi_q',r'\phi_{\mathbf q}'),(r'\rho_q',r'\rho_{\mathbf q}'),(r'\delta(r)',r'\delta(\mathbf r)'),(r'e^{-iq \cdot r}',r'e^{-\ii\mathbf q\cdot\mathbf r}'),('ndV',r'n\,\dd V'),('The first%','The first-%'))
edit(598,(r'\int rn(r)',r'\int\mathbf r n(r)'),('e^{-iqa_0}',r'\e^{-\ii\mathbf q\cdot\mathbf r}'),(r'\sin^{4\frac{1}{2}}\vartheta',r'\sin^4(\vartheta/2)'),('_{tr}',r'_{\mathrm{tr}}'),(r'\times x \sin',r'\times\sin'),(r'd\vartheta',r'\dd\vartheta'))
edit(600,(r'\frac{1}{2}q^2',r'\tfrac14 q^2'),(r'd\vartheta',r'\dd\vartheta'),('_{ur}',r'_{\mathrm{tr}}'),('operator $f$',r'operator $\hat f$'))
edit(601,(r'\[f = \hat{a} + b',r'\[\hat f = \hat a + \hat b'),(r'and $b$',r'and $\hat b$'),(r'\hat{l} \cdot \hat{s}',r'\hat{\mathbf l}\cdot\hat{\mathbf s}'),(r'\frac{1}{2}b_l',r'\tfrac12 l b_l'),(r'\theta_l',r'\delta_l'),('2ik',r'2\ii k'),(r'i\nu \cdot \hat{s}',r'\ii\bm\nu\cdot\hat{\mathbf s}'),(r'$\nu$ a unit',r'$\bm\nu$ a unit'),('operator $f$',r'operator $\hat f$'))
line(1701,r'''\[\left.\begin{aligned}
A&=\frac1{2\ii k}\sum_{l=0}^\infty[(l+1)(\e^{2\ii\delta_l^+}-1)+l(\e^{2\ii\delta_l^-}-1)]P_l(\cos\theta),\\
B&=\frac1{2k}\sum_{l=1}^\infty(\e^{2\ii\delta_l^+}-\e^{2\ii\delta_l^-})P_l^1(\cos\theta).
\end{aligned}\right\}\tag{140.5}\]''')
line(1708,lambda s:s.split('calculated as')[0]+r'calculated as $\tfrac13\bm\nu^2\mathbf s^2=\tfrac13s(s+1)=\tfrac14$. The result is')
line(1710,lambda s:s.replace(r'\hat',r'\bar'))
line(1718,r"\[\mathbf P'=2\,\overline{(f^+\hat{\mathbf s}f)_{\sigma\sigma}}/\overline{(f^+f)_{\sigma\sigma}}.\tag{140.9}\]")
for j in (602,603):
 page(j,lambda s:s.replace(r'\mathbf{v}',r'\bm\nu').replace(r'\operatorname{re}',r'\operatorname{Re}').replace(r'\text{re}',r'\operatorname{Re}'))
edit(604,(r'\mathbf{k} \times \mathbf{k}',r'\mathbf{n} \times \mathbf{n}'),('$n$. $n$',r'$n\cdot n$'))
line(1761,lambda s:s.replace(r'\frac{1}{2}',r'\tfrac14',1).replace(r'\frac{1}{2}',r'\tfrac34',1).replace(r'\frac{1}{2}',r'\tfrac14'))
for j in (1743,1744,1745,1747,1750,1756,1757,1761):
 a=raw.splitlines()[j-1]
 b=next(b for b in pages[605].splitlines() if b.startswith(a[:42]))
 b0=b
 if j==1757:b=b.replace('P',r'\mathbf P')
 b1=b.replace(r'\hat{s}^2',r'\hat S^2').replace(r'\hat{s}',r'\hat{\mathbf s}')
 for t in ['lambda','mu','nu']:b1=b1.replace(chr(92)+t,r'\bm'+chr(92)+t)
 b1=re.sub(r'(?<![A-Za-z\\])n\b',r'\\mathbf n',b1)
 b1=b1.replace('s_1',r'\mathbf s_1').replace('s_2',r'\mathbf s_2')
 edit(605,(b0,b1))
edit(606,(r'\dd (','d('))
edit(607,('A(l, E) B(l, E),','A(l, E)/B(l, E),'))
edit(608,(r"\right] - \frac{2m}",r"\right]' - \frac{2m}"))
edit(609,('i/k',r'\ii/k'))
edit(610,(r'\alpha(E - E_0)','a(E - E_0)'),(r'i\eta',r'\ii\eta'))
for j in (605,606,607,608,609,610):
 page(j,lambda s:re.sub(r'\\(?:text|operatorname)\{ *(im|re) *\}',lambda m:r'\operatorname{'+m[1].title()+'}',s))
edit(611,('2ik',r'2\ii k'),(r'\pi i',r'\pi\ii'),('closed at infinity:',r'''closed at infinity:
\[\input{figures/regge-contour}\]'''))
for j in (549,552,596):
 page(j,lambda s:s.replace(r'\Delta',r'\nabla^2 '))
for j in pages:
 page(j,lambda s:re.sub(r'(?<![a-zA-Z\\])e\^\{(?=[+-]?(?:\d*\\(?:pi|ii|kappa|lambda|Gamma)|r|cr|q\^|2k\^|C\b))',r'\\e^{',s))
save()
