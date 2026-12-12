"""BA=BC>CA durumunda uçların ve gerekirse kısa kirişin sıra değerleri."""
from collections import Counter
from itertools import product
from pathlib import Path
import shutil
from ucgenleme import first, independent, ROOT

CAPS=(7,7,6);RANK='rank at least'

def ranges():return [(a,b,c) for a,b,c in product(range(6,9),repeat=3) if a<=c]

def subcases(code):
    a,_,c=code
    return [(i,j) for i in range(5,a) for j in range(5,c) if a<c or i<=j]

def decode(tag):
    parts=tag.split('_');code=tuple(map(int,parts[0]));sub=tuple(map(int,parts[1])) if len(parts)>=2 else None
    if len(parts)>3 or code not in ranges() or (sub is not None and sub not in subcases(code)):raise ValueError(tag)
    if len(parts)==3 and (code[0]!=7 or sub[0]!=6 or parts[2] not in {'m'+str(h) for h in range(7)}):raise ValueError(tag)
    return code,sub

def first_extra(f,tag):
    code,sub=decode(tag);units=[]
    values=list(zip(((0,7),(7,0),(14,7)),code))
    if sub is not None:values+=list(zip(((0,14),(14,0)),sub))
    for (p,q),r in values:
        units.append((f.variables[RANK,p,q,r],))
        if r<8:units.append((-f.variables[RANK,p,q,r+1],))
    if len(tag.split('_'))==3:
        skip=int(tag.split('_')[2][1:])
        for j,r in enumerate([h for h in range(8) if h!=skip],1):
            if r:units.append((f.variables[RANK,0,j,r],))
            if r<8:units.append((-f.variables[RANK,0,j,r+1],))
    return units

def primary(tag):
    f=first(CAPS,'tie_long');f.clauses.extend(first_extra(f,tag));return f

def second(tag,target,base):
    f=first(CAPS,'tie_long');code,sub=decode(tag);limits={(14,7):code[2],(0,7):code[0],(7,0):code[1]}
    if sub is not None:limits.update({(14,0):sub[1],(0,14):sub[0]})
    extra=[]
    for (p,q),r in limits.items():
        for h in range(1,9):
            if h==r:extra.append((f.variables[RANK,p,q,h],))
            if h==r+1:extra.append((-f.variables[RANK,p,q,h],))
    if len(tag.split('_'))==3:
        skip=int(tag.split('_')[2][1:])
        for x in range(1,8):
            bound=x-1+int(x-1>=skip)
            for h in range(1,9):
                if h==bound:extra.append((f.variables[RANK,0,x,h],))
                if h==bound+1:extra.append((-f.variables[RANK,0,x,h],))
    if Counter(extra)!=Counter(first_extra(f,tag)):raise ValueError(tag)
    with base.open() as src,target.open('w') as out:
        _,_,n,c=src.readline().split();print('p cnf',n,int(c)+len(extra),file=out)
        for cl in sorted(extra):print(*cl,0,file=out)
        shutil.copyfileobj(src,out)
    return int(n),int(c)+len(extra)
