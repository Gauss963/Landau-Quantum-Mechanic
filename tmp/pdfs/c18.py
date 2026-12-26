from base import *

line(661,r'''\[\begin{aligned}
I={}&\biggl[-\frac12\frac{\partial}{\partial\lambda}
  \int_0^\infty\!\int_0^\infty\!\int_0^{2\pi}
  \exp\Bigl(-\tfrac12\ii q(\xi-\eta)\cos\gamma
    +\ii q\sqrt{\xi\eta}\sin\gamma\cos\phi\\
&\quad-\tfrac12\lambda(\xi+\eta)-\tfrac12\ii\kappa(\xi-\eta)\Bigr)
  F(\ii/\kappa,1,\ii\kappa\xi)\,\dd\phi\,\dd\xi\,\dd\eta\biggr]_{\lambda=1},
\end{aligned}\]''')
splitmath(665,r'\times')
edit(650,(r'2^3 k',r'2^8 k'),(r'2^8 k'+"'"+r' \kappa [q^2 + \frac{1}{2}',r'2^{10} k'+"'"+r' \kappa [q^2 + \frac{1}{3}'),(r'\e^{-i2/\kappa \tan - i',r'\e^{-(2/\kappa)\tan^{-1}'),(r'e^{-2\pi',r'\e^{-2\pi'),(r'$\kappa = 0$',r'$n = 0$'))
line(731,lambda s:s.replace('in the form $','in the form\n\\[').replace('$. Adding','.\\]\nAdding'))

line(34,r'\[\sqrt{\sigma_0}-\sqrt{\sigma_0-\sigma_r^{(l)}}\le\sqrt{\sigma_e^{(l)}}\le\sqrt{\sigma_0}+\sqrt{\sigma_0-\sigma_r^{(l)}},\tag{142.9}\]')
edit(614,('S_i','S_l'),('f_i','f_l'),(r'\sigma_i',r'\sigma_t'))
edit(615,(r'(V/N)^{\frac{1}{2}}','(V/N)^{1/3}'))
edit(616,('U_{en}',r'U_{\mathrm{eff}}'),('U_{eff}',r'U_{\mathrm{eff}}'),(r'\sqrt{(2mE)/\hbar}',r'\sqrt{2mE}/\hbar'),(r'E \gg \overline{U_{\mathrm{eff}}}',r'E \gg |\overline{U_{\mathrm{eff}}}|'))
edit(617,(r'e^{-N\sigma_l/V}',r'\e^{-N\sigma_t z/V}'),(r'$\sigma_l$ is the total',r'$\sigma_t$ is the total'),('h^2 a v/m',r'\hbar^2\alpha\nu/m'),('and $v$ the number',r'and $\nu$ the number'),(' L_0(',r' lJ_0('))
edit(618,('(ia/',r'(\ii a/'),(r'e^{2i\delta_l}',r'\e^{2\ii\delta_l}'))
def ops(s):
 s=re.sub(r'\\(?:text|operatorname)\{ *(im|re) *\}',lambda m:r'\operatorname{'+m[1].title()+'}',s)
 return re.sub(r'(?<![a-zA-Z\\])i(?=k\b|kf_|k\\|\\Gamma|\\gamma|\\eta)',r'\\ii ',s)
for j in range(612,618):page(j,ops)
exec((root/'blocks.py').read_text())
edit(618,(r'2ika',r'2\ii k\alpha'),('k^{4l-1}','k^{2l-1}'),('_r(l)','_r^{(l)}'),('_e(l)','_e^{(l)}'))
edit(619,(r'\Delta\psi',r'\nabla^2\psi'))
edit(620,(r'\sqrt{kr^l}',r'\sqrt{k}\,r^l'),('a^2 l / k','a^{2l}/k'),(r'\psi_k',r'\psi_{\mathbf k}'))
pages[620]=movenote(pages[620],r'angular momentum $l$.','The same is true')
line(166,r'\[\psi_f=f_{fi}(\theta)\sqrt{\frac{m_f}{m_i}}\,\frac{\e^{\ii k_f r}}r,\tag{144.3}\]')
edit(621,(r'where $k_f$',r'where $\mathbf k_f$'),(r'\frac{\partial f}{\partial t}',r'\frac{p_f}{p_i}'),(r'operators $f_{ii}$, $f_{fi}$',r'operators $\hat f_{ii}$, $\hat f_{fi}$'),(r'2i\sqrt{(k_i k_f)} f_{fi}',r'2\ii\sqrt{k_i k_f}\hat f_{fi}'))
for j in [179,181,182,183]:
 line(j,lambda s:s.replace('f_{',r'\hat f_{').replace('2i ',r'2\ii '))
