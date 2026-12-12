# Finite proof for 14 through 21 vertices

Doruk Yüksel · 12 December 2026 · [Reproduction instructions and AI disclosure](README.md)

**Claim (a, d).** If $P$ consists of $n$ points in strictly convex position in the real Euclidean plane and $14\le n\le21$, some $p\in P$ determines at least $\lfloor n/2\rfloor$ distinct positive distances. The regular polygon attains this bound. Here (a) indicates an elementary argument and (d) a computation with supplied certificates.

## 1. The common reduction (a)

It suffices to prove the even cases $n=2m$. In a hypothetical counterexample, replace each positive distance in row $p$ by its rank starting at zero, with ties sharing one rank. There are $k=m-1$ available ranks. A row using fewer ranks uses an initial segment. Comparisons between lengths sharing a vertex are read at that vertex.

The [base argument](small/Geometry.md) proves the enclosing-disk reduction and gives the precise rank, crossing, triangle and sector constraints. In brief, antipodal contacts would supply an increasing chain of at least $m$ distances. Otherwise select three contacts forming a triangle containing the centre strictly inside it. The triangle is acute. Each of the three intervening boundary chains, called caps, lies in the disk on its chord as diameter. In any triple in order along a cap the middle angle is obtuse, and distances from either end increase strictly along the cap. The three edge counts sum to $n$ and each is at most $k$. Cyclic relabelling and reversal induce all permutations of the three contacts. Ties in cap sizes leave a relabelling freedom, without imposing any symmetry on the polygon.

For 14 and 16 vertices this gives precisely the [nine base formulas](small/README.md). Their checked empty clauses finish those two orders. The following sections give the extra implications and partitions used for 18 and 20.

## 2. Comparing adjacent caps (a)

Take contacts $U,V,W$ in either cyclic direction. Let $X$ be strictly inside the chain $UV$ and $Z$ on the chain from $V$ to $W$, including $W$ and excluding $V$. Put $L=|UV|$, $t=|VX|$, $r=|VZ|$, $\phi=\angle UVX$, $\theta=\angle UVZ$. Write $A,B,C$ for the angles at $U,V,W$. The disk gives $\angle UXV\ge\pi-C$ by extending $UX$ to the circle and using the exterior-angle theorem. Thus $\phi<C$, $\theta\ge B$ and $t\le L\cos\phi$. Whenever $r\le t$ and $\theta>\phi$,

$$
|UZ|^2-|UX|^2=(t-r)(2L\cos\phi-t-r)+2Lr(\cos\phi-\cos\theta)>0.
$$

Here are three ways the hypotheses arise.

1. If $|UW|\ge |UV|$ and $r\le t$, then $B\ge C$.
2. If $t\ge |VW|$, then $r\le |VW|\le t$. The chord of the enclosing circle along the ray $VX$ has length $2R\sin(C-\phi)$, by the tangent-chord angle. As $|VW|=2R\sin A$, this gives $\phi\le C-A<B$, using $2C<\pi$.
3. If $|UW|\ge|VW|$, $t\ge|UX|$ and $r\le t$, then $\phi\le\pi/4$ whereas $B\ge A$ and $C<\pi/2$ give $B>\pi/4$.

Each conclusion $|UZ|>|UX|$ also gives $|PZ|>|PX|$ at every intervening $P$ on the chain from $U$ to $X$. Indeed $|UX|+|PZ|>|UZ|+|PX|$ by the crossing diagonals.

With the disk centre at zero, $X=sU+t'V$ for positive $s,t'$ by radial order. If $|VW|\ge|VU|$, then $2X\cdot(U-W)>0$ because the $U$ term is positive and the $V$ term nonnegative. Thus $|XW|>|XU|$. Also $|UX|^2+|VX|^2\le |UV|^2<|UW|^2+|VW|^2$, so at least one of the two individual comparisons is strict in the same direction.

