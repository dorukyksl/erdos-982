# Pinned distances in strictly convex polygons

**(a, d) Finite result.** For every \(3\le n\le17\), the smallest possible value of the largest pinned distance count is exactly \(\lfloor n/2\rfloor\). At \(n=18\) we exclude every three-support case with an eight-edge cap. Four such cases and the sixteen cases required for the finite result have individually checkable proofs.

Throughout, **(a)** denotes an elementary rigorous argument, **(b)** reliance on a named published theorem, **(c)** an unverified hypothesis, and **(d)** an executed computation. The finite conclusion combines (a) and (d). Each step of the computational part has a certificate or a second exact computation. We make no claim of publication priority.

## (a) Smallest enclosing disk

Write \(P\) for the given vertices in cyclic order and \(d(X,Y)\) for Euclidean distance. A smallest enclosing disk exists. Its center \(O\) belongs to the convex hull of the points of \(P\) on its circle. Otherwise a direction toward that hull has positive inner product with every \(Q-O\) for a contact \(Q\). Moving \(O\) a sufficiently short way in that direction strictly lowers all contact distances. The other distances have positive slack because \(P\) is finite. This would shrink the disk.

If \(O\) lies on a segment between two contacts, those contacts are antipodes. In the other case, triangulate the contact hull. A triangle of contacts contains \(O\) in its interior, since an edge through \(O\) would have antipodal endpoints. The three forward arcs between its contacts each subtend less than a half-turn at \(O\). This remains true if there are more contacts on the circle.

For two consecutive selected contacts \(U,V\), take the boundary chain from \(U\) to \(V\) on the side away from \(O\). The vertices between them lie on that side of \(UV\) by convex order. The part of the enclosing disk on that side lies inside the disk with diameter \(UV\). Indeed, in coordinates \(U=(-s,0), V=(s,0), O=(0,-t)\), with \(t\ge0\), its points satisfy \(x^2+y^2+2ty\le s^2\) and \(y\ge0\). The same inclusion holds on both chains if \(U,V\) are antipodes.

For any \(A,B,C\) in order on that chain,
\[
\angle ABC\ \ge\ \angle UBV\ \ge\ \pi/2,\qquad
d(A,C)>\max\{d(A,B),d(B,C)\}.
\]
The second angle inequality follows from the diameter disk. For the first, the rays \(BV,BU\) occur between \(BC,BA\) in the interior fan at \(B\), allowing coincident endpoint rays. The final strict inequalities follow from the cosine rule in a nondegenerate triangle. In particular the first vertex of a chain with \(t\) edges sees \(t\) strictly increasing distances along it.

Put \(n=2m\) and suppose every pin has at most \(k=m-1\) distances. An antipodal pair is impossible, since one chain has at least \(m\) edges. The three chain sizes \(a,b,c\) are positive integers with sum \(n\) and maximum at most \(k\). A rotation or reversal of the three contact labels effects any permutation. Thus sorting loses no case. The program enumerates these triples in two ways, first by positive parts and then by choosing the two support indices other than zero.

## (a) What a hypothetical failure must satisfy

Assign each pin \(p\) a row of ranks \(r(p,x)\in\{0,\ldots,k-1\}\), in strictly increasing order of the actual distances from \(p\). Equal distances receive equal ranks. Different rows may have different rank scales.

* **Crossing diagonals.** In cyclic order \(p,a,b,c\), the diagonals meet strictly inside both segments. Adding two strict triangle inequalities at their intersection gives \(d(p,b)+d(a,c)>d(p,c)+d(a,b)\). Hence \(r(p,c)<r(p,b)\) or \(r(a,b)<r(a,c)\).
* **Triangle comparisons.** The three numerical side lengths of each triangle have a consistent weak order. For example \(d(a,b)\le d(a,c)\le d(b,c)\) implies \(d(a,b)\le d(b,c)\). Impose every relabeling.
* **Ray order and angle.** The rays from \(p\) to subsequent vertices occur in polygon order inside an angle strictly smaller than \(\pi\). Measure from the first ray and give a ray of angle \(\theta\) the sector \(\lfloor3\theta/\pi\rfloor\in\{0,1,2\}\). These indices are nondecreasing and the first is zero. If \(xy\) is a longest side of \(pxy\), including a tie, \(\angle xpy\ge\pi/3\). The two sector indices must then differ. For \(a,b,c\) in forward order on a cap, the preceding diameter-disk argument also gives \(\operatorname{sector}(b,c)<\operatorname{sector}(b,a)\).
* **Cap lengths.** Every ordered cap triple \(a,b,c\) satisfies both \(r(a,b)<r(a,c)\) and \(r(c,b)<r(c,a)\).