block(623,191,192,r'''\[\left.\begin{aligned}
\sigma_{ii}&=\frac{\pi}{k_i^2}\sum_{l=0}^\infty(2l+1)|1-S_{ii}^{(l)}|^2,\\
\sigma_{fi}&=\frac{\pi}{k_i^2}\sum_{l=0}^\infty(2l+1)|S_{fi}^{(l)}|^2.
\end{aligned}\right\}\tag{144.10}\]''')
line(206,r'\[\frac{\dd\sigma_{fi}}{p_f^2\,\dd o_f}=\frac{\dd\sigma_{i^*f^*}}{p_i^2\,\dd o_{i^*}}.\tag{144.13}\]')
edit(623,('i,f^*','i^*f^*'))
for j in range(618,624):page(j,ops)
edit(624,('f_{ii} = f_{if}^*','f_{fi} = f_{if}^*'))
line(239,r'\[f_{ab}^{(l)}=\frac1{2\ii k_a}(\e^{2\ii\delta_a}-1)\delta_{ab}-\frac1{2\sqrt{k_a k_b}}\e^{\ii(\delta_a+\delta_b)}\frac{\Gamma M_{ab}}{E-E_0+\tfrac12\ii\Gamma}\tag{145.1}\]')
edit(625,('index $l$) to','index $l$ to'))
pages[625]=movenote(pages[625],'state in question.','We shall at first ignore')
edit(626,(r'\delta_i^{(0)}',r'\delta_l^{(0)}'),(r'\frac{1}{2}\Gamma^2',r'\tfrac14\Gamma^2'))
edit(627,(r'M^{(a)}',r'M^{(\alpha)}'),(r'\sqrt{(\Gamma_a \Gamma_b)/\Gamma}',r'\sqrt{\Gamma_a \Gamma_b}/\Gamma'),(r'\frac{1}{2}\Gamma^2',r'\tfrac14\Gamma^2'),(r'e^{2i\delta_1(\theta)}',r'\e^{2\ii\delta_l^{(0)}}'),(r'\Sigma U_{1c}',r'\sum_c U_{1c}'))
for j in range(624,630):page(j,ops)
line(332,lambda s:s.replace('} S)',r'} \bar S)'))
line(334,lambda s:s.replace('|S-',r'|\bar S-'))
line(336,lambda s:s.replace('|S|',r'|\bar S|'))
edit(631,(r'e^{2i\delta^{(*)}}',r'\e^{2\ii\delta^{(0)}}'))
edit(632,(r'\[S = e^{2i',r'\[\bar S = \e^{2\ii'),(r'\delta(^0)',r'\delta^{(0)}'),('Let $p_0$',r'Let $\mathbf p_0$'),('quantity $S$',r'quantity $\bar S$'))
edit(633,(r'\mathbf{r}','r'),(r'\mathbf{p} \ll','p \\ll'),(r'\psi_{\mathbf{p}}^-$',r'\psi_{\mathbf{p}}^{(-)}$'))
line(382,r'\[\mathbf p_0=\mathbf p_1+\mathbf p_2,\qquad\mathbf p=\tfrac12(\mathbf p_2-\mathbf p_1)\]')
line(383,lambda s:s.replace(r'p_0 \times p = p_1 \times p_2',r'\mathbf p_0\times\mathbf p = \mathbf p_1\times\mathbf p_2'))
for j in (381,385):line(j,lambda s:re.sub(r'\$p(?=_[012]|\$)',r'$\\mathbf p',s))
for j in (386,387):line(j,lambda s:s.replace('p_1',r'p_\parallel'))
edit(634,(r'\sqrt{(m|\epsilon|)/\hbar}',r'\sqrt{m|\epsilon|}/\hbar'),(r'\sqrt{EdE}',r'\sqrt E\,\dd E'),(r'\frac{1}{2} p_0^2',r'\tfrac14 p_0^2'))
edit(635,('element do $',r'element $\dd o '),('f_{f_1}','f_{fi}'))
for j in range(630,636):page(j,ops)
edit(636,(r'\sqrt{(2mE_t)/\hbar}',r'\sqrt{2mE_t}/\hbar'),(r'\delta_t(E)',r'\delta_l(E)'),(r'4\pi l',r'4\pi\ii'),(r'iz(\theta)',r'\ii\alpha(\theta)'))
line(424,r'''\[\frac{\dd\sigma}{\dd o}=|f_t(\theta)|^2-\frac{k_t}{2\pi}A|f_t(\theta)|\sqrt{|E-E_t|}\times
\begin{cases}\sin(2\delta_0-\alpha),&E>E_t,\\
\cos(2\delta_0-\alpha),&E<E_t.\end{cases}\tag{147.9}\]''')
line(433,r'''\[\sigma=\sigma_t-2A\sqrt{|E-E_t|}\times
\begin{cases}\sin^2\delta_0&\text{for } E>E_t,\\
\sin\delta_0\cos\delta_0&\text{for }E<E_t.\end{cases}\tag{147.10}\]''')
line(456,lambda s:s.replace(']_{r_0}',"]'_{r_0}"))
edit(639,(r'\sqrt{[2m_b(E_t - E)]/\hbar}',r'\sqrt{2m_b(E_t - E)}/\hbar'),(r'-\kappa r',r'-\kappa_b r'))
edit(640,('0$!!','0$'),('iF_0',r'\ii F_0'),('$i$',r'$\ii$'),('= i ',r'= \ii '),(r'i\kappa',r'\ii\kappa'),(r'2}i$',r'2}\ii$'))
for a,k in [('and $r$.','In what follows'),(r'\S{}138), we have','To simplify the subsequent'),(r'with $\kappa \rightarrow 0$','The first term in')]:
 assert a in pages[640]
 pages[640]=movenote(pages[640],a,k)
