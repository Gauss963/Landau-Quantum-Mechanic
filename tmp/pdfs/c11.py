from base import *

pages[323]=pages[323].split('$\\Lambda = L_1 + L_2$\n')[0]+r'''\[\begin{array}{ll}
\Lambda=L_1+L_2 & \text{twice}\\
\phantom{\Lambda={}}L_1+L_2-1 &\text{four times}\\
\hfill\vdots\hfill &\quad\vdots\\
\phantom{\Lambda={}}L_1-L_2 &2(2L_2+1)\text{ times}\\
\phantom{\Lambda={}}L_1-L_2-1 &2(2L_2+1)\text{ times}\\
\hfill\vdots\hfill &\quad\vdots\\
\phantom{\Lambda={}}1 &2(2L_2+1)\text{ times}\\
\phantom{\Lambda={}}0 &2L_2+1\text{ times}.
\end{array}\]
Remembering that all terms with $\Lambda\ne0$ are doubly degenerate, while those with $\Lambda=0$ are not degenerate, we find that there will be
\[\left.\begin{aligned}
1&\text{ term with }\Lambda=L_1+L_2,\\
2&\text{ terms with }\Lambda=L_1+L_2-1,\\
&\qquad\vdots\\
2L_2+1&\text{ terms with }\Lambda=L_1-L_2,\\
2L_2+1&\text{ terms with }\Lambda=L_1-L_2-1,\\
&\qquad\vdots\\
2L_2+1&\text{ terms with }\Lambda=0;
\end{aligned}\right\}\tag{80.1}\]
'''


splitmath(429,r'- a\xi')
line(590,lambda s:s.replace(r', & \langle',r', \\ \langle').replace(r'\sqrt{[J(J+1)/(2J+1)]}',r'\sqrt{J(J+1)}/(2J+1)'))

save()
