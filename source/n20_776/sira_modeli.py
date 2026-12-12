"""İki beşinci komşunun da yüksek sırada olduğu alt durumu iki kodla kur."""
from collections import Counter
from itertools import permutations
from pathlib import Path
import sys
sys.dont_write_bytecode=True
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'devam'))
from guclu import strengthen
from model_devam import LESS
from bagimsiz import base_clauses,conditions,positive_controls,path_avoiding

N=20; S=(0,7,14); CAPS=(7,7,6)

def fortyfive():
    for i,v in enumerate(S):
        for d in (-1,1):
            u,w=S[(i-d)%3],S[(i+d)%3]
            chain=[(u+d*t)%N for t in range((d*(v-u))%N+1)]
            right=[(v+d*t)%N for t in range(1,(d*(w-v))%N+1)]
            for j,x in enumerate(chain[1:-1],1):
                for z in right:
                    for p in chain[:j]:yield ((LESS,w,u,v),(LESS,x,v,u),(LESS,v,x,z),(LESS,p,x,z))

def build(index):
    f=strengthen(CAPS)
    for c in fortyfive():f.add(*(f.var(t) for t in c))
    for t in (7-index,7+index):f.add(f.var(('rank at least',7,t,index+1)))
    return f

def direct_rules():
    for u,v,w in permutations(S):
        first=path_avoiding(N,u,v,w);second=path_avoiding(N,v,w,u)
        for p in first:
            for x in first[1:-1]:
                if first.index(p)>=first.index(x):continue
                for z in second[1:]:yield ((LESS,w,u,v),(LESS,x,v,u),(LESS,v,x,z),(LESS,p,x,z))

def independent(index,path):
    names,rows=base_clauses(CAPS,9)
    rows+= [tuple(sign*names[l] for sign,l in c) for c in conditions(CAPS,True)]
    extras=list(direct_rules());rows.extend(tuple(names[k] for k in c) for c in extras)
    rows.extend((names['rank at least',7,t,index+1],) for t in range(N) if t+index==7 or t-index==7)
    f=build(index);translate={i:f.variables[k] for k,i in names.items()};out=[]
    for c in rows:out.append(tuple(sorted(translate[t] if t>0 else -translate[-t] for t in c)))
    if Counter(out)!=Counter(tuple(sorted(c)) for c in f.clauses):raise ValueError('İki model uyuşmuyor')
    if Counter(fortyfive())!=Counter(extras):raise ValueError('Yay üretimi uyuşmuyor')
    positive_controls(CAPS,[[ (1,k) for k in c ] for c in extras])
    with path.open('w') as f1:
        print('p cnf',len(names),len(out),file=f1)
        for c in sorted(out,reverse=True):print(*reversed(c),0,file=f1)
    return len(names),len(out),len(extras)