edit(641,(r'\frac{1}{2}(\sqrt{91/3}',r'\tfrac14(\sqrt{91/3}'))
for j in range(636,642):page(j,lambda s:ops(s.replace(r'e^{2i',r'\e^{2\ii ').replace(r'e^{-2i',r'\e^{-2\ii ')))

edit(642,(r"\psi_p, \psi_p'",r"\psi_{\mathbf p}, \psi_{\mathbf p'}"))
edit(643,('prime to do.',r'prime to $\dd o$.'),('$p = p$',"$p' = p$"),('$m$th','$n$th'),('qdq',r'q\,\dd q'))
pages[643]=movenote(pages[643],r'prime to $\dd o$.','In this form,')
edit(645,(r'\text{ \dd o.}',r'\,\dd o.'),(r'\hbar q =',r'\hbar\mathbf q ='))
edit(646,(r'\epsilon/e^2',r'\epsilon/\epsilon^2'))
line(598,r'\[\dd \sigma_r=\left(\frac{2e^2}{mv^2}\right)^2\biggl\{\Bigl\langle\Bigl|\sum_a\e^{-iq \cdot r_a}\Bigr|^2\Bigr\rangle-\Bigl|\Bigl\langle\sum_a\e^{-iq \cdot r_a}\Bigr\rangle\Bigr|^2\biggr\}\frac{\dd o}{\vartheta^4}\tag{148.22}\]')
edit(647,(r'_{a=1}^{\infty}',r'_{a=1}^{Z}'),(r'iq \cdot (r_a - r_b)',r'\ii \mathbf q\cdot(\mathbf r_a-\mathbf r_b)'))
for j in range(642,650):page(j,lambda s:s.replace(r'iq \cdot r',r'\ii\mathbf q\cdot\mathbf r').replace('iqx_a',r'\ii qx_a').replace('vector $q$',r'vector $\mathbf q$').replace(r' d\vartheta',r' \dd\vartheta'))


