from base import *

def chars(cols,s):
 return r'$\begin{array}{@{}'+cols+r'@{}}\toprule'+'\n'+s.strip()+r'\\\bottomrule\end{array}$'
pages[396]=pages[396].split('\n$C_1$')[0].replace('e^{2\\pi i',r'\e^{2\pi\ii')+r'''
\begin{table}[H]\centering\small
\caption{Characters of irreducible representations of point groups}\label{tab:7}
\setlength{\arraycolsep}{4pt}\renewcommand{\arraystretch}{1.4}
'''+chars('lll|cc',r'''
C_i&&&E&I\\
&C_2&&E&C_2\\
&&C_s&E&\sigma\\\midrule
A_g&A;z&A';x,y&1&1\\
A_u;x,y,z&B;x,y&A'';z&1&-1''')+r'\qquad'+chars('l|ccc',r'''
C_3&E&C_3&C_3^2\\\midrule
A;z&1&1&1\\
E;x+\ii y&1&\epsilon&\epsilon^2\\
E;x-\ii y&1&\epsilon^2&\epsilon''')+r'''
\par\bigskip
'''+chars('lll|cccc',r'''
C_{2h}&&&E&C_2&\sigma_h&I\\
&C_{2v}&&E&C_2&\sigma_v&\sigma'_v\\
&&D_2&E&C_2^x&C_2^y&C_2^z\\\midrule
A_g&A_1;z&A&1&1&1&1\\
B_g&B_2;y&B_3;x&1&-1&-1&1\\
A_u;z&A_2&B_1;z&1&1&-1&-1\\
B_u;x,y&B_1;x&B_2;y&1&-1&1&-1''')+r'\qquad'+chars('ll|ccc',r'''
C_{3v}&&E&2C_3&3\sigma_v\\
&D_3&E&2C_3&3U_2\\\midrule
A_1;z&A_1&1&1&1\\
A_2&A_2;z&1&1&-1\\
E;x,y&E;x,y&2&-1&0''')+r'''
\par\bigskip
'''+chars('ll|cccc',r'''
C_4&&E&C_4&C_2&C_4^3\\
&S_4&E&S_4&C_2&S_4^3\\\midrule
A;z&A&1&1&1&1\\
B&B;z&1&-1&1&-1\\
E;x+\ii y&E;x+\ii y&1&\ii&-1&-\ii\\
E;x-\ii y&E;x-\ii y&1&-\ii&-1&\ii''')+r'\qquad'+chars('l|cccccc',r'''
C_6&E&C_6&C_3&C_2&C_3^2&C_6^5\\\midrule
A;z&1&1&1&1&1&1\\
B&1&-1&1&-1&1&-1\\
E_1&1&\omega^2&-\omega&1&\omega^2&-\omega\\
E_1&1&-\omega&\omega^2&1&-\omega&\omega^2\\
E_2;x+\ii y&1&\omega&\omega^2&-1&-\omega&-\omega^2\\
E_2;x-\ii y&1&-\omega^2&-\omega&-1&\omega^2&\omega''')+'\n\\end{table}\n'
pages[397]=r'''% Source PDF 397
\origpage{380}%
\begin{table}[H]\centering\small
\caption*{Table 7 (continued). Characters of irreducible representations of point groups}
\setlength{\arraycolsep}{5pt}\renewcommand{\arraystretch}{1.42}
'''+chars('lll|ccccc',r'''
C_{4v}&&&E&C_2&2C_4&2\sigma_v&2\sigma'_v\\
&D_4&&E&C_2&2C_4&2U_2&2U'_2\\
&&D_{2d}&E&C_2&2S_4&2U_2&2\sigma_d\\\midrule
A_1;z&A_1&A_1&1&1&1&1&1\\
A_2&A_2;z&A_2&1&1&1&-1&-1\\
B_1&B_1&B_1&1&1&-1&1&-1\\
B_2&B_2&B_2;z&1&1&-1&-1&1\\
E;x,y&E;x,y&E;x,y&2&-2&0&0&0''')+r'''
\par\bigskip
'''+chars('lll|cccccc',r'''
D_6&&&E&C_2&2C_3&2C_6&3U_2&3U'_2\\
&C_{6v}&&E&C_2&2C_3&2C_6&3\sigma_v&3\sigma'_v\\
&&D_{3h}&E&\sigma_h&2C_3&2S_3&3U_2&3\sigma'_v\\\midrule
A_1&A_1;z&A'_1&1&1&1&1&1&1\\
A_2;z&A_2&A'_2&1&1&1&1&-1&-1\\
B_1&B_2&A''_1&1&-1&1&-1&1&-1\\
B_2&B_1&A''_2;z&1&-1&1&-1&-1&1\\
E_2&E_2&E';x,y&2&2&-1&-1&0&0\\
E_1;x,y&E_1;x,y&E''&2&-2&-1&1&0&0''')+r'''
\par\bigskip
\setlength{\arraycolsep}{3.6pt}
'''+chars('l|cccc',r'''
T&E&3C_2&4C_3&4C_3^2\\\midrule
A&1&1&1&1\\
E&1&1&\epsilon&\epsilon^2\\
E&1&1&\epsilon^2&\epsilon\\
F;x,y,z&3&-1&0&0''')+r'\qquad'+chars('ll|ccccc',r'''
O&&E&8C_3&3C_2&6C_2&6C_4\\
&T_d&E&8C_3&3C_2&6\sigma_d&6S_4\\\midrule
A_1&A_1&1&1&1&1&1\\
A_2&A_2&1&1&1&-1&-1\\
E&E&2&-1&2&0&0\\
F_2&F_2;x,y,z&3&0&-1&1&-1\\
F_1;x,y,z&F_1&3&0&-1&-1&1''')+'\n\\end{table}\n'


