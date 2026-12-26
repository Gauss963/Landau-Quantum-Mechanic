from base import *

line(374,lambda s:s.replace('{ll}','{lll}').replace(r'B_3^{(\ell)}',r'B_3^{(\xi)}').replace(r'B_1^{(\ell)}',r'B_1^{(\zeta)}').replace(r'A_\xi : & A \leftrightarrow B_1',r'A_\zeta : & A \leftrightarrow B_1'))


line(438,r'\[\begin{vmatrix}\langle0+|H|0+\rangle-E&\langle0+|H|2+\rangle\\\langle2+|H|0+\rangle&\langle2+|H|2+\rangle-E\end{vmatrix}=0.\tag{6}\]')

exec((root/'blocks.py').read_text())
line(46,lambda s:s.replace("u'_z","u'_x",1).replace('u_z','u_x',2))
edit(418,(r'\delta\Omega',r'\delta\bm{\Omega}'))
grid(419,70,79,'ccc',r'E&2C_3&3\sigma_v\\\midrule 6&0&2')
grid(420,94,105,'cccc',r"E&C_2&\sigma_v&\sigma'_v\\\midrule 3&1&3&1")
line(59,lambda s:s.replace('C_{sv}',r'\bm{C}_{\infty v}'))
edit(419,('C_{sv}',r'\bm{C}_{3v}'))
pages[419]=pages[419].replace(r'The symmetry group is $\bm{C}_{3v}$. The transformation $C_s$',r'The symmetry group is $\bm{C}_{2v}$. The transformation $C_2$')
line(119,r'\solution The symmetry of the molecule is $\bm{D}_{6h}$. The vibrations are $2A_{1g}$, $1A_{2g}$, $1A_{2u}$, $1B_{1g}$, $1B_{1u}$, $1B_{2g}$, $3B_{2u}$, $1E_{1g}$, $3E_{1u}$, $4E_{2g}$, $2E_{2u}$.')
line(123,r'\solution The symmetry of the molecule is $\bm{O}_h$. The vibrations are $1A_{1g}$, $1A_{2u}$, $1E_g$, $1E_u$, $2F_{1u}$, $2F_{2g}$, $1F_{2u}$.')
line(127,r'\solution The symmetry of the molecule is $\bm{O}_h$. The vibrations are $1A_{1g}$, $1E_g$, $2F_{1u}$, $1F_{2g}$, $1F_{2u}$.')
edit(420,('OsF}_6','OsF}_8'),('2F_1$','2F_2$'),('$T_d$',r'$\bm{T}_d$'),('$C_{3v}$',r'$\bm{C}_{3v}$'))
line(137,r'\solution The symmetry of the molecule is $\bm{D}_{3d}$. The vibrations are $3A_{1g}$, $1A_{1u}$, $2A_{2u}$, $3E_g$, $3E_u$.')
line(141,r'\solution The symmetry of the molecule is $\bm{D}_{2h}$. The vibrations are $3A_{1g}$, $1A_{1u}$, $2B_{1g}$, $1B_{1u}$, $2B_{3u}$, $1B_{2g}$, $2B_{2u}$; the axes of coordinates are taken as shown in the figure.')
edit(421,('C_4H_',r'\mathrm{C}_2\mathrm{H}_'),('D_{mh}',r'\bm{D}_{\infty h}'))
edit(422,(r'1\sigma','1g'),(r'\[H^{(v)}',r'\[\hat H^{(v)}'))
line(176,r'\[\prod_{i=1}^{f_\alpha} H_{v_{\alpha i}}(c_\alpha Q_{\alpha i}) = \text{constant} \times Q_{\alpha 1}^{v_{\alpha 1}} Q_{\alpha 2}^{v_{\alpha 2}}\dots Q_{\alpha f_\alpha}^{v_{\alpha f_\alpha}} + \text{terms of lower degree.}\]')
edit(424,('(-1)^{1/2}','(-1)^{v/2}'),('iy)',r'\ii y)'),('$T_d$',r'$\bm{T}_d$'),('$O$',r'$\bm{O}$'),('iv\\phi',r'\ii v\phi'))
edit(426,(r'\psi_p',r'\psi_\rho'),('D_x',r'D_\alpha'),('D^{el}',r'D^{(\mathrm{el})}'),('(el)2',r'(\mathrm{el})2'),('$T_d$',r'$\bm{T}_d$'))
edit(427,('C_1, C_s, C_n, C_{nv}',r'\bm{C}_1, \bm{C}_s, \bm{C}_n, \bm{C}_{nv}'))
edit(428,('$D_2$',r'$D_\alpha$'),('$G$',r'$\bm{G}$'))
for n in (427,428,429):
 pages[n]=pages[n].replace('(el)',r'(\mathrm{el})').replace(r'\mathbf',r'\bm')
