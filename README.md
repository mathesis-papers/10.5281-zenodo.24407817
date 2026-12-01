# A sharp affine-exponent criterion for Hanna's binomial-power integrality conjectures

**Authors:** Haobo Ma, Wenlin Zhang

We prove Paul D. Hanna's integrality conjecture in OEIS A181082, COMMENT, first line (2 October 2010; entry revision 6, 22 September 2025), by prime-scaling congruences and the Dieudonne-Dwork criterion. More generally, for nonnegative integers u,w,c, the ordinary coefficients of exp(sum_{n>=1} sum_{k=0}^n binomial(n,k)^(u(n-k)+wk+c) x^(n+k)/n) are integers if and only if c>=1 or u+w>=2. The same method proves the linked negative-binomial conjectures and Gauss congruences for eight logarithmic companions, confirms three nonintegral comparison series, and corrects two companion cross-references.

- PDF: [frozen public file](paper.pdf)
- DOI: [https://doi.org/10.5281/zenodo.24701927](https://doi.org/10.5281/zenodo.24701927)
- Concept DOI: [https://doi.org/10.5281/zenodo.24407817](https://doi.org/10.5281/zenodo.24407817)
- License: CC-BY-4.0
- Version: 3
- Mathesis record: [hanna-a181080-integrality](https://mathesis-omega-research.apps.chrono-ai.fun/papers/hanna-a181080-integrality?version=3)

## How to cite

Haobo Ma, Wenlin Zhang (2026). A sharp affine-exponent criterion for Hanna's binomial-power integrality conjectures. Mathesis, version 3. https://doi.org/10.5281/zenodo.24701927

## Statement progress

| Statement | Formalization status | Source | Verification basis |
|---|---|---|---|
| Theorem (s1) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Lemma (s2) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Lemma (s3) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Lemma (s4) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Corollary (s5) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Corollary (s6) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Corollary (s7) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |
| Corollary (s8) | preparing | [Lean source](https://github.com/the-omega-institute/trureturing/blob/710a79fb947375958b6ba56de080a0a961bf9786/D5/S1/Recurrence/Algebraic/HannaA181082Integrality.lean) | No public receipt |

## Prove a result from this paper

For a ready paper-owned target, read its statement, mathematical value and source in `lean/targets.json`, then the exact proposition in `lean/targets/TARGET_ID/Target.lean`. In GitHub's browser editor, edit `lean/proofs/TARGET_ID/Solution.lean` and optional helpers under `lean/proofs/TARGET_ID/Modules/`, then open one target per pull request. Read the **Mathesis paper proof** check on that revision. This route needs no local Rust or Lean build, NyxID API token or shared-request registration. See [CONTRIBUTING.md](CONTRIBUTING.md) for the proof declaration, optional local setup and other contribution routes.

Mathesis aggregates paper targets and existing shared requests in one task pool and leaderboard, preserving original proof evidence and existing credit eligibility. Original paper authors and proof contributors remain separate; `formalization/nodes.json` retains the projected statement evidence and attribution. If this repository has no ready paper-owned target, follow the target's linked action in the Mathesis task pool.
