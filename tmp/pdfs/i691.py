from config import *
n=691
ls=['']+(root/f'layer/{n}.txt').read_text().strip().splitlines()
def replace(k,l):ls[k]=l
def multi(k,j,t):ls[k:j+1]=[t]+['']*(j-k)
def depth(k,j,d=2):
 for i in range(k,j+1):ls[i]='>'*d+ls[i]
replace(1,'')
replace(5,'Multiplet')
replace(8,'splitting 252, 322')
replace(15,'$9j$-symbol 449-50')
multi(30,31,ls[30]+' '+ls[31])
replace(35,'Odd--odd nuclei 486')
replace(41,'addition of 13\nannihilation 243')
replace(51,'>Hermitian 11')
depth(52,52,1)
multi(58,59,'')
replace(73,'Oscillation theorem 60-1')
replace(74,'Oscillator')
depth(77,77)
replace(89,'Paschen--Back effect 467, 468')
replace(115,'in quasi-classical case 179-85, 191-5')
replace(116,'Potential scattering 562, 611')
(root/f'ix{n}').write_text('\n'.join(l for l in ls if l))
