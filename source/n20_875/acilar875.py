"""Açı orta noktası ve çap diski formüllerinin bağımsız iki üretimi."""
from collections import Counter
from itertools import combinations,permutations
from pathlib import Path
from fdt875 import primary as fd_primary, independent as fd_independent
from model875 import CAPS,N,SUPPORT,LESS
import isin,thales


def build(major,second,strict=False):
    f=fd_primary(major,second);units=f.clauses[-3:];del f.clauses[-3:]
    isin.add(f,CAPS,SUPPORT);thales.add(f,CAPS);f.clauses.extend(units)
    if strict:
        edges=[(SUPPORT[i],SUPPORT[(i+1)%3]) for i in range(3)];p,=set(edges[major])&set(edges[second]);x,=set(edges[major])-{p};y,=set(edges[second])-{p}
        f.add(f.var((LESS,p,y,x)))
    return f


def independent(cnf,major,second,strict=False):
    f=build(major,second,strict);fd_independent(cnf,major,second)
    with cnf.open() as src:
        next(src);out=Counter(tuple(map(int,line.split()[:-1])) for line in src)
    def var(*key):return f.variables[key]
    def lt(p,x,y):return var(LESS,p,x,y)
    def inside(p,x,y):return var('in diameter disk',p,min(x,y),max(x,y))
    def mid(p,trip,which):return var('fan midpoint relation',p,*trip,which)
    def add(*lits):out[tuple(sorted(lits))]+=1
    for p in SUPPORT:
        rays=list(range(p+1,N))+list(range(0,p))
        for a,b,c in combinations(rays,3):
            tri=(a,b,c); near,far=(mid(p,tri,d) for d in (0,1));add(-near,-far)
            # Azalan farkın (sağdaki aralık eksi soldaki) eski işareti,
            # tek bir sınırın bir ışın kaydırılmasındaki kesin sonucu belirler.
            for k,x in enumerate(tri):
                pos=rays.index(x)+1
                if pos>=len(rays):continue
                new=tri[:k]+(rays[pos],)+tri[k+1:]
                if len(set(new))<3:continue
                if k==1:add(near,mid(p,new,1))
                else:add(far,mid(p,new,0))
            for x,y,k in ((a,c,0),(c,a,1)):
                radial_upper=lt(p,x,y);radial_lower=lt(p,y,x)
                target=lt(b,x,y);opposite=lt(b,y,x)
                closer=mid(p,tri,k);further=mid(p,tri,1-k)
                add(radial_upper,radial_lower,-target,closer);add(radial_upper,radial_lower,-closer,target)
                except_close=lt(p,x,b)
                add(radial_lower,except_close,-closer,target);add(radial_lower,except_close,further,-opposite)
                add(-radial_upper,except_close,further,target)
    for p in range(N):
        rays=list(range(p+1,N))+list(range(p))
        for a,c in combinations(rays,2):
            val=inside(p,a,c);add(-val,lt(a,p,c));add(-val,lt(c,p,a))
            l,r=rays.index(a),rays.index(c)
            if l:add(-val,inside(p,rays[l-1],c))
            if r+1<len(rays):add(-val,inside(p,a,rays[r+1]))
        for a,b,c in combinations(rays,3):
            add(-inside(p,a,b),-inside(p,b,c));add(lt(p,c,b),lt(p,a,b),inside(b,a,c))
    for verts in combinations(range(N),4):
        add(*(inside(p,verts[i-1],verts[(i+1)%4]) for i,p in enumerate(verts)))
    for a,c in combinations(range(N),2):
        for x,y in permutations(set(range(N))-{a,c},2):add(-inside(x,a,c),lt(a,x,y),lt(c,x,y),inside(y,a,c))
    for s,t in zip(SUPPORT,CAPS):
        cap=[(s+i)%N for i in range(t+1)]
        for a,b,c in combinations(cap,3):add(inside(b,a,c))
    if strict:
        high=set((SUPPORT[major],SUPPORT[(major+1)%3]));low=set((SUPPORT[second],SUPPORT[(second+1)%3]));p,=high&low;x,=low-{p};y,=high-{p};add(lt(p,x,y))
    check=Counter(tuple(sorted(c)) for c in f.clauses)
    if out!=check:raise RuntimeError((list((out-check).items())[:4],list((check-out).items())[:4]))
    with cnf.open('w') as f2:
        print('p cnf',len(f.variables),sum(out.values()),file=f2)
        for cl,n in sorted(out.items()):
            for _ in range(n):print(*cl,0,file=f2)
    return len(f.variables),sum(out.values())
