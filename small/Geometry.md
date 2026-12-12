# From convex polygons to finite contradictions

Here (a) marks an elementary geometric argument. The finite certificate checks are computational (d). A pin is a vertex from which distances are measured.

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
