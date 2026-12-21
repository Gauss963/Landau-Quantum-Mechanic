from pathlib import Path
import re
p=Path('../v5-Statistical-Physics-1/publication.tex').read_text().replace('Volume 5','Volume 3').replace('STATISTICAL PHYSICS','QUANTUM MECHANICS').replace('Part 1','Non-relativistic Theory')
p=re.sub('Volume 3 & .*\n','',p).replace('Volume 6 &',r'Volume 5 & Statistical Physics, Part 1, 3rd Edition\\'+'\nVolume 6 &')
p=p.replace(r'\vspace{2.6em}',r'\bigskip{\Large\scshape Non-relativistic Theory\par}\vspace{2.6em}')
p=p[:p.index(r'\textsc{Non-relativistic')]+p[p.index(r'\emph{Translated'):]
p=p.replace(r'M. J. KEARSLEY\par',r'J. S. BELL\par'+'\n'+r'\vspace{2em}\emph{Third edition, revised and enlarged}\par')
p=p[:p.index(r'{\large ELSEVIER')]+p[p.index(r'\bigskip'+'\n'+r'{\sffamily\footnotesize AMSTERDAM'):]
p=p[:p.index('First published')]+r'''First published in English 1958\\
Reprinted 1959, 1962\\
Second revised edition 1965\\
Third revised edition 1977\\
Reprinted 1981, 1985, 1987, 1989, 1991 (with corrections), 1994,\\
\quad 1998, 1999, 2000, 2002, 2003, 2005 (twice)

Copyright \textcopyright{} 1958, 1965, 1977, Elsevier Ltd. All rights reserved

'''+p[p.index('No part of'):]
p=p.replace('statutory','statutory').replace('published.','publisher').replace("Elsevier's Science and Technology Right ",r"Elsevier's Science \& Technology Rights ").replace('(+44) (0)','(+44)').replace('843830;','843830,').replace('853333;','853333,').replace('Permissions’.','Permissions’').replace('Cataloging','Cataloguing').replace('3372 7','3539 8').replace('all Butterworth','all Elsevier Butterworth').replace('publication visit','publications visit').replace(r'\textbullet\ ',r'\enspace ')
Path('publication.tex').write_text(p)
q=Path('tmp/pdfs')
out=''
for i,title,stop,pars,author in [
(12,'From the Preface to the First English Edition','Institute of Physical Problems',['1. Mechanics','Of these,','The scope','We have tried','We attempt','The present volume'],r'''\emph{Institute of Physical Problems}\hfill L. D. \textsc{Landau}\\
\emph{USSR Academy of Sciences}\hfill E. M. \textsc{Lifshitz}\\
August 1956'''),
(13,'Preface to the Second English Edition','L. D. Lanpau',['We should','Our sincere','Finally,'],r'''\hfill L. D. \textsc{Landau}\\
October 1964\hfill E. M. \textsc{Lifshitz}'''),
(14,'Preface to the Third Russian Edition','Moscow',['For the third','Landau’s','As when','The whole'],r'''\emph{Moscow}\hfill E. M. \textsc{Lifshitz}\\November 1973'''),
(15,"Editor's Preface to the Fourth Russian Edition",'May 1988',['I am grateful'],r'May 1988\hfill L. P. \textsc{Pitaevski\u{\i}}')]:
 s=(q/'layer'/f'{i:03}.txt').read_text().split(stop)[0].split('\n',2)[2]
 s=s.replace('self-\n','self- ').replace('-\n','').replace('self- ','self-').replace('\n',' ').replace('Tue present','The present').replace('“‘on','“on').replace('reference, Even','reference. Even').replace('| have','I have')
 for a in pars:s=s.replace(' '+a,'\n\n'+a)
 if i==12:
  s=s.replace('Theoretical Physics',r'\emph{Theoretical Physics}')
  s=re.sub(r'(?<=\d\. )([^.:]+)([.:])',r'\\emph{\1}\2',s)
 if i==13:s=s.replace('skii',r'ski\u{\i}')
 if i==14:s=s.replace('Course of Theoretical Physics',r'\emph{Course of Theoretical Physics}')
 if i==15:s=s.replace('Quantum Mechanics',r'\emph{Quantum Mechanics}')
 s=re.sub('^[a-zA-Z]+',lambda m:r'\lead{'+m[0].title()+'}',s)
 out+='% Source PDF '+str(i)+'\n'+r'\frontchapter{'+title+'}\n'+s.strip()+'\n\n'+r'\medskip\noindent '+author+'\\par\n'
Path('preface.tex').write_text(out)