These implications go only from a polygon to the abstract constraints. That direction suffices for a refutation.

## (a) Reading the certificates

The main encoder represents each bounded rank or sector by unary threshold bits. The bit indexed by \(h\) means its value is at least \(h\). Bits above the first false threshold are false. A bit \(L\) representing \(r_x<r_y\) requires \(r_y\ge r_x+1\) when \(L\) is true and \(r_x\ge r_y\) when \(L\) is false. The code imposes these implications at every threshold, including the two end conditions. The geometric assertions above then translate into clauses.

In a reverse unit propagation (RUP) proof, to add a clause \(C\) one assumes that every literal of \(C\) is false. A clause with a single remaining possible literal forces that literal. If such implications produce a contradiction, the current formula entails \(C\). Induction validates every added clause. In particular a verified empty clause excludes every assignment. The proof does not require completeness of unit propagation, the truth of a solver's status message, or that an arbitrary rank pattern can be embedded in the plane.

The second verifier reconstructs the formula from the mathematical rules, reconciles variable names, and checks equality of the clause multisets including multiplicities. It identifies the predecessors used by the contradiction. A separate checker inspects every literal in each supplied reason clause to verify that it was unit or conflicting at that point. The reason producer and the SAT solver are outside this checker's trust assumptions.

## (a, d) Complete cap partition and outcomes

Every entry in the second column has its own checked refutation. The third lists all the feasible sizes lacking a whole-partition certificate here.

| \(n\) | Refuted three-cap sizes | Remaining sizes |
|---|---|---|
| 4 | No triple can sum to 4 with all parts at most 1 | None |
| 6 | (2,2,2) | None |
| 8 | (3,3,2) | None |
| 10 | (4,4,2), (4,3,3) | None |
| 12 | (5,5,2), (5,4,3), (4,4,4) | None |
| 14 | (6,6,2), (6,5,3), (6,4,4), (5,5,4) | None |
| 16 | (7,7,2), (7,6,3), (7,5,4), (6,6,4), (6,5,5) | None |
| 18 | (8,8,2), (8,7,3), (8,6,4), (8,5,5) | (7,7,4), (7,6,5), (6,6,6) |

For odd \(n=2m+1\ge5\), delete any vertex. The other \(2m\) vertices stay strictly convex. A witnessing vertex in that subset still has at least \(m\) distances after the deletion is undone. The triangle case is immediate. In a regular \(n\)-gon the positive distances in every row are the strictly increasing chord lengths \(2\sin(\pi h/n)\) for \(1\le h\le\lfloor n/2\rfloor\). This gives the matching upper bound for every size considered.

The separate octagon proof in OCTAGON.md uses only the cap and crossing comparisons. Its two branches can be checked by hand. The optional small-case tree search uses a single global weak ordering of undirected lengths together with the integer ranks at each pin. It splits an unforced crossing disjunction into a strict inequality and its complement, with the remaining disjunct forced in the second branch. Transitive compositions with a strict edge stay strict, rank intervals tighten by one along a strict comparison, and inconsistent bounds or a strict cycle end a branch.

The remaining 18-vertex cases are handled separately in this release.

## Source locations

* P. Fishburn, *Distances in Convex Polygons*, pp. 284–285, especially C4 and the last paragraph of p. 285. [Springer original preview](https://page-one.springer.com/pdf/preview/10.1007/978-3-642-60406-5_25)
* H. Nozaki and M. Shinohara, *On a generalization of distance sets*, Proposition 4.18. [Full text](https://arxiv.org/pdf/0906.0199)
* P. C. Fishburn, *A remarkable eight-point planar configuration*. The original abstract describes the two squares. The classification was also checked in the preceding full text. [Article and abstract](https://doi.org/10.1016/S0012-365X(01)00134-0)
* P. Erdős and P. Fishburn, *A postscript on distances in convex n-gons*, theorem on p. 112. [Full text](https://link.springer.com/content/pdf/10.1007/BF02573998.pdf)
* A. Dumitrescu, *On distinct distances from a vertex of a convex polygon*, Theorems 1 and 2 in the conference text. [Full text](https://citeseerx.ist.psu.edu/document?doi=f4e977665be13759eff55793295ed1a2bfbab6f8&repid=rep1&type=pdf)
* Google DeepMind, *Formal Conjectures*. [Problem declaration](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjectures/ErdosProblems/982.lean) and [geometry definitions](https://github.com/google-deepmind/formal-conjectures/blob/main/FormalConjecturesForMathlib/Geometry/2d.lean).