edit(648,(r'\sum_{a,b} \e^{iq_a(r_a - r_b)}',r'\sum_{a\ne b}\e^{\ii\mathbf q\cdot(\mathbf r_a-\mathbf r_b)}'),('$x$-axis','$z$-axis'),(r'\problems\fn{We use atomic units in all the Problems.}',r'\problems\centerline{\small\itshape We use atomic units in all the Problems.}\smallskip'))
line(625,r'\[\e^{\ii\mathbf q\cdot\mathbf r}=\e^{\ii qz}=\e^{\frac12\ii q(\xi-\eta)}.\]')
line(630,r'\[\psi_{000}=\pi^{-1/2}\e^{-(\xi+\eta)/2}\]')
line(632,r'\[\psi_{n_1,n_2,0}=\frac1{\sqrt{\pi}\,n^2}\e^{-(\xi+\eta)/2n}F(-n_1,1,\xi/n)F(-n_2,1,\eta/n)\]')
edit(649,(r'i \pi \epsilon \cdot r',r'\ii\mathbf q\cdot\mathbf r'),(r'i q(\xi - n)',r'\ii q(\xi - \eta)'),(r']^{n-3}} [(n_1',r']^{n+3}} [(n_1'),('2^{1-1}','2^{11}'),(r'{v^2} n^2 \left[ \frac{1}{2}',r'{v^2} n^7 \left[ \frac{1}{3}'),('9/4)^3','9/4)^5'),('E_s','E_2'),('3! 0','3^{10}'),(r'by $\kappa$',r'by $\bm\kappa$'),(r'$\psi(\vec{r})$.',r'$\psi_{\bm\kappa}^{(-)}$'),(' = e^{-r}',r' = \e^{-r}'))
edit(650,(r'$\psi(\vec{r})$',r'$\psi_{\bm\kappa}^{(-)}$'),(r'\pi/2\pi',r'\bm\kappa/2\pi'),(r'\langle \kappa',r'\langle \bm\kappa'),(r'-iq\cdot r',r'-\ii\mathbf q\cdot\mathbf r'),(r'\psi_\kappa^{(-)} *',r'\psi_{\bm\kappa}^{(-)*}'),(r'e^{-\bm\kappa/2\pi}',r'\e^{-\pi/2\kappa}'),('1-i/',r'1-\ii/'),(r'- i\kappa \cdot r',r'-\ii\bm\kappa\cdot\mathbf r'),(r'+ \kappa \cdot r',r'+\bm\kappa\cdot\mathbf r'),(r'$\kappa$',r'$\bm\kappa$'),(r'$(q, \kappa)',r'$(\mathbf q, \bm\kappa)'),('and $q$. The integration',r'and $\mathbf q$. The integration'),('F(i/',r'F(\ii/'),(' i(',r' \ii('),('[i(',r'[\ii('),(r'{i(',r'{\ii('),(r' i\kappa',r' \ii\kappa'),('k^3','k^2'))
edit(651,(r'Nd\kappa',r'N\dd\kappa'),(r'\delta \gg',r'\vartheta \gg'),(r'iq_a \cdot r_a',r'\ii\mathbf q\cdot\mathbf r_a'),(r'derivative $f$',r'derivative $\dot f$'),('(f)_',r'(\dot f)_'),('ff^+',r'\dot f f^+'),('f^+ f',r'f^+\dot f'),(r'\[f = -',r'\[\dot f = -'),(r'q \cdot \nabla_a',r'\mathbf q \cdot \nabla_a'),('(i/',r'(\ii/'))
edit(652,(r'i a \cdot r_a',r'\ii\mathbf q\cdot\mathbf r_a'),(r'\partial',r'\vartheta'),(r'\quad f =',r'\quad \dot f ='))
line(725,lambda s:r'Commuting $f^+$ and $\dot f$ gives (in the present case, $f^+$ is the same as $f$) $\dot f f^+ - f^+\dot f = -\ii\hbar Z/m$, so that'+s[s.index(r'\fn'):])
edit(653,(r'\hbar^4',r'\hbar^2'),('Z^{3/2}','Z^{2/3}'),("= 'mv","= mv"))


