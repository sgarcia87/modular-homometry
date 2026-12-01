# Applications: optical phase, finite ABC stacks and structured coherence

2026-12-01 · v0.3 closure. These are separate working notes on the modular catalogue; their original wording is preserved for provenance. Read the limitations and current status below before quoting them. No human peer review, experimental realization or bibliographic priority is established.

## 1. Crystallographic bridge

[Original polytype note](applications/03-polytypes.md), [complete source and reported census logs](archive/polytype-bridge.zip). In an ideal close-packed stacking with equal layers, Hägg increments +1/−1 encode the layer position a_x=(2p_x−x) mod 3. The stacking-sensitive kinematic rod has amplitude proportional to Σ_x exp(2πia_x/3+iqx). Its Fourier intensity at every q is equivalent to the modular profile P_3, after fixing the labelled rod and orientation. A mirror B↔C conjugates lateral phases (and reverses the axial q argument when comparing intensities). Stacking-insensitive rods are common. The periodic version uses cyclic counts, not finite windows.

Define inherited pairs as those whose integer composition profiles are also equal (with the appropriate symmetry convention), purely modular pairs as those whose full integer profiles differ. The source census reports the first periodic purely modular pairs at N=20 (two sets), and the first finite purely modular pairs at 24 layers (n=23). These claims rely on the supplied census; the large enumerations were not rerun here. One explicit period-20 pair was checked directly for closure, symmetry inequivalence, different full cyclic compositions even allowing complement, and exactly equal cyclic phase histograms (without conjugation):

    ++-+++-+-+--++-+----
    +++-++-++--+-+-+----

The minimum period 15 for general periodic homometry is a known result of Mardix, not ours. His 1990 paper derives close-packed examples from one-dimensional homometry. Zobetz (1994) already constructs homometric n-tuples. The purely modular distinction and mechanism are candidates for comparison, not established novel crystallography. Full-text review of these and earlier works (including Chadha and Fichtner) is pending.

## 2. Optical intensity and indexed coherent modes

[Optical intensity v0.1](applications/01-optical-intensity.md) and [source archive](archive/optical-modular-homometry-v0.1.zip): for the catalogue, full intensity rows |Σ exp(i(qx+θp_x))|² coincide iff θKB_j is a multiple of 2π for the first differing bit j. Exact full rows induce only prefix partitions; arbitrary compression or other observables need not. Finite sampling and statistical bounds concern normalized conditional detections in the stated model, not physical exposure times.

[Optical selectivity v0.2](applications/02-optical-selectivity.md) and [source archive](archive/optical-selectivity-v0.2.zip): known reference compensation separates digit phases in indexed modes. For radix 4 and θ=π the two states (1,1,1,1)/2 and (1,−1,−1,1)/2 are orthogonal. With even K, all catalogue members have identical Fourier intensity at that phase, yet can be distinguished by coherent mode projections. Arbitrary single-digit readout is possible with that access, not by inspecting the common intensity photograph. The v0.2 code includes binary-path controls and detuning tests; there is no claimed advantage over direct geometry.

[Balanced ABC construction and coherence](applications/04-coherence-ABC.md), [source archive](archive/coherence-ABC-v0.1.zip): replace digit profiles by v^0(i)=max(0,i−s), v^1(i)=min(i,s−1) at radix 2s. Their difference takes each residue twice. The reciprocal proof and converse extend, with W updated as in the note. For s=3, K=3, α=4, r=2, e=1 this gives four 288-layer finite ABC stacks with equal kinematic intensity, pairwise different integer profiles and orthogonal indexed phase states. More generally the coherence graph criterion says two dephased states agree iff relative phase is constant on every connected component of the common nonzero coherence matrix. Digit dephasing can exactly erase arbitrary subsets of bits; surviving patterns have orthogonal supports in that engineered indexed model. The Gaussian/triple and adjacent receivers illustrate different throughput/coherence tradeoffs, not universal coherence thresholds.