edit(429,('$C_3$',r'$\bm{C}_3$'),('$O$',r'$\bm{O}$'),('is 3s','is $3s$'))
line(273,lambda s:s.replace(r'J_\zeta',r'J_\xi',1).replace('J_z','J_x',1).replace('J_',r'\hat J_'))
line(274,r'\[(\hat{\mathbf J}\cdot\mathbf a)(\hat{\mathbf J}\cdot\mathbf b)-(\hat{\mathbf J}\cdot\mathbf b)(\hat{\mathbf J}\cdot\mathbf a)=-\ii\hat{\mathbf J}\cdot\mathbf a\times\mathbf b,\tag{103.2}\]')
edit(430,('$a, b$',r'$\mathbf a,\mathbf b$'),('$a$ and $b$',r'$\mathbf a$ and $\mathbf b$'),(r'$a \times b$',r'$\mathbf a \times\mathbf b$'),(r'\[H = \hbar^2 J^2',r'\[\hat H = \hbar^2 \hat{\mathbf J}^2'))
line(278,lambda s:s.replace('J_',r'\hat J_').replace('-i ',r'-\ii '))
line(279,lambda s:s.replace('J_',r'\hat J_'))
edit(431,(r'\epsilon',r'\xi'),(r'\hat{J}_{\zeta}^2/2I_A',r'\hat{\mathbf J}^2/2I_A'),(r'\hat{J}_{\zeta}^2$',r'\hat{\mathbf J}^2$'),(r'\hat{J} \cdot',r'\hat{\mathbf J} \cdot'))
pages[431]=movenote(pages[431],'rigidly attached to a physical system','Not to be confused')
edit(432,('= i^J',r'= \ii^J'))
line(326,r"\[\sum_{k'}(\langle Jk|H|Jk'\rangle-E\delta_{kk'})c_{k'}=0,\tag{103.10}\]")
line(328,lambda s:s.replace('kk}',"kk'}"))
edit(433,(r'while $\hat{J}_\xi$',r'while $\hat{J}_\zeta$'),(r'\hat{J}_\eta^2, \hat{J}_\xi^2',r'\hat{J}_\eta^2, \hat{J}_\zeta^2'),('$D_2$',r'$\bm{D}_2$'))
edit(434,(r'operation $C_2^{(\eta)}$)',r'operation $C_2^{(\zeta)}$)'),('C_2^{(0)}',r'C_2^{(\zeta)}'))
block(434,351,352,r'''\[\left.\begin{aligned}
\psi_{Jk}^+&\begin{cases}
J\text{ even},\ k\text{ even}&A\\
J\text{ even},\ k\text{ odd}&B_3\\
J\text{ odd},\ k\text{ even}&B_1\\
J\text{ odd},\ k\text{ odd}&B_2
\end{cases}\\[4pt]
\psi_{Jk}^-&\begin{cases}
J\text{ even},\ k\text{ even}&B_1\\
J\text{ even},\ k\text{ odd}&B_2\\
J\text{ odd},\ k\text{ even}&A\\
J\text{ odd},\ k\text{ odd}&B_3
\end{cases}
\end{aligned}\right\}\tag{103.14}\]''')
block(434,355,370,r'''\[\begin{array}{lcc}\toprule
&A&B_1,B_2,B_3\\\midrule
J\text{ even}&\tfrac12 J+1&\tfrac12 J\\
J\text{ odd}&\tfrac12 J-\tfrac12&\tfrac12 J+\tfrac12\\\bottomrule
\end{array}\tag{103.15}\]''')
for n in (382,392):
 line(n,lambda s:s.replace('J}_z','J}_x',1).replace(r'\phi_r',r'\phi_x'))
