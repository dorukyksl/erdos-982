# Distinct distances from a vertex of a convex polygon with 14 to 17 vertices

Review draft for [Erdős Problem 982](https://www.erdosproblems.com/982). This AI-assisted computer proof is available for scrutiny. The draft makes no priority claim.

## Statement

**(a, d)** Let P consist of n points in strictly convex position in the real Euclidean plane. For n equal to 14, 15, 16 or 17, some vertex of P determines at least floor(n/2) different positive distances to other vertices. This is sharp.

## Proof

For n equal to 14 or 16, suppose that every vertex sees at most n/2 − 1 distances. The [geometric argument](Geometry.md) rules out an antipodal support pair and maps every remaining polygon to a satisfying assignment for at least one of the following triples. A triple records the numbers of polygon edges along the three boundary chains between selected contacts of a smallest enclosing disk.

| n | Upper limit assumed at each vertex | Complete list of triples up to relabelling |
|---|---:|---|
| 14 | 6 | (6,6,2), (6,5,3), (6,4,4), (5,5,4) |
| 16 | 7 | (7,7,2), (7,6,3), (7,5,4), (6,6,4), (6,5,5) |

Each of these nine formulas has a checked derivation of the empty clause, contradicting the assumed polygon. For n equal to 15 or 17, delete any vertex. The remaining set is strictly convex, and the even-order conclusion supplies the required vertex. Restoring the deleted point preserves every distance already seen. In a regular n-gon of circumradius R the distances at a vertex are exactly 2R sin(πj/n) for j from 1 to floor(n/2). They are strictly increasing in j, proving sharpness.

## Reproduction and scope

Run the following command at the root of the extracted folder with Python 3.9 or later and a C++17 compiler. The verifier uses the Python standard library and local source files.

~~~sh
python3 -B verify_review.py
~~~

The verifier checks the support cover by three enumerations. It reconstructs the formulas, replays the supplied reverse unit propagation certificates, compares the clause multisets against a second encoding and checks the explicit implication chains with a second checker. The second encoder uses the first encoder's variable numbering for proof replay. No SAT solver is required. The geometry and the correctness of its translation are mathematical review obligations. The executable checks address the finite contradictions. The files under independent are shared components from a larger research archive. Use the entry point above for this subset.

For a further check with the included DRAT-trim and LRAT checker sources, run the following command using a C99 compiler. It builds the independently generated formula for each case, verifies the RUP trace, generates explicit LRAT justifications and checks them against that formula.

~~~sh
python3 -B verify_lrat.py
~~~

The supplied replay.log and lrat.log record the two commands. The checker sources retain their original attribution and licenses.

## Context and provenance

Paul J. Lee reports a [computer verification through n = 13](https://github.com/Paulee314/erdos982). Quantavane reports a [Lean proof through n = 13](https://quantavane.com/achievements/theorems/erdos-problem-982-for-every-n-up-to-13/). These results provide context. The present argument starts with 14 and 16 directly. It does not assume the smaller cases.

The source files and proof traces come from the project’s earlier computational archive. ChatGPT and Codex were used extensively to develop arguments, write and run programs, and prepare the text. See the [complete submission](../README.md) for scope and provenance.
