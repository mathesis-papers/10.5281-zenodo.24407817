# A sharp affine-exponent criterion for Hanna's binomial-power integrality conjectures

Haobo Ma — ChronoAI Pte Ltd, Singapore  
Wenlin Zhang — National University of Singapore; ChronoAI Pte Ltd, Singapore

## Results

For nonnegative integers `u,w,c`, the ordinary coefficients of

`exp(sum(n>=1, sum(0<=k<=n, binomial(n,k)^(u*(n-k)+w*k+c) * x^(n+k)/n)))`

are integers exactly when `c>=1` or `u+w>=2`. The note gives a complete
written proof, including the endpoint and prime-two cases. The three excluded
triples have explicit nonintegral coefficients. It also proves the linked
negative-binomial conjectures, includes the coefficient-array linear-exponent
extension, establishes Gauss congruences for eight logarithmic companions,
confirms three nonintegral comparison series, and corrects the A181079
companion from A181076 to A181078 (degree-four values 59 and 95, respectively).
The A181075 exponential link is also corrected from A181076 to A181074;
the corresponding degree-four logarithmic values are 59 and 71.

The primary posing source is [Hanna's A181082 COMMENT](https://oeis.org/A181082),
2 October 2010, entry revision 6 dated 22 September 2025. The note's coverage
table identifies all eight exponential entries and their companions, source
assertions, additional consequences, and the distinct statements outside its
scope. No absolute priority claim is made.

## Build

Use **Tectonic 0.17.0**:

```sh
tectonic --untrusted note.tex
```

Alternatively, run `pdflatex -interaction=nonstopmode -halt-on-error note.tex`
twice. The bibliography is embedded; BibTeX and external figures are unnecessary.
The document uses standard LaTeX packages listed in `note.tex`.

## Exact arithmetic

Python 3.10 or later, standard library only:

```sh
python3 verify.py --output reproduced-verification.json
cmp verification.json reproduced-verification.json
```

The checker computes all eight exponentials and Euler products through degree
70 and independently evaluates the direct exponential sum through degree 16.
It compares 574 values from the cited sixteen OEIS sequences. It checks the
sharp criterion for the 72 admissible triples with `0<=u,w<=4`, `0<=c<=2`
through degree 16. Array divisibility and prime scaling use `1<=n<=24`,
`0<=k<=n` for binomial arrays, `0<=k<=24` for negative-binomial arrays,
and primes `2,3,5,7,11`. Logarithmic Gauss congruences use every `m` with
`p*m<=70` for those primes. The three excluded triples and all three source
comparison series are checked by exact rational arithmetic.

`source-values.json` retains the exact reference integers in hexadecimal,
alongside source URLs, attribution, indices and original source digests.
`verification.json` gives deterministic ranges, counts and coefficient digests.
These finite checks support the written proofs; they do not replace their
unbounded conclusions. The general coefficient-array extension has its written
proof in Corollary 6; its full parameter range is not a finite-check claim.

## Formal scope

The seven linked `.lean` files in the note give their respective `result`
declarations for A181082, A181080, A181084, A181070, A181074, A181076 and
A181078 at one pinned source revision. Each states integrality of the literal
formal exponential in every degree, including degree zero. The A181070 file
also gives `coefficientDivisibility`, `coeffLift` and `integralGeneric` for
the base-array properties and the nonnegative-array criterion.

The exact parameter classification, the A166894 specialization, the logarithmic
congruences, the comparison values and the companion correction have written
proofs in `note.tex`. They are not the conclusions of those seven individual
`result` declarations.

## License

The note and checker: Creative Commons Attribution 4.0 International,
**CC BY 4.0**, `cc-by-4.0`. The reference values are attributed to the OEIS
contributors and retain the [OEIS terms](https://oeis.org/LICENSE).