edit(654,(r'E = \frac{1}{2}v^2$ (by',r'E = \frac{1}{4}v^2$ (by'),(r'\sqrt{(\frac{1}{2}\epsilon)}',r'\sqrt{\tfrac12\e}'))
edit(655,(r') \iint',r') \left| \iint'),(r'\dd V |^2',r'\dd V \right|^2'))
edit(656,(r' d\vartheta',r' \dd\vartheta'),(r'/\vartheta^2.\tag',r'/\vartheta^3.\tag'),(r'\sigma_e = (2\pi',r'\sigma_\epsilon = (2\pi'),(r'v \cdot \hbar q',r'\mathbf v\cdot\hbar\mathbf q'))
edit(657,(r'v \cdot q',r'\mathbf v\cdot\mathbf q'))
edit(658,('U_a a^2','U_0 a^3'),('depth $U_a','depth $U_0'))
line(842,r'\[\mathbf s\cdot\mathbf i=\tfrac12[j(j+1)-i(i+1)-\tfrac34].\]')
line(850,r'\[\overline{(\mathbf s\cdot\mathbf i)^2}=\tfrac13\mathbf s^2\mathbf i^2=\tfrac13s(s+1)i(i+1)=\tfrac14i(i+1).\]')
edit(659,(r'\[f_a =',r'\[\hat f_a ='),(r'$s \cdot \hat{i}_a =',r'$\overline{\mathbf s\cdot\mathbf i_a} ='),(r'(s \cdot \hat{i}',r'(\mathbf s\cdot\mathbf i'),(r'\hat{s}',r'\hat{\mathbf s}'),(r'\hat{i}',r'\hat{\mathbf i}'))
line(855,r'''\[\begin{aligned}
\dd\sigma_n=M_m^2\frac{p'}p\biggl[&\Bigl|\sum_a\frac{a_a}{M_a}\langle n|\e^{-\ii\mathbf q\cdot\mathbf R_a}|0\rangle\Bigr|^2\\
&+\tfrac14\sum_a\frac{i_a(i_a+1)}{M_a^2}b_a^2|\langle n|\e^{-\ii\mathbf q\cdot\mathbf R_a}|0\rangle|^2\biggr]\dd o.
\end{aligned}\]''')
line(859,r'''\[\begin{aligned}
\dd\sigma_n=\frac{16}9\frac{p'}p\Bigl|&a\langle n|\e^{-\ii\mathbf q\cdot\mathbf r/2}+\e^{\ii\mathbf q\cdot\mathbf r/2}|0\rangle\\
 &+b\hat{\mathbf s}\cdot\langle n|\hat{\mathbf i}_1\e^{-\ii\mathbf q\cdot\mathbf r/2}+\hat{\mathbf i}_2\e^{\ii\mathbf q\cdot\mathbf r/2}|0\rangle\Bigr|^2\dd o,
\end{aligned}\tag{1}\]''')
line(860,r'\[a=\tfrac14(3f^++f^-),\qquad b=f^+-f^-,\]')
line(868,r"\[\dd\sigma_n=\frac49\frac{p'}p|\langle n|\cos\tfrac12\mathbf q\cdot\mathbf r|0\rangle|^2[(3f^-+f^-)^2+I(I+1)(f^++f^-)^2]\dd o.\tag{2}\]")
line(872,r'''\[\begin{aligned}
\overline{[\mathbf s\cdot(\mathbf i_1-\mathbf i_2)]^2}&=\tfrac13\cdot\tfrac34\overline{(\mathbf i_1-\mathbf i_2)^2}\\
&=\tfrac14(2\mathbf i_1^2+2\mathbf i_2^2-\mathbf I^2)\\
&=\tfrac14[3-I(I+1)].
\end{aligned}\]''')
line(874,r"\[\dd\sigma_n=(1)(3)\frac49\frac{p'}p|\langle n|\sin\tfrac12\mathbf q\cdot\mathbf r|0\rangle|^2(f^+-f^-)^2\dd o,\tag{3}\]")
edit(660,(r'\pm \pi/2',r'\pm\mathbf r/2'),(r'\hat{\mathbf{i}}$',r'\hat{\mathbf I}$'),(r'\hat{\mathbf{i}} =',r'\hat{\mathbf I} ='),(r'\mathbf{i})^2',r'\mathbf I)^2'),(r'\frac{1}{2}b^2',r'\tfrac14 b^2'),(r'i \mathbf{q}',r'\ii \mathbf{q}'),(r'= i \langle',r'= \ii \langle'))
line(885,r"\[\dd\sigma_n=\frac{p'}p\frac{\sigma_0}{\pi}\sum\left|\int\e^{-\ii\mathbf q\cdot\mathbf r}\psi_{000}(\mathbf r)\psi_{n_1,n_2,n_3}(\mathbf r)\,\dd V\right|^2\dd o,\]")
edit(661,(r'iq_x',r'\ii q_x'),('a^2 x^2',r'\alpha^2 x^2'),('(ax)',r'(\alpha x)'),('($a =',r'($\alpha ='),(r'2\pi\alpha',r'2^n\alpha'),(' e^{-',r' \e^{-'))


