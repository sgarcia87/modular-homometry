# General lower bound for pure modular collisions

Documentation revision v0.3.1 · 2026-12-01. Adapted from Appendix A of the unpublished working manuscript v1.1 (itself based on the earlier strengthened-bound note). AI-assisted derivation and checks; human peer review pending. This is an analytic proof, not a new census.

## Proposition

Let s,t be binary words of length n with different full composition profiles C_s,C_t, and equal modular profiles P_m for every m in a finite set M containing at least one m≥3. Put Q(y)=lcm_{m∈M}(y^m−1) (monic) and r=deg Q. Then n≥2r+6.

In particular, for m≥3, n_min(m)≥2m+6. Together with the construction in EXTENDED_W.md (q=2, b=3, K=m, α=m+1), this gives

    2m+6 ≤ n_min(m) ≤ 6m+5.

The conjecture n_min(m)=6m+5 remains open in general.

## Proof

Write w for the common number of ones (the histogram at d=1 fixes it), z=n−w and D_d(y)=C_s(d,y)−C_t(d,y), with C(d,y)=Σ_k C(d,k)y^k.

### 1. Divisibility and support

Every y^m−1 divides D_d, hence so does Q. Let S_d be the sum of weights of all length-d windows. With S_0=S_(n+1)=0, direct counting gives

    S_(d−1)−2S_d+S_(d+1)=−(s_d+s_(n+1−d)),  1≤d≤n.

Equality of modular histograms gives equality of S_d modulo each m. The symmetric sums on the right are in {0,1,2}, so equality modulo any m≥3 implies exact equality. The recurrence with S_0=0 and S_1=w therefore gives equal S_d for the two words. Thus D_d(1)=D'_d(1)=0. Since Q contains y−1 exactly once, (y−1)Q divides D_d.

A nonzero multiple of this degree-(r+1) polynomial with nonzero constant term has support width at least r+1 (highest exponent minus lowest). Possible weights lie in

    I_d=[max(0,d−z), min(w,d)],

whose width is min(w,z,d,n−d). Consequently a nonzero D_d requires w,z,d,n−d≥r+1. All histograms with d≤r or n−d≤r agree.

### 2. Run-length reconstruction

For symbol b, let A_b(h) count pure length-h windows of b. For maximal b-runs of lengths L, A_b(h)=Σ_L max(0,L−h+1). Knowing A_b(1),...,A_b(t+1) determines multiplicities of runs shorter than t by second differences; the number R of runs of length ≥t is A_b(t)−A_b(t+1), and their total length is A_b(t)+(t−1)R.

If the total number of b's is ≤2t+1 with t≥2, at most two runs can have length ≥t. With one such run its length is known; with two, their unordered lengths are (t,t) or (t,t+1), distinguished by their total. Thus all run lengths and all A_b(h) are determined. If the total is ≤2t, the long run is unique or both long runs have length exactly t.

### 3. One additional lag

If D_(r+1) is nonzero, its support width is at least r+1, so both coefficients at 0 and r+1 differ. Both symbols' pure-window counts differ. By step 2 with t=r−1, this is impossible for a symbol occurring at most 2r−1 times, since counts through r agree. Thus w,z≥2r and n≥4r. If n<4r, histograms agree through r+1, and step 2 with t=r determines all pure-window counts of every symbol occurring at most 2r+1 times.

### 4. End omissions

For symbol b let a_b,c_b be its initial and final run lengths, zero if absent at that end. A length-(n−k) window omits i prefix positions and k−i suffix positions. The number E_b(k) of omissions consisting solely of b is the coefficient of x^k in

    (1+x+...+x^(a_b))(1+x+...+x^(c_b)),   k<n.

For k≤r these counts are determined by step 1 (E_b(0)=1). They determine the unordered truncated end lengths min(a_b,r),min(c_b,r): multiplying by (1−x)^2 gives the low-degree coefficients of (1−x^(a_b+1))(1−x^(c_b+1)), revealing each endpoint shorter than r, including multiplicity. If n<4r and b occurs at most 2r times, steps 2–3 determine its full run multiset; any run of length ≥r is unique or both such runs have length r. The truncated end lengths therefore extend uniquely as an unordered pair, and all E_b(k) for k<n are determined.

### 5. Finish

Suppose D_d is nonzero. If n>3r+2, then n≥3r+3≥2r+6 since r≥3. Otherwise n≤3r+2<4r. Step 1 gives w,z≥r+1, so both are ≤2r+1. Step 3 fixes all pure-window counts.

Case A: w,z≤2r. Step 4 fixes all pure omissions. The lower extreme of I_d is counted by pure zero windows (if d≤z) or omissions of ones; the upper extreme is counted by pure one windows (if d≤w) or omissions of zeros. Both extreme coefficients of D_d vanish. The remaining support width is at most min(w,z,d,n−d)−2. Step 1 implies min(w,z,d,n−d)≥r+3, hence n≥2r+6.

Case B: one of w,z equals 2r+1. The other must equal r+1, and n=3r+2. Pure windows of both symbols and pure omissions of the minority symbol are determined. At least one extreme coefficient of D_d therefore vanishes: if ones are the minority the lower extreme is determined, and if zeros are the minority the upper extreme is determined. The original width is at most r+1, leaving width at most r, a contradiction to step 1.

This proves the proposition. QED.
