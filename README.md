# Erdős Problem #645: exact thresholds W(c) for d > c*x, c = 3/2, 2, 5/2, 3

## Claim (finite partial advance; not a solution of #645, no prize claim)

W(c) = least N such that every 2-colouring of [1,N] contains a
monochromatic three-term progression x, x+d, x+2d with d > c*x.
Exact values by complete backtracking search (`data.csv`, witness
colourings of [1,W(c)-1] in `verify_independent.py`):

| c | W(c) |
|---|---|
| 1 | 46 (known, see below; reproduced as control) |
| 3/2 | 61 |
| 2 | 114 |
| 5/2 | 138 |
| 3 | 226 |

## Prior work (declared honestly)

#645 asks whether every 2-colouring of N has a monochromatic x,x+d,x+2d
with d > x. Resolved: Brown–Landman (1999) prove this for d > f(x) for
any increasing f (so W(c) exists for all c); Alweiss gave a simple proof
for c = 1. The exact threshold W(1) = 46 (with a 45-colouring avoiding
such a progression) was already claimed on 2026-12-10 in a Lean
formalisation (openagentswarms task t-b17ddd3f6b); it is reproduced here
only as a control and is NOT claimed as new. The claimed new values are
W(3/2) = 61, W(2) = 114, W(5/2) = 138, W(3) = 226.

## Novelty check (2026-12-26)

Checked before computing: OEIS searches; Zenodo/DataCite and web searches
for Erdős 645 December-2026 claims (which located the W(1) = 46 claim
above, hence its exclusion); erdosproblemaday submissions for #645;
searches for monochromatic progressions with d > 2x. No earlier values
of W(c) for c = 3/2, 2, 5/2, 3 were located in those sources. Absence of
a located source is not proof none exists; no priority claim is made.

## Method and exactness

`solver645.py`: backtracking with unit propagation over all triples
(x,x+d,x+2d), d > c*x, x+2d <= N; colour of 1 fixed by symmetry.
SAT at N = W(c)-1 (explicit witness) and UNSAT at N = W(c) for each c.
`verify_independent.py` is an independent implementation: generic CNF
DPLL (clauses x|y|z, ~x|~y|~z; smallest-index branching, no symmetry
fixing) confirming SAT(W-1)/UNSAT(W), direct audit of each witness
colouring against all triples, and negative controls (all-zero
colouring rejected; tampered witness detected).

## Reproduce

    ./run.sh

Not peer reviewed.