pages[412]=r'''% Source PDF 412
\origpage{395}%
\begin{table}[H]\centering\small
\caption{Two-valued representations of point groups}\label{tab:8}
\renewcommand{\arraystretch}{1.32}
\setlength{\arraycolsep}{6pt}
\newcommand{\classes}[2]{\substack{#1\\#2}}
'''+ '\n\\par\\medskip\n'.join(chars('l|'+'c'*count,s) for count,s in [
(5,r'''D'_2&E&Q&\classes{C_2^{(x)}}{C_2^{(x)}Q}&\classes{C_2^{(y)}}{C_2^{(y)}Q}&\classes{C_2^{(z)}}{C_2^{(z)}Q}\\\midrule
E'&2&-2&0&0&0'''),
(6,r'''D'_3&E&Q&\classes{C_3}{C_3^2Q}&\classes{C_3^2}{C_3Q}&3U_2&3U_2Q\\\midrule
E'_1&1&-1&-1&1&\ii&-\ii\\
E'_1&1&-1&-1&1&-\ii&\ii\\
E'_2&2&-2&1&-1&0&0'''),
(9,r'''D'_6&E&Q&\classes{C_2}{C_2Q}&\classes{C_3}{C_3^2Q}&\classes{C_3^2}{C_3Q}&\classes{C_6}{C_6^5Q}&\classes{C_6^5}{C_6Q}&\classes{3U_2}{3U_2Q}&\classes{3U'_2}{3U'_2Q}\\\midrule
E'_1&2&-2&0&1&-1&\sqrt3&-\sqrt3&0&0\\
E'_2&2&-2&0&1&-1&-\sqrt3&\sqrt3&0&0\\
E'_3&2&-2&0&-2&2&0&0&0&0'''),
(7,r'''D'_4&E&Q&\classes{C_2}{C_2Q}&\classes{C_4}{C_4^3Q}&\classes{C_4^3}{C_4Q}&\classes{2U_2}{2U_2Q}&\classes{2U'_2}{2U'_2Q}\\\midrule
E'_1&2&-2&0&\sqrt2&-\sqrt2&0&0\\
E'_2&2&-2&0&-\sqrt2&\sqrt2&0&0'''),
(7,r'''T'&E&Q&4C_3&4C_3^2&4C_3Q&4C_3^2Q&\classes{3C_2}{3C_2Q}\\\midrule
E'&2&-2&1&-1&-1&1&0\\
G'&2&-2&\epsilon&-\epsilon^2&-\epsilon&\epsilon^2&0\\
G'&2&-2&\epsilon^2&-\epsilon&-\epsilon^2&\epsilon&0'''),
(8,r'''O'&E&Q&\classes{4C_3}{4C_3^2Q}&\classes{4C_3^2}{4C_3Q}&\classes{3C_4^2}{3C_4^2Q}&\classes{3C_4}{3C_4^3Q}&\classes{3C_4^3}{3C_4Q}&\classes{6C_2}{6C_2Q}\\\midrule
E'_1&2&-2&1&-1&0&\sqrt2&-\sqrt2&0\\
E'_2&2&-2&1&-1&0&-\sqrt2&\sqrt2&0\\
G'&4&-4&-1&1&0&0&0&0''')])+'\n\\end{table}\n'
line(1174,lambda s:s.replace("the Schrödinger","Schrödinger"))

