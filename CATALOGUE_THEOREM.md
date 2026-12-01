# Mixed-radix catalogues with exact modular resolution

Working mathematical note, 2026-12-01. No priority claim or human peer review.

## Definitions and theorem

For a binary word s of length n with prefix weights p_0=0,p_1,...,p_n, put F_s(x,y)=Σ_i x^i y^{p_i}, with involution F*=F(x^-1,y^-1). The coefficient at x^d y^k in F_s F_s* for d>0 is C_s(d,k). The modular profile P_m is obtained by reducing y^m=1.

Choose r≥1, radices b_j≥3 for j=0,...,r−1, K≥2, α≥K+1, and e∈{0,1}. Let B_0=1, W_0=0, B_{j+1}=b_j B_j, W_{j+1}=b_j W_j+b_j−2. For each binary orientation vector c∈{0,1}^r define v_j^0(i)=max(0,i−1) and v_j^1(i)=b_j−2−v_j^0(b_j−1−i) for 0≤i<b_j.

For 0≤l<B_r write l=Σ_j i_j B_j (mixed radix), and set

    U_c(l)=Σ_j [i_j W_j+v_j^{c_j}(i_j)].

The catalogue word s_c has 2αB_r prefix weights, indexed by (g,l,h), g∈{0,1}, 0≤l<B_r, 0≤h<α, in lexicographic order:

    p_c(0,l,h)=U_c(l)
    p_c(1,l,h)=W_r+e+U_c(l)+lK+max(0,h−(α−1−K)).

The consecutive differences form s_c of length n=2αB_r−1.

**Theorem.** For any distinct c,c' and j=min{i:c_i≠c'_i}:

