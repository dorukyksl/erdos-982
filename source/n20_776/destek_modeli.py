"""(7,7,6) destek sıraları ve her bir sıra için bağımsız Boole maddeleri."""
from collections import Counter
from itertools import combinations,permutations,product
from pathlib import Path
import sys
sys.dont_write_bytecode=True
ROOT=Path(__file__).resolve().parents[1]
sys.path.insert(0,str(ROOT/'devam'));sys.path.insert(0,str(ROOT/'n20_genel'))
from guclu import strengthen
from model_devam import LESS
from bagimsiz import base_clauses, conditions, path_avoiding
from projeksiyon import add_projection,tighten_projection,independent_projection,independent_tightening
from sira_modeli import fortyfive,direct_rules

CAPS=(7,7,6);N=20;S=(0,7,14)
# Values for sides AB, BC, AC. Only comparisons of these small labels matter.
ORDERS={'long':(2,1,3),'mid':(3,1,2),'short':(3,2,1),'eqhi':(2,1,2),'eqlo':(2,1,1)}
AKEY='diameter triangulation side';TKEY='diameter triangulation triangle';RANK='rank at least'

def primary_ears(f):
    def lt(p,x,y):return f.var((LESS,p,x,y))
    def fan(p,x,h):return f.var(('sector at least',p,x,h))
    def edge(a,b):return f.var((AKEY,a,b))
    def sub(a,b,c):return f.var((TKEY,a,b,c))
    for h,size in enumerate(CAPS):
        arc=[(S[h]+j)%N for j in range(size+1)];f.add(edge(arc[0],arc[-1]))
        for i,k in combinations(range(size+1),2):
            if k==i+1:continue
            a,c=arc[i],arc[k];active=edge(a,c);opts=[sub(a,b,c) for b in arc[i+1:k]]
            f.add(-active,*opts)
            for left,right in combinations(opts,2):f.add(-left,-right)
            for j,t in zip(range(i+1,k),opts):
                b=arc[j];f.add(-t,active)
                if j>i+1:f.add(-t,edge(a,b))
                if k>j+1:f.add(-t,edge(b,c))
                for p in range(N):
                    if p not in (a,b,c):
                        f.add(-t,lt(b,a,p),lt(c,p,a));f.add(-t,lt(b,c,p),lt(a,p,c))
                outside=set(range(N))-set(arc[i:k+1])
                for v,w,inside,chain in ((a,c,arc[i+1:j],arc[i:j+1]),(c,a,arc[j+1:k],arc[j:k+1])):
                    if not inside:continue
                    for x in inside:
                        for z in sorted(outside|{w}):f.add(-t,lt(b,w,v),lt(v,x,z),lt(b,x,z))
                    for l,x,r in combinations(chain,3):
                        f.add(-t,lt(b,w,v),-fan(x,r,1));f.add(-t,lt(b,w,v),fan(x,l,2))


def independent_ears():
    def plus(*s):return (1,s)
    def minus(*s):return (-1,s)
    def lt(p,x,y):return plus(LESS,p,x,y)
    for a0,b0,c0 in ((0,7,14),(7,14,0),(14,0,7)):
        arc=path_avoiding(N,a0,b0,c0);yield [plus(AKEY,a0,b0)]
        for width in range(2,len(arc)):
            for offset in range(len(arc)-width):
                segment=arc[offset:offset+width+1];a,c=segment[0],segment[-1]
                poss=[(TKEY,a,b,c) for b in segment[1:-1]]
                yield [minus(AKEY,a,c),*[(1,t) for t in poss]]
                for x,y in combinations(poss,2):yield [(-1,x),(-1,y)]
                for t in poss:
                    b=t[2];guard=(-1,t);yield [guard,plus(AKEY,a,c)]
                    for half,v,w in ((segment[:segment.index(b)+1],a,c),(segment[segment.index(b):],c,a)):
                        if len(half)>2:yield [guard,plus(AKEY,half[0],half[-1])]
                        for q in range(N):
                            if q not in (a,b,c):yield [guard,lt(b,v,q),lt(w,q,v)]
                        for x in half[1:-1]:
                            for q in range(N):
                                if q not in segment or q==w:yield [guard,lt(b,w,v),lt(v,x,q),lt(b,x,q)]
                        for l,x,r in combinations(half,3):
                            yield [guard,lt(b,w,v),minus('sector at least',x,r,1)]
                            yield [guard,lt(b,w,v),plus('sector at least',x,l,2)]


