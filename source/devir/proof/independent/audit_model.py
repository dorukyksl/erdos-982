"""Independent semantic construction, exact positive controls, optional ID reconciliation.

The released encoder is used only for the opaque DIMACS numbering in its proof
files and to compare the resulting clause multisets after reconstruction.
"""
from collections import Counter
from itertools import combinations, combinations_with_replacement, permutations
from pathlib import Path
import argparse
import hashlib
import importlib.util
import sys

sys.dont_write_bytecode = True

RANK = 'rank at least'
SHORTER = 'distance to x less than distance to y'
SECTOR = 'sector at least'


def partitions(n):
    limit = n // 2 - 1
    return [tuple(reversed(p)) for p in combinations_with_replacement(range(1, limit + 1), 3)
            if sum(p) == n]


def proof_inventory(package):
    required = [c for n in range(4,17,2) for c in partitions(n)]
    optional = [c for c in partitions(18) if c[0] == 8]
    def filename(caps):
        return '-'.join(map(str,caps)) + '.rup.gz'
    actual = {path.name for path in (package/'proofs').glob('*.rup.gz')}
    must_have = {filename(c) for c in required}
    recognized = must_have.union(filename(c) for c in optional)
    if must_have-actual or actual-recognized:
        raise ValueError(f'proof inventory differs: missing {must_have-actual}, unexpected {actual-recognized}')
    return required, [c for c in optional if filename(c) in actual]


def formula(caps, levels):
    n = sum(caps)
    symbols = {}
    clauses = []

    def atom(*name):
        if name not in symbols:
            symbols[name] = len(symbols) + 1
        return symbols[name]

    def threshold(kind, p, x, bound, value):
        if value <= 0:
            return True
        if value > bound:
            return False
        return atom(kind, p, x, value)

    def negate(value):
        return not value if type(value) is bool else -value

    def imply(preconditions, conclusions):
        raw = [negate(t) for t in preconditions] + list(conclusions)
        if any(t is True for t in raw):
            return
        clauses.append(tuple(t for t in raw if t is not False))

    def compare(kind, bound, p, x, y, step=0, given=()):
        # given => integer[y] >= integer[x] + step. Interpret via all thresholds.
        for h in range(bound + 1):
            lhs = threshold(kind, p, x, bound, h)
            rhs = threshold(kind, p, y, bound, h + step)
            imply((*given,lhs), (rhs,))

    def lt(p, x, y):
        return atom(SHORTER, p, x, y)

    ids = range(n)
    for p in ids:
        ring = [(p + j) % n for j in range(1, n)]
        for x in ring:
            for kind, bound in ((RANK,levels-1),(SECTOR,2)):
                for h in range(2, bound + 1):
                    imply((atom(kind,p,x,h),), (atom(kind,p,x,h-1),))
        for x,y in permutations(ring,2):
            order = lt(p,x,y)
            compare(RANK,levels-1,p,x,y,step=1,given=(order,))
            compare(RANK,levels-1,p,y,x,given=(-order,))
        imply((), (-atom(SECTOR,p,ring[0],1),))
        for x,y in zip(ring,ring[1:]):
            compare(SECTOR,2,p,x,y)
        for x,y in combinations(ring,2):
            # A longest opposite side gives angle >= pi/3.
            compare(SECTOR,2,p,x,y,step=1,given=(-lt(x,y,p),-lt(y,x,p)))

    def edge_lt(left,right):
        vertex, = set(left).intersection(right)
        u, = set(left).difference([vertex])
        v, = set(right).difference([vertex])
        return lt(vertex,u,v)

    for triangle in combinations(ids,3):
        for e,f,g in permutations(combinations(triangle,2)):
            # e <= f and f <= g imply e <= g.
            imply((-edge_lt(f,e),-edge_lt(g,f)), (-edge_lt(g,e),))

    for quad in combinations(ids,4):
        for start in range(4):
            i,j,h,l = quad[start:] + quad[:start]
            # Each chord crossing another splits it at an interior point.
            # Sum of crossing diagonals strictly exceeds the sum of opposite sides.
            imply((),(edge_lt((i,l),(i,h)),edge_lt((j,h),(j,l))))

    start = 0
    for length in caps:
        arc = [(start+h) % n for h in range(length+1)]
        for i,j,h in combinations(arc,3):
            # Angle at j >= 90 degrees. Thus ih is longest, sector(h)<sector(i).
            imply((),(edge_lt((i,j),(i,h)),))
            imply((),(edge_lt((j,h),(i,h)),))
            compare(SECTOR,2,j,h,i,step=1)
        start += length
    return symbols,clauses


