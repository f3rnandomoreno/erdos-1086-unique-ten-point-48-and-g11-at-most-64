# Referee's independent check

The programs in `code/` were written by a second Claude agent acting as referee, before it read the
package's code. They share no code with `../code/`; they reuse the same strategy (placement lemma,
canonical forms, exact realisation of patterns, Gröbner bases) with an independent implementation.
They are included unchanged. They write their intermediate files (`*.pkl`) in the current directory, and
`cmp_am_mio.py` reads the prior work's JSON files from `../am_repo/results/`; `../run_checks.sh` sets
up this layout in `work/referee/` and runs them there.

`logs/` holds their standard output with wall-clock times replaced by `T`. Python 3.14.7, sympy 1.14.0,
python-flint 0.9.0.

| program | what it checks |
|---|---|
| `test_q.py` | e(Q) = 48, degrees 12⁴ 16⁶; an eleventh point adds at most 12 triangles (no point with 13), at (−3/2, 1) and (9/2, 1) |
| `chain_mio.py` | the chain C(4,3), C(5,6), C(6,10) Type I, C(7,16), C(8,24), C(9,35), C(10,48) part A, C(10,49) = ∅ |
| `cmp_am_mio.py` | these classes equal those in the prior work's JSON files |
| `five_mio.py` | the 5-point patterns of C(5,6) |
| `identities_mio.py` | the counting identities of cases B2/B3 on 3000 random 3-graphs, and the arithmetic of the case split |
| `typeII_mio.py` | Type II: 1044 labelled 3-graphs, 7 classes; six have no realisation, the design gives the unit ideal (sympy) |
| `patterns_mio.py` | core lemma, enumeration: 55620 labelled graphs, 109 classes, 20904 patterns |
| `B4_mio.py` | the 3 core sets; chain B4 is empty; second case of the 9-regular lemma |
| `core_mio.py` | core lemma: 20896 patterns settled by exact search, 8 flexible, 3 realised classes equal to those claimed |
| `core_route2_mio.py` | core lemma by a second enumeration (deleting a vertex of maximum degree): the same 3536 isomorphism classes, consistent results from every start edge, the same 3 classes |
| `flex_inspect.py` | the 8 flexible patterns form one isomorphism class |
| `flex_groebner_mio.py a` | sympy: unit ideal for every system of the flexible class from 4 start edges |
| `flex_control_mio.py` | a realisable flexible pattern gives non-trivial bases (sympy) |
| `flex_flint_mio.py` | FLINT: unit ideals for the flexible class and the design; non-trivial bases for the realisable control. Optional: skipped when python-flint is not installed |
| `caseB_mio.py` | chains B1, B2, B3 and the first case of the 9-regular lemma (17, 12 and 4 sets, 17 distinct classes, none 9-regular) |

`compare_with_package.py` was written by the package's author, not by the referee. It re-canonicalises
the package's classes with the referee's `canon()` and checks that they equal the referee's classes,
from C(4,3) to C(10,48) and for the core lemma.

Not included: the referee's signed Gröbner run (`flex_groebner_mio.py b`, 49152 systems, all unit
ideals), which is slow. Run it by hand from `work/referee/code/` after `run_checks.sh`.