edit(662,(r'e^{\ii kr/r}',r'\e^{\ii kr}/r'),('infinity.||','infinity.'))
pages[662]=movenote(pages[662],'at infinity.','In (152.3)')
edit(663,(r'\hbar a^2','ka^2'),(r'ik \cdot r} \Phi_i',r'\ii\mathbf k\cdot\mathbf r} \Phi_i'),(r'ik \cdot r} / r',r'\ii kr} / r'),(r'iq \cdot \rho',r'\ii\mathbf q \cdot \rho'),('_{a1}',r'_{a\perp}'),('xy-plane','$xy$-plane'))
splitmath(970,r'- \frac{1}{2\pi i k}')
edit(665,(r'\cdot \sigma}',r'\cdot \rho}'),('radius $R_n$', 'radius $R_0$'))
for j in (663,664,665):
 page(j,lambda s:ops(s.replace(r'\tilde{S}',r'\bar S').replace(r'\pi i',r'\pi\ii ').replace(r'e^{2i',r'\e^{2i').replace(r'2i\delta',r'2\ii\delta').replace(r'\theta',r'\vartheta')))
for j in (663,664,665):page(j,lambda s:re.sub(r'(?<!\^2)(?<!\^2 )\\rho(?! = l/|_[np])',r'\\bm\\rho',s))
line(1001,r'\[\bar S(x)=1-\e^{-4\kappa x}+4\kappa x\int_{4\kappa x}^\infty\frac{\e^{-\xi}}\xi\,\dd\xi.\tag{3}\]')
line(1003,r'\[\int_0^\infty(\e^{-\xi}-\e^{-2\xi})\frac{\dd\xi}{\xi}=\log 2.\]')
edit(666,(r'\sqrt{(m|\epsilon|)/\hbar}',r'\sqrt{m|\epsilon|}/\hbar'),(r'\text{\dd is}',r'\mathrm{dis}'),(r'_{-\frac{1}{2}x}^{\frac{1}{2}x}',r'_{-2x}^{2x}'),(r'e^{-\kappa',r'\e^{-\kappa'))
edit(667,(r'\dd is',r'\mathrm{dis}'),(r'capt, \rho','capt, p'),('{capt',r'{\mathrm{capt}'))
for j in (665,666,667):page(j,lambda s:s.replace(r'\psi_\dd',r'\psi_d'))
t,u=pages[667].split(' With the same condition')
pages[667]=t.replace('The result is','The result is\\fn{With the same condition'+u.rstrip()+'}') 

edit(667,('The result is',r'\Needspace{18\baselineskip}The result is'))
edit(666,('When $R_0',r'\pagebreak When $R_0'))
save()
