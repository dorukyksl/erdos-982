"""(7,6,5) için ispatın asıl ve bağımsız CNF modelleri. Birim uzaklık sıraları dışında ölçü yoktur."""
from collections import Counter
from fractions import Fraction
from itertools import combinations, permutations
from pathlib import Path
from kaynak import bagimsiz_taban, temel

CAPS = (7, 6, 5)
N = 18
A, B, C = 0, 7, 13
LESS = 'distance to x less than distance to y'


def implications():
    """U→V ve V→W kapları, X açık UV'de ve Z yarı açık (V,W]'de."""
    supports = (A, B, C)
    for i, v in enumerate(supports):
        for direction in (-1, 1):
            u = supports[(i - direction) % 3]
            w = supports[(i + direction) % 3]
            first_size = ((v - u) * direction) % N
            next_size = ((w - v) * direction) % N
            for s in range(1, first_size):
                x = (u + s * direction) % N
                for t in range(1, next_size + 1):
                    z = (v + t * direction) % N
                    yield ((u, w, v), (v, x, z), (u, x, z))


def build():
    formula = temel.build(CAPS)
    for triple in implications():
        formula.add(*(formula.var((LESS, *key)) for key in triple))
    return formula


def direct_symbols():
    """Üreteçten bağımsız olarak iki açık yayı tepe kümeleriyle belirle."""
    def interior(a, b, other):
        forward = {p for p in range(N) if 0 < (p-a)%N < (b-a)%N}
        if other not in forward:
            return forward
        return set(range(N)).difference(forward, {a, b})

    for u, v, w in permutations((A, B, C)):
        first = interior(u, v, w)
        second = interior(v, w, u) | {w}
        for x in sorted(first):
            for z in sorted(second):
                yield ((LESS, u, w, v), (LESS, v, x, z), (LESS, u, x, z))


def independent_formula(target):
    """İkinci modelle aynı madde çoklu kümesini, yalnız atom isimlerinde uzlaşarak üret."""
    names, clauses = bagimsiz_taban.formula(CAPS, 8)
    clauses.extend(tuple(names[key] for key in group) for group in direct_symbols())
    published = build()
    if set(names) != set(published.variables):
        raise RuntimeError('Bağımsız modelin değişkenleri farklı')
    rename = {v: published.variables[key] for key, v in names.items()}
    translated = [tuple(sorted((1 if x>0 else -1) * rename[abs(x)] for x in clause))
                  for clause in clauses]
    if Counter(translated) != Counter(tuple(sorted(c)) for c in published.clauses):
        raise RuntimeError('Bağımsız modelin maddeleri farklı')
    # Önceki dosyanın satır ve literal sırasını da değiştir.
    with target.open('w') as file:
        print('p cnf', len(names), len(translated), file=file)
        for clause in sorted(translated):
            print(*clause, 0, file=file)
    return len(names), len(translated)


def controls():
    """Düzgün kontrol kiriş adımlarıyla, düzensiz kontrol rasyonel koordinatla."""
    extra = list(direct_symbols())
    for group in extra:
        def regular_order(key):
            _, p, x, y = key
            def gap(a, b):
                return min((a-b)%N, (b-a)%N)
            return gap(p,x) < gap(p,y)
        if not any(map(regular_order,group)):
            raise RuntimeError('Düzgün kontrol reddedildi')
    # Noktaları birim çemberin rasyonel parametrizasyonundan oluştur.
    F = Fraction
    params = [F(0),F(2,17),F(3,11),F(4,9),F(6,11),F(8,9),F(11,10),F(13,9),
              F(21,8),F(37,6),None,F(-41,9),F(-17,7),F(-3,2),F(-11,9),
              F(-6,7),F(-4,7),F(-2,7)]
    pts = []
    for i, t in enumerate(params):
        x,y = (F(-1),F(0)) if t is None else ((1-t*t)/(1+t*t),2*t/(1+t*t))
        factor = 1 if i in (A,B,C) else 1-F((i+2)**2,10_000_000)
        pts.append((factor*x,factor*y))
    def orient(o,p,q):
        return (p[0]-o[0])*(q[1]-o[1])-(q[0]-o[0])*(p[1]-o[1])
    if min(orient(o,p,q) for o,p,q in combinations(pts,3)) <= 0:
        raise RuntimeError('Kontrol konveks değil')
    if any(x*x+y*y>1 or ((x*x+y*y==1)!=(j in (A,B,C))) for j,(x,y) in enumerate(pts)):
        raise RuntimeError('Destek çemberi yanlış')
    if any(orient((0,0),pts[p],pts[q])<=0 for p,q in ((A,B),(B,C),(C,A))):
        raise RuntimeError('Destek üçgeni merkezi dışlıyor')
    def dist(p,q):
        x,y=pts[p]; u,v=pts[q]
        return (x-u)**2+(y-v)**2
    for group in extra:
        if not any(dist(p,x)<dist(p,y) for _,p,x,y in group):
            raise RuntimeError('Rasyonel kontrol reddedildi')
    if len(extra) != 2*(7*6+6*5+5*7)-2*18:
        raise RuntimeError("Yönlü komşu kap ürünlerinin toplamı yanlış")
    return len(extra)


if __name__ == '__main__':
    import argparse
    cmd=argparse.ArgumentParser()
    cmd.add_argument('path',type=Path)
    cmd.add_argument('--independent',action='store_true')
    args=cmd.parse_args()
    if args.independent:
        print(independent_formula(args.path))
    else:
        build().write(args.path)
