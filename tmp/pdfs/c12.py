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

save()
