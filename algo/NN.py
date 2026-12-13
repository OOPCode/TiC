""" 
Not Named yet
"""
isfirst=None
enemy=None
area=None

def protect():
    return 1

def selector(ch:list):
    for x,y in ch:
        if area[x][y]=='.':return (x+1)*10+(y+1)
    return False

def main(areas:str,char) -> int:
    global isfirst,enemy,area
    area=list(map(lambda x:x.split(' '),areas.split('\n')))
    if isfirst==None:
        enemy="O" if char=="X" else "X"
        if (-1==areas.find(enemy)):
            if j:=selector(((1,1),)):return j
        selector(((0,0),(0,2),(2,0),(2,2)))
        isfirst=False
    
    
    return 1




terr=""". . .
. . .
. . ."""

print(main(terr,'X'))