page(376,lambda s:re.sub(r'^\(\d\) ',lambda m:(r'\begin{enumerate}[label=(\arabic*),nosep]'+'\n' if '1' in m[0] else '')+r'\item ',s,flags=re.M).replace(r'\section',r'\end{enumerate}'+'\n'+r'\section').replace('\nThe following remark',r'\par The following remark'))
def groupnames(s,letters):
 def g(m):
  return re.sub(r'(?<![A-Za-z\\])(['+letters+r'])(?![a-zA-Z_])',r'\\bm{\1}',m[0])
 return re.sub(r'\$.*?\$|\\\[.*?\\\]',g,s)
for i in [377,378,379]:
 a,sep,b=pages[i].partition('Let us consider a group $A$')
 a=a.replace('HG_',r'\bm{H}G_')
 pages[i]=groupnames(a,'GH').replace(r'\bm{\bm{H}}',r'\bm{H}').replace(r'\bm{G}AG','GAG')+sep+b
pages[378]=pages[378].replace(r'where $\bm{G}$ is','where $G$ is')
line(107,lambda s:s.replace('$A$',r'$\bm{A}$').replace('$B$',r'$\bm{B}$').replace(r'A \times B',r'\bm{A}\times\bm{B}'))
edit(379,('Two groups $A$ and $B$',r'Two groups $\bm{A}$ and $\bm{B}$'))
line(124,lambda s:groupnames(s,'G').replace('C_i',r'\bm{C}_i'))
edit(381,('C_g','C_s'))
pages[381]=movenote(pages[381],'geometrical theorem','In a finite group').rstrip()+'\n'
edit(382,('D_{3p+1}','D_{2p+1}'),('U_3','U_2'))
edit(383,(r'D_n \times C_i$, where $C_i',r'D_n \times C_s$, where $C_s'))
edit(384,('group T (','group $T$ ('))
for i in range(381,388):
 s=pages[i]
 s=re.sub(r'([CD]_\{\w+),([vhd])\}',r'\1\2}',s)
 s=re.sub(r'(?<=\$)(C_(?:[n1is]|\{[^\}]+\})|D_(?:\w|\{[^\}]+\})|S_(?:2|\{[^\}]+\})|V|[TOY](?:_[dh])?)(?=\$| = )',lambda m:m[0] if m[0] in ('C_{2p+1}','C_{2p}') else r'\bm{'+m[0][0]+'}'+m[0][1:],s)
 s=re.sub(r'(?<== )([DTOC])(?=_(?:n|\{2p[^}]*\})? \\times)',r'\\bm{\1}',s)
 s=s.replace(r'\times C_',r'\times \bm{C}_')
 s=re.sub(r'^([XIV, ]+)\. (.*)$',lambda m:r'\par\Needspace{4\baselineskip}\smallskip\noindent '+m[1]+r'.\enspace \emph{'+m[2].removeprefix(r'\emph{').removesuffix('}')+r'}\par\nobreak',s,flags=re.M)
 pages[i]=s
