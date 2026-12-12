"""Build the propositional rank relaxation described in the accompanying paper.

No numerical coordinates or floating-point operations enter this file.
"""
from itertools import combinations, permutations
from pathlib import Path
import sys


def possible_caps(n):
    """Three positive cap lengths up to permutation for a hypothetical failure."""
    k = n // 2 - 1
    return [(a, b, n-a-b) for a in range(k, 0, -1) for b in range(a, 0, -1)
            if 1 <= n-a-b <= b]


class Formula:
    def __init__(self):
        self.variables = {}
        self.clauses = []

    def var(self, label):
        if label not in self.variables:
            self.variables[label] = len(self.variables) + 1
        return self.variables[label]

    def add(self, *literals):
        self.clauses.append(literals)

    def write(self, path):
        with open(path, 'w', newline='\n') as out:
            print('p cnf', len(self.variables), len(self.clauses), file=out)
            for clause in self.clauses:
                print(*clause, 0, file=out)


def build(caps):
    n = sum(caps)
    k = n // 2 - 1
    if n % 2 or k < 2 or tuple(caps) not in possible_caps(n):
        raise ValueError('expected three decreasingly ordered feasible cap lengths')
    f = Formula()

    def level(p, x, h):
        return f.var(('rank at least', p, x, h))

    def less(p, x, y):
        return f.var(('distance to x less than distance to y', p, x, y))

    def sector(p, x, h):
        return f.var(('sector at least', p, x, h))

    for p in range(n):
        rest = [x for x in range(n) if x != p]
        # The row rank lies in {0,...,k-1}. Give each threshold its own bit.
        for x in rest:
            for h in range(1, k-1):
                f.add(-level(p,x,h+1), level(p,x,h))
        for x,y in permutations(rest, 2):
            lt = less(p,x,y)
            # lt -> rank(x)+1 <= rank(y), including both endpoints.
            f.add(-lt, level(p,y,1))
            f.add(-lt, -level(p,x,k-1))
            for h in range(1,k-1):
                f.add(-lt, -level(p,x,h), level(p,y,h+1))
            # not lt -> rank(y) <= rank(x).
            for h in range(1,k):
                f.add(lt, -level(p,y,h), level(p,x,h))
        ordered = [(p+h) % n for h in range(1,n)]
        for a,b,c in combinations(ordered,3):
            # In p,a,b,c order, |pb|+|ac| > |pc|+|ab|.
            f.add(less(p,c,b), less(a,b,c))

    # Comparisons in three rows must be consistent for each triangle.
    for a,b,c in permutations(range(n),3):
        # |ab| <= |ac| <= |bc| implies |ab| <= |bc|.
        f.add(less(a,c,b), less(c,b,a), -less(b,c,a))

    # Split each vertex fan, in cyclic order, into sectors of width pi/3.
    for p in range(n):
        rays = [(p+h) % n for h in range(1,n)]
        f.add(-sector(p,rays[0],1))
        for x in rays:
            f.add(-sector(p,x,2), sector(p,x,1))
        for x,y in zip(rays,rays[1:]):
            for h in (1,2):
                f.add(-sector(p,x,h), sector(p,y,h))
        for x,y in combinations(rays,2):
            # If xy is a longest side of pxy then the sectors strictly differ.
            exception1 = less(x,y,p)
            exception2 = less(y,x,p)
            f.add(exception1, exception2, sector(p,y,1))
            f.add(exception1, exception2, -sector(p,x,1), sector(p,y,2))
            f.add(exception1, exception2, -sector(p,x,2))

    start = 0
    for steps in caps:
        chain = [(start+h) % n for h in range(steps+1)]
        for a,b,c in combinations(chain,3):
            # The middle angle is at least pi/2 in the cap. Hence ac is
            # longer than ab and bc. Around b the ray bc precedes ba.
            f.add(less(a,b,c))
            f.add(less(c,b,a))
            f.add(sector(b,a,1))
            f.add(-sector(b,c,1), sector(b,a,2))
            f.add(-sector(b,c,2))
        start += steps
    return f


if __name__ == '__main__':
    if len(sys.argv) != 5:
        raise SystemExit('Usage: python model.py a b c formula.cnf')
    build(tuple(map(int,sys.argv[1:4]))).write(Path(sys.argv[4]))
