"""(8,7,5) imzalı en uzak Delaunay üçgenleme modeli. Python 3."""
from collections import Counter
from itertools import combinations
from pathlib import Path
from model875 import CAPS,N,SUPPORT,LESS,base_clauses,conditions,positive_controls,strengthen


def edge(a,c):return ('diameter triangulation side',a,c)
def triangle(a,b,c):return ('diameter triangulation triangle',a,b,c)
def sector(x,y,i):return ('sector at least',x,y,i)
def less(p,x,y):return (LESS,p,x,y)


def primary(major,second):
    f=strengthen(CAPS)
    def lt(p,x,y):return f.var(less(p,x,y))
    for z,size in enumerate(CAPS):
        arc=[(SUPPORT[z]+j)%N for j in range(size+1)]
        f.add(f.var(edge(arc[0],arc[-1])))
        for ia,ic in combinations(range(size+1),2):
            if ic==ia+1:continue
            a,c=arc[ia],arc[ic];active=f.var(edge(a,c))
            opts=[f.var(triangle(a,b,c)) for b in arc[ia+1:ic]]
            f.add(-active,*opts)
            for x,y in combinations(opts,2):f.add(-x,-y)
            for ib,t in zip(range(ia+1,ic),opts):
                b=arc[ib];f.add(-t,active)
                if ib>ia+1:f.add(-t,f.var(edge(a,b)))
                if ic>ib+1:f.add(-t,f.var(edge(b,c)))
                for p in range(N):
                    if p not in (a,b,c):
                        f.add(-t,lt(b,a,p),lt(c,p,a));f.add(-t,lt(b,c,p),lt(a,p,c))
                outside=set(range(N))-set(arc[ia:ic+1])
                for v,w,xs in ((a,c,arc[ia+1:ib]),(c,a,arc[ib+1:ic])):
                    if not xs:continue
                    for x in xs:
                        for p in sorted(outside|{w}):f.add(-t,lt(b,w,v),lt(v,x,p),lt(b,x,p))
                    chain=arc[ia:ib+1] if v==a else arc[ib:ic+1]
                    for l,x,r in combinations(chain,3):
                        f.add(-t,lt(b,w,v),-f.var(sector(x,r,1)));f.add(-t,lt(b,w,v),f.var(sector(x,l,2)))
    for z,size in enumerate(CAPS):
        arc=[(SUPPORT[z]+j)%N for j in range(size+1)]
        def e(i,j):return f.var(edge(arc[i],arc[j]))
        def tr(i,b,j):return f.var(triangle(arc[i],arc[b],arc[j]))
        for b in range(1,size):
            candidates=[tr(i,b,j) for i in range(b) for j in range(b+1,size+1)];f.add(*candidates)
            for x,y in combinations(candidates,2):f.add(-x,-y)
        for i,j in combinations(range(size+1),2):
            if 1<j-i<size:f.add(-e(i,j),*[tr(h,i,j) for h in range(i)],*[tr(i,j,h) for h in range(j+1,size+1)])
        for i,j,k,l in combinations(range(size+1),4):f.add(-e(i,k),-e(j,l))
    u,v,w=SUPPORT[major],SUPPORT[(major+1)%3],SUPPORT[(major+2)%3]
    f.add(-lt(u,v,w));f.add(-lt(v,u,w))
    third=3-major-second;sides=[(SUPPORT[i],SUPPORT[(i+1)%3]) for i in range(3)]
    p,=set(sides[second])&set(sides[third]);x,=set(sides[second])-{p};y,=set(sides[third])-{p}
    f.add(-lt(p,x,y))
    return f


def independent(cnf,major,second):
    names,base=base_clauses(CAPS,9);ext=list(conditions(CAPS,True));positive_controls(CAPS,ext)
    def rule(pos=(),neg=()):
        for atom in (*pos,*neg):
            if atom not in names:names[atom]=len(names)+1
        base.append(tuple([names[atom] for atom in pos]+[-names[atom] for atom in neg]))
    for clause in ext:base.append(tuple(s*names[k] for s,k in clause))
    for i,cap in enumerate(CAPS):
        ring=[(SUPPORT[i]+s)%N for s in range(cap+1)]
        triples=list(combinations(ring,3));ts={t:triangle(*t) for t in triples}
        rule([edge(ring[0],ring[-1])]);edges=sorted({(a,c) for a,b,c in triples})
        for a,c in edges:
            opts=[ts[t] for t in triples if t[0]==a and t[2]==c]
            rule(opts,[edge(a,c)])
            for subpair in combinations(opts,2):rule(neg=subpair)
            if (a,c)!=(ring[0],ring[-1]):
                parents=[ts[t] for t in triples if t[:2]==(a,c) or t[1:]==(a,c)]
                rule(parents,[edge(a,c)])
        for b in ring[1:-1]:
            opts=[ts[t] for t in triples if t[1]==b];rule(opts)
            for subpair in combinations(opts,2):rule(neg=subpair)
        for a,b,c,d in combinations(ring,4):rule(neg=[edge(a,c),edge(b,d)])
        for a,b,c in triples:
            tr=ts[a,b,c];rule([edge(a,c)],[tr]);
            for ee in [(a,b),(b,c)]:
                if ee in edges:rule([edge(*ee)],[tr])
            for v,w in ((a,c),(c,a)):
                for z in set(range(N))-{a,b,c}:rule([less(b,v,z),less(w,z,v)],[tr])
                start,end=sorted([ring.index(v),ring.index(b)]);chain=ring[start:end+1]
                far=[z for z in range(N) if z==w or not (0<=(z-a)%N<=(c-a)%N)]
                for x in chain[1:-1]:
                    for z in far:rule([less(b,w,v),less(v,x,z),less(b,x,z)],[tr])
                for l,x,r in combinations(chain,3):
                    rule([less(b,w,v)],[tr,sector(x,r,1)]);rule([less(b,w,v),sector(x,l,2)],[tr])
    edges=[(v,SUPPORT[(i+1)%3]) for i,v in enumerate(SUPPORT)];third=3-major-second
    for big,small in ((major,second),(major,third),(second,third)):
        p,=set(edges[big])&set(edges[small]);u,=set(edges[big])-{p};v,=set(edges[small])-{p};rule(neg=[less(p,u,v)])
    f=primary(major,second);rename={idx:f.variables[name] for name,idx in names.items()}
    got=Counter(tuple(sorted(rename[abs(v)] if v>0 else -rename[-v] for v in cl)) for cl in base)
    expected=Counter(tuple(sorted(x)) for x in f.clauses)
    if got!=expected:raise ValueError((list((got-expected).items())[:3],list((expected-got).items())[:3]))
    with cnf.open('w') as out:
        print('p cnf',len(names),len(base),file=out)
        for cl,n in sorted(got.items()):
            for _ in range(n):print(*cl,0,file=out)
    return len(names),len(base)
