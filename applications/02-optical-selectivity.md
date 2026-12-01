# AIv1 — Selective phase-mode readout of modular homometry (v0.2)

2026-12-01. Sergi Garcia Mecinas, research direction; AI-assisted derivations and computation. Working note, not externally audited or experimentally realized. No priority claim. Extends optical-modular-homometry v0.1; does not supersede its intensity theorem or the modular/cosmological repositories. Their main commits were checked via GitHub: modular `98a1bb7129619172d0c0d182a3bae70fb0d196f0`, cosmological `dcf942a57a6a68076f55d63cd63fb0e417ea101d`. Neither modified.

## 1. Intensity-only obstruction

In the known mixed-radix catalogue let b_j>=3, B_j=product of preceding radices, W_0=0, W_{j+1}=b_j W_j+b_j-2, K>=2, alpha>=K+1, e in {0,1}. With g in {0,1}, 0<=h<alpha, l=sum i_j B_j, L=2 alpha B_r, the prefix path is

    p_c(g,l,h)=sum_j (i_j W_j+v_j^{c_j}(i_j))
                  + g[W_r+e+lK+max(0,h-(alpha-1-K))].
    v^0(i)=max(0,i-1); v^1(i)=min(i,b_j-2).

Previous theorem: for c != c', first differing bit j, the full q-intensity row at theta agrees iff theta K B_j is a multiple of 2pi. Therefore any fixed collection of exact full rows induces a prefix partition; intersections are the finest partition. Cannot yield just bit j>0 as the full-data equivalence relation. This does not forbid selective compression of a revealing row, nor make a claim about arbitrary adaptive protocols or restricted detector bins.

## 2. Phase-mode factorization (new derivation)

The elementary identity v^1(i)-v^0(i)=f_j(i), where f_j(i)=1 for 1<=i<=b_j-2 and 0 otherwise, yields

    p_c-p_0=sum_j c_j f_j(i_j).

Take a normalized equal-amplitude coherent path state |psi_c(theta)> = L^(-1/2) sum_x exp(i theta p_c(x)) |x>, with indexed paths x=(g,i_{r-1},...,i_0,h). This is the phase-only representation used in v0.1, not a row intensity and not a claim that one can recover the path state from a row intensity. Apply known diagonal unitary D(theta)|x>=exp(-i theta p_0(x))|x>. It is independent of c; the reference p_0 is a known catalogue template, not data about the unknown word. Then

    D(theta)|psi_c(theta)> = |+_2> tensor [tensor_j |u_j(c_j)>] tensor |+_alpha>,
    |u_j(c)> = b_j^(-1/2) sum_i exp(i theta c f_j(i)) |i>.

The tensor notation is a relabeling of a single photon's L path modes, NOT r separate photons or an assertion of physical entanglement. Relative phase and coherent control of indexed paths are required. The Gram entry between states factors, with overlap per differing 0->1 digit (2+(b_j-2)exp(i theta))/b_j; reverse direction conjugates it. The entire Gram matrix is invariant under D. A measurement on one digit with all other mode labels ignored has exactly the same outcome distribution for all c with the same c_j. It does not expose preceding bits. The joint output or an observer who can change measurements may learn more; not cryptographic security.

## 3. Optimal single-bit projection at theta=pi

Let E be the normalized uniform vector on endpoints {0,b-1}, A the normalized uniform vector on interior {1,...,b-2}. Then u(c)=sqrt(2/b) E + (-1)^c sqrt((b-2)/b) A. Project onto (E+A)/sqrt(2) and (E-A)/sqrt(2) and an orthogonal-complement erasure outcome. At ideal calibration no erasure occurs. The two guesses have symmetric success

    S_b = 1/2 + sqrt(2(b-2))/b.

This is the equal-prior Helstrom optimum for the two pure states with overlap (4-b)/b; because errors are symmetric it is also minimax on this binary problem. Other bits contain no information about the target for independent uniform priors. For b=3 success=0.9714045. For b=4 success=1. The minimum overlap over theta is attained at pi, and zero iff b=4. In all-quaternary catalogues all 2^r states are mutually orthogonal. Joint product basis measurement can read all r bits with one ideal photon in L=2 alpha 4^r modes. The optical mode count grows exponentially in r; this is not unlimited information per photon, nor an advantage over direct access to the word.

**Corollary:** for all b_j=4 and even K, theta=pi gives exactly the same raw Fourier intensity for all 2^r paths (previous theorem, m=2 divides K), while the coherent path states are mutually orthogonal. An intensity-only receiver cannot distinguish them regardless of photon number; a phase-mode receiver can in principle read one arbitrary bit or all bits in one lossless ideal detection. Orthogonal field states with identical Fourier magnitudes and Helstrom readout are standard concepts; the specific catalogue connection is the contribution investigated here. No novelty claim.

## 4. Simpler interferometric receiver (b_j=4)

At fixed g, all other i's and h, pair i_j=0 with 1, and 3 with 2. After known reference compensation, each pair has equal amplitudes whose ratio is (-1)^c_j. Balanced two-mode interferometers send each pair into a plus or minus port, respectively. Sum probabilities of all plus outputs and all minus outputs, discard the pair labels. Every path belongs to a pair, so ideally no postselection or erasures. Other digits enter as common phase factors and cancel in each pair. The ideal measurement needs no absolute optical phase. At fixed j, pairs are separated in horizontal index by alpha B_j. For b_j=4 the simple pair measurement and the E/A projection are equivalent on the ideal two-dimensional signal subspace but differ under errors.

