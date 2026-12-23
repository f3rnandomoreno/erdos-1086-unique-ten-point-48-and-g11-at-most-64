# Erdős Problem #1086: the 48-triangle configuration of ten points is unique, and g(11) ≤ 64

Author: Fernando Moreno Ruiz. Licence: MIT (see `LICENSE`).

`g(n)` is the largest number of triangles of one positive area spanned by `n` points in the plane
(Erdős Problem #1086; Lean statement in google-deepmind/formal-conjectures,
`FormalConjectures/ErdosProblems/1086.lean`).

## Prior work

The repository [incrediblecrab/armchair-mathematics](https://github.com/incrediblecrab/armchair-mathematics),
folder `results/erdos-1086` (MIT licence, commit `c573ada242bc`, 2 December 2026), determines
g(5), …, g(10) = 7, 12, 18, 28, 36, 48. It also classifies the sets with many triangles of one
area: 15 six-point sets with at least 10, 19 seven-point sets with at least 16, 24 eight-point sets
with at least 24, 3 nine-point sets with at least 35, and no nine-point set with 37. It gives
60 ≤ g(11) ≤ 66. It states that its enumeration does not show that its 48-triangle ten-point
configuration is the only one. All of g(5), …, g(10) and these classifications are credited to that
work.

## New results

1. **Uniqueness at ten points.** Every 10-point set spanning 48 triangles of one area is an affine
   image of

       Q = {(0,0), (1,0), (2,0), (3,0), (0,2), (1,2), (2,2), (3,2), (1/2,1), (5/2,1)}

   whose 48 triangles have area 1.
2. **Eleven points.** An 11-point set containing 10 points with 48 triangles of one area spans at most
   60 triangles of that area; 60 is attained by adding (9/2, 1) to Q. Hence **g(11) ≤ 64**, improving
   66. Averaging then gives g(12) ≤ 85.
3. **Independent reproduction.** Our programs share no code with the repository above. They reproduce
   its classes for C(6,10), C(7,16), C(8,24), C(9,35) and the 10-point extensions with 48: the same
   classes with the same counts (`compare_prior.py`). The two exceptional cases of the chain are
   handled differently. For Type II six-point sets, the prior work uses Gröbner bases over systems with
   signed areas, cross-checked with z3; we use the exact search for six of the seven classes and one
   Gröbner computation for the last. For 9-regular eight-point sets, the prior work uses a SAT solver;
   we use a short lemma (Lemma 8 of the paper), with no SAT solver.

The proof is in `paper.pdf`. In outline:

- Points of degree ≤ 13 reduce the ten-point case to C(9,35) (part A). This is the step of the prior
  work.
- If every degree is at least 14 (case B), four sub-cases B1–B4 each give a chain of rigid
  extensions. The three counting lemmas behind them are proved in the paper.
- The last sub-case needs a *core lemma*: a 7-point set with exactly 15 unit triangles, minimum
  degree ≥ 6 and at most 9 in every 6-subset is one of 3 explicit sets. Its proof takes three steps:
  1. list the 20904 possible labelled patterns;
  2. compute every realisation exactly;
  3. use Gröbner bases for the 8 patterns that stay flexible.
- All case-B chains reach only Q, whose minimum degree is 12, so case B is empty.

## Running the checks

    sh run_checks.sh                    # or: PYTHON=/path/to/python3 sh run_checks.sh

It needs Python 3.9 or later and sympy (used for Gröbner bases); python-flint is optional
(`pip install python-flint`). It re-runs every step in a fresh `work/` folder and compares each step's
standard output with `logs/`. Timings go to `work/*.err`. It then re-runs the referee's independent
programs (`referee/`, see its README) against `referee/logs/` (wall-clock times masked), including the
FLINT cross-check when python-flint is installed (otherwise it prints `SKIPPED`), and compares the
referee's classes with ours one by one. The whole run takes 2 to 5 minutes; it ends with
`ALL CHECKS PASSED`. The logs were produced with Python 3.14.7, sympy 1.14.0 and python-flint 0.9.0
on macOS (arm64).

| step (`code/`) | what it establishes | log |
|---|---|---|
| `run_chain.py` | C(4,3), C(5,6), C(6,10) Type I, C(7,16), C(8,24) (non-9-regular), C(9,35), C(10,48) part A, C(10,49) = ∅; line multiplicities; the five-point conditions | `logs/run_chain.log` |
| `run_typeII.py` | the 7 classes of 5-regular 10-edge 3-graphs on 6 vertices are not realisable (Type II sets do not exist) | `logs/run_typeII.log` |
| `run_core.py` | the core lemma: 109 six-vertex classes, 20904 labelled patterns, 3 realised seven-point classes | `logs/run_core.log` |
| `run_nine_regular.py` | no 9-regular 8-point set with 24 (case c ≥ 4: 17, 12 and 4 sets for s = 10, 11, 12, 17 distinct classes; case c ≤ 3: 3 sets) | `logs/run_nine_regular.log` |
| `run_caseB.py` | case B (minimum degree ≥ 14) of the ten-point theorem is empty | `logs/run_caseB.log` |
| `run_g11.py` | the best eleventh point for Q has 12 triangles; g(11) ≤ 64 | `logs/run_g11.log` |
| `compare_prior.py` | our classes equal those of the prior work | `logs/compare_prior.log` |
| `run_controls.py` | controls, below | `logs/run_controls.log` |

Library modules:

- `geo.py`: exact geometry, extension step and canonical forms.
- `realise.py`: exact realisation of a pattern.
- `algebra.py`: the Gröbner step.
- `realise_cert.py`: a second, independent realisation routine.
- `common.py`: helpers.

## Controls

1. **Recovery.** The exact search recovers each of the 68 classified configurations from its own
   pattern. A planted defect (one line instead of two per edge) makes it recover none.
2. **Algebraic step.** A realisable pattern that stays flexible from every start edge gives non-trivial
   Gröbner bases: three points at unit spacing on a line, two at unit spacing on a parallel line, and
   one more on it. The 2-(6,3,2) design gives none.
3. **Rigidity refusal.** In case B3, a need of 4 at the eighth point is refused, because a line serves
   4 pairs.
4. **Orbit count.** For the 109 six-vertex classes, the sum of 6!/|Aut| is 55620, with automorphisms
   counted by brute force. This equals the number of labelled graphs. Dropping one class breaks the
   identity.
5. **Independent cross-check of the core lemma.** `realise_cert.py` orders vertices by combinatorial
   certificates and intersects two explicit lines per step. It settles 20718 of the 20904 patterns,
   agrees with `realise.py` on every one of them, and finds the same 3 classes. The other 186 patterns,
   including the 8 flexible ones, rest on `realise.py` and `algebra.py` alone.

## Trust base and limits

- All geometry uses exact rational arithmetic.
- Gröbner bases are used for the 2-(6,3,2) design and for the 8 flexible seven-point patterns (one
  isomorphism class). They were computed with sympy and confirmed with a second engine, FLINT
  (python-flint 0.9, Buchberger, degrevlex): from two start edges each, all 8 + 8 systems of the
  design and all 24 + 8 systems of the flexible class give the unit ideal. On a realisable flexible
  control both engines give non-trivial bases. (From a third start edge of the flexible class, 9 of
  16 systems give the unit ideal and 7 reach the iteration limit of FLINT's naive algorithm; one start
  edge is enough.) Script: `referee/code/flex_flint_mio.py`.
- The written steps are in the paper: the degree and placement lemmas, the Type II and 9-regular
  reductions, and the counting lemmas of cases B1–B4.
- This is not a formal proof.
- C(10,47) is not attempted. Going below g(11) ≤ 64 would need it, and its direct reduction starts
  from C(9,33).

## Third-party data

`third_party/armchair-mathematics/` holds unmodified copies of two result files of the prior work,
under their MIT licence. Only `compare_prior.py` and the referee's `cmp_am_mio.py` use them.

## How this was produced

This work was produced with AI agents: Claude Opus 5.5 (Anthropic) in Claude Code, coordinating Claude
subagents. One agent did the following:

- reproduced the prior classifications with its own code;
- found the case analysis and the core lemma;
- wrote the programs and the paper.

A first attempt to settle case B with a SAT encoding of growth rules did not finish within its time
limit and is not used.

A second Claude agent refereed the result. It wrote its own code before reading ours (now in
`referee/`) and redid:

- the extension of Q by an eleventh point (at most 12 new triangles);
- the whole chain from C(4,3) to C(10,49), matching the prior work's JSON files class by class;
- the Type II case;
- the core lemma, with a second enumeration (deleting a vertex of maximum degree) that gives the same
  3536 isomorphism classes of patterns;
- the 9-regular lemma;
- the chains B1–B4 and Table 2 of the paper, number by number;
- the counting lemmas, also tested on 3000 random 3-graphs.

It confirmed the unit ideals with sympy (also in a signed formulation) and with FLINT, and found no
failing step. Its objections (a sympy-only trust base, a miscount of sets in the 9-regular lemma, the
wording of the comparison with the prior work) are corrected in this version. `run_checks.sh` re-runs
its programs and compares its classes with ours.

The human author chose to publish the result and did not verify it by hand.
