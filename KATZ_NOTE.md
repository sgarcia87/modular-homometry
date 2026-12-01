# Prime lengths and binary aperiodic autocorrelation

Working note · 2026-12-01. Research direction: Sergi Garcia Mecinas; AI-assisted derivation and checks. The irreducibility argument is standard. Priority of this application has not been established.

## Statement

Let ℓ be an odd prime with multiplicative order ord_ℓ(2)=ℓ−1. Every sequence of length ℓ with coefficients in {−1,+1} is determined by its full aperiodic autocorrelation up to negation and reversal. Thus ℓ is unequivocal in the terminology of Katz, Rahman and Ward (2025).

## Proof

Write A(x)=Σ_(i=0)^(ℓ−1) a_i x^i. Modulo 2, all coefficients are 1, hence A reduces to Φ_ℓ(x)=1+x+...+x^(ℓ−1). Over F_2, the primitive ℓ-th roots have Frobenius orbits of size ord_ℓ(2); by hypothesis this is ℓ−1, so Φ_ℓ is irreducible. The leading coefficient of A is ±1, and its coefficients are primitive. Gauss's lemma and degree-preserving reduction therefore imply irreducibility over Q. The same holds for any other such B.

Equal autocorrelations mean A(x)A(x^-1)=B(x)B(x^-1). Multiplying by x^(ℓ−1) yields A A^rev=B B^rev. In Q[x], A is irreducible and so divides B or B^rev. Degrees coincide and leading coefficients are ±1, giving B=±A or B=±A^rev. QED.

This is a sufficient criterion, not a characterization. It yields the odd primes 3, 5, 11, 13, 19, 29, 37 through 44, consistent with the published table. These are sequence lengths ℓ, not the binary-word lengths n=ℓ−1 in the prefix construction. The general cyclotomic-field version for modular substring profiles is in EXTENDED_W.md.

## Conditional infinitude

Hooley's 1967 result implies Artin's primitive root conjecture under the appropriate GRH for Dedekind zeta functions of the relevant Kummer extensions. Applied to 2, it yields infinitely many such primes ℓ and hence infinitely many unequivocal sequence lengths, conditional on that GRH. This addresses the question of finitude in Katz–Rahman–Ward only conditionally. It does not settle the unconditioned question, and no claim is made that this consequence has not appeared before.

## References and status

- D. J. Katz, A. Rahman, M. J. Ward, Sequences With Identical Autocorrelation Functions, IEEE Trans. Inf. Theory 71 (2025), 3194–3202, DOI 10.1109/TIT.2025.3529639; https://arxiv.org/abs/2308.07467.
- C. Hooley, On Artin's conjecture, J. Reine Angew. Math. 225 (1967), 209–220.
- Standard finite-field cyclotomic irreducibility criterion and Gauss's lemma.

The historical email in archive/claude-preprint-v0.1-superseded.zip is not current and must not be sent unchanged. The project owner reports having contacted Katz with the observation. No reply is documented here. Private correspondence is not included. The criterion remains sufficient, not necessary: lengths 7 and 23 are unequivocal in the published table without meeting it. The consolidated manuscript v1.1 remains a working draft.