edit(435,(r'\hat{J}^z',r'\hat{\mathbf J}^2'),('discretions','directions'))
line(397,r'''\[\begin{aligned}
\hat J_+&=\hat J_x+\ii\hat J_y=\e^{\ii\alpha}\left(\frac{\partial}{\partial\beta}-M\cot\beta+\frac{k}{\sin\beta}\right),\\
\hat J_-&=\hat J_x-\ii\hat J_y=\e^{-\ii\alpha}\left(-\frac{\partial}{\partial\beta}-M\cot\beta+\frac{k}{\sin\beta}\right).
\end{aligned}\]''')
line(413,r'''\[\begin{aligned}
\langle k|J_\xi^2|k\rangle&=\langle k|J_\eta^2|k\rangle=\tfrac12[J(J+1)-k^2],\\
\langle k|J_\xi^2|k+2\rangle&=\langle k+2|J_\xi^2|k\rangle=-\langle k|J_\eta^2|k+2\rangle=-\langle k+2|J_\eta^2|k\rangle\\
&=\tfrac14\sqrt{(J-k)(J-k-1)(J+k+1)(J+k+2)}.
\end{aligned}\]''')
edit(436,('angles $x$',r'angles $\alpha$'),(r'\exp(ixM + i\gamma k)$.',r'\exp(\ii\alpha M+\ii\gamma k)$).'),(r'\hat{c}',r'\partial'),('$J_+',r'$\hat J_+'),('i^J (-1)^J',r'\ii^J (-1)^{J-k}'),('i(J_a',r'\ii(J\alpha'),("D_{k'}^J",'D_{kJ}^{(J)}'),(r'\[J \psi',r'\[\hat J_- \psi'),('D_{kM}^J','D_{kM}^{(J)}'),(r'\frac{1}{2}h^2(a+b)',r'\frac{1}{4}h^2(a+b)'),(r'\frac{1}{2}h^2(a-b)',r'\frac{1}{8}h^2(a-b)'),(r'0 \pm |H|2 \pm','0 + |H|2 +'))
for i in (436,437):
 edit(i,('h^2',r'\hbar^2'))
edit(437,('|H|(','|H|'),(r'H = Af_x^2 + Bf_y^2 + Cf_z^2',r'\hat H = A\hat J_x^2+B\hat J_y^2+C\hat J_z^2'),(r'\langle0+|H|2+\rangle',r'\langle2+|H|0+\rangle'))
pages[437]=movenote(pages[437],'$B_3$ respectively.','This follows at once')
line(459,r'''\[\begin{aligned}
J=1:\quad &\Delta E=-A,-B,-C;\\
J=3/2:\quad &\Delta E=\pm\sqrt{3(A^2+B^2+C^2)/2};\\
J=2:\quad &\Delta E=3A,3B,3C,\pm\sqrt{6(A^2+B^2+C^2)}.
\end{aligned}\]''')
line(469,r'\[\psi_{v_{\alpha 1}v_{\alpha 2}}=\text{constant}\times\e^{-c_\alpha^2(Q_{\alpha1}^2+Q_{\alpha2}^2)/2}H_{v_{\alpha1}}(c_\alpha Q_{\alpha1})H_{v_{\alpha2}}(c_\alpha Q_{\alpha2}),\]')
line(471,r'\[\begin{aligned}\psi_{v_\alpha l_\alpha}&=\text{constant}\times\e^{-c_\alpha^2(Q_{\alpha1}^2+Q_{\alpha2}^2)/2}\\&\quad{}\times[(Q_{\alpha1}+\ii Q_{\alpha2})^{(v_\alpha+l_\alpha)/2}(Q_{\alpha1}-\ii Q_{\alpha2})^{(v_\alpha-l_\alpha)/2}+\dots].\end{aligned}\tag{104.1}\]')
edit(438,(r'\psi_{v_\alpha, v_\alpha}',r'\psi_{v_{\alpha1}v_{\alpha2}}'))
edit(439,('Q_{x',r'Q_{\alpha '),(r'\e^{il_',r'\e^{\ii l_'),(r'\sum mr \times v',r'\sum m\mathbf r\times\mathbf v'))
edit(440,(r'\Sigma m',r'\sum m'))
line(516,lambda s:s.replace('H_',r'\hat H_').replace(r'\mathbf{J}',r'\hat{\mathbf J}').replace(r'J_\zeta',r'\hat J_\zeta'))
edit(441,(r'k_v = J_\zeta^{(v)}',r'k_v = \overline{J_\zeta^{(v)}}'),(r'mean value $H_',r'mean value $\hat H_'))
edit(442,(r'\hat{\mathbf{J}}^{(v)2}',r'\overline{\hat{\mathbf{J}}^{(v)2}}'),(r'for a given $\hat{\mathbf{J}}$',r'for a given $J$'))
edit(443,('can be no rotation','can by no rotation'),('_{sp}',r'_{\mathrm{sp}}'))
grid(444,566,585,'cccccccc',r'E&\sigma(xy)&\sigma(xz)&\sigma(yz)&I&C_2(x)&C_2(y)&C_2(z)\\\midrule 16&16&4&4&4&4&4&4')
for i in (443,444):
 edit(i,(r'\Pi(',r'\prod('))
