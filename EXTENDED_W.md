# Modular homometry — working consolidation v0.1 (2026-12-01)

Research direction: Sergi Garcia Mecinas; derivations, computations and review assisted by ChatGPT and Claude. No human peer review or priority established. No general open-source license is granted; see LICENSE.md. Historical working note retained in the public `modular-homometry` repository; census range corrected in v0.3.

## Result in this version: the exact-spectrum conjecture is false

For binary s of length n, C_s(d,k) counts contiguous windows of length d with k ones. P_m(s;d,r) sums C_s(d,k) for k congruent to r mod m. A pure modular collision has equal P_m but unequal C. Let N_m be the set of its possible lengths.

The original W family proved that n+1=2ab, a≥3, b≥m+1 suffices. Claude's conjecture that this condition is also necessary for m≥3 is **refuted** by the extension below: n=44 for m=3 and m=4. It does not refute the minimum-length conjecture n_min(m)=6m+5 or the conjecture of uniqueness at that minimum.

## Theorem: extended family with q groups

Let q≥2, b≥3, K≥2, α≥K+1 be integers, and e∈{0,1}. Construct words S and T from lists of prefix weights. Use v_i=max(0,i−1) for i=0,...,b−1 and vtilde_i=b−2−v_(b−1−i). For each group g=0,...,q−1, set K_g=0 except K_(q−1)=K. Its α local prefix weights are p_g(r)=max(0,r−(α−1−K_g)), 0≤r<α. Group starting weights H_0=0 and H_(g+1)=H_g+(b−2)+bK_g+e. Define the prefix weight at index (gb+i)α+r by

    S: H_g + i K_g + v_i + p_g(r)
    T: H_g + i K_g + vtilde_i + p_g(r).

Consecutive differences are always 0 or 1: inside each block by definition of p; between successive blocks by the steps of v or vtilde; between groups by e. Both lists start at zero and end at the same weight. They describe two binary words of length n=q b α−1. For q=2, b=j+1, α=u+1+K, e=1 this is exactly Claude's W, in its given orientation.

**Claim.** For every integer m≥2,

    P_m(S)=P_m(T) iff m divides K; C_S≠C_T.

The first unequal complete histogram is at d=α+1.

### Proof of modular equality

For the prefix polynomial F_s(x,y)=Σ_i x^i y^{w_i}, F_sF_s* has coefficient C_s(d,k) at x^d y^k for d>0, where * inverts both variables. Therefore P_m equality is equivalent to equal Laurent autocorrelations modulo y^m−1. Set X=x^α, V(Z,y)=Σ_(i=0)^(b−1) Z^i y^{v_i}; Vtilde(Z,y)=Z^(b−1)y^(b−2)V*(Z,y). Set A_g=Σ_(r=0)^(α−1) x^r y^{p_g(r)}. Direct summation of prefix weights gives

    F_S = Σ_g x^(gbα)y^H_g A_g V(X y^K_g,y),
    F_T = Σ_g x^(gbα)y^H_g A_g Vtilde(X y^K_g,y).

For m|K every y^K_g=1 modulo y^m−1, so the common factor G=Σ_g x^(gbα)y^H_g A_g is multiplied by reciprocal factors V(X,y), Vtilde(X,y). Their products with their own involutions agree. No cancellation or domain assumption is needed. This is a direct proof, not reliance on the earlier formal 313-term identity.

### Proof of the exact first difference and converse

In each individual group, the two full prefix polynomials differ by reversal of one factor V(X y^K_g,y), with the same A_g. Its normalized reciprocal in x,y is precisely Vtilde(X y^K_g,y); hence all windows whose two prefix endpoints are inside that group make identical contributions to the two autocorrelations. The overall x,y shift of a group cancels.

For d≤α, a window crossing a group boundary can only use the last block of one group and the first block of the next. Their start and end weights agree in S,T, and the local profiles agree, so such windows match. At d=α+1 there are also exactly two crossing windows per boundary with endpoints two blocks apart: one starts at the last prefix of the penultimate block and ends at the first prefix of the next group; the other starts at the last prefix of the last block and ends at the first prefix of the second block of the next group. All other crossing windows match as above. The last increment of v is 1 and its first increment is 0, while those of vtilde are 0 and 1. Thus the two weights are e+K_g+1 and e+K_(g+1) for S, and e+K_g and e+K_(g+1)+1 for T. Their contribution to D=C_S−C_T as a polynomial in y is

    (y−1)y^e(y^K_g−y^K_(g+1)).

