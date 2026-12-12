"""Değişken kap ölçülerinde tüm-içeren disk modelinin iki ayrı üretimi."""
from collections import Counter
from itertools import combinations
from pathlib import Path
import sys

ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'n20_875'))
import fdt875, acilar875, yaricap_aktar
from model875 import LESS


def parameters(caps):
    # Bu iki modülün geometrisi üç pozitif kap uzunluğu cinsindendir. 875 kopyasının
    # varsayılan etiketleri yerine seçilen üçlünün etiketleri kullanılır.
    supports=(0,caps[0],caps[0]+caps[1]);n=sum(caps)
    if n!=20:raise ValueError('Bu sonlu sertifika ailesi yirmi köşe içindir')
    for module in (fdt875,acilar875):
        module.CAPS=caps;module.SUPPORT=supports;module.N=n
    return supports


def first(caps,kind):
    A,B,C=parameters(caps);major=(kind!='tie_long');second=(kind!='tie_short')
    f=acilar875.build(0,1,major);size=3+int(major);units=f.clauses[-size:];del f.clauses[-size:]
    yaricap_aktar.add(f,caps,True);f.clauses.extend(units[:3])
    if second:f.add(f.var((LESS,C,A,B)))
    if major:f.clauses.append(units[-1])
    if kind=='tie_short':f.add(-f.var((LESS,C,A,B)))
    if kind=='tie_long':f.add(-f.var((LESS,B,C,A)))
    if kind not in ('strict','tie_long','tie_short'):raise ValueError(kind)
    return f


def independent(caps,kind,target):
    """İkinci FDT yapımı + üçlü ve yay kümelerinden koşulları yeniden çıkarma."""
    a0,b0,c0=parameters(caps);n=sum(caps);supports=(a0,b0,c0)
    acilar875.independent(target,0,1,kind!='tie_long');f=first(caps,kind)
    def lt(p,x,y):return f.variables[LESS,p,x,y]
    with target.open() as inp:
        next(inp);cs=Counter(tuple(map(int,row.split()[:-1])) for row in inp)
    def add(*lits):cs[tuple(sorted(lits))]+=1
    if kind!='tie_short':add(lt(c0,a0,b0))
    if kind=='tie_short':add(-lt(c0,a0,b0))
    if kind=='tie_long':add(-lt(b0,c0,a0))
    for m,width in enumerate(caps):
        ring=[(supports[m]+j)%n for j in range(width+1)];w0=supports[m-1]
        for a,b,c in combinations(ring,3):
            node=f.variables[fdt875.triangle(a,b,c)]
            for vertex,other,opposite in ((a,b,c),(c,b,a)):
                lo,hi=sorted([ring.index(vertex),ring.index(other)]);inner=ring[lo+1:hi]
                distant=[p for p in range(n) if p==opposite or (p-a)%n>(c-a)%n]
                for x in inner:
                    for z in distant:add(-node,lt(other,opposite,x),lt(vertex,x,z),lt(other,x,z))
        for a,c in combinations(ring,2):
            span=(c-a)%n;root=span==width
            if not root and span<4:continue
            xs=[x for x in range(n) if 0<(x-a)%n<span]; outside=[x for x in range(n) if (x-a)%n>span]
            for w in outside:
                guards=[] if root else [-f.variables[fdt875.edge(a,c)]]
                if not root or w!=w0:guards.append(f.variables['in diameter disk',w,min(a,c),max(a,c)])
                for u,v in ((a,c),(c,a)):
                    forward=0<(w-v)%n<(u-v)%n
                    until=[q for q in outside if (0<(q-v)%n<=(w-v)%n if forward else 0<(v-q)%n<=(v-w)%n)]
                    for x in xs:
                        for z in until:add(*guards,lt(u,w,x),lt(v,x,z),lt(u,x,z))
    if cs!=Counter(tuple(sorted(c)) for c in f.clauses):raise ValueError('İki formül uyuşmuyor')
    with target.open('w') as out:
        print('p cnf',len(f.variables),sum(cs.values()),file=out)
        for row,count in sorted(cs.items()):
            for _ in range(count):print(*row,0,file=out)
    return len(f.variables),sum(cs.values())

if __name__=='__main__':
    import argparse
    p=argparse.ArgumentParser();p.add_argument('caps',type=int,nargs=3);p.add_argument('kind',choices=('strict','tie_short','tie_long'));p.add_argument('out',type=Path);p.add_argument('--bagimsiz',action='store_true');q=p.parse_args();caps=tuple(q.caps)
    if q.bagimsiz:print(independent(caps,q.kind,q.out))
    else:f=first(caps,q.kind);f.write(q.out);print(len(f.variables),len(f.clauses))
