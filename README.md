# Modular homometry of binary words — working consolidation v0.3.4

2026-12-04 · Research direction: Sergi Garcia Mecinas · AI-assisted mathematical derivations, computations and cross-checks (ChatGPT and Claude). This is a working repository, not a peer-reviewed paper. Bibliographic priority remains open. No general open-source license is granted.

## Mathematical core

For a binary word, the profile P_m records the number of consecutive windows of each length and weight residue modulo m. Purely modular collisions have equal P_m but different complete composition profiles C.

- [Mixed-radix catalogue theorem](CATALOGUE_THEOREM.md): for any m≥2 and r≥1, 2^r pairwise non-equicomposable words of length 2(m+1)3^r−1 share P_m. In the general construction the first differing orientation j determines both the first unequal full histogram (d=αB_j+1) and the exact modular equality criterion m|KB_j, where B_j is the product of preceding radices. Catalogue fibres are prefix partitions, not a theorem about all binary words.
- [Extended W theorem](EXTENDED_W.md): q≥2, b≥3, α≥K+1, K≥2 give words of length qbα−1 sharing P_m exactly for m|K. The explicit n=44 examples for m=3 and 4 refute the earlier spectrum conjecture. The conjectured minimum n_min(m)=6m+5 for m≥3 is still open; verified finite minima are 23, 29 and 35 for m=3, 4 and 5, respectively. The reported exhaustive census extends through n=38 for m=3 and 4, n=35 for m=5 and n=36 for m=6. No new exhaustive census was performed here.
- [Arithmetic exclusion and binary autocorrelation](KATZ_NOTE.md): a primitive-root irreducibility criterion gives unequivocal prime lengths in the sense of Katz–Rahman–Ward. Its consequence of infinitely many unequivocal lengths is conditional on the relevant generalized Riemann hypothesis, not an unconditional solution or a priority claim.

- [General lower bound](LOWER_BOUND.md): for m≥3, 2m+6≤n_min(m)≤6m+5. More generally, if non-equicomposable words share P_m for every m in a finite set M containing at least one modulus ≥3, their length is at least 2 deg(lcm_{m∈M}(y^m−1))+6. The proof is reproduced from Appendix A of the working manuscript v1.1; the upper bound follows from Extended W. The minimum conjecture remains open.

## Unified observation model

[Observers as sections](OBSERVERS.md) records Lemma 2.4 of working manuscript v1.2: full composition profiles correspond to the entire ideal Fourier intensity torus; modular profiles to all root-of-unity rows; for prime m a single primitive row suffices. Binary autocorrelation and finite ABC stack diffraction are particular cases (with the stated normalization and axial/mirror conventions). This is an exact Fourier-algebraic reformulation, not an additional physical law or a claim that arbitrary measurements access the torus. The catalogue divisibility and primitive-root theorems are unchanged.

## Applications and completed exploration

See [applications overview](APPLICATIONS.md) for precise models, results, limitations, and original reproducibility archives. The ABC connection identifies P_3 with ideal kinematic diffraction of finite close-packed stacks, and cyclic P_3 with periodic polytypes (with the stated mirror convention). Distinguish inherited homometry from purely modular homometry. Mardix and Zobetz are essential prior art; the latter already constructs homometric n-tuples. Whether the particular purely modular mechanism is new remains open.

The optical notes derive identical intensity rows and mutually orthogonal indexed phase states, selective readout, digit dephasing, stationary channels and a finite-stack bound. These are mathematical constructions under restricted access and exact hiding, not evidence that conventional X-ray diffraction provides independent layer modes. The stationary branch is closed for now. Ravy (2013) is prior art on coherent-beam discrimination of homometric structures. No new physical law, experiment or general advantage over direct geometry is claimed.

## Reproduction and history

Run `python code/check_catalog.py` (standard library) and `python code/check_extension.py` (NumPy). They check constructed parameter families, not all binary words. The previous catalogue check comprises 103 catalogues, 352 words counting repeats, 51,104 complete histograms, 624 first-difference identities, 7,424 pair/modulus tests and 1,312 direct substring count comparisons. The q-group check covers 486 parameter choices and 46,170 window lengths. Retained outputs are in `results/`.

