"""Exact controls. Only Python integer arithmetic is used by the executable checks."""
from functools import cache


def remainder(poly, divisor):
    work = list(poly)
    while len(work) >= len(divisor):
        leading = work.pop()
        offset = len(work) + 1 - len(divisor)
        for j, coefficient in enumerate(divisor[:-1]):
            work[offset + j] -= leading * coefficient
    return tuple(work + [0] * (len(divisor) - 1 - len(work)))


def divide_exactly(poly, divisor):
    work = list(poly)
    quotient = [0] * (len(work) - len(divisor) + 1)
    for i in reversed(range(len(quotient))):
        quotient[i] = work[i + len(divisor) - 1]
        for j, coefficient in enumerate(divisor):
            work[i + j] -= quotient[i] * coefficient
    if any(work):
        raise ArithmeticError("polynomial division left a remainder")
    return tuple(quotient)


@cache
def cyclotomic(n):
    poly = (-1,) + (0,) * (n - 1) + (1,)
    for d in range(1, n):
        if n % d == 0:
            poly = divide_exactly(poly, cyclotomic(d))
    return poly


def actual_counts(n, radii):
    # For z = exp(2 pi i/n), evaluate (r_i z^i - r_j z^j) times
    # its conjugate in Z[z]/Phi_n. A common scale factor is immaterial.
    mod = cyclotomic(n)
    def squared(i, j):
        h = (i - j) % n
        v = [0] * n
        v[0] = radii[i]**2 + radii[j]**2
        v[h] -= radii[i] * radii[j]
        v[(-h) % n] -= radii[i] * radii[j]
        return remainder(v, mod)
    return [len({squared(i, j) for j in range(n) if j != i})
            for i in range(n)]


def analytic_counts(n, denominator):
    # Independent lower/upper bounds in the proof in PROOF.md.
    num = 2**(n - 1)  # delta = num / denominator
    err = 8 * num * denominator + 4 * num**2
    checks = (
        err * n**3 < 32 * denominator**2,    # determinant sign persists
        2 * err * n**2 < 16 * denominator**2,  # distinct original groups stay apart
        num * n**2 < 8 * denominator,        # splits both members of a group
    )
    if not all(checks):
        raise ArithmeticError("separation or convexity could not be certified")
    # Count shorter cyclic steps and then split every two-member step.
    groups = [min(h, n - h) for h in range(1, n)]
    return len(set(groups)), sum(groups.count(h) for h in set(groups))


def fishburn_control():
    # Coefficients (a,b) mean a + b sqrt(3).
    def sub(x, y):
        return x[0] - y[0], x[1] - y[1]
    def sq(x):
        a, b = x
        return a*a + 3*b*b, 2*a*b
    def add(x, y):
        return x[0] + y[0], x[1] + y[1]
    def dist(p, q):
        return add(sq(sub(p[0], q[0])), sq(sub(p[1], q[1])))
    outer = [((1,1),(0,0)),((0,0),(1,1)),((-1,-1),(0,0)),((0,0),(-1,-1))]
    inner = [((a,0),(b,0)) for a in (-1,1) for b in (-1,1)]
    points = outer + inner
    rows = [{dist(p,q) for q in points if p != q} for p in points]
    # Independent computation by the symmetry classes of each square.
    # Four outer-to-outer sides have square 2(1+sqrt(3))^2 and the two
    # diagonals have square 4(1+sqrt(3))^2. Mixed squared distances =
    # ((1+sqrt(3)) +/- 1)^2 + 1.
    if rows != [{(8,4), (16,8), (4,0)}]*4 + [{(4,0), (8,0), (8,4)}]*4:
        raise ArithmeticError("incorrect Fishburn distance sets")
    # Outer diamond is |x|+|y| <= 1+sqrt(3); each inner norm is 2,
    # and (2-1)^2 < 3 proves strict inclusion.
    if not all(abs(x[0])+abs(y[0]) == 2 for x,y in inner) or not (2-1)**2 < 3:
        raise ArithmeticError("diamond containment failed")


def run():
    for n in range(3, 37):
        scale = 2**(3*n + 40)
        regular, generic = analytic_counts(n, scale)
        if regular != n//2 or generic != n-1:
            raise ArithmeticError("independent chord count")
        for radii, expected in (([scale]*n, regular),
                                ([scale + 2**i for i in range(n)], generic)):
            if actual_counts(n, radii) != [expected] * n:
                raise ArithmeticError(f"control mismatch at n={n}")
    fishburn_control()
    print("Exact controls passed for 3 <= n <= 36, at every pin: "
          "regular n//2, perturbed n-1; strict convexity certified.")
    print("Fishburn configuration: 3 distances at each pin, 4 hull vertices.")


if __name__ == "__main__":
    run()