def verify_regular(caps, levels, kind):
    # Regular n-gon: positive chord ranks depend only on circular difference,
    # with spacing pi/n between consecutive rays viewed from a fixed vertex.
    n = sum(caps)
    names,clauses = formula(caps, levels)
    def distance_step(p,x):
        h = (x-p) % n
        return min(h,n-h)
    values = {}
    for name,i in names.items():
        what,p,x,y = name
        if what == SHORTER:
            values[i] = distance_step(p,x) < distance_step(p,y)
        elif what == RANK:
            values[i] = distance_step(p,x)-1 >= y
        else:
            sector = (3 * (((x-p) % n) - 1)) // n
            values[i] = sector >= y
    unsat = sum(not any(values[abs(t)] == (t>0) for t in cl) for cl in clauses)
    if (unsat == 0) != kind:
        raise ValueError(f'wrong geometric control {n}, {levels}, {caps}: {unsat} bad clauses')
    return len(clauses),unsat


def controls(orders=range(5,18)):
    for n in orders:
        valid = [p for p in combinations_with_replacement(range(1,n//2+1),3) if sum(p)==n]
        # All enclosures of a regular polygon determined by a support triple of this type.
        for p in valid:
            verify_regular(tuple(p),n//2,True)
        count,bad = verify_regular(valid[-1],n//2-1,False)
        print(f'control n={n}: exact known ranks admitted for {len(valid)} cap types; too-small ranks violate {bad} clauses')


def name_map(package):
    module = importlib.util.spec_from_file_location('proof_variable_names', package/'model.py')
    loaded = importlib.util.module_from_spec(module)
    module.loader.exec_module(loaded)
    return loaded


def canonical(clauses):
    return Counter(tuple(sorted(cl)) for cl in clauses)


def reconcile(caps, package, dest=None):
    n=sum(caps)
    ours,clauses = formula(caps,n//2-1)
    released = name_map(package).build(caps)
    if set(ours) != set(released.variables):
        raise ValueError('different sets of named variables')
    translate = {i:released.variables[s] for s,i in ours.items()}
    nums = [tuple((1 if t>0 else -1)*translate[abs(t)] for t in c) for c in clauses]
    left,right = canonical(nums),canonical(released.clauses)
    if left != right:
        raise ValueError(f'different semantic constraints: {list((left-right).items())[:4]}, {list((right-left).items())[:4]}')
    lines = [f'p cnf {len(ours)} {len(nums)}\n']
    for cl in sorted(left):
        lines += [(' '.join(map(str,cl)) + ' 0\n')] * left[cl]
    data = ''.join(lines).encode('ascii')
    if dest:
        dest.write_bytes(data)
    return len(ours),len(nums),hashlib.sha256(data).hexdigest()


if __name__=='__main__':
    arg=argparse.ArgumentParser()
    arg.add_argument('--package',type=Path)
    arg.add_argument('--caps',type=int,nargs=3)
    arg.add_argument('--out',type=Path)
    arg.add_argument('--controls',action='store_true')
    options=arg.parse_args()
    if options.controls:
        controls()
    if options.package:
        cases = [tuple(options.caps)] if options.caps else [case for group in proof_inventory(options.package) for case in group]
        for p in cases:
            print(p,*reconcile(p,options.package,options.out),flush=True)
