from importlib.util import spec_from_file_location, module_from_spec
from time import perf_counter as tim
import os
from os import system

def load_algo(name):
    for ext in ('.pyc', '.py'):
        path = os.path.join('algo', name + ext)
        if os.path.exists(path):
            spec = spec_from_file_location("algo_" + name, path)
            module = module_from_spec(spec)
            spec.loader.exec_module(module)
            return module
    raise FileNotFoundError(f"Bot module '{name}' not found in algo/")

def fin(pl,note):
    global al1wc,al2wc
    print('____________________')
    print(shw_biome())
    print("Natija >>>")
    if pl=='X':print(pt[0],"Algoritmi G'alaba qozondi !");winner=pt[0];al1wc+=1
    elif pl=='O':print(pt[1],"Algoritmi G'alaba qozondi !");winner=pt[1];al2wc+=1
    elif pl=='DR':print('DurRANG');winner="Durrang!";al1wc+=1;al2wc+=1
    if note:
        print('Algo xato o\'ynadi :',note)
    print("O'ratacha tezlik >>>")
    avg1 = al1s / al1c if al1c else 0.0
    avg2 = al2s / al2c if al2c else 0.0
    print(pt[0], avg1, al1c, 'yurish')
    print(pt[1], avg2, al2c, 'yurish')
    print(pt[avg1 > avg2], 'tezroq')
    print('____________________')
    return winner

def shw_biome():
    biome=''
    for i in board:
        biome+=' '.join(i)+'\n'
    return biome

def checkthisout():
    k=board
    if k[0][0] == k[1][1] == k[2][2] != '.':
        j=k[1][1]
        k[0][0] = k[1][1] = k[2][2]='\\'
        return j
    if k[0][2] == k[1][1] == k[2][0] != '.':
        j=k[1][1]
        k[0][2] = k[1][1] = k[2][0]='/'
        return j
    full=0
    for i in range(3):
        if k[i][0] == k[i][1] == k[i][2] != '.':
            j=k[i][1]
            k[i][0] = k[i][1] = k[i][2]='-'
            return j
        if k[0][i] == k[1][i] == k[2][i] != '.':
            j=k[1][i]
            k[0][i] = k[1][i] = k[2][i]='|'
            return j
        full+=('.' not in k[i])
    if full==3:return "DR"

with open(os.path.join('algo', 'algo.dat'), 'r') as f:
    pt = [line.strip() for line in f.read().splitlines() if line.strip()]

al1 = load_algo(pt[0])
al2 = load_algo(pt[1])

al1wc=0
al2wc=0
for i in range(int(pt[2])):
    board=[['.','.','.'],['.','.','.'],['.','.','.']]
    al1s,al2s=0,0
    al1c,al2c=0,0
    while 1:
        try:
            al1c+=1
            st=tim()
            al1m=al1.main(shw_biome(),'X')
            al1s+=tim()-st
            if board[int(al1m//10)-1][al1m%10-1]!='.':fin('O','Xato joylashtirish(Bu joyda belgi mavjud)');break
            board[int(al1m//10)-1][al1m%10-1]='X'
        except:fin('O','ERR');break
        if (ch:=checkthisout()):fin(ch,'Yaxshi taktika');break
        
        try:
            al2c+=1
            st=tim()
            al2m=al2.main(shw_biome(),'O')
            al2s+=tim()-st
            if board[int(al2m//10)-1][al2m%10-1]!='.':fin('X','Xato joylashtirish(Bu joyda belgi mavjud)');break
            board[int(al2m//10)-1][al2m%10-1]='O'
        except:fin('X','ERR');break

        if (ch:=checkthisout()):fin(ch,'');break
print('X ->',pt[0])
print('O ->',pt[1])
print(pt[0],al1wc)
print(pt[1],al2wc)
print('____________________')
print('Durrang' if al2wc==al1wc else (pt[al2wc>al1wc], "Algoritmi G'alaba qozondi !"))
if os.name == 'nt':
    system("pause")