If $UV$ is a shortest support side, $C\le\pi/3$. The middle angle of every ordered triple in that cap is at least $2\pi/3$, forcing its two rays into the first and third 60-degree sectors. If $UW$ is a longest side then $\angle XVZ>B\ge\pi/3$, so $|XZ|>\min(|XV|,|VZ|)$. These implications are applied only in the formulas that need them. [Source and derivation](source/devam/GEOMETRI.md)

## 3. Eighteen vertices (a, d)

The sorted triples are $(8,8,2),(8,7,3),(8,6,4),(8,5,5),(7,7,4),(7,6,5),(6,6,6)$. The first four use the base formula. For the next two, the first comparison in Section 2 is applied in both directions. Where the two seven-edge caps agree in size, take the first chord to be at least as long as the second by reversal. For three six-edge caps the support chords may be arranged in weakly decreasing order. The strengthened formula for this last case has no prescribed initial run of distances.

Replay records for the [first four cases](replay-base.log), [7,7,4](replay-774.log), [7,6,5](replay-765.log) and [6,6,6](replay-666.log) give the final contradictions. The source programs and traces for all seven are in this repository.

## 4. Additional geometric tests for twenty vertices (a)

**Circumdisks.** Suppose a selected interval has endpoints $U=(-s,0)$ and $V=(s,0)$ on a disk containing the entire polygon. Put its interior chain vertices in $y>0$. A disk through the endpoints with centre $(0,t)$ contains $(x,y)$ exactly when $x^2+y^2-s^2\le 2ty$. Lower $t$ to the largest value of $(x^2+y^2-s^2)/(2y)$ over the interior chain. The inequalities across the chord only relax. A maximizing vertex $K$ yields a triangle $UKV$ with a circumdisk containing the entire polygon. Repeat in its two child intervals. The selection variables allow all choices of $K$. Each interior vertex is selected once, each non-root active interval has a parent, and active chords do not cross. These facts follow by induction on the interval length.

The circumcentre has barycentric weights $\lambda_U,\lambda_V>0$ and $\lambda_K<0$, since the angle at $K$ is obtuse and the other two are acute. For every $Z$ in the disk,

$$
\sum_{J\in\{U,K,V\}}\lambda_J(|ZJ|^2-|UJ|^2)=|ZO|^2-R^2\le0.
$$

For $Z\ne U$ with $|KZ|\le|KU|$, the $U$ term is strictly positive and the $K$ term nonnegative. Consequently $|VZ|<|VU|$. Exchange the endpoints for the other implication. If $|KU|\le|KV|$, the angle at $V$ is smaller than $\pi/4$. The child cap on $KU$ then has middle angles greater than $3\pi/4$. For $X$ in this child and $Z$ on the opposite path from $U$ to $V$, the angles satisfy $\angle KUX<\angle KVU\le\angle KUV\le\angle KUZ$. The calculation in Section 2 shows that $|UZ|\le|UX|$ forces $|KZ|>|KX|$.

**A second transfer rule.** For endpoints $U,V$ of an active cap, let $X$ be inside its chain, and $W$ across it with $\angle UWV<\pi/2$. For $Z$ on the opposite chain from $V$ up to $W$, excluding $V$,

$$
|UX|\le |UW|,\quad |VZ|\le |VX|\quad\Longrightarrow\quad |UZ|>|UX|.
$$

In the preceding coordinates the circumcentre heights for $X$ and $W$ satisfy $t_X\le t\le t_W<0$. Thus $R_X\ge R_W$. By the sine rule $\sin\angle UVX\le\sin\angle UVW$. The first angle is acute, so $\angle UVX\le\angle UVW$, including when the latter angle is obtuse. For $Z\ne W$ the ray order gives the strict angle inequality needed in Section 2. For $Z=W$ the conclusion also follows from the strict inequality between the sums of squared distances to the two endpoints, since $X$ is inside the diameter disk and $W$ outside it. This applies to child caps with the opposite parent endpoint, and to any other qualifying $W$. [Transfer rules](source/n20_875/IKIUCLU.md)

