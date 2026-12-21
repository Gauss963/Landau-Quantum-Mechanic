from config import *
n=689
ls=['']+(root/f'layer/{n}.txt').read_text().strip().splitlines()
def replace(k,l):ls[k]=l
def multi(k,j,t):ls[k:j+1]=[t]+['']*(j-k)
def depth(k,j,d=2):
 for i in range(k,j+1):ls[i]='>'*d+ls[i]
replace(1,'')
replace(2,ls[2].replace('Degencracy','Degeneracy'))
depth(4,4,1)
replace(13,ls[13]+'., 371')
multi(21,23,'Dummy indices 208')
replace(28,ls[28]+'.')
replace(33,'states in the atom 252 ff.')
replace(34,ls[34]+' 300 ff.')
depth(35,35)
depth(39,45)
depth(44,44,1)
replace(42,'>>hydrogen-like 256-7')
multi(46,51,'''> >in potential well 65
>>in quasi-classical case 173-5
>>vibrational 405-7
>>virtual 554
>>width of 159, 559, 610
representation 33 n.'''.replace('> >','>>'))
multi(55,69,'''states 253
Eulerian angles 216
Even--even nuclei 486
Even states 97
of molecules 301
Exchange
integral 233
interaction 232, 572''')
replace(70,chr(96)*2+"Fall'' to the centre 54, 114-17")
replace(71,'Fermi(--Dirac) statistics 228')
depth(88,88,1)
depth(97,104)
multi(112,113,'representation of 370-85; see also Representation of group')
depth(116,116)
(root/f'ix{n}').write_text('\n'.join(l for l in ls if l))
