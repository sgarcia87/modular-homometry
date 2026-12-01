# Optical readout of modular homometry — working note v0.1

2026-12-01 · Research direction: Sergi Garcia Mecinas · AI-assisted mathematical derivation and code. No human peer review, experimental realization or priority claim.

## 1. Static geometry, coherent illumination and detector direction

Use the mixed-radix catalogue in `sgarcia87/modular-homometry`, CATALOGUE_THEOREM.md (commit 98a1bb7129619172d0c0d182a3bae70fb0d196f0). Each binary word s of length n has L=n+1 prefix weights p_i (p_0=0). Place equal scalar coherent emitters, or identical disjoint small apertures, at coordinates (a i,b p_i) for i=0,...,L−1, illuminated normally by a plane wave. In the ideal Fraunhofer model, after removing the common single-aperture envelope, the intensity is

    I_s(q,theta) = |Σ_i exp(i(q i+theta p_i))|²

where q and theta are dimensionless transverse wavevector components times a and b. In particular q=(2π/λ)a sin-angle_x and theta=(2π/λ)b sin-angle_y, with the transverse direction cosines satisfying the propagation disk constraint. Choose pitches a,b sufficiently larger than λ to keep the desired cuts within the propagating, approximately paraxial region. The pattern is static; selecting a detector row changes the phase increment without changing the mask. Alternatively encode exp(i theta p_i) on a phase-only spatial light modulator and read the one-dimensional Fourier plane. Real illumination, finite aperture envelope, coupling, alignment, calibration and polarization are not modeled.

Expansion yields I_s(q,theta)=L+2 Re Σ_{d=1}^{L−1} exp(i q d) C_s(d,exp(i theta)), where C_s(d,y)=Σ_i y^(p_{i+d}−p_i). Thus the entire two-dimensional intensity determines all complete window histograms, but one horizontal row generally does not. This is a linear coherent-field model, not an inverse-scattering identity for a thick medium or the cosmological Bogoliubov problem.

## 2. Exact optical hierarchy (corollary of catalogue theorem)

For two distinct orientation vectors c,c', let j be their earliest differing digit, B_j=product of radices preceding j, W_0=0 and W_{j+1}=b_j W_j+b_j−2. The catalogue theorem gives the first different histogram, d=α B_j+1, with difference (up to sign)

    y^(e+W_j)(y−1)(1−y^(K B_j)).

Then for arbitrary real theta, equality of I_c(q,theta) and I_c'(q,theta) for every q holds **if and only if** theta K B_j is an integer multiple of 2π.

Proof of necessity: uniqueness of Fourier coefficients implies the displayed polynomial evaluated at y=exp(i theta) is zero. Its factors vanish iff exp(i theta K B_j)=1 (which includes exp(i theta)=1). Sufficiency: at this value of y, every changed digit factor V_i in the two groups agrees because B_j divides B_i; the proof by extracting normalized reciprocal factors in the catalogue note applies over complex numbers unchanged. This works even for composite m. For an arbitrary pair of binary words, equality of a single primitive-root intensity need not imply equality of the complete modular histogram when m is composite; the equivalence here is particular to the catalogue.

At theta=2π/m the condition is precisely m | K B_j. If t is the smallest j with m|K B_j, or r if none, there are 2^t optical intensity patterns, each shared by 2^(r−t) catalogue members. At a generic theta (for example theta/(2π) irrational) all catalogue members have different intensity functions. No universal reconstruction from arbitrary intensity data is claimed. Measuring the entire far-field plane distinguishes the catalogue, and one generic cut already suffices with exact data. Progressive disclosure is deliberately constructed, not an inherent restriction on all observers.

## 3. Finite angular sampling and precision

Each cut is a trigonometric polynomial of degree L−1. M≥2L−1 equally spaced q samples over one period determine it exactly in noiseless arithmetic; no aliasing of positive and negative lags. For the phase-only readout use the normalized probability distribution P_k=I(q_k,theta)/(M L). It is also a single-photon Fourier-basis measurement on the normalized equal-amplitude phase-coded path state, with zero padding to M modes. For a static 2D aperture this is an idealized conditional angular-row distribution after removing any common aperture envelope, not a count of total emitted photons.

