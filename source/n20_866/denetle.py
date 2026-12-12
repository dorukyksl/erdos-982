"""İki bağımsız madde üretimiyle (8,6,6) sertifikalarını denetle."""
import argparse, gzip, hashlib, os, shutil, subprocess, sys, tempfile
from collections import Counter
from itertools import combinations
from pathlib import Path
from time import monotonic
from geometri import make, strengthen, LESS
from bagimsiz import base_clauses, conditions, positive_controls, rational_points, determinants_and_distances

ROOT=Path(__file__).resolve().parent
CAPS=(8,6,6)
N=20


def symbolic(grade):
    def L(p,x,y):return (1,(LESS,p,x,y))
    def O(p,x,y):return (1,('angle at least 90',p,min(x,y),max(x,y)))
    def S(p,x,h):return (1,('sector at least',p,x,h))
    def neg(item):return (-item[0],item[1])
    # İlk üretimin fan döngüsü yerine her etiket üçlüsünde açıları sırala.
    for tri in combinations(range(N),3):
        for p in tri:
            x,y=sorted((s for s in tri if s!=p),key=lambda s:(s-p)%N)
            o=neg(O(p,x,y));first=(p+1)%N
            yield (o,L(x,p,y));yield (o,L(y,p,x))
            yield (o,S(p,y,1));yield (o,neg(S(p,x,1)),S(p,y,2));yield (o,neg(S(p,x,2)))
            if (x-p)%N>1:
                yield (o,O(p,(x-1)%N,y));yield (o,neg(O(p,first,x)))
            if (y-p)%N<N-1:yield(o,O(p,x,(y+1)%N))
    for ordered in combinations(range(N),4):
        if grade>=1:yield tuple(O(v,ordered[t-1],ordered[(t+1)%4]) for t,v in enumerate(ordered))
    for p in range(N):
        rays=sorted(set(range(N))-{p},key=lambda x:(x-p)%N)
        for a,b,c in combinations(rays,3):
            g=(L(p,a,b), L(p,c,b));yield (*g,O(b,a,c))
            if grade>=2:
                for trigger in [S(p,a,1),neg(S(p,c,2))]:
                    yield (*g,neg(trigger),neg(S(b,c,1)));yield (*g,neg(trigger),S(b,a,2))
    for u,v in ((0,8),(8,14),(14,0)):
        seq=sorted((j for j in range(N) if (j-u)%N<=(v-u)%N),key=lambda j:(j-u)%N)
        for a,b,c in combinations(seq,3):yield (O(b,a,c),)
    for p,x,y in ((0,8,14),(8,14,0),(14,0,8)):yield (neg(O(p,x,y)),)
    for a,b in combinations(range(N),2):
        for u,v in ((a,b),(b,a)):
            interior=tuple(x for x in range(N) if 0<(x-u)%N<(v-u)%N)
            if len(interior)>=9: yield tuple(neg(O(x,u,v)) for x in interior)


def primary(tag):
    if tag=='short':
        f=strengthen(CAPS);f.add(-f.var((LESS,0,14,8)))
    elif tag=='mid':
        f=make(CAPS,2);f.add(-f.var((LESS,0,8,14)));f.add(-f.var((LESS,8,14,0)))
    else:raise ValueError(tag)
    return f


def independent(tag,f,path):
    names,base=base_clauses(CAPS,9);extra=list(conditions(CAPS,True));positive_controls(CAPS,extra)
    valley=list(symbolic(2)) if tag=='mid' else []
    facets=[((-1,(LESS,0,14,8)),)] if tag=='short' else [((-1,(LESS,0,8,14)),),((-1,(LESS,8,14,0)),)]
    # Reconciliations use the first model's DIMACS IDs only for its opaque variable names.
    oldmap={v:f.variables[k] for k,v in names.items()}
    cs=[tuple(sorted((1 if v>0 else -1)*oldmap[abs(v)] for v in cl)) for cl in base]
    symbols=set(names)
    for cl in extra+valley+facets:
        cs.append(tuple(sorted(s*f.variables[k] for s,k in cl))); symbols.update(k for _,k in cl)
    if symbols!=set(f.variables) or Counter(cs)!=Counter(tuple(sorted(c)) for c in f.clauses):
        raise ArithmeticError('Bağımsız madde üretimi farklı')
    with path.open('w') as out:
        print('p cnf',len(symbols),len(cs),file=out)
        for cl in sorted(cs):print(*cl,0,file=out)
    return len(symbols),len(cs)


