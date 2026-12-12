"""AB>BC>CA sırasını eleyen geniş kap aktarımı."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from model875 import CAPS,N,SUPPORT,LESS
from acilar875 import build as base,independent as independent_base
from fdt875 import triangle,edge
import yaricap_aktar


def primary():
    f=base(0,1,True); last=f.clauses[-4:];del f.clauses[-4:]
    yaricap_aktar.add(f,CAPS,True)
    f.clauses.extend(last[:3]);f.add(f.var((LESS,15,0,8)));f.clauses.append(last[3]);return f


def independent(cnf):
    independent_base(cnf,0,1,True); f=primary()
    def lt(p,x,y):return f.variables[LESS,p,x,y]
    with cnf.open() as src:next(src);rules=Counter(tuple(map(int,line.split()[:-1])) for line in src)
    def add(*lits):rules[tuple(sorted(lits))]+=1
    add(lt(15,0,8))
    for i,width in enumerate(CAPS):
        ring=[(SUPPORT[i]+j)%N for j in range(width+1)];opposite=SUPPORT[i-1]
        for a,b,c in combinations(ring,3):
            tr=f.variables[triangle(a,b,c)]
            for (u,v),w in (((a,b),c),((c,b),a)):
                sub=[x for x in ring if min(ring.index(u),ring.index(v))<ring.index(x)<max(ring.index(u),ring.index(v))]
                # u is the outside endpoint, v the splitter, w the other endpoint.
                distant=[q for q in range(N) if q==w or (q-a)%N>(c-a)%N]
                for x in sub:
                    for q in distant:add(-tr,lt(v,w,x),lt(u,x,q),lt(v,x,q))
        for a,c in combinations(ring,2):
            span=(c-a)%N;root=span==width
            if not root and span<4:continue
            xs=[x for x in range(N) if 0<(x-a)%N<span]; far=[x for x in range(N) if (x-a)%N>span]
            for w in far:
                g=[]
                if not root:g.append(-f.variables[edge(a,c)])
                if not root or w!=opposite:g.append(f.variables['in diameter disk',w,min(a,c),max(a,c)])
                for u,v in ((a,c),(c,a)):
                    # Pick the v-to-w subarc avoiding 'u'; at most one is such a path.
                    forward=0<(w-v)%N<(u-v)%N
                    zs=[q for q in far if (0<(q-v)%N<=(w-v)%N if forward else 0<(v-q)%N<=(v-w)%N)]
                    for x in xs:
                        for q in zs:add(*g,lt(u,w,x),lt(v,x,q),lt(u,x,q))
    predicted=Counter(tuple(sorted(x)) for x in f.clauses)
    if rules!=predicted:raise ValueError((list((rules-predicted).items())[:4],list((predicted-rules).items())[:4]))
    with cnf.open('w') as out:
        print('p cnf',len(f.variables),sum(rules.values()),file=out)
        for c,mult in sorted(rules.items()):
            for _ in range(mult):print(*c,0,file=out)
    return len(f.variables),sum(rules.values())