## 3. Stationary coherence: closure result and audit

[Stationary coherence note](applications/05-stationary-coherence.md), [source archive](archive/stationary-coherence-v0.1.zip). In the all-six-radix ABC catalogue set D_j=α6^j and L=2α6^r. With a specimen-independent stationary positive-semidefinite coherence matrix Γ(x,y)=γ(x−y), lag d fails to carry bit j iff 6D_j divides d or L−d≤D_j. The long-lag comb d_j=L−5D_j selects exactly j; mixtures select arbitrary subsets at the level of equality of output states. All stationary ensemble intensity rows remain identical. Exact single-copy Helstrom success for that single comb is 1/2+2√3 D_j/L, not perfect readout in general.

If a higher bit k is exactly hidden, j<k, the state difference for a flip of j is confined to the first and last D_k modes, giving S≤1/2+D_k/L. This is a finite-stack bound conditional on stationary dephasing, uniform indexed modes and exact hiding. It is not a universal bound on physical optical measurements. Distinguishing a lower bit while hiding a higher one requires informative lags longer than half the stack; this does not model conventional illumination with nearby coherence. For r=2, α=4, the lower bit long-lag comb gives 0.548113 and the bound is 0.583333. The upper bit long-lag comb gives 0.788675; a different suffix comb gives perfect upper-bit readout while hiding lower bits. Do not confuse these receivers. The optimum stationary channel is not proved.

The [supplied Claude audit](archive/audit-stationary-coherence.zip) was executed again with OPENBLAS_NUM_THREADS=1. Its [script](applications/audit/audit_stat.py), [supplied output](applications/audit/salida_audit_stat.txt) and [reproduced output](applications/audit/replay.txt) are retained. The output is byte-identical. It checks lag criteria directly from words at r=1,2,3, full-matrix Helstrom success at r=1,2, and 400 random mixtures of modulated long-lag combs at r=2. The maximum in that sampled subclass is 0.5481; none exceeds the 0.5833 bound. It is not an exhaustive optimization or proof of sharpness. These are AI-assisted cross-checks, not external human review.

## 4. Reproduce

Extract the individual ZIPs and run from their respective directories. Optical v0.1: python verify_optics.py; optical v0.2: python verify_selectivity.py; ABC: python verify.py; stationary: OPENBLAS_NUM_THREADS=1 python verify.py. NumPy is required. The four original internal SHA256 manifests were verified in this consolidation. The polytype and Claude audit ZIPs had no supplied SHA256 manifests; archive CRCs were checked and this repository now records SHA256 for the exact received bytes. The original source reports and logs are retained, not rewritten. Prior optical and ABC replays are described in the notes; the large polytype census was not repeated. The archive-level filenames are normalized, but original ZIP bytes are unchanged.

## 5. Prior art and stopping point

- S. Mardix, Homometrism in close-packed structures, Acta Cryst. A46 (1990), 133–138, DOI 10.1107/S0108767389010950.
- E. Zobetz, Homometric polytypes, Cryst. Res. Technol. 29 (1994), 379–385, DOI 10.1002/crat.2170290318.
- S. Ravy, Homometry in the light of coherent beams, Acta Cryst. A69 (2013), 543–548, DOI 10.1107/S0108767313022733: coherent-beam diffuse scattering, speckle and higher-order correlations are important precedents. The general idea that coherence can resolve certain homometries is known; this work studies specific designed channels and the indexed-mode model.
- U. Grimm and M. Baake, Homometric point sets and inverse problems, arXiv:0808.0094; C. W. Helstrom, Quantum Detection and Estimation Theory (1976).

No experiment on actual crystals, physical resource advantage, universal time bound, or derivation of time/gravity is claimed. T=N/Φ is bookkeeping given a detection flux, not a new physical theory. Further coherence optimization is deferred in favor of a concise mathematical preprint and independent human review. The separate cosmological-homometry model and its assumptions are unchanged.