**Fans and diameter disks.** At a pin, compare the two angular gaps of any three rays in order. With outer directions $\alpha,\gamma$ and inner direction $\beta$, the sign of $2\beta-\alpha-\gamma$ changes monotonically as one ray advances with the other two fixed. For equal outer radii the nearer direction determines the nearer target as measured from the inner point. More generally, if the inner radius is $t$ and the outer radii satisfy $t\le r_1\le r_2$, a weakly smaller first gap gives a weakly shorter first distance, strictly if either comparison is strict. This follows by increasing the radius and then the angle in $r^2+t^2-2rt\cos\theta$.

Membership in the disk on $ac$ as diameter means $\angle abc\ge\pi/2$. It persists under enlarging the angle, or replacing $b$ by a point weakly closer to both endpoints. Two adjacent angles at one vertex cannot both reach $\pi/2$ inside its fan. Every convex quadrilateral has at least one angle at least $\pi/2$. If $p,a,b,c$ occur in this order and $|pb|\le\min(|pa|,|pc|)$, comparison of the base angles in the two triangles meeting along $pb$ gives $\angle abc\ge\pi-\angle apc/2$. This exceeds $\pi/2$, and exceeds $2\pi/3$ for an aperture below $2\pi/3$. A chain of ten or more edges with every interior point in the diameter disk would itself supply ten increasing distances. Also, a cycle of weak inequalities between actual side lengths cannot have a strict step. [Angle and cycle tests](source/n20_875/GEOMETRI.md) · [Diameter constraints](source/n20_866/ISPAT.md)

**Projections.** At a contact $B$, use depth $t_X=(X-B)\cdot(O-B)/R$ and a perpendicular horizontal coordinate. On each outgoing cap, depth strictly increases because distance from $B$ increases and the acute angle with $BO$ decreases. The two caps have opposite horizontal signs. Horizontal magnitude on each arm first increases and then can only decrease, allowing a flat maximum by convexity. For consecutive $Y,Z$ on one arm and $X$ on the other, an outward horizontal step with $t_X\le t_Y$ gives $|XZ|>|XY|$. A non-outward step with $t_X\ge t_Z$ gives the reverse strict inequality. Contacts satisfy $t_A=|BA|^2/(2R)$, and for all points $t_X\ge |BX|^2/(2R)$. With positive barycentric coordinates of the centre in $ABC$,

$$
2R(t_Y-t_X)=(\lambda_A+\lambda_C)(|BY|^2-|BX|^2)+\lambda_A(|AX|^2-|AY|^2)+\lambda_C(|CX|^2-|CY|^2).
$$

This translates simultaneous distance comparisons into depth comparisons. If $|BA|\ge|BC|$, then $t_A\ge t_C$. Once the arm to $C$ turns inward, distances to $A$ strictly decrease. A suffix of $\ell$ such steps requires $\ell$ ranks above the rank of $AC$ at $A$. Also $|AY|\le|AC|$ for an earlier $Y$ implies its horizontal magnitude is smaller than that of $C$, since its depth is strictly smaller. Every subsequent point therefore has larger horizontal magnitude than $Y$. [Detailed projection inequalities](source/n20_genel/GEOMETRI.md)

## 5. The twenty-vertex cover (a, d)

Use $A,B,C$ for the contacts in cyclic order, with cap sizes given along $AB,BC,CA$ respectively. The [inventory](source/N20_ISPAT_LISTESI.json) records the following cover.

