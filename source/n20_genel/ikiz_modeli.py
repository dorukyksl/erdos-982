"""Ortak destekte ikizkenar 20-genler: AC tabanı ile eşit iki kenarı karşılaştırır."""
from collections import Counter
from pathlib import Path
import shutil,sys
from eskenar_modeli import CAPS,S,GE,LESS,prepare
from guclu import strengthen
from projeksiyon import add_projection,tighten_projection,independent_projection,independent_tightening


def cases(side):
    if side not in ('uzun','kisa'):raise ValueError(side)
    outer=(6,7) if side=='uzun' else (6,7,8)
    return [(a,b,c) for a in outer for b in (6,7,8) for c in outer if a<=c]


def primary(side,code):
    f=strengthen(CAPS);add_projection(f,CAPS);tighten_projection(f,CAPS)
    def lt(p,x,y):return f.var((LESS,p,x,y))
    f.add(-lt(7,0,14));f.add(-lt(7,14,0))
    if side=='uzun':f.add(lt(0,7,14));f.add(lt(14,7,0))
    elif side=='kisa': f.add(lt(0,14,7));f.add(lt(14,0,7))
    else:raise ValueError(side)
    for (p,q),h in zip(((0,7),(7,0),(14,7)),code):
        f.add(f.var((GE,p,q,h)))
        if h<8:f.add(-f.var((GE,p,q,h+1)))
    return f


def independent(side,code,base,old,target):
    given=list(independent_projection(CAPS))+list(independent_tightening(CAPS))
    for a,c in ((0,14),(14,0)):
        given.append([(-1,(LESS,7,a,c))]); near,far=(7,c) if side=='uzun' else (c,7)
        given.append([(1,(LESS,a,near,far))])
    for p,q,h in zip((0,7,14),(7,0,7),code):
        for t in range(1,9):
            if t==h:given.append([(1,(GE,p,q,t))])
            if t-1==h:given.append([(-1,(GE,p,q,t))])
    f=primary(side,code)
    if set(base.variables)|{v for row in given for _,v in row}!=set(f.variables):raise ValueError('Değişken ayrılığı')
    signed=[tuple(sorted(s*f.variables[v] for s,v in row)) for row in given]
    if Counter(signed)!=Counter(tuple(sorted(row)) for row in f.clauses[len(base.clauses):]):raise ValueError('Madde ayrılığı')
    with old.open() as src,target.open('w') as out:
        src.readline();print('p cnf',len(f.variables),len(f.clauses),file=out)
        for row in sorted(signed):print(*row,0,file=out)
        shutil.copyfileobj(src,out)
    return len(f.variables),len(f.clauses)
