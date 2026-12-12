# Distinct distances from a vertex of a convex polygon, 14–21 vertices

**Doruk Yüksel · Computer-assisted partial result for [Erdős Problem #982](https://www.erdosproblems.com/982) · 12 December 2026**

For a finite set $P$ of points in strictly convex position in the real Euclidean plane, put

$$D_P(p)=\bigl|\{|p-q|:q\in P,\ q\ne p\}\bigr|,\qquad
f(n)=\min_{|P|=n}\max_{p\in P}D_P(p).$$

**Claim for review.** For $14\le n\le21$, $f(n)=\lfloor n/2\rfloor$. The proof uses elementary geometry and computer-checked propositional refutations. The general conjecture remains open in this work.

| Number of vertices | Guaranteed distances | Even-order support triples | Refutations in the selected cover |
|---|---:|---:|---:|
| 14, 15 | 7 | 4 | 4 |
| 16, 17 | 8 | 5 | 5 |
| 18, 19 | 9 | 7 | 7 |
| 20, 21 | 10 | 8 | 170 |

## How to read the proof

The [geometric reduction](small/Geometry.md) explains how any hypothetical counterexample gives a Boolean assignment. For $n=2m$, its vertices see at most $m-1$ positive distances each. Three contacts of the smallest enclosing disk cut the boundary into chains of at most $m-1$ edges each. The alternative of two antipodal contacts already gives the desired vertex. The local distance ranks must respect crossing diagonals, triangle comparisons and angles.

At 14 and 16 vertices those rules suffice. At 18 and 20 vertices the argument adds comparisons across adjacent chains and, in some cases, recursively constructs triangles whose circumdisks contain every point. See the [proof and case index for the larger orders](PROOF.md). The [20-vertex inventory](source/N20_ISPAT_LISTESI.json) lists the exact proof files. Detailed supporting notes in the source folders are in Turkish and English. The release contains the selected supporting materials. The source directory alone omits the large 20-vertex traces.

An empty clause in every case rules out the hypothetical polygon. For odd $n$, remove any vertex and apply the result for $n-1$. Restoring it cannot reduce the number of distances already present at the witnessing vertex. A regular polygon gives equality because its chord lengths are strictly increasing in the smaller cyclic separation up to $\lfloor n/2\rfloor$.

## Reproduce the checks

Use Python 3.9 or later, a C99 compiler and a C++17 compiler. Run from the repository root. No SAT solver is needed for replay.

**14 and 16.** The [small package](small/) is self-contained. The first command compares two encodings and checks the proofs by unit propagation and explicit reasons. The second runs DRAT-trim and a separate LRAT checker.

~~~sh
python3 -B small/verify_review.py
python3 -B small/verify_lrat.py
~~~

**18.** The first command below includes four eight-edge-chain cases as well as smaller orders. The next three commands check the three remaining cases. All the necessary files are in the repository.

~~~sh
python3 -B source/devir/proof/independent/run_audit.py source/devir/proof --jobs 2
python3 -B source/yedi/dogrula.py
python3 -B source/karisik/dogrula.py
python3 -B source/devam/dogrula.py G6-6-6
~~~

**20.** Download the [full certificate archive](https://github.com/dorukyksl/erdos-982/releases/download/v1.0/Erdos_982_n20_n21_Ispat_ve_Sertifikalar.zip) from the [release](https://github.com/dorukyksl/erdos-982/releases/tag/v1.0). Its SHA-256 is in [SHA256SUMS](SHA256SUMS). Extract it and run these commands inside the extracted folder named `Erdos_982_n20_n21`. The first checks integrity, coverage and geometric controls. The second replays the 170 selected certificates. Allow substantial time and scratch space for the larger LRAT traces.

~~~sh
python3 -B n20_tekrar.py --kontroller
python3 -B n20_tekrar.py --is 2
~~~

For a subset, use the same script with `--dal 875` to check the five cases for $(8,7,5)$. The [replay log](replay-875.log) includes the RAT steps. A log records a past run. The downloadable archive provides the evidence needed to repeat it.

## Scope and credits

The geometric lemmas and their encoding need mathematical review. The certificate checkers establish contradictions for the generated formulas. This is a submission for review, with no claim of peer review, full Lean formalisation or historical priority.

Paul J. Lee reports a [verification through 13 vertices](https://github.com/Paulee314/erdos982), and Quantavane reports [a Lean proof through 13](https://quantavane.com/achievements/theorems/erdos-problem-982-for-every-n-up-to-13/). The four even orders here are checked directly. The smallest-disk method is part of the classical work on this problem. See the [historical notes and references](source/devir/proof/PROOF.md).

Doruk Yüksel directed the investigation. OpenAI ChatGPT and Codex were used extensively for mathematical arguments, implementation, computational searches, verification runs and drafting. The work draws on the project's earlier handover archive. Separate programs were used to check the computations. The included third-party checker sources retain their original attribution and licence notices.

## Citation and reuse

Suggested citation: Doruk Yüksel (2026), *Distinct distances from a vertex of a convex polygon, 14–21 vertices*, version 1.0, [computational research archive](https://github.com/dorukyksl/erdos-982/releases/tag/v1.0). Please cite the version and commit when discussing or building on these computations.

This repository is public for examination and reproducibility. No project-wide open-source licence is granted. Third-party components retain the terms stated in their source files.