* **Four cases with a nine-edge cap.** $(9,9,2),(9,8,3),(9,7,4),(9,6,5)$ have one trace each. They use the adjacent-cap comparisons, with the extra sector and transfer conditions for the latter two.
* **$(8,8,4)$, 45 traces.** The eight increasing ranks on each arm from $B$ omit one member of $\{0,\ldots,8\}$. By reversal the omitted ranks can be ordered $g\le h$. This also puts the first arm's ranks weakly above the second's, term by term. There are $9+8+\cdots+1=45$ choices. [Details](source/n20_884/ISPAT.md)
* **$(8,7,5)$, five traces.** The alternatives are $CA\ge\max(AB,BC)$, $BC\ge CA\ge AB$, $BC\ge AB\ge CA$, $AB>CA\ge BC$, and $AB>BC>CA$. Overlap on ties is harmless. [Details](source/n20_875/DURUM.md)
* **$(8,6,6)$, four traces.** Reverse to take $BC\ge CA$. The cases are $AB\le CA$, $CA\le AB\le BC$, $AB>BC=CA$, and $AB>BC>CA$. [Details](source/n20_866/ISPAT.md)
* **$(7,7,6)$, 112 traces.** Reverse to take $AB\ge BC$. The table below covers every relative order.

| Chord order | Leaves | Case index |
|---|---:|---|
| $CA>AB>BC$ | 12 | [long](source/n20_776/DESTEK_SIRALARI.md) |
| $AB>CA>BC$ | 18 | [mid](source/n20_776/DESTEK_SIRALARI.md) |
| $CA=AB>BC$ | 18 | [eqhi](source/n20_776/DESTEK_SIRALARI.md) |
| $CA>AB=BC$ | 9 | [long base](source/n20_genel/IKIZKENAR.md) |
| $CA=AB=BC$ | 18 | [equilateral](source/n20_genel/ESKENAR.md) |
| $AB>BC=CA$ | 1 | [short tie](source/n20_ortak/GECIS.md) |
| $AB>BC>CA$ | 3 | [strict](source/n20_ortak/GECIS.md) |
| $AB=BC>CA$ | 33 | [short base](source/n20_ortak/IKIZ_KISA_TAM.md) |

For the first three rows the two increasing lists at $B$ end in one of the pairs $(6,7),(6,8),(7,8)$ in shorter-first order. At $A$ the smaller of the two support ranks has respectively 2, 3 or 3 options. At $C$ it has two options in all three rows. These ranges follow from the minimum terminal rank of chain length minus one, and the maximum of 7 for a strictly smaller rank. This gives $12,18,18$. If $AB=BC$ the common length has rank 6, 7 or 8 at each support. When $CA$ is larger the endpoint ranks are at most 7. Ordering the endpoint ranks by reversal gives respectively $3\cdot3=9$ and $6\cdot3=18$ in the next two rows.

In the strict row the terminal pair at $B$ gives three choices. For either arm, subtracting $i-1$ from the $i$th rank gives a nondecreasing sequence in $\{0,1,2\}$. A comparison pattern $+,-,+$ between the arms would demand a value at least 3. The final comparison is positive, which excludes an earlier positive followed by a negative. This explains the extra order clauses. [Rank argument](source/n20_776/TEK_GECIS.md)

For the last row, 18 triples of ranks of the common length remain after ordering the endpoint ranks. Fifteen close directly. For 787, 788 and 777, refine by the ranks of $CA$ at $A,C$, each at least 5 and below the corresponding common rank. If the endpoint ranks agree one can order the two new ranks. This gives 3, 6 and 3 subcases respectively. In the 777 case with both new ranks 6, the seven ranks on the first arm end at 7 and omit exactly one rank from 0 to 6. Replacing that one subcase by seven gives $15+3+6+2+7=33$.

Each real counterexample must therefore satisfy at least one of the $4+45+5+4+112=170$ selected formulas. The second generators reconstruct the required clauses and the checkers validate the contradictions. The [replay commands](README.md) include all selected branches. Together with the preceding orders and the deletion and regular-polygon arguments, this proves the stated finite claim subject to the supplied computational checks and the mathematical reduction.
