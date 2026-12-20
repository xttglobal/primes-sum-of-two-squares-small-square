# Primes of the form p = a² + b² with b ≪ log p

Julius Chandler, XTT · [Paper source](paper.tex) · Paper ([doi:10.5281/zenodo.25444946](https://doi.org/10.5281/zenodo.25444946))

For some absolute C > 0 and all sufficiently large X, the number of
primes p in (X, 2X] with p = a² + b² and 1 ≤ b ≤ C log p is of order
√X. For these primes a can be taken to be ⌊√p⌋. The same count holds
for the principal norm forms of all thirteen imaginary quadratic orders
of class number one, with the absolute value of the second coordinate
in place of b.

Ankeny and Kubilius proved infinitude at this scale under a Riemann
hypothesis for Hecke characters over ℚ(i). For the nonzero angular
modes we use the complex multiplication case of
[OpenAI's symmetric-power theorem](https://github.com/openai/math/blob/main/preprints/The-Riemann-hypothesis-for-elliptic-curves-over-Q-and-their-symmetric-powers-December-19-2026/paper.pdf)
(Theorem 11.17). Even the first Gaussian mode needs the fourth
symmetric power. The [Lean formalisation](https://github.com/openai/math/blob/main/lean/docs/386.md)
covers only the first power in this family.

The constant mode follows from
[OpenAI's theorem on Dedekind zeta functions](https://github.com/openai/math/blob/main/preprints/The-extended-Riemann-hypothesis-for-Dedekind-zeta-functions-December-11-2026/paper.pdf).
In these quadratic fields it also follows from Dirichlet GRH, proved
by [Levent Alpöge with Anthropic's Claude](https://alpo.ge/remark.pdf).
[Sernau and collaborators](https://github.com/lsernau/grh-lean) give
a shorter Lean proof.

The paper determines the finite conductors and uses the explicit
formula to count primes. [VERIFY.md](VERIFY.md) explains how to build
the paper and run [blocks.py](blocks.py). The script finds the least
positive b, when one exists, in each of 40 intervals up to 10¹².
The proof is independent of this finite search.