for i in (386,387):
 pages[i]=re.sub(r'= ([TOY]) \\times',r'= \\bm{\1} \\times',pages[i])
edit(388,(r'\sum_i G_{ii} H_{ik}',r'\sum_l G_{il} H_{lk}'))
for letter in ('alpha','beta'):
 edit(390,(r'G^{(\alpha)} \chi^{(\%s)} G^{(\%s)}'%(letter,letter),r'G^{(\alpha)}_{ik} {G^{(\%s)}_{lm}}^*'%letter))
edit(390,(r'|G^{(\alpha)}|',r'|G^{(\alpha)}_{ik}|'),(r'\mathcal{G}','G'),('$, ..., $',r'$, \dots, $'))
line(334,r"\[\sum_\alpha f_{\alpha C} f_{\alpha C'}^* = \delta_{CC'}.\]")
line(336,lambda s:s.replace(r'\sum_C',r'\sum_\alpha'))
line(338,lambda s:s.replace(r'\sum_C',r'\sum_G',1))
edit(391,('aC',r'\alpha C'),(r'a\beta',r'\alpha\beta'),(r'(a)',r'(\alpha)'),(r'= \cdot \sqrt',r'= \sqrt'))
edit(392,('(z)',r'(\alpha)'),('f_z',r'f_\alpha'),('f_a',r'f_\alpha'))
line(367,r'\[\psi = \frac{1}{g} \sum_G \sum_\alpha f_\alpha \chi^{(\alpha)*}(G) \cdot \hat{G} \psi.\tag{94.20}\]')
edit(393,(r'\psi_{f_1(^\alpha)}',r'\psi_{f_\alpha}^{(\alpha)}'),(r'\psi_2(^\beta)',r'\psi_1^{(\beta)}'),(r'\psi_{f_2(^\beta)}',r'\psi_{f_\beta}^{(\beta)}'),('of a $g$ group','of a group'),(r'\sum_i G_{ii}(^\alpha) \psi_i',r'\sum_l G_{li}(^\alpha) \psi_l'),(r'\sum_{i,m} G_{ii}(^\alpha) G_{mk}(^\beta) \psi_i',r'\sum_{l,m} G_{li}(^\alpha) G_{mk}(^\beta) \psi_l'),(r'(^\alpha) *',r'^{(\alpha)*}'),(r'(^\alpha)',r'^{(\alpha)}'),(r'(^\beta)',r'^{(\beta)}'))
line(384,lambda s:s.replace(r'\tilde',r'\hat').replace('i,k','l,m').replace('G_{ii}','G_{li}').replace('G_{kk}','G_{lk}').replace(r'\psi_i \phi_m + \psi_m \phi_i',r'\psi_l \phi_m + \psi_m \phi_l'))
edit(394,(r'$(\chi^2)(G)',r'$\{\chi^2\}(G)'))
edit(393,(r'\sum_G \sum_\alpha',r'\sum_\alpha'))
edit(395,('$A$',r'$\bm{A}$'),('$B$',r'$\bm{B}$'),(r'$A \times B$',r'$\bm{A} \times \bm{B}$'))
edit(398,('G^*','G^g'),(r'e^{2\pi i',r'\e^{2\pi\ii'),('C_{2k}','C_{2h}'))
def groupmath(s):
 return re.sub(r'(?<![A-Za-z\\])([CSDTOVY])(?=[_$ ,\\\']|$)',r'\\bm{\1}',s)
for i in (395,398):
 pages[i]=re.sub(r'\$[^$\n]*\$',lambda m:groupmath(m[0]),pages[i]).replace(r'rotation $\bm{C}_3',r'rotation $C_3')
for i in [396,397,412]:
 pages[i]=re.sub(r'(?m)^(&*)([CDSTOY])(?=[_\x27&])',r'\1\\bm{\2}',pages[i])
def paired(i,label1,label2,combined):
 s=pages[i]
 a=s.index('\n'+label1+'&')+1
 b=s.index('\n'+label2+'&',a)+1
 def merged(x):
  return r'\multirow{2}{*}{$'+x+r'$}'
 pages[i]=s[:a]+'&'.join(merged(x) for x in combined.split('&'))+s[a+len(label1):b]+'&'*label2.count('&')+s[b+len(label2):]
