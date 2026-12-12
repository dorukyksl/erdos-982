"""(8,7,5) durumunda dört uzunluğun döngülerini ve destek kirişlerinin sırasını ekle."""
from collections import Counter
from itertools import combinations, permutations
from pathlib import Path
import sys

PARENT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(PARENT/'devam'))
from guclu import strengthen
from model_devam import LESS
from bagimsiz import base_clauses, conditions, positive_controls

CAPS=(8,7,5); N=20; SUPPORT=(0,8,15)


def primary(largest):
    f=strengthen(CAPS)
    def lt(p,x,y):return f.var((LESS,p,x,y))
    for quad in combinations(range(N),4):
        for tail in permutations(quad[1:]):
            cyc=quad[:1]+tail
            down=[lt(cyc[j],cyc[(j+1)%4],cyc[j-1]) for j in range(4)]
            for j in range(4):
                f.add(*down[:j],-lt(cyc[j],cyc[j-1],cyc[(j+1)%4]),*down[j+1:])
    if largest is not None:
        u,v,w=SUPPORT[largest],SUPPORT[(largest+1)%3],SUPPORT[(largest+2)%3]
        f.add(-lt(u,v,w));f.add(-lt(v,u,w))
    return f


def independent(cnf_out, largest):
    names,base=base_clauses(CAPS,9);ext=list(conditions(CAPS,True));positive_controls(CAPS,ext)
    def sig(e,g):
        p,=set(e)&set(g);x,=set(e)-{p};y,=set(g)-{p}
        return names[LESS,p,x,y]
    # K4'te üç yönsüz Hamilton çevrimi, her birinde iki yönde dört sıkı eşitsizlik konumu.
    for a,b,c,d in combinations(range(N),4):
        for rooted in ((a,b,c,d),(a,c,b,d),(a,b,d,c)):
            cuts=[(rooted[h],rooted[(h+1)%4]) for h in range(4)]
            for edges in (cuts,cuts[::-1]):
                cmp=[sig(edges[j],edges[j-1]) for j in range(4)]
                for j in range(4):
                    base.append(tuple(-sig(edges[j-1],edges[j]) if t==j else cmp[t] for t in range(4)))
    base.extend(tuple(s*names[key] for s,key in clause) for clause in ext)
    if largest is not None:
        i,j=SUPPORT[largest],SUPPORT[(largest+1)%3]
        for side in combinations(SUPPORT,2):
            if set(side)!={i,j}:base.append((-sig((i,j),side),))
    encoder=primary(largest);assign={v:encoder.variables[key] for key,v in names.items()}
    all_rules=Counter(tuple(sorted((1 if l>0 else -1)*assign[abs(l)] for l in c)) for c in base)
    assert all_rules==Counter(tuple(sorted(c)) for c in encoder.clauses)
    with cnf_out.open('w') as out:
        print('p cnf',len(names),len(base),file=out)
        for c in sorted(all_rules):
            for _ in range(all_rules[c]):print(*c,0,file=out)
    return len(names),len(base)