def check_new_controls():
    # Koşullu açısal kuralları hem düzgün kiriş/fan aritmetiği hem rasyonel yönlerle doğrula.
    # Uzun zincir maddeleri dokuz yarıçap varsayımından türetilir. Onları burada,
    # iki uçta en az 10 ayrı uzaklık çıkaran doğru önermesiyle ayrıca denetleriz.
    pts=rational_points(CAPS);ds=determinants_and_distances(pts,(0,8,14))
    def gap(i,j):return min((j-i)%N,(i-j)%N)
    def regular(key):
        typ,p,x,y=key
        if typ==LESS:return gap(p,x)<gap(p,y)
        if typ=='sector at least':return 3*((x-p)%N-1)>=N*y
        return 2*abs((x-p)%N-(y-p)%N)>=N
    def rational(key):
        typ,p,x,y=key
        if typ==LESS:return ds[p][x]<ds[p][y]
        if typ=='angle at least 90':return ds[x][y]>=ds[p][x]+ds[p][y]
        ax,ay=pts[(p+1)%N];bx,by=pts[x];px,py=pts[p]
        dot=(ax-px)*(bx-px)+(ay-py)*(by-py);product=ds[p][(p+1)%N]*ds[p][x]
        return dot<=0 or 4*dot*dot<=product if y==1 else dot<0 and 4*dot*dot>=product
    for fun,distance in ((regular,gap),(rational,lambda a,b:ds[a][b])):
        value={}
        for cl in symbolic(2):
            for _,key in cl:
                if key not in value:value[key]=fun(key)
            if any(value[key]==(sign>0) for sign,key in cl):continue
            if len(cl)<9 or any(sign!=-1 or key[0]!='angle at least 90' for sign,key in cl):raise ValueError(cl)
            a,b=cl[0][1][2:];middle=[key[1] for _,key in cl];assert len({distance(a,x) for x in middle+[b]})>=10
            assert len({distance(b,x) for x in middle+[a]})>=10


def command(args,success=None):
    r=subprocess.run([str(a) for a in args],stdout=subprocess.PIPE,stderr=subprocess.STDOUT)
    out=r.stdout.decode(errors='replace').replace('\r','\n').splitlines()
    if r.returncode or (success and success not in out):raise ValueError('\n'.join(out[-14:]))
    return out


def main():
    p=argparse.ArgumentParser();p.add_argument('dallar',nargs='*');args=p.parse_args()
    check_new_controls()
    with tempfile.TemporaryDirectory(prefix='n20-866-') as tmp:
        t=Path(tmp);tools=ROOT.parent/'devam'/'kaynak'
        for n in ('drat-trim','lrat-check'):command([os.environ.get('CC','cc'),'-O3','-std=c99',tools/(n+'.c'),'-o',t/n])
        for tag in args.dallar or ('short','mid'):
            f=primary(tag);cnf=t/'independent.cnf';sizes=independent(tag,f,cnf);del f
            with gzip.open(ROOT/(tag+'.brat.gz'),'rb') as inp,(t/'proof').open('wb') as out:shutil.copyfileobj(inp,out)
            start=monotonic();log=command([t/'drat-trim',cnf,t/'proof','-i','-U','-L',t/'chain'],'s VERIFIED')
            if not any('0 RAT lemmas in core' in line for line in log):raise RuntimeError('Sıfır RAT bekleniyordu')
            command([t/'lrat-check',cnf,t/'chain'],'c VERIFIED')
            print(tag,sizes,'İki CNF, iki kesin geometri kontrolü, DRAT ve LRAT geçti.',round(monotonic()-start,2),flush=True)
            print(next(line for line in log if 'lemmas in core using' in line).strip(),flush=True)

if __name__=='__main__':main()
