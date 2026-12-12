"""İki yedi-kapın ortak ucunu kesin sıralarla bölme."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from ucgenleme import first, independent, ROOT

CAPS=(7,7,6);SHORTER='distance to x less than distance to y';RANK='rank at least'

def main_units(f,tag):
    units=[]
    for i,j in combinations(range(1,8),2):
        units.append((-f.variables[SHORTER,7,7+i,7-i],-f.variables[SHORTER,7,7-j,7+j]))
    def fix(x,r):
        if r:units.append((f.variables[RANK,7,x,r],))
        if r<8:units.append((-f.variables[RANK,7,x,r+1],))
    if tag.startswith('B'):
        sm,big=map(int,tag[1:]);fix(14,sm);fix(0,big)
    else:
        gap=int(tag[1:]);fix(0,8)
        for i,r in enumerate([j for j in range(8) if j!=gap],1):fix(7+i,r)
    return units


def second_units(f,tag):
    ids=f.variables;out=[]
    for j in range(2,8):
        for i in range(1,j):out.append((-ids[SHORTER,7,7-j,7+j],-ids[SHORTER,7,7+i,7-i]))
    if tag.startswith('B'):
        bounds={0:int(tag[2]),14:int(tag[1])}
    else:
        omit=int(tag[1:]);bounds={0:8};bounds.update({7+i:(i if i-1>=omit else i-1) for i in range(1,8)})
    for node,height in bounds.items():
        for h in range(1,9):
            if h==height:out.append((ids[RANK,7,node,h],))
            if h==height+1:out.append((-ids[RANK,7,node,h],))
    return out


def primary(tag):
    f=first(CAPS,'strict');f.clauses.extend(main_units(f,tag));return f


def second(tag,file,base):
    f=first(CAPS,'strict');expected=main_units(f,tag);actual=second_units(f,tag)
    if Counter(tuple(sorted(c)) for c in actual)!=Counter(tuple(sorted(c)) for c in expected):raise ValueError(tag)
    with base.open() as src,file.open('w') as out:
        _,_,n,k=src.readline().split();print('p cnf',n,int(k)+len(actual),file=out)
        for c in sorted(actual):print(*c,0,file=out)
        import shutil;shutil.copyfileobj(src,out)
    return int(n),int(k)+len(actual)
