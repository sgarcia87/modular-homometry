# Observers as sections of one Fourier intensity

Documentation v0.3.2 · 2026-12-01 · Adapted from the unified view and Lemma 2.4 of the unpublished working manuscript v1.2. This is a Fourier-algebraic synthesis of existing results, not a priority claim or an additional physical law. AI-assisted; human review pending.

## Definitions

For a binary word s of length n let w_i be its prefix weights, w_0=0, and let

    F_s(x,y)=Σ_(i=0)^n x^i y^(w_i),
    F_s*(x,y)=F_s(x^-1,y^-1),
    I_s(q,θ)=|F_s(exp(iq),exp(iθ))|².

The variables q and θ are dimensionless and periodic modulo 2π. For equal-amplitude coherent point scatterers on the lattice path (i,w_i), I_s is the ideal Fraunhofer intensity after removing a common envelope. It is defined mathematically on the two-dimensional torus.

## Lemma (observers as sections)

For words of the same length:

1. C_s=C_t iff I_s(q,θ)=I_t(q,θ) on the whole torus.
2. P_m(s)=P_m(t) iff I_s(q,2πk/m)=I_t(q,2πk/m) for every real q and k=0,...,m−1.
3. If m is prime, one primitive row (e.g. k=1) suffices in item 2.

Proof: on the torus I_s=(F_s F_s*)(exp(iq),exp(iθ)). The coefficient of x^d y^u for d>0 counts windows of length d and weight u. Equality on the whole torus is equivalent to equality of all Laurent coefficients by Fourier uniqueness. For a fixed m the coefficients reduced modulo y^m−1 are precisely the modular counts. The distinct m roots of unity determine the degree <m representative in y, including for Laurent polynomials by reducing negative powers modulo m. For each fixed root, equality for all q determines every coefficient in x. This proves both directions of item 2. For prime m, put ζ=exp(2πi/m); at each d the coefficient difference evaluated at ζ is Σ_r a_r ζ^r, where a_r are integer residue-count differences. Its vanishing implies that the polynomial of degree ≤m−1 is a constant multiple of 1+y+...+y^(m−1), the minimal polynomial. Since Σ_r a_r=0 (same number of windows), the multiple is zero. This proves item 3. QED.

## Dictionary

| Observer | Equivalent exact intensity data |
|---|---|
| Full composition profile C | Entire (q,θ) torus |
| Modular profile P_m | All m rows θ=2πk/m |
| P_m with prime m | One primitive row |
| Binary aperiodic autocorrelation | θ=π, normalized first sign |
| Finite ABC stack diffraction | θ=2π/3 (or 4π/3), with the known axial shift and labelled-rod/mirror conventions |

The k=0 row is common for fixed n. For composite m, a single primitive row is not assumed to determine the general residue histogram. For m=2 the sequence (-1)^(w_i) starts at +1; reversing the binary word reverses this sign sequence up to the global factor (-1)^(w_n). This normalization does not change autocorrelation. For ABC stacks use a_x=(2w_x−x) mod 3; the factor exp(−2πix/3) shifts the axial Fourier coordinate, and lateral mirroring conjugates the phase sequence. Periodic stacks require cyclic correlations and discrete Fourier samples, not the general finite-path torus; see APPLICATIONS.md.

## Relation to the existing theorems

- For the q-group pair the nonzero-angle intensity rows coincide precisely when exp(iθK)=1. The proof uses the reciprocal factors and the first different coefficient.
- For the mixed-radix catalogue and first differing digit j, the corresponding condition is exp(iθKB_j)=1. The modular criterion and prefix partitions follow at θ=2π/m. This single-row statement holds for the catalogue even at composite m, not for arbitrary words.
- Under the hypotheses of the primitive-root reconstruction theorem, the row θ=2π/p alone determines the word up to reversal. The criterion is sufficient, not necessary.
- The full intensity torus determines C, not necessarily a unique word. Access to complex fields or indexed coherent modes is a different observation model.

Physical caveat: an actual scattering apparatus accesses a wavelength- and geometry-dependent subset of the Fourier plane, potentially with envelopes, losses and finite resolution. The lemma assumes exact mathematical intensity functions and does not establish a physical measurement advantage. The cosmological inverse problem has its own observation maps; the lemma does not unify its transfer equations with lattice diffraction.

The previous constructions, code, exhaustive counts as reported, and applications are unchanged. No additional census, optical experiment or proof of bibliographic priority is claimed.
