# Modular homometry and X-ray diffraction of close-packed stackings

Working note, 1 December 2026. Sergi Garcia Mecinas; computations and verification assisted by Claude. Not peer reviewed.

## 1. Physical equivalence (m = 3)

A close-packed stacking is a sequence of layer positions A, B, C. Consecutive positions differ, so each step is +1 or −1 mod 3 (Hägg symbols). Read a binary word as Hägg symbols, with 1 → +1 and 0 → −1. Then the layer positions are the prefix sums mod 3.

In kinematic theory, with identical layers:

- Reflections with h−k ≡ 0 (mod 3) do not depend on the stacking.
- Reflections with h−k ≡ 1 (mod 3) give |Σ_j ω^{s_j} e^{2πi l j}|², with ω = e^{2πi/3}.
- Reflections with h−k ≡ 2 (mod 3) are the complex conjugate of the h−k ≡ 1 case.

Since s_j ≡ 2W_j − j, where W_j is the prefix weight, two finite stacks give identical diffraction (allowing for the mirror B↔C) iff their words have equal P_3, possibly after complementing one of them. This was checked on 3000/3000 random pairs and on the W pairs of lengths 23, 29 and 31.

For periodic polytypes the same holds with cyclic windows. This is the classical setting of homometric polytypes.

## 2. Periodic polytypes: reproduction of a known result

`polytypes2.py` enumerates the structurally primitive Hägg sequences of period N with Σh ≡ 0 (mod 3), up to shift, mirror and inversion. It groups them by the cyclic autocorrelation of ω^s.

- **Polytype counts.** N = 2…22: 1, 1, 1, 1, 2, 3, 6, 7, 16, 21, 43, 63, 129, 203, 404, 685, 1343, 2385, 4625, 8492, 16409. These should coincide with the published counts (Iglesias 1981; McLarnan 1981), but they have not been checked against those tables.
- **Homometric sets.** The smallest period with a homometric pair is N = 15, with 2 pairs. This agrees with Mardix (1990), whose exhaustive search reached period 26. The counts for N = 15…22 are 2, 0, 1, 11, 2, 6, 58, 18.
- **Independent check.** For the reported pairs, the diffraction intensities were computed directly and are identical.

## 3. New observation: inherited versus purely modular homometry

Call a homometric pair *inherited* if it also has equal integer (cyclic) composition. Such pairs would remain homometric if the lateral positions were not wrapped mod 3. Call it *purely modular* otherwise.

- **Periodic polytypes** (`classify.py`): all homometric sets with N ≤ 19 are inherited. Purely modular sets first appear at N = 20 (2 sets), then N = 21 (1 of 58) and N = 22 (1 of 18). Example at N = 20: `++-+++-+-+--++-+----` / `+++-++-++--+-+-+----`.
- **Finite stacks** (`finite_stacks.py`, N = n+1 layers): homometric sets first appear at 9 layers. That pair is the smallest equicomposable pair of Acharya et al. All sets up to 20 layers are inherited, and they occur exactly at the non-reconstructible lengths of Acharya et al. Purely modular finite stacks first appear at 24 layers (n = 23, exhaustive census). There the families W and the mixed-radix catalogues give infinitely many, including 2^r-tuples.

This matches Mardix's statement that infinitely many homometric close-packed pairs can be derived from one-dimensional homometric pairs, which is the inherited mechanism. The purely modular mechanism (factor reversal that exists only modulo y^m − 1) is different, but its novelty relative to Zobetz (1994), Chadha (1981) and Fichtner (1986) has **not** been checked. Those texts were not accessible.

## References

- S. Mardix, Homometrism in close-packed structures, Acta Cryst. A 46 (1990) 133–138, doi:10.1107/S0108767389010950.
- E. Zobetz, Homometric polytypes, Cryst. Res. Technol. 29 (1994), doi:10.1002/crat.2170290318.
- J. E. Iglesias, A formula for the number of closest packings of equal spheres having a given repeat period, Z. Kristallogr. 155 (1981) 121–127.
- J. Acharya et al., String reconstruction from substring compositions, SIAM J. Discrete Math. 29 (2015), doi:10.1137/140962486.