1. Both are binary words with the same length and weight, and C_{s_c}≠C_{s_c'}.
2. Their first unequal complete composition histogram has d=αB_j+1. If c_j=0 and c'_j=1 then its difference polynomial is

       C_{s_c}(d,y)−C_{s_c'}(d,y)=y^(e+W_j)(y−1)(1−y^(KB_j)).

   The sign is reversed for the other orientation.
3. For every integer m≥2, P_m(s_c)=P_m(s_c') iff m divides KB_j.

Consequently, if m|K all 2^r words belong to one modular fibre and are pairwise non-equicomposable (in particular, none is a reversal of another). If t is the smallest j∈{0,...,r−1} with m|KB_j, or r if none, the P_m partition of the catalogue consists exactly of the 2^t classes of vectors having a common first t bits, each of size 2^(r−t). These are not assertions about the full set of binary words outside the catalogue.

## Proof

### Binary increments

Inductively the lower j digits traverse a prefix-weight list of length B_j from 0 to W_j. Extending by digit i gives copies with offsets i W_j+v_j(i). The gap between copies is v_j(i+1)−v_j(i), always 0 or 1. The endpoint is W_{j+1}. Thus U_c is a nondecreasing binary prefix path independent of orientation in total weight. Within each α-block, increments of the local profile are 0 or 1. Between α-blocks in group 1, the K increase in block start cancels the K increase inside the previous block, leaving the increment of U_c. Between groups the increment is e. Group 0 is analogous with K=0. Both words have total weight 2W_r+e+B_r K.

### Factorization

Write X=x^α, and define the digit factor

    V_{j,c}(Z,y)=Σ_{i=0}^{b_j−1} Z^i y^{iW_j+v_j^{c_j}(i)}.

The two choices are normalized reciprocals: V_{j,1}=Z^(b_j−1)y^((b_j−1)W_j+b_j−2) V_{j,0}*. Set A=Σ_{h=0}^{α−1}x^h, D=Σ_{h=0}^{α−1}x^h y^max(0,h−(α−1−K)). The complete polynomial is

    F_c=A ∏_j V_{j,c_j}(X^(B_j),y)
        + X^(B_r)y^(W_r+e) D ∏_j V_{j,c_j}((X y^K)^(B_j),y).

Within either group alone all orientations have identical Laurent autocorrelations (the normalization monomials cancel). If m divides KB_j for the smallest changed digit j, it divides KB_i at every changed digit i≥j. In the quotient y^m=1 the factors at those changed positions agree across the two groups. Pull their product out of the sum; the remaining sum is identical for c,c'. The extracted factors are replaced by normalized reciprocals, preserving their autocorrelations. Hence F_cF_c*=F_c'F_c'* modulo y^m−1. This requires neither an integral domain nor division in the quotient ring.

### Exact first unequal histogram

Internal-group window contributions agree at every d by the factorization above in the ordinary Laurent ring. A crossing window has endpoints separated by d, described by offsets a,b from the last prefix of group 0 and the first prefix of group 1; a+b=d−1. Its weight is the remaining weight in group 0 over offset a, plus e, plus the weight accumulated in group 1 over offset b. For offsets strictly less than αB_j the two vectors agree at both ends: all varying digits at levels ≥j are either 0 at the start or b_i−1 at the end, whose weights are orientation independent. Lower digits coincide. Therefore crossing windows agree for d≤αB_j.

At d=αB_j+1 only (a,b)=(αB_j,0),(0,αB_j) can change. They exist since B_r≥3 B_j. If c_j=0, the first digit increment is W_j and the last is W_j+1; if c_j=1 they are W_j+1 and W_j. Group 1 additionally contributes K B_j over the prefix offset. Thus for c_j=0 the two crossing weights are e+W_j+1 and e+W_j+KB_j; for c'_j=1 they are e+W_j and e+W_j+KB_j+1. The difference is the asserted four-term polynomial. It is nonzero for K≥2. Evaluating it at a primitive mth root of unity ζ≠1, P_m equality implies ζ^(KB_j)=1, hence m|KB_j. This proves necessity and completes the theorem.

### Fibres

B_j divides B_{j+1}; therefore the set of j satisfying m|KB_j is a final segment of the levels. By part 3, two vectors are equivalent exactly when their first t bits coincide. This proves the claimed partition and its cardinalities.

## Consequences

- All ternary radices b_j=3 and α=m+1,K=m give length n=2(m+1)3^r−1 with 2^r pairwise pure modular collisions. Exponential in r, polynomial in n (exponent log_3 2), not exponential in word length.
- At r=1, b_0=j+1, α=u+K+1, e=1 this is precisely W(α,j,u) of the older note, and the theorem proves its previously conditional converse. The q-group generalization in EXTENDED_W.md also allows even lengths; it is a separate extension, not subsumed in the present two-group theorem.
- For any finite collection of modules, choose K equal to their least common multiple. Or for a fixed catalogue, simultaneous observations have exactly the partition for their lcm (since each module must divide KB_j).
- For K=3, α=4, b_j=3 and r=4 (n=647), modules 3,9,27,81,243 yield respectively 1,2,4,8,16 classes. Their sizes are 16,8,4,2,1. With m=2 or 4 every word is distinguished in this catalogue, not necessarily outside it.
- The first complete histogram that detects the earliest differing digit occurs at d=αB_j+1, which supplies a precise resolution hierarchy, independent of any statistical model.

## Scope and prior art

Acharya et al. (2015, DOI 10.1137/140962486) use iterated interleaving and reciprocal factorization to build large classes of **equicomposable** strings. Whitehead (1978) and Bodea et al. (2011, IEEE TIT 57:3805–3809) study shared autocorrelation in binary/polyphase sequences, including tensor products; Katz et al. (arXiv:2308.07467) address identical autocorrelation functions. The present theorem uses the same standard algebraic tools in a two-group construction with unequal lifts of modular phase weights, and gives pairwise **non-equicomposable** words and an exact divisibility criterion. This distinction is mathematical, not proof of bibliographic novelty. A targeted search did not establish priority; Mardix/Zobetz full-text review remains pending. In particular no novelty claim is made for the binary length corollary (Whitehead precedent reported by Claude).

The finite minimum-length conjecture 6m+5 for m≥3 is not resolved by this theorem. The older exact-spectrum conjecture n+1=2ab is refuted by the q-group construction (n=44 for m=3,4). The larger sufficient set in EXTENDED_W.md is not asserted necessary. No new exhaustive census of all binary words was performed here.
