# Homometry in ideal quarter-translation stacking

Research note, 4 December 2026. Research direction: Sergi Garcia Mecinas; AI-assisted mathematical derivation and finite checks. Working mathematical note, not a crystallographic data fit or human peer review.

## 1. Stationary two-neighbour model

Let s_i in {-1,+1} be successive layer shifts in units of a/4. Assume stationarity and symmetry under simultaneous sign reversal. Let R_i=s_i s_(i+1) be +1 for a repetition and -1 for an alternation. Model R_i as a stationary two-state Markov chain with row transition matrix

    P = [[A,1-A],[B,1-B]],
    r = B/(1-delta), delta=A-B.

Assume 0<r<1, delta<1, and valid stochastic transitions. The stationary law is pi=(r,1-r). Writing Pi for the matrix with both rows pi, P=Pi+delta(I-Pi), so P^2=Pi+delta^2(I-Pi).

The normalized ideal translation correlation at layer separation k and integer harmonic h is

    C_k(h)=E[exp(i*pi*h/2 sum_(j=0)^(k-1) s_(i+j))].

For h divisible by 4 this is 1. For h=2 mod 4 it is (-1)^k, independent of the stacking. For odd h, odd-k correlations vanish by sign-reversal symmetry. At even k=2l,

    C_(2l)(h)=(-1)^l E[prod_(j=0)^(l-1) R_(i+2j)].

The sampled R-chain has transition P^2. Consequently all these correlations depend only on (r,delta^2). The distinct partner, when admissible, has parameters

    delta'=-delta, r'=r,
    B'=r(1+delta), A'=B'-delta.

It is distinct if delta!=0 and exists exactly when A',B' lie in [0,1]. Conversely C_2(1)=-(2r-1) fixes r, and C_4(1)=(2r-1)^2+4r(1-r)delta^2 fixes delta^2 for 0<r<1. Hence there is at most one distinct partner within this stationary two-state family. Boundary cases with degenerate stationary laws or additional nonergodic conventions are not included in the uniqueness assertion.

## 2. Interleaved model with a longer memory

Construct R_i instead from two independent stationary Markov chains on the even and odd indices, each with stationary law pi and transition P^2. Their interleaving is stationary because the chains have the same law. Starting from a uniform sign, reconstruct s by s_(i+1)=s_i R_i. This gives a sign-reversal-invariant stationary shift process.

Every sampled subsequence R_i,R_(i+2),... has exactly the original two-step transition law; the ideal correlations above therefore agree for all separations and harmonics. The conditional law of R_i now depends on R_(i-2), so the construction is a three-neighbour shift model. The two models can coincide in degenerate cases; no assertion of distinctness in all parameter regimes is needed for the existence construction. This is a statement about correlation equivalence, not identity of the full process.

## 3. An exact cyclic example and small translation perturbation

Use L=+1 and R=-1. Direct integer enumeration gives the following distinct primitive 12-step words (not related by cyclic shift, reversal or global sign reversal):

    RRRRLRLRLLLL
    RRRLRLLLRRLL

Both close modulo four and have identical counts of the sum of k cyclic consecutive shifts modulo four for every k=0,...,11. By the finite Fourier transform on Z/4Z they have the same ideal translation correlations for all integer harmonics and separations. This is a specific example under the stated equivalences, not a universal minimum-period theorem.

For k=3 the difference of the integer-sum counts of the first word minus the second is +1 at sums -3,+3, and -1 at sums -1,+1. Hence with translation angle theta the difference in normalized correlations is exactly

    Delta C_3(theta)=(cos(3 theta)-cos(theta))/6.

For the first harmonic and translation a(1/4+epsilon), theta=pi/2+2pi epsilon. Thus

    Delta C_3=(sin(6pi epsilon)+sin(2pi epsilon))/6
             =(4pi/3)epsilon+O(epsilon^3).

The perturbation breaks this ideal homometry to first order. This calculation is for an ideal normalized correlation and does not establish a resolution threshold for an actual experiment.

## 4. Context and reproduction

B. Stöger, *One dimensional diffuse scattering and homometry*, Acta Cryst. A80 (2024), e595, https://journals.iucr.org/a/issues/2024/a1/00/a64274/a64274.pdf, already describes homometric pairs of two-neighbour parameters at +/-a/4 translations and the effect of small desymmetrization. The parameter calculation above gives an explicit stationary-chain derivation with its conventions fixed. No priority claim is made. Further comparison with the full crystallographic literature, and review of the longer-memory construction, remain necessary.

Run python code/check_a4.py for exact rational transition and cyclic integer-profile checks. The analytic proofs are independent of these finite checks. No external correspondence or measured structural data is part of this note.