Sum over boundaries; it telescopes to

    D_(α+1)(y)=y^e(y−1)(1−y^K).

It is nonzero. If P_m agrees, y^m−1 divides D. Evaluating at a primitive m-th root ω≠1 gives ω^K=1, hence m|K. QED.

## Consequences

For all m≥2, n+1=q b α with q≥2, b≥3, α≥m+1 is sufficient (take K=m). In particular even word lengths occur for every modulus by taking q=b=3 and α the smallest odd integer ≥m+1. This gives n=9α−1. This is an upper bound on the first even collision, not a proof of optimality. The smallest length produced by this mechanism remains 6m+5. No converse for the new sufficient arithmetic condition is claimed.

Example m=3, n=44, q=b=3, α=5, e=0:

    S = 00000000010000000000000010000001110011110111
    T = 00001000000000000001000000000001111011100111

Both weight 12. At d=6 the full histograms (weights 0..6) are (14,13,1,3,5,3,0) and (15,12,1,2,6,3,0); their residue histograms are both (17,18,4). The complete modular histograms coincide for all d=1,...,44. The two words are not reversals, since their full compositions differ.

## Arithmetic exclusion criterion (separate small theorem)

If a prime p divides m and N=n+1 is prime ℓ≠p with multiplicative order ord_ℓ(p)=ℓ−1, P_m determines the word up to reversal. Proof: equal P_m implies equal P_p. At y=ζ_p, specialize the prefix polynomial over K=Q(ζ_p). Divide by its leading coefficient, a root of unity, to get a monic polynomial. Reduction modulo the prime ideal (1−ζ_p) of Z[ζ_p] gives 1+x+...+x^(ℓ−1), irreducible over F_p by the primitive-root criterion. Any monic factors over K have integral coefficients, hence in Z[ζ_p], the ring of integers; reduction preserves their degrees, so the specialized polynomial is irreducible. Equality of Laurent autocorrelations over K forces it to divide the other polynomial or its conjugate reciprocal. Equal degrees and normalized constant terms then give the same coefficient sequence or its normalized conjugate reversal. Ratios of successive coefficients are 1 or ζ_p and recover the bits, respectively in the original or reversed order. The proof also covers p=2, where the reduction is modulo 2. Example: n=42 and m=3 (or any multiple of 3) is excluded because ord_43(3)=42. This does NOT exclude n=40 for m=3: ord_41(3)=8. The argument is a standard irreducibility method, with originality of this application unverified.

## Previous evidence and priorities

The original analytic bounds are 2m+6≤n_min(m)≤6m+5 for m≥3 (see archived strengthened-bound proof). Exact computed minima 23,29,35 for m=3,4,5 were independently reproduced by Claude. Latest supplied Claude census has m=3 through 38, m=4 through 38, m=5 through 35, m=6 through 36; the previous finite spectrum observations remain valid, not the global conjecture. The newer exact minimum for m=6 is still unknown (37≤n_min(6)≤41 according to the supplied c6 range; see W note). No new exhaustive census of all binary words was conducted in this iteration. Uniqueness at known minima is modulo reversal, exchange and simultaneous complement.

Reproduce new checks: `python code/check_extension.py` (NumPy). 486 parameter combinations and 46,170 complete window-length tests, plus ten even-length witnesses verified by direct substring counting. These are exact checks of a family, not a census of all binary words. Files in archive/ are unchanged previous ZIP snapshots; their historical conjectures are retained for provenance and are superseded where indicated above. The new result and arithmetic criterion await independent audit. Bibliographic priority not established.

## References

- Acharya et al., String Reconstruction from Substring Compositions, SIAM J. Discrete Math. 29 (2015), DOI 10.1137/140962486.
- Katz, Rahman and Ward, Sequences With Identical Autocorrelation Functions, IEEE TIT 71 (2025), DOI 10.1109/TIT.2025.3529639, arXiv:2308.07467.
- Rosenblatt and Seymour, The Structure of Homometric Sets, SIAM J. Algebraic Discrete Methods 3 (1982), 343–350.
- Mardix and Zobetz are relevant crystallography precedents; full-text review still pending. No claim that reciprocal factorization or root-of-unity reduction is new.