def primary_order(f,order):
    def lt(p,x,y):return f.var((LESS,p,x,y))
    f.add(lt(7,14,0))
    if order=='long':f.add(lt(0,7,14));f.add(lt(14,7,0))
    elif order=='mid':f.add(lt(0,14,7));f.add(lt(14,7,0))
    elif order=='short':f.add(lt(0,14,7));f.add(lt(14,0,7))
    elif order=='eqhi':f.add(-lt(0,14,7));f.add(-lt(0,7,14));f.add(lt(14,7,0))
    elif order=='eqlo':f.add(lt(0,14,7));f.add(-lt(14,0,7));f.add(-lt(14,7,0))
    else:raise ValueError(order)


def independent_order(order):
    ab,bc,ac=ORDERS[order]
    for p,x,y,xv,yv in ((0,7,14,ab,ac),(7,0,14,ab,bc),(14,0,7,ac,bc)):
        if xv==yv:
            yield [(-1,(LESS,p,x,y))];yield [(-1,(LESS,p,y,x))]
        else:yield [(1,(LESS,p,x,y) if xv<yv else (LESS,p,y,x))]


def units(order,cell):
    a,lo,hi,c=cell;qa=7 if order in ('long','eqhi') else 14;qc=0 if order in ('short','eqlo') else 7
    for p,q,h in ((0,qa,a),(7,14,lo),(7,0,hi),(14,qc,c)):
        if h:yield (1,(RANK,p,q,h))
        if h<8:yield (-1,(RANK,p,q,h+1))


def primary(order):
    f=strengthen(CAPS);primary_ears(f)
    for clause in fortyfive():f.add(*(f.var(k) for k in clause))
    primary_order(f,order);add_projection(f,CAPS);tighten_projection(f,CAPS)
    return f


def cells(order):
    first,last={'long':((6,7),(6,7)),'mid':((5,6,7),(6,7)),
                'short':((5,6,7),(5,6,7)),'eqhi':((6,7,8),(6,7)),
                'eqlo':((5,6,7),(6,7,8))}[order]
    return sorted((a,u,v,c) for a,c in product(first,last) for u,v in combinations((6,7,8),2))


def independent_cells(order):
    ab,bc,ac=ORDERS[order]
    def sg(x,y):return (x>y)-(x<y)
    def pairs(xmin,ymin,x,y):
        return [(i,j) for i in range(xmin,9) for j in range(ymin,9) if sg(i,j)==sg(x,y)]
    ans=set()
    for (ab_at_a,ac_at_a),(ab_at_b,bc_at_b),(bc_at_c,ac_at_c) in product(pairs(6,5,ab,ac),pairs(6,6,ab,bc),pairs(6,5,bc,ac)):
        ans.add((min(ab_at_a,ac_at_a),bc_at_b,ab_at_b,min(bc_at_c,ac_at_c)))
    return sorted(ans)


def prepare(order):
    if cells(order)!=independent_cells(order):raise ValueError('Eksik hücre')
    f=primary(order);names,rows=base_clauses(CAPS,9);nextnum=len(names)+1
    def literal(s,k):
        nonlocal nextnum
        if k not in names:names[k]=nextnum;nextnum+=1
        return s*names[k]
    additions=list(conditions(CAPS,True))+list(independent_ears())
    additions.extend([[(1,k) for k in c] for c in direct_rules()])
    additions.extend(independent_order(order));additions.extend(independent_projection(CAPS));additions.extend(independent_tightening(CAPS))
    for clause in additions:rows.append(tuple(literal(s,k) for s,k in clause))
    if set(names)!=set(f.variables):raise ValueError('Atom farkı')
    remap={num:f.variables[k] for k,num in names.items()}
    alt=[tuple(sorted(remap[x] if x>0 else -remap[-x] for x in row)) for row in rows]
    if Counter(alt)!=Counter(tuple(sorted(c)) for c in f.clauses):raise ValueError('Bağımsız madde farkı')
    return f,sorted(alt,reverse=True)


def write_cell(path,order,key,prepared,alt=True):
    f,canon=prepared;inputs=list(units(order,key));u=[s*f.variables[k] for s,k in inputs]
    if alt:
        a,lo,hi,c=key;ab,bc,ac=ORDERS[order]
        refs=[(0,7 if ab<=ac else 14,a),(7,14,lo),(7,0,hi),(14,7 if bc<ac else 0,c)]
        independent_units=[(s,(RANK,p,q,t)) for p,q,h in refs for t,s in ((h,1),(h+1,-1)) if 1<=t<=8]
        if Counter(inputs)!=Counter(independent_units):raise ValueError('Hücre birim maddeleri farklı')
    with path.open('w') as out:
        rows=canon if alt else f.clauses
        print('p cnf',len(f.variables),len(rows)+len(u),file=out)
        if alt:
            for x in reversed(u):print(x,0,file=out)
            for row in rows:print(*reversed(row),0,file=out)
        else:
            for row in rows:print(*row,0,file=out)
            for x in u:print(x,0,file=out)
