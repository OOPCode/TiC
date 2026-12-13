""" 
Random Based stupid Algorithm
"""
from random import randint

def main(area:str,trash):
    area=list(map(lambda x:x.split(' '),area.split('\n')))
    for i in range(3):
        if '.' in area[i]:
            while 1:
                if area[i][(garb:=randint(0,2))]=='.':return (i+1)*10+(garb+1)
    print("bo'sh joy yo'q !?")