The original application ZIPs in `archive/` contain proofs, source and results; see APPLICATIONS.md for extraction and commands. The stationary coherence cross-check is also directly runnable as `OPENBLAS_NUM_THREADS=1 python applications/audit/audit_stat.py`. The archived audit output was reproduced exactly. Run `sha256sum -c SHA256SUMS` from the repository root to verify this snapshot.

The earlier exact-spectrum conjecture is refuted, and its conditional converse has been replaced by a proof. Whitehead's 1978 prior art invalidates the previously suggested novelty of particular binary composite lengths. The current mathematical notes determine the scope of the claims.

## Next priorities

A consolidated English working manuscript v1.2 (11 pages) has been prepared. Compared with v1.1 it adds the unified observer table and Lemma 2.4; the earlier cyclic diffraction proof, complement convention, optical condition s|K and lower-bound proof are unchanged. It remains an unpublished draft and is not included in this repository. Obtain full texts of Mardix (1990), Fichtner (1986) and Zobetz (1994) before making any novelty claim for polytypes. Human review remains pending. The minimum conjecture is open.

The companion [cosmological-homometry](https://github.com/sgarcia87/cosmological-homometry) repository concerns a different inverse problem for prescribed FLRW backgrounds. Its transfer theorems are not consequences of this modular construction; its physical restrictions and separate history remain unchanged.

## Companion observability studies (v0.3.3)

- [Relational geometry and observability](https://github.com/sgarcia87/relational-geometry-observability): independent graph-zeta and holonomy examples, including scalar homometry and quaternionic chirality.
- [Spectral detection horizons](https://github.com/sgarcia87/spectral-detection-horizons): a separate conditional Toeplitz problem motivated by Riemann-zeta zero ordinates. It does not establish RH and is not a consequence of modular homometry.

This documentation-only revision adds cross-references; it changes no theorem, conjecture, source code, numerical result or physical claim in the modular project.

## Ideal a/4 stacking models (v0.3.4)

[Stationary two-neighbour and interleaved three-neighbour models](applications/06-quarter-shift-homometry.md) gives a direct proof of the parameter reflection (r,delta) -> (r,-delta) for a symmetric repeat/alternate Markov chain at ideal quarter translations. It also gives an independent period-12 cyclic example and an exact first-order sensitivity formula for deviations from the ideal shift. The work concerns an ideal correlation observer, not a fit to measured crystal data. The two-neighbour homometry and its breaking under desymmetrization have published antecedents in B. Stöger, Acta Cryst. A80 (2024), e595; no claim of priority for them is made. The core modular theorems are unchanged.

## Copyright and reuse

**All rights reserved.** See [LICENSE.md](LICENSE.md) for the rights notice, third-party and legal exceptions, and the absence of a general reuse license. Academic citation is welcome; this is a public research repository, not a grant of open-source rights.

## Phase-probe selection — research snapshot (7 December 2026)

The separate [phase-probe research branch](https://github.com/sgarcia87/modular-homometry/tree/2af105b05a28f897105b031eaa35df4bb1ad79e8/research/phase-probes-2026-12-07) preserves the invisible-phase examples, bridge probes, bounded-noise selector, exact fixed and finite-alphabet adaptive policies, and the [global-confidence extension](https://github.com/sgarcia87/modular-homometry/blob/2af105b05a28f897105b031eaa35df4bb1ad79e8/research/phase-probes-2026-12-07/global-confidence/LEEME.md). The latter reports 98 verified records, 362 rejected mutations and 1,421 calibration controls; its statistical guarantee is conditional on the specified noise model. The exact selector is optimal only within its declared catalogue and error model. These are research results, not measured instrumental feasibility or universal superiority. The modular-word theorems and v0.3.4 remain unchanged.

The connection with [IAMath RC7.9](https://github.com/sgarcia87/iam-certified-reasoning/tree/137738639339637e1ebf9b5a2646551d79cfc8b1/candidates/rc7.9-recursive-preview-2026-12-07) is observational design and certified ambiguity: the bounded phase selector is retained in the earlier IAMath integration, while the Gaussian global-confidence extension is separate. Experimental acquisition selection and calibration traceability belong to Observa Lab, not to the modular theorem. No experimental validation of the Sebti models or claim of exact homometry of those models is made.
