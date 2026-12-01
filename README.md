# Modular homometry — working consolidation v0.2

2026-12-01 · Research direction: Sergi Garcia Mecinas · AI-assisted derivations, code and reviews (ChatGPT and Claude). No human peer review or priority established. No license selected.

## Current results

For binary words, the modular profile P_m records the counts of weights of all consecutive windows of each length, reduced modulo m. Pure modular collisions share P_m but differ in their full composition profiles C.

1. **New catalogue theorem:** for any m≥2 and r≥1 there exist 2^r pairwise non-equicomposable words of length 2(m+1)3^r−1 with identical P_m. More generally, mixed radices b_j≥3 yield length 2α∏b_j−1, with exact criterion P_m(s_c)=P_m(s_c') iff m divides K∏_{i<j} b_i, where j is the first differing orientation bit. The first unequal full histogram is at d=α∏_{i<j}b_i+1. See [proof](CATALOGUE_THEOREM.md).
2. **Extended W theorem:** q≥2, b≥3, α≥K+1, K≥2 yields a pure collision of length q b α−1 for exactly the moduli dividing K. This disproves the old spectrum conjecture n+1=2ab: n=44 works for m=3 and m=4. See [previous proof](EXTENDED_W.md).
3. **Minimum conjecture:** n_min(m)=6m+5 for m≥3 remains open, verified computationally for m=3,4,5. The supplied Claude census has m=3 and 4 through n=38, m=5 through 35, m=6 through 36 (the latter reported in the older note). These censuses have not been rerun in full in this iteration. Uniqueness at the known minima remains a separate conjecture.
4. **Arithmetic exclusion:** the primitive-root criterion in EXTENDED_W.md gives some prime prefix lengths at which modular observations determine a word up to reversal.

## Reproduction

`python code/check_catalog.py` uses only Python standard library. It checks 103 catalogues, 352 words (including repetitions across different parameter choices), 51,104 complete window histograms, 624 pair first-difference identities, 7,424 pair/modulus tests and 1,312 direct substring count comparisons. This is a parameter-family check, not an exhaustive census of arbitrary words.

`python code/check_extension.py` (NumPy) reproduces the previous q-group checks. The outputs in results/ are retained for comparison. `sha256sum -c SHA256SUMS` verifies this snapshot.

## Historical files — important

- `archive/claude-preprint-v0.1-superseded.zip`: supplied English preprint, original code and data, draft email to Katz, and citation metadata. All 37 manifest entries verified; the separately supplied PDF is byte-identical to the included PDF. The formal 313-term identity and 720-case converse script were rerun successfully. The preprint is superseded as to its exact-spectrum conjecture, conditional converse, and scope. DO NOT submit the historical email or preprint unchanged. Its Whitehead correction and added census results are retained.
- `archive/chatgpt-v0.1-extended-W.zip`: previous consolidated proof, code, historical archives; all 8 manifest entries verified. The older exact-spectrum conjecture is refuted, not merely weakened.
- No historical files have been rewritten. The numerical results are exact integer counts for their stated domains.

## Next priorities

Prove or refute the minimum conjecture, test whether the extended sufficient set is close to the true spectrum without asserting a new necessity prematurely, and seek expert feedback on the catalogue theorem and relevant prior art. The companion [cosmological-homometry](https://github.com/sgarcia87/cosmological-homometry) repository studies inverse problems for prescribed FLRW backgrounds; its transfer identities are not consequences of the modular catalogue theorem. The two projects remain separate. The new proof uses standard reciprocal factorization and mixed-radix interleaving; priority is open. The non-conformal cosmological check was prepared separately in the previous iteration and is not included in this repository.
