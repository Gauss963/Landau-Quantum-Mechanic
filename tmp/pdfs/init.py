from pathlib import Path
import re
q=Path('tmp/pdfs')
r=Path('../v9-Statistical-Physics-2')
v=Path('../v5-Statistical-Physics-1')
main=(r/'main.tex').read_text().replace('Vol. 9','Vol. 3').replace('STATISTICAL PHYSICS, PART 2 (Theory of the Condensed State)','QUANTUM MECHANICS (Non-relativistic Theory)').replace('STATISTICAL PHYSICS, PART 2','QUANTUM MECHANICS').replace('Statistical Physics, Part 2, Volume 9','Quantum Mechanics (Non-relativistic Theory), Volume 3').replace('E. M. Lifshitz and L. P. Pitaevskii','L. D. Landau and E. M. Lifshitz').replace(r'E.\,M.~LIFSHITZ \and L.\,P.~PITAEVSKI\u{I}',r'L.\,D.~LANDAU \and E.\,M.~LIFSHITZ')
main=re.sub(r'^\\runningtitle.*\n','',main,flags=re.M)
for n,t in {6:'The classical limit',9:'Differentiation of operators with respect to time',36:'Coulomb field in spherical polar coordinates',37:'Coulomb field in parabolic coordinates',41:'Perturbations acting for a finite time',42:'Transitions under a periodic perturbation',49:'Quasi-classical motion in a central field',53:'Transitions under adiabatic perturbations',57:'Wave functions for arbitrary spin',61:'Indistinguishability of similar particles',71:'Outer electrons near the nucleus',82:'Singlet terms in the diatomic molecule',96:'Irreducible representations and classification of terms',102:'Stability of symmetrical configurations',104:'Interaction of vibrations and rotation',130:'Scattering in the momentum representation',136:'Wave functions of the continuous spectrum',142:'Elastic scattering with inelastic processes',144:'The scattering matrix with reactions',147:'Cross-sections near the reaction threshold',148:'Inelastic collisions of fast electrons with atoms',150:'Inelastic collisions of heavy particles with atoms'}.items():
 main=main.replace(r'\renewcommand{\chaptermark}',r'\runningtitle{%d}{%s}'%(n,t)+'\n'+r'\renewcommand{\chaptermark}')
main=main.replace('3.1em','3.55em').replace('3.3em','3.65em')
main=main.replace(r'\backmatter',''.join(r'\input{chapter%d}'%i+'\n' for i in range(10,19))+r'\input{appendix}'+'\n'+r'\backmatter')
main=main.replace(r'\input{preface}',r'''\thispagestyle{empty}\noindent\textsf{This page intentionally left blank}\clearpage
\input{preface}''').replace(r'\input{notation}',r'''\input{notation}
\clearpage\thispagestyle{empty}\noindent\textsf{This page intentionally left blank}\clearpage''')
Path('main.tex').write_text(main)
cov=(r/'cover.tex').read_text();data=Path('cover/Quantum-Mechanics.tex').read_text()
Path('cover.tex').write_text(cov[:cov.index(r'\def\coColors')]+data[data.index(r'\def\coColors'):data.index(r'\input')]+cov[cov.index(r'\newfontfamily'):])
Path('diagram-styles.tex').write_text((r/'diagram-styles.tex').read_text().split('% Green functions')[0])
Path('tools/chapter.py').write_text((r/'tools/chapter.py').read_text().replace('range(1, 10)','range(1, 19)'))
sec=[];starts=[0];titles=['']
for l in (q/'toc').read_text().splitlines():
 p,lev,t=l.split(' ',2)
 if t.startswith('CHAPTER'):
  starts.append(int(p));t=t.split('. ',1)[1].title().replace(' Of ',' of ').replace(' In A ',' in a ').replace('Schrodinger\'S',"Schrödinger's")
  titles.append(t)
 if lev=='2':
  t=t.replace('Schrodinger','Schrödinger').replace("Bom's","Born's").replace('Thomas-Fermi','Thomas--Fermi').replace('terms.Case','terms. Case').replace('Λ',r'\texorpdfstring{$\Lambda$}{Lambda}')
  sec.append(p+' '+t)
starts.extend([668,688]);titles.append('Mathematical Appendices')
(q/'sections').write_text('\n'.join(sec)+'\n')
print(starts,titles)
cfg=(q/'config.py').read_text()
cfg=cfg[:cfg.index('starts=')]+f'starts={starts!r}\ntitles={titles!r}\n'+cfg[cfg.index('def texfile'):cfg.index('figpages=')]+'figpages=[]\n'+cfg[cfg.index('def final'):]
cfg=cfg.replace(r'§(\d+)',r'§(\d+|[a-f])').replace("if i else 'introduction.tex'","if i!=19 else 'appendix.tex'")
(q/'config.py').write_text(cfg)
