"""(7,7,6) eşkenar destekleri için geometrik projeksiyon düzenini kur ve bağımsız karşılaştır."""
from pathlib import Path
from collections import Counter
import sys,shutil
HERE=Path(__file__).resolve().parent
sys.path.insert(0,str(HERE.parent/'devam'))
from guclu import strengthen
from model_devam import LESS
from bagimsiz import compare_and_write,path_avoiding

S=(0,7,14)
CAPS=(7,7,6)
N=20
HEIGHT='height below'
STEP='outward step'
GE='rank at least'


def cases():
    return [(a,b,c) for a in (6,7,8) for b in (6,7,8) for c in (6,7,8) if a<=c]


def primary(code):
    f=strengthen(CAPS)
    def lt(p,x,y):return f.var((LESS,p,x,y))
    def level(p,x,t):return f.var((GE,p,x,t))
    for i,p in enumerate(S):
        a,b=S[(i-1)%3],S[(i+1)%3]
        f.add(-lt(p,a,b)); f.add(-lt(p,b,a))
    for i,(p,h) in enumerate(zip(S,code)):
        q=S[(i+1)%3];f.add(level(p,q,h))
        if h<8:f.add(-level(p,q,h+1))
    for j,p in enumerate(S):
        a,b=S[(j-1)%3],S[(j+1)%3]
        left=[(p-i)%N for i in range(1,CAPS[(j-1)%3]+1)]
        right=[(p+i)%N for i in range(1,CAPS[j]+1)]
        def higher(x,y):return f.var((HEIGHT,p,x,y))
        def step(q):return f.var((STEP,p,q))
        for seq,opp in [(left,b),(right,a)]:
            for idx,q in enumerate(seq[:-1]):
                f.add(step(q),lt(opp,seq[-1],q))
                if idx+1<len(seq)-1:f.add(step(q),-step(seq[idx+1]))
        for i,x in enumerate(left):
            for t,y in enumerate(right):
                f.add(-higher(x,y),-higher(y,x))
                if i+1<len(left): f.add(higher(x,y),higher(y,left[i+1]))
                if t+1<len(right): f.add(higher(y,x),higher(x,right[t+1]))
                if i+1<len(left): f.add(higher(x,y),-step(x),lt(y,x,left[i+1]))
                if t+1<len(right):f.add(higher(y,x),-step(y),lt(x,y,right[t+1]))
                if x==a and y!=b:f.add(higher(y,x))
                if y==b and x!=a:f.add(higher(x,y))
                if x==a and y==b:f.add(-higher(x,y));f.add(-higher(y,x))
    return f


def independent_rules():
    def pos(*v):return (1,v)
    def neg(*v):return (-1,v)
    # Konumu saymak yerine destek üçgeninin yönlendirilmiş iki yolunu çıkar.
    for p in S:
        neighbors=[q for q in S if q!=p]
        a=next(q for q in neighbors if (p-q)%N<10)
        b=next(q for q in neighbors if (q-p)%N<10)
        yield [neg(LESS,p,a,b)];yield [neg(LESS,p,b,a)]
        l=path_avoiding(N,p,a,b)[1:];r=path_avoiding(N,p,b,a)[1:]
        for side,opp in [(l,r),(r,l)]:
            for u,v in zip(side,side[1:]):
                yield [pos(STEP,p,u),pos(LESS,opp[-1],side[-1],u)]
                if v!=side[-1]:yield [neg(STEP,p,v),pos(STEP,p,u)]
                for z in opp:
                    yield [pos(HEIGHT,p,u,z),pos(HEIGHT,p,z,v)]
                    yield [pos(LESS,z,u,v),neg(STEP,p,u),pos(HEIGHT,p,u,z)]
            for z in opp[:-1]:yield [pos(HEIGHT,p,z,side[-1])]
            yield [neg(HEIGHT,p,side[-1],opp[-1])]
        for u in l:
            for v in r:yield [neg(HEIGHT,p,u,v),neg(HEIGHT,p,v,u)]


def prepare(directory):
    base=strengthen(CAPS); old=directory/'base.cnf'
    compare_and_write(CAPS,True,base,old)
    return base,old


def independent(code,base,old,target):
    given=list(independent_rules());f=primary(code)
    for j,p in enumerate(S):
        q=S[(j+1)%3];h=code[j]
        for t in range(1,9):
            if t==h:given.append([(1,(GE,p,q,t))])
            if t==h+1:given.append([(-1,(GE,p,q,t))])
    sym=set(base.variables)|{v for row in given for _,v in row}
    if sym!=set(f.variables):raise RuntimeError('Farklı değişkenler')
    additions=[tuple(sorted(s*f.variables[v] for s,v in row)) for row in given]
    if Counter(tuple(sorted(row)) for row in f.clauses[len(base.clauses):])!=Counter(additions):
        raise RuntimeError('Eşkenar modelin bağımsız üretimi uyuşmuyor')
    with old.open() as src,target.open('w') as out:
        src.readline();print('p cnf',len(f.variables),len(f.clauses),file=out)
        for row in sorted(additions):print(*row,0,file=out)
        shutil.copyfileobj(src,out)
    return len(f.variables),len(f.clauses)