The first unequal coefficient gives the rigorous lower bound on total variation

    TV(P_c,P_c') >= 2 |sin(theta/2) sin(theta K B_j/2)|/L.

Indeed Σ_k (P_c−P_c') exp(−i q_k d) = ΔC(d,exp(i theta))/L, whose absolute value is at most 2 TV. This is a lower bound, not a tight asymptotic estimate.

For a known finite catalogue of C distinct distributions, equal likelihood or maximum-likelihood decoding with N independent ideal detected samples has worst-case error at most (C−1) BC_max^N, where BC_max=max_{different distributions} Σ_k sqrt(P_k Q_k). For each pair, the probability of preferring the wrong likelihood is bounded by the expected square root likelihood ratio, BC^N; union bound proves the assertion. Thus ceil(log((C−1)/0.05)/(-log BC_max)) is sufficient for at most 5% class error in the numerical ideal model. Values are computed in floating point, not interval certified; they are neither necessary nor optimal nor practical exposure estimates. Hidden words within the same class cannot be decoded by this readout at any N. An alternative cut or detector can distinguish them.

## 4. Numerical results

`verify_optics.py` independently constructs prefix paths using the mixed-radix formula and checks FFT intensity distributions and first unequal correlation coefficients in four catalogues. Run `python verify_optics.py` (NumPy needed). `results.json` and `run.log` are preserved outputs.

Main catalogue r=4, ternary radices, K=3, α=4, e=0: 16 words of length 647 (648 emitters), 2048 q bins. At m=3,9,27,81,243 the class counts are 1,2,4,8,16. m=2 also distinguishes all 16 and in this model is a much stronger practical discriminator than m=243. See JSON for ideal sample sufficiency bounds and distances. Across four catalogues there are 2154 pair-setting checks and 2154 first-coefficient checks. The largest TV of a theoretically equal pair is 9.78e−15 (roundoff). The smallest TV of a theoretically different pair is 1.3041e−4. The max coefficient discrepancy is 1.35e−13. For a deterministic shuffled-height control at m=3, TV=0.678: the hierarchy depends on structured arrangements, not simply the height marginal. The control is not a binary prefix path and does not establish optimality against other such paths.

The detuning control for r=4 at m=3 shows that an angle-phase error of 0.001 rad already creates TV as large as 0.00895 between formerly hidden patterns. Exact equality needs exact calibrated theta, coherent illumination and the model assumptions. Fully incoherent equal-strength emitters would erase all interference terms (every pattern identical after common envelope removal), hence would not realize the hierarchy. No optical experiment has been performed. No connection to emergent time or gravity has been proved; the optical readout and cosmological transfer construction share an inverse-problem motivation but use different physical forward maps.

## 5. Arithmetic side result (independent of optics)

Claude reported that the modular repository's irreducibility criterion implies a conditional answer to Katz–Rahman–Ward's question about infinitely many unequivocal binary sequence lengths (arXiv:2308.07467; DOI 10.1109/tit.2025.3529639). Proof: let prime ℓ be such that 2 has order ℓ−1 modulo ℓ. For a binary ±1 sequence polynomial A in Z[x] of length ℓ, reduction mod 2 is 1+x+...+x^(ℓ−1)=Φ_ℓ(x), irreducible over F₂ by the standard factor-degree theorem for prime cyclotomic polynomials. Since A has unit leading coefficient, a nontrivial integer factorization would retain both degrees modulo 2. Therefore A is irreducible over Q by Gauss's lemma. If A A^rev=B B^rev (equal aperiodic autocorrelation), irreducibility and equal degrees imply B=±A or ±A^rev. Thus ℓ is unequivocal. Hooley (1967) proves Artin's primitive root conjecture under the appropriate GRH for cyclotomic-Kummer fields, so infinitely many such ℓ exist conditionally (in fact asymptotic Artin density among primes). This is not unconditional and the criterion is only sufficient. Novelty of this consequence has not been established. A literature search found the original open question but was not exhaustive. Do not send a priority claim without expert review.

## References / provenance

- Modular homometry working repository: https://github.com/sgarcia87/modular-homometry/blob/98a1bb7129619172d0c0d182a3bae70fb0d196f0/CATALOGUE_THEOREM.md
- D. Katz, A. Rahman, M. Ward, Sequences with identical autocorrelation functions, https://arxiv.org/abs/2308.07467 (published IEEE TIT 2025).
- C. Hooley, On Artin's conjecture, J. Reine Angew. Math. 225 (1967), 209–220. Conditional primitive-root theorem.
- Standard Fourier optics and phase-only SLM readout: https://opg.optica.org/ol/abstract.cfm?uri=ol-39-7-2137. This is background, not evidence that the present catalogue is novel.
