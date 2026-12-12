"""İkinci madde üretimi ve tam koordinatlarla olumlu kontroller."""
from collections import Counter
from fractions import Fraction as F
from itertools import combinations, permutations
from pathlib import Path
import sys

sys.path.insert(0, str(Path(__file__).resolve().parents[1] / 'devir' / 'proof' / 'independent'))
from audit_model import formula as base_clauses

LT = 'distance to x less than distance to y'
SECTOR = 'sector at least'


def path_avoiding(n, u, v, w):
    """Kalan desteğe uğramadan u'dan v'ye giden sınır yolunu seç."""
    forward = list(range(u, n)) + list(range(u))
    if forward.index(w) < forward.index(v):
        forward = [u] + list(reversed(forward[1:]))
    return forward[:forward.index(v) + 1]


def conditions(caps, strong):
    n = sum(caps)
    supports = (0, caps[0], n-caps[2])
    def lt(p,x,y): return (1, (LT,p,x,y))
    def ge(p,x,y): return (-1, (LT,p,x,y))
    for u,v,w in permutations(supports):
        incoming = path_avoiding(n,u,v,w)
        outgoing = path_avoiding(n,v,w,u)
        for x in incoming[1:-1]:
            yield [lt(v,w,u),lt(x,u,w)]
            yield [lt(u,x,w),lt(v,x,w)]
            for z in outgoing[1:]:
                yield [lt(u,w,v),lt(v,x,z),lt(u,x,z)]
                yield [lt(v,x,w),lt(u,x,z)]
                if strong:
                    yield [lt(u,w,v),lt(w,u,v),lt(x,v,z),lt(z,v,x)]
                    for p in incoming[1:incoming.index(x)]:
                        yield [lt(u,w,v),lt(v,x,z),lt(p,x,z)]
                        yield [lt(v,x,w),lt(p,x,z)]
        if strong and incoming[1] == (u+1)%n:
            for left,vertex,right in combinations(incoming,3):
                guards = [lt(u,w,v),lt(v,w,u)]
                yield guards + [(-1,(SECTOR,vertex,right,1))]
                yield guards + [(1,(SECTOR,vertex,left,2))]
            if len(set(caps)) == 2 and len(incoming) == len(outgoing):
                yield [ge(v,u,w)]
    if len(set(caps)) == 1:
        a,b,c = supports
        yield [ge(b,a,c)]
        yield [ge(c,b,a)]


def rational_points(caps):
    anchors = [(F(-3,5),F(-4,5)),(F(1),F(0)),(F(-3,5),F(4,5))]
    pts = []
    for i, steps in enumerate(caps):
        x,y = anchors[i]
        a,b = anchors[(i+1)%3]
        tangent = (x*b-y*a)/(1+x*a+y*b)
        for j in range(steps):
            t = tangent*j/steps
            c,s = (1-t*t)/(1+t*t),2*t/(1+t*t)
            rho = 1-F((j+1)**2, 100000000) if j else 1
            pts.append((rho*(x*c-y*s),rho*(x*s+y*c)))
    return pts


def determinants_and_distances(pts, support):
    for i,(x,y) in enumerate(pts):
        if (x*x+y*y==1) != (i in support) or x*x+y*y>1:
            raise ArithmeticError('Rasyonel kontrolde çember teması geçersiz')
    for (x,y),(u,v),(a,b) in combinations(pts,3):
        if (u-x)*(b-y)-(v-y)*(a-x)<=0:
            raise ArithmeticError('Rasyonel kontrolde determinant pozitif değil')
    for i,j in zip(support, support[1:]+support[:1]):
        x,y=pts[i];u,v=pts[j]
        if x*v-y*u<=0:
            raise ArithmeticError('Merkez destek üçgeninin dışında')
    return [[(x-u)**2+(y-v)**2 for u,v in pts] for x,y in pts]


def positive_controls(caps, clauses):
    n=sum(caps); pts=rational_points(caps); ds=determinants_and_distances(pts,(0,caps[0],n-caps[2]))
    def gap(p,q): return min((p-q)%n,(q-p)%n)
    def regular(key):
        typ,p,x,y=key
        if typ==LT: return gap(p,x)<gap(p,y)
        return 3*((x-p)%n-1)>=n*y
    def rational(key):
        typ,p,x,y=key
        if typ==LT: return ds[p][x]<ds[p][y]
        px,py=pts[p]; ax,ay=pts[(p+1)%n]; bx,by=pts[x]
        a,b,c,d=ax-px,ay-py,bx-px,by-py
        dot=a*c+b*d; product=(a*a+b*b)*(c*c+d*d)
        if y==1: return dot<=0 or 4*dot*dot<=product
        if y==2: return dot<0 and 4*dot*dot>=product
        raise ValueError(key)
    for truth in (regular,rational):
        for clause in clauses:
            if not any(truth(key)==(sign>0) for sign,key in clause):
                raise ArithmeticError(f'{truth.__name__}: {clause}')


def compare_and_write(caps, strong, primary, target):
    extra=list(conditions(caps,strong))
    positive_controls(caps,extra)
    names,clauses=base_clauses(caps,sum(caps)//2-1)
    if set(names)!=set(primary.variables): raise ValueError('Değişken adları farklı')
    clauses.extend(tuple(sign*names[key] for sign,key in cl) for cl in extra)
    rename={value:primary.variables[key] for key,value in names.items()}
    translated=[tuple(sorted((1 if lit>0 else -1)*rename[abs(lit)] for lit in cl)) for cl in clauses]
    if Counter(translated)!=Counter(tuple(sorted(c)) for c in primary.clauses):
        raise ValueError('Bağımsız üreteç farklı maddeler verdi')
    with target.open('w') as out:
        print('p cnf',len(names),len(translated),file=out)
        for cl in sorted(translated): print(*cl,0,file=out)
    return len(names),len(translated),len(extra)