for n,t in [(396,r'E;x+\ii y'),(396,r'E;x+\ii y&E;x+\ii y'),(396,'E_1'),(396,r'E_2;x+\ii y'),(397,'E'),(412,"E'_1"),(412,"G'")]:
 paired(n,t,t.replace('+','-'),t.replace('+',r'\pm '))
def block(i,a,b,t):
 l=raw.splitlines()
 s='\n'.join(l[a-1:b])
 assert s in pages[i],(i,a,b)
 edit(i,(s,t))
def grid(i,a,b,cols,s):
 block(i,a,b,r'\[\begin{array}{'+cols+r'}\toprule'+'\n'+s.strip()+r'\\\bottomrule\end{array}\]')
grid(399,1108,1170,'l|cccccc',r'''
\bm{D}_{3d}&E&2C_3&3U_2&I&2S_6&3\sigma_d\\\midrule
A_{1g}&1&1&1&1&1&1\\
A_{2g}&1&1&-1&1&1&-1\\
E_g&2&-1&0&2&-1&0\\
A_{1u}&1&1&1&-1&-1&-1\\
A_{2u}&1&1&-1&-1&-1&1\\
E_u&2&-1&0&-2&1&0''')
edit(399,('(or $C_i$)','(or $C_s$)'),(r'C_3 \times C_i & D_{2h}',r'C_3 \times C_s & D_{2h}'))
pages[399]=re.sub(r'\$[^$\n]*\$|\\\[\\begin\{aligned\}.+?\\\]',lambda m:groupmath(m[0]),pages[399])
edit(400,('$C_3$',r'$\bm{C}_3$'))
grid(401,1194,1207,'ccccc',r'E&8C_3&3C_2&6\sigma_d&6S_4\\\midrule 3&0&-1&1&-1')
grid(401,1211,1220,'ccc',r'E&2C_3&3\sigma_v\\\midrule 3&0&1')
grid(402,1228,1238,'cccc',r"E&C_2&\sigma_v&\sigma'_v\\\midrule 3&-1&1&1")
pages[401]=movenote(pages[401].replace(r'higher $\parallel$','higher'),'same as or higher','If a symmetry group')
edit(401,('H = H_0',r'\hat H = \hat H_0'),('$H_0$',r'$\hat H_0$'),('$H$',r'$\hat H$'),(r'\mathcal{V}',r'\hat V'))
pages[401]=re.sub(r'\\fn\{If a symmetry group .*?of \$\\hat H\$\.\}',lambda m:m[0].replace(r'\hat H',r'\bm{H}').replace('$G$',r'$\bm{G}$'),pages[401])
for i in [401,402]:
 pages[i]=re.sub(r'\$([TC])_',r'$\\bm{\1}_',pages[i])
edit(402,(r'\int G \psi',r'\int \hat G \psi'),(r'\sum_g',r'\sum_G'))
pages[402]=movenote(pages[402],'integral over all space','That is,')
edit(395,(r'\bm{C} = AB','C = AB'))
edit(403,(r'(\alpha)',r'^{(\alpha)}'),(r'(\beta)',r'^{(\beta)}'),('^{^{','^{'),(')}}',')}'),('operator $f$',r'operator $\hat f$'))
pages[403]=pages[403].replace(r'} f \psi',r'} \hat f \psi')
edit(404,('(z)',r'(\alpha)'),('(a)',r'(\alpha)'),('c_k *','c_k^*'),(r'\mathbf{O}',r'\bm{O}'))
for i in [404,405]:
 edit(i,(r'$\mu$',r'$\bm{\mu}$'))
