# AIv1 — Coherence-selective modular homometry in finite ABC stacks

Working note · 2026-12-01 · Research direction: Sergi Garcia Mecinas; AI-assisted derivation and verification. Not externally audited, experimentally realized or established as bibliographically new.

This phase combines optical-selectivity v0.2 with Claude's polytype_bridge. Both are retained as separate predecessors. The five entries of the optical v0.2 manifest were verified and its script reproduced the archived JSON exactly (248 digit checks, 182 signed autocorrelation equalities, 720 interferometer checks and 15056 boundary identities). The period-20 pure modular witness in the polytype note was checked directly, including closure and symmetry inequivalence; the large periodic/finite censuses were not repeated.

## 1. Balanced reciprocal factors at any phase order

Use the catalogue notation from modular-homometry v0.2, but replace each digit's prefix profile by the following one. For integers s_j>=2 let b_j=2s_j, B_0=1, W_0=0, B_{j+1}=b_j B_j and W_{j+1}=b_j W_j+s_j-1. Set

    v_j^0(i)=max(0,i-s_j),
    v_j^1(i)=s_j-1-v_j^0(b_j-1-i)=min(i,s_j-1).

For l=sum i_j B_j define U_c(l)=sum_j [i_j W_j+v_j^{c_j}(i_j)]. For K>=2, alpha>=K+1, e in {0,1}, define the prefix path of length L=2 alpha B_r as

    p_c(0,l,h)=U_c(l)
    p_c(1,l,h)=W_r+e+U_c(l)+lK+max(0,h-(alpha-1-K)).

Here g=0,1, h=0,...,alpha-1 and coordinates are in lexicographic order (g,l,h). The differences of p are binary: each digit list has binary increments and fixed endpoints; consecutive lower-block copies join with the increment of v; the group-1 increase K across starts cancels the K rise within the preceding alpha-block; groups join with step e. Weight = 2W_r+e+KB_r, independent of c.

The prior catalogue theorem extends verbatim with these new profiles. For clarity the proof is included. Let X=x^alpha, A=sum_h x^h, D=sum_h x^h y^max(0,h-(alpha-1-K)), V_j^c(Z,y)=sum_i Z^i y^(i W_j+v_j^c(i)). Then

    F_c=A prod_j V_j^{c_j}(X^(B_j),y)
        +X^(B_r)y^(W_r+e) D prod_j V_j^{c_j}((X y^K)^(B_j),y).

The digit factors are normalized reciprocals, hence both orientations have equal autocorrelation. If j is the first differing bit, and m divides K B_j, all changed factors have identical arguments in the two groups modulo y^m-1. Pull them out; flipping to reciprocals preserves the autocorrelation. This proves P_m equality without cancellation or division in the quotient ring.

Within either group the complete composition histograms agree by reciprocal factorization over the ordinary Laurent ring. Cross-group windows of length d are indexed by a,b>=0 with a+b=d-1, the prefix offsets from the end of group 0 and start of group 1. For a,b<alpha B_j the changed digits are at their orientation-independent endpoints. Thus there is no difference for d<=alpha B_j. At d=alpha B_j+1 only offsets (alpha B_j,0),(0,alpha B_j) differ. The first step of v^0 is 0 and its last is 1, and the reverse orientation swaps them. For c_j=0 vs c'_j=1 the two weights are e+W_j+1,e+W_j+K B_j versus e+W_j,e+W_j+K B_j+1. Therefore the first difference is exactly

    y^(e+W_j)(y-1)(1-y^(K B_j)).