for i in (444,445):
 edit(i,('C_{12}^2H_4',r'\mathrm{C}^{12}_2\mathrm{H}^1_4'))
edit(444,('C_{12}^2',r'\mathrm C^{12}'),('7A_{1r}','7A_g'),('3B_{1r}','3B_{1g}'),('$x$-axis is perpendicular','$z$-axis is perpendicular'))
grid(445,602,611,'ccc',r'E&2C_3&3\sigma_v\\\midrule 24&6&-12')
edit(445,('12A_3','12A_2'),(r'weights are $\frac{1}{2}$ and 6','weights are 12 and 6'),('given $f$','given $J$'),('N^{14}H_3','N^{14}H^1_3'))
pages[445]=movenote(pages[445],'nuclear statistical weights are','A total spin')
grid(446,625,632,'ccc',r'E&2C_3&3U_2\\\midrule 2&2&0')
grid(446,638,645,'ccc',r'E&2C_3&3U_2\\\midrule 1&1&(-1)^J')
edit(446,(r'e^{\pm 2\pi i',r'\e^{\pm 2\pi\ii'))
def parity(i,a,b,rows):
 labels=[r'|k|\text{ not a multiple of }3',r'|k|\text{ a multiple of }3',r'k=0,\quad J\text{ even}',r'k=0,\quad J\text{ odd}']
 grid(i,a,b,'lcc',r'&+&-\\\midrule '+'\n'+('\\\\\n').join(l+'&'+r for l,r in zip(labels,rows)))
parity(447,654,666,['6E&6E','12A_2&12A_2','-&6A_2','6A_2&-'])
grid(448,685,727,'l|cccccccc',r'''&E&\sigma(xy)&\sigma(xz)&\sigma(yz)&I&C_2(z)&C_2(y)&C_2(x)\\\midrule
M_I=2&1&1&1&1&1&1&1&1\\
M_I=1&4&4&0&0&0&0&0&0\\
M_I=0&6&6&2&2&2&2&2&2''')
line(735,r'\problem Determine the types of symmetry of the total (coordinate) wave functions, and the statistical weights of the corresponding levels, for the molecules $C^{12}_2H^2_4$, $C^{13}_2H^1_4$, $N^{14}_2O^{16}_4$ (all these molecules are of the same form; the spins are $i(H^2)=1$, $i(C^{13})=\frac12$, $i(N^{14})=1$).')
grid(448,739,758,'lcc',r'''\text{Molecule}&+&-\\\midrule
C^{12}_2H^2_4&27A_g,18B_{1g}&18B_{2u},18B_{3u}\\
C^{13}_2H^1_4&16A_g,12B_{1g}&12B_{2u},24B_{3u}\\
N^{14}_2O^{16}_4&6A_g&3B_{3u}''')
parity(448,766,784,['24E&24E','30A_1,3A_2&30A_1,3A_2','30A_1&3A_2','3A_2&30A_1'])
parity(448,792,810,['9E_g&11E_u','7A_{1g},3A_{2g}&1A_{1u},13A_{2u}','7A_{1g}&1A_{1u}','3A_{2g}&13A_{2u}'])
edit(448,(r'A_\sigma','A_g'),(r'1\sigma','1g'),(r'2\sigma','2g'),(r'E_\sigma','E_g'),('A_{4u}','A_{2u}'),('C^{1s}_3H^1_4','C^{12}_2H^1_6'),('C^{1s}','C^{12}'),('N^{1s}','N^{14}'),('H^3_3','H^2_3'),('3A_3','3A_2'))
grid(449,821,834,'ccccc',r'E&8C_3&6C_2&6C_4&3C_4^2\\\midrule 7&1&-1&-1&-1')
grid(449,838,867,'lcc',r'''&+&-\\\midrule
J=0&-&5A_2\\
J=1&3F_1&-\\
J=2&1E&1E,3F_1\\
J=3&5A_2,3F_1&3F_1\\
J=4&1E,3F_1&5A_2,1E,3F_1''')
edit(449,('T_4','T_d'),('A_4','A_2'))
for i in range(444,450):
 pages[i]=re.sub(r'\$(C_\{3v\}|D_3|D_\{[23][hd]\}|T_d|O)\$',r'$\\bm{\1}$',pages[i])
 pages[i]=re.sub(r'(?<![a-zA-Z\\])([CNHO])(?=\^(?:\{1[2346]\}|[12]))',r'\\mathrm{\1}',pages[i])
 pages[i]=pages[i].replace('$ND_3$',r'$\mathrm{ND}_3$').replace('$NH_3$',r'$\mathrm{NH}_3$')
save()