line(1312,r'\[\begin{gathered}Q_{xy},Q_{xz},Q_{yz}\sim F_2,\qquad Q_{xx}+\epsilon Q_{yy}+\epsilon^2 Q_{zz},\quad Q_{xx}+\epsilon^2 Q_{yy}+\epsilon Q_{zz}\sim E\\(\epsilon=\e^{2\pi\ii/3}).\end{gathered}\]')
line(1320,r'\[Q_{zz}\sim A_{1g};\qquad Q_{xx}-Q_{yy}, Q_{xy}\sim E_g;\qquad Q_{xz}, Q_{yz}\sim E_g.\]')
edit(405,(r'\theta','g'),('d_1,','d_x,'),(r'\mu_1',r'\mu_x'),('$d_z$, $d_y$','$d_x$, $d_y$'),('Q_{xz}, Q_{yy}','Q_{xx}, Q_{yy}'),('$O$',r'$\bm{O}$'),('$D_{3d}',r'$\bm{D}_{3d}'))
pages[405]=re.sub(r'\\left\. (\\begin\{aligned\} \\text\{for .*?\\end\{aligned\}) \\right\\\}',r'\1',pages[405])
edit(406,(r'\mapsto',r'\leftrightarrow'))
pages[406]=re.sub(r'(?<![a-zA-Z\\])([CDK])(?=[_$ ])',r'\\bm{\1}',pages[406])
edit(407,('(a)',r'(\alpha)'),('(b)',r'(\beta)'))
edit(408,(r'\mathbf{K}',r'\bm{K}'),('C_i',r'\bm{C}_i'))
block(409,1380,1405,r'''\[\begin{array}{l|ccc}\toprule
\bm{C}_{\infty v}&E&2C(\phi)&\infty\sigma_v\\\midrule
A_1&1&1&1\\
A_2&1&1&-1\\
E_k&2&2\cos k\phi&0\\\bottomrule
\end{array}\tag{98.5}\]''')
edit(409,('m=-J','M=-J'),(r'\phi$ do, where do',r'\phi\,\dd o$, where $\dd o$'),(r'\infty r',r'\infty v'),(r'group $C_',r'group $\bm{C}_'),(r'symmetry $C_',r'symmetry $\bm{C}_'))
for i in [409,410]:
 edit(i,(r'e^{\pm i\Omega',r'\e^{\pm \ii\Omega'))
edit(410,(r'D_{\infty,h}',r'\bm{D}_{\infty h}'),(r'C_{\infty,v}',r'\bm{C}_{\infty v}'),('C_i',r'\bm{C}_i'))
edit(411,(r"\dagger T'",r"\bm{T}'"),("cyclic. ||","cyclic."),("groups.\n'The groups",r'groups.}\fn{The groups'),("C_2'$","C_i'$"),("C_3'$","C_{3i}'$"),("C_{n'}","C_{nv}'"),(r'e^{\pm ik',r'\e^{\pm\ii k'),(r'e^{\pm 2\pi ik',r'\e^{\pm 2\pi\ii k'))
pages[411]=movenote(movenote(pages[411],r"$\bm{T}'$",'We distinguish'),'are cyclic.','The groups')
pages[411]=re.sub(r'(?<![a-zA-Z\\])([CDST])(?=_(?:n|i|2|4|6|\{3i\}|\{nv\})\x27|[\x27$])',r'\\bm{\1}',pages[411])
edit(413,(r'\chi(C_3^3)',r'\chi(C_3^2)'),('C_4$',r'\bm{C}_i$'),('group $C_n$',r"group $\bm{C}_n'$"),('group $T$',r'group $\bm{T}$'),("$O'$",r"$\bm{O}'$"),('(a)',r'(\alpha)'),(r'e^{\pi i',r'\e^{\pi\ii'),(r'e^{-\pi i',r'\e^{-\pi\ii'))
edit(414,(r'\dagger O',r'\bm{O}'),('$O$',r'$\bm{O}$'))
pages[414]=movenote(pages[414],r'cubic symmetry $\bm{O}$.','For example').split('$J = 0$')[0]+r'''\[\begin{array}{r@{\qquad}l}
J=0&A_1\\
1/2&E'_1\\
1&F_1\\
3/2&G'\\
2&E+F_2\\
5/2&E'_2+G'\\
3&A_2+F_1+F_2\\
\cdots&\cdots
\end{array}\]
'''
save()