Evaluation at a primitive mth root gives necessity. Thus P_m(s_c)=P_m(s_c') iff m divides K B_j, and complete profiles are pairwise unequal. This does not resolve the general minimum-length conjecture.

## 2. Orthogonal phase states for any fixed root order

If all s_j=s, then f(i)=v^1(i)-v^0(i) has the values 0,1,...,s-1,s-1,...,1,0, each residue twice. The compensated indexed single-photon state factors exactly as in optical v0.2:

    |+_2> tensor prod_j |u_j(c_j)> tensor |+_alpha>,
    u_j(c)_i = exp(i theta c f(i))/sqrt(2s).

At theta=2pi a/s with gcd(a,s)=1, <u(0)|u(1)>=0 by the sum of all roots. Thus all 2^r states are orthogonal. With K divisible by s their full Fourier intensity row is identical by section 1. This generalizes the previous base-4 binary-phase readout to radix 2s and s phases. For prime s, 2s is the minimum radix for this equal-amplitude reciprocal-factor orthogonality at a primitive root: integer multiplicities of residues must all agree (minimal polynomial 1+...+y^(s-1)); the orientation-independent two endpoints both have residue 0, so each residue must occur at least twice. This is not a minimal total catalogue size, nor a bound for arbitrary encodings or amplitude weights.

## 3. Finite close-packed layers (ABC)

For s=3, K=3, alpha=4, b_j=6, e=1, read each binary increment as a Hägg step +1 (1) or -1 (0). The layer label a_x=(2p_x-x) mod 3 lies in {A,B,C}, with unequal consecutive labels. Identical layers with ideal kinematic scattering have stacking-sensitive rod amplitude proportional to sum_x exp[2pi i a_x/3 + iq x]; the conjugate rod is also equal in intensity, and the stacking-insensitive rods are common. The known ramp exp(-2pi i x/3) shifts q, leaving the effective weight phase theta=4pi/3. Equality of P_3 therefore implies equality of the kinematic intensities. The indexed phase-mode states (equal-amplitude layers, phase-sensitive access) are orthogonal by section 2. There are four finite stacks at r=2 with 288 layers, pairwise non-equicomposable in the unwrapped binary description. None is related to another by reversal or complement of the binary word: reversal preserves the complete histogram and complement changes total weight since n=L-1 is odd. Translations of the lateral starting layer are fixed by a_0=0. This is a finite-stack statement, not an assertion of a new periodic census or an actual fabricated crystal.

The period-20 witness of Claude was independently checked with exact cyclic phase histograms (up to conjugation), different full cyclic composition profiles (even up to complement), and distinct canonical cyclic words. The previous census and distinction between inherited and pure modular homometry remain source-reported beyond that witness. Mardix (1990) already established homometric close-packed structures and a minimum periodic example at 15; Zobetz (1994) explicitly constructs homometric n-tuples by decomposition. Full texts were not accessible, so priority of the present specific construction or terminology is not claimed.

## 4. General coherence graph: exact information loss

Model partial coherence by a catalogue-independent Hermitian positive-semidefinite matrix Gamma with unit diagonal (a valid dephasing channel). In the layer-mode basis,

    rho_c(x,y)=Gamma(x,y) exp[i theta(p_c(x)-p_c(y))]/L

(up to a known common axial ramp). Put an undirected edge x--y when Gamma(x,y) is nonzero. Two density operators are equal iff exp[i theta(p_c(x)-p_c'(x))] is constant on every connected component. Indeed equality on each nonzero matrix element is equivalent to equality of those relative phases along its edge, and the converse follows along each component. This holds regardless of coherence magnitude as long as it is nonzero, but says nothing about statistical cost. With nonzero nearest-neighbor coherence the graph is connected, and since p_c(0)=p_c'(0)=0, every distinct orientation is identifiable in principle at the selected primitive phase. Complete independent dephasing gives the same diagonal for all.

Two explicit channels make the stronger notion of selectivity intrinsic to the output state (not merely discarding measurements).
- Dephase each digit in any chosen hidden subset H: Gamma(x,y)=product_{j in H} 1_{i_j(x)=i_j(y)}. This is implementable in the ideal indexed model by independent uniform random phases per digit value, with random records inaccessible. After template compensation, hidden digits are maximally mixed, and all other digits remain in their orthogonal phase states. Equality iff the visible bits agree; distinct visible patterns have orthogonal supports. Any subset, not just a prefix, can be selected.
- Stationary comb channel: Gamma(x,y)=1_{x=y mod M}, M=alpha B_t (t=0,...,r). It is the average over the M axial phase ramps 2pi k x/M. Within each residue class, h and lower t digits are fixed; the remaining digits vary freely. Thus precisely the suffix c_t,...,c_(r-1) survives as orthogonal states while the prefix is erased. For t=r no catalogue bit survives. This illustrates that coherence can hide fine scales first, unlike the usual Gaussian falloff. It is an engineered channel, not a law of natural illumination.

For any stationary axial Gamma(x,y)=gamma(x-y) the ensemble Fourier intensity at the fixed primitive phase has autocorrelation coefficients multiplied by gamma(d). The original homometric row stays exactly equal even with partial coherence. The claim is about ensemble intensities or independent detections in the averaged state, not intensity fluctuations, correlations across repeated shots sharing a phase ramp, or arbitrary specimen-dependent coherence. A varying lateral phase angle or layer amplitude can break it.

## 5. Gaussian axial coherence and a selective receiver

Use gamma(d)=exp[-d^2/(2 ell^2)] in units of layer separation (ell=0 interpreted as complete independent dephasing). In an all-six-radix catalogue for bit j put D=alpha B_j. After known template compensation, split each six-channel digit group (all other labels fixed) into triples i=(0,1,2) and (5,4,3). Each triple contains all three relative phases; adjacent members have axial separation D. Ignore triple labels. Conditional density matrices are

    R_c = U_c R_0 U_c^dagger,
    R_0 = (1/3) [[1,a,b],[a,1,a],[b,a,1]],
    U_c = diag(1,exp(i theta c),exp(2i theta c)),
    a=gamma(D), b=gamma(2D), theta=4pi/3.

All other bits cancel, exactly. A 3-port Fourier measurement distinguishes the two hypotheses (third port is a tie) with equal-prior success

    S_DFT=1/2+(2a+b)/6.

Derivation: correct-port probability (3+4a+2b)/9 and both other probabilities equal. Optimal binary success on these extracted triple states is

    S_H=1/2+(1/2)sqrt((2a^2+b^2)/3).

For Delta=R_0-R_1 the antiunitary U_1 complex conjugation interchanges the two states, so eigenvalues of Delta are lambda,0,-lambda. Tr Delta^2=2(2a^2+b^2)/3, proving the formula by Helstrom. This is optimal only on the extracted triples, not over arbitrary coherent measurements across all L modes.

Short-baseline alternative: use the four differing digit transitions (1,2,4,5 as the new digit value), selecting only the two consecutive layer indices across each such boundary. These pairs do not overlap. Their compensated relative phase changes by +/-theta when the target bit changes. Pairwise binary Helstrom success is 1/2+sqrt(3)gamma(1)/4, independent of j, and the collection fraction is 8/(alpha B_{j+1}). Without postselection, guessing randomly on erasure gives 1/2+fraction*(S_cond-1/2). Local phases of other bits are irrelevant. Thus there is no universal minimum coherence length for a given bit: there is a tradeoff between separation, throughput and discrimination quality. For any ell>0 the adjacent receiver has nonzero advantage at every finite level, but for higher levels its collection fraction shrinks. Direct access to a known binary boundary remains a trivial noiseless baseline.

## 6. Reproduction

Run `python verify.py` (NumPy). 16 catalogues, 154 exact first-difference pair tests, 1694 modular equivalence tests, 98 exact balanced-root histogram tests; 64 numerical triple receiver tests plus Helstrom and adjacent checks; 1326 exact coherence-block tests over seven engineered channels (18 equal and 24 orthogonal pair/channel cases). Maximum numerical Gram error 5.45e-16; FFT error 1.21e-13 (normalized path states, 4096 bins); receiver formula error 1.56e-15. All analytic proofs are independent of floating checks. results.json includes explicit ABC stacks and coherence tables. The verification script only tests the specified cases, not a census of all binary words.

Physical limits: this is a single-photon indexed-path or classical normalized mutual-intensity model, not an assertion that ordinary X-ray diffraction provides access to independent coherent layer modes. A phase-only optical modulator could emulate it; layer-resolved routing, losses, absorption, multiple scattering, finite detector bandwidth, alignment and sample-dependent illumination are not modelled. No claim of a physical advantage over direct imaging or a derivation of the origin of time/gravity. The Gaussian law is an assumed coherence model, while section 4 holds for any common valid dephasing matrix. No repository changes performed.

## References and next review

- S. Mardix, Homometrism in close-packed structures, Acta Cryst. A46 (1990), 133–138, https://doi.org/10.1107/S0108767389010950 (abstract).
- E. Zobetz, Homometric polytypes, Cryst. Res. Technol. 29 (1994), https://doi.org/10.1002/crat.2170290318 (abstract).
- U. Grimm and M. Baake, Homometric point sets and inverse problems, https://arxiv.org/abs/0808.0094 (precedent on inverse diffraction).
- C. W. Helstrom, Quantum Detection and Estimation Theory (1976); standard binary discrimination formula.
- Optical coherence and fringe visibility background: https://pmc.ncbi.nlm.nih.gov/articles/PMC5647132/.

Request an independent audit of the reciprocal extension, minimal radix under the specified constraint, exact coherence-graph criterion, suffix channel and triple/adjacent receiver expressions. Obtain Mardix and Zobetz full texts before claiming novelty. A useful next experiment is programmable phase masks, with an explicit equal incident-photon budget, tunable axial dephasing and measured output distributions.
