## Mohammad Arafiq (241331017)
import math

# parameter global
a = float(input('Masukkan nilai a: '))
b = float(input('Masukkan nilai b: '))
c = float(input('Masukkan nilai c: '))

def pers_kuadrat(a,b,c):
    if a == 0 and b == 0: # untuk a = 0 dan b == 0
        print('Persamaan tersebut bukanlah suatu persamaan')
    elif a == 0 and b != 0: # untuk a = 0 dan b != 0 (persamaan linear) 
        x = -c/b # parameter local
        print(f'Persamaan tersebut adalah persamaan linear dengan titik x = {x}')
    else:
        d = (b**2) - (4*a*c) # parameter local
        print(f'Diskriminan (d) sebesar: {d}')
        if d < 0: # bilangan imajiner
            print('Hasil persamaan kuadrat tersebut bukanlah bilangan real (imajiner)')
        elif d > 0: # bilangan real
            x1 = (-b + math.sqrt(d))/(2*a) # parameter local
            x2 = (-b - math.sqrt(d))/(2*a) # parameter local
            print(f'Persamaan tersebut merupakan persamaan kuadrat dengan dua titik x\n x1 = {x1} dan x2 = {x2}')
        else:
            x = -b/(2*a) # parameter local
            print(f'Persamaan tersebut memiliki dua akar yang sama, yaitu x1 = x2 = {x}')

pers_kuadrat(a,b,c) # memanggil fungsi