With actual phase pi+delta and reference frozen at pi, define A_g=W_j+g K B_j. Relative phases in the first pair and second pair have residual magnitudes delta(A_g+c_j) and delta(A_g+1-c_j), up to signs. Averaging the pair success over both g and both pair types gives the exact common-detuning formula

    S_j(delta)= (1/4) sum_{g=0,1} sum_{v=0,1} cos^2(delta (W_j+g K B_j+v)/2).

Independent of every c, but worsens at large geometric scale. Equal intensities after binning or actual loss/noise are not guaranteed. If the g label is resolved one can use only g=0 at half throughput. Arbitrary per-pair common phases cancel; differential phase errors, loss imbalance and c-dependent optical coupling are not covered. The full digit projection (section 3) under common detuning also has exact same-bit selectivity: conditional on g the residual phases factor over digits and h, and tracing out g and all unselected digits leaves a mixture of two single-digit states with equal weights. The code includes erasure probabilities in this check.

## 5. Short-baseline alternative and direct-access control

At each upper block and each g, choose the consecutive horizontal index pair spanning the transition from digit j=0 to 1 (lower digits wrap), and from j=b_j-2 to b_j-1. From the definition, the first pair's height difference is c_j and the second is 1-c_j: the lower block's terminal W_j cancels, and gK cancels the last-h increment. Thus direct access to a single known boundary already gives a bit. Interfere all such adjacent pairs; reverse the output labels on the second type. The collected fraction of uniform path photons is 4/(alpha B_{j+1}); other paths must be rejected (or reported as erasures). Matched pairs are disjoint since alpha>=3. Under common detuning the conditional success is (1+cos^2(delta/2))/2, independent of j and c, with no long-baseline phase amplification. This demonstrates a throughput/calibration tradeoff, not a universal advantage: the direct geometric access benchmark is trivial and perfect in the noiseless model. The long-baseline design collects all paths for b_j=4 but requires stronger calibration and coherent routing. Neither includes optical insertion loss or detector inefficiency.

## 6. Reproduction and controls

Run `OPENBLAS_NUM_THREADS=1 python verify_selectivity.py` (NumPy). The code recursively builds binary prefix paths independent of v0.1's digit-loop construction. Six suites, 68 words counting repeats, 248 single-bit probability checks, 182 exact integer signed-autocorrelation equal pairs at even K, 720 pair interferometer tests at five detunings, 15056 adjacent-boundary identity checks. Integer Gram matrix checked for each all-quaternary suite; floating general Gram error <1e-12. Largest digit probability discrepancy 4.45e-16; largest same-bit TV under tested common detunings 2.00e-15. Rounding can give probabilities within ~1e-15 outside [0,1]; no interval certification. Includes 32 random equal-length, equal-weight valid binary paths per suite at theta=2pi/K, with TV against the reference: in the r=4 quaternary K=2 case min 0.568, median 0.589, max 0.606. This is a more appropriate control than shuffling heights, but does not establish optimality or uniqueness. Catalogue-membership prior is essential. For r=4, b=4, K=2, alpha=3, e=0: L=1536, 16 states, exact identical signed autocorrelations and exact integer orthogonality. Raw intensity TV <=3.85e-14 (floating FFT). At delta=0.001, pair success for digits 0..3 = [0.999999125,0.999985375,0.999760409,0.996149204]; at 0.01 last digit 0.694306958. At delta=0.001 the global E/A projection last-digit success is only 0.980904401. Adjacent-pair collection fractions [1/3,1/12,1/48,1/192]; conditional success >0.9999998 at 0.001. Smaller demonstrator r=2, b=4, K=2, alpha=3, e=0 has four states and 96 paths.

Original v0.1 manifest verified before execution; replay reproduced all 2154 pair-setting checks and 2154 coefficient checks (see replay_v01.log). It is a replay, not an external audit. The original ML bound and TV lower bound follow by union/Markov and Fourier coefficient magnitude respectively; unchanged. No new optimization of Fourier angular samples, detector width, physical photon budget or physical hardware has been done. The comparison between raw intensity and phase-mode readout changes the measurement access model; the photons are not normalized by identical experimental losses. No claim of superiority over other coherent measurements or direct geometry.

## 7. Physical scope and relation to cosmology

Both the optical catalogue and cosmological construction are inverse problems: a restricted observable collapses many states, and a phase-sensitive observable may split the equivalence classes. Here the factorization is exact for indexed optical path states. It is not a tensor factorization of Bogoliubov modes; the cosmological transfer map has different dynamics. No derivation of time, gravity, or additional dimensions. Static aperture imaging with a coherent relay and known indexed-channel correction is a possible physical target; a phase-only SLM can simulate this encoding. The latter would demonstrate the readout, not establish a new physical law. A minimal next test is r=2 with four 96-path phase masks and a switchable pair-mode receiver, with loss/noise/calibration and direct-access baselines. Independently audit the algebra and the code before publishing.

Background: Baake & Grimm, *Homometric model sets and window covariograms*, DOI 10.1524/zkri.2007.222.2.54; Grimm & Baake, *Homometric Point Sets and Inverse Problems*, arXiv:0808.0094; Helstrom, *Quantum Detection and Estimation Theory* (1976). Literature search preliminary; no claim that phase ambiguity or orthogonal states with equal Fourier intensity are novel. Preserve previous modular minima conjecture, Katz conditional result, cosmological limitations and histories in AIv1_CONTINUIDAD.md.
