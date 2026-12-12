"""Önceki güçlü modele ortak desteğin iki koşusunu birlikte sabitleyen maddeleri ekler."""
from itertools import combinations
from pathlib import Path
import sys

HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'devam'))
from model_devam import LESS
from guclu import strengthen
from bagimsiz import compare_and_write

CAPS=(8,8,4)
P=8
GE='rank at least'


def branches():
    return [(g,h) for g in range(9) for h in range(g,9)]


def primary(base,g,h):
    if not (0 <= g <= h < 9):
        raise ValueError('Geçersiz ortak destek dalı')
    def var(key):return base.variables[key]
    result=[(-var((LESS,P,P-i,P+i)),) for i in range(1,9)]
    for step,missing in ((-1,g),(1,h)):
        for j,value in enumerate([x for x in range(9) if x!=missing],1):
            point=P+step*j
            if value:result.append((var((GE,P,point,value)),))
            if value<8:result.append((-var((GE,P,point,value+1)),))
    return result


def make(g,h):
    f=strengthen(CAPS)
    for cl in primary(f,g,h): f.add(*cl)
    return f


def independent_table():
    # Her gerçek artan 8-liye, 9 seviyenin sıralı bir 8'li altkümesi karşılık gelir.
    levels=set(range(9)); table={}
    for left in combinations(range(9),8):
        for right in combinations(range(9),8):
            if all(a>=b for a,b in zip(left,right)):
                g,=levels-set(left); h,=levels-set(right)
                table[g,h]=(left,right)
            elif not all(a<=b for a,b in zip(left,right)):
                raise ValueError('Karşılaştırılamayan koşu çifti')
    if set(table)!=set(branches()):raise ValueError('Dallar örtüşmüyor')
    return table


def add_independent(numeration,g,h):
    left,right=independent_table()[g,h]
    signs=[(-numeration[(LESS,8,16-v,v)],) for v in range(9,17)]
    for seq,vertices in [(left,range(7,-1,-1)),(right,range(9,17))]:
        for v,level in zip(vertices,seq):
            for t in range(1,9):
                if t==level:signs.append((numeration[(GE,8,v,t)],))
                if t-1==level:signs.append((-numeration[(GE,8,v,t)],))
    return signs


def independent(f,g,h,basepath,target):
    from collections import Counter
    a=primary(f,g,h); b=add_independent(f.variables,g,h)
    if Counter(a)!=Counter(b):raise RuntimeError('Ortak destek maddeleri uyuşmadı')
    with basepath.open() as src,target.open('w') as out:
        _,_,n,k=src.readline().split();print('p cnf',n,int(k)+len(b),file=out)
        for clause in sorted(b):print(*clause,0,file=out)
        from shutil import copyfileobj
        copyfileobj(src,out)
    return int(n),int(k)+len(b)


def prepare(directory):
    f=strengthen(CAPS);basepath=directory/'temel.cnf'
    compare_and_write(CAPS,True,f,basepath)
    return f,basepath
