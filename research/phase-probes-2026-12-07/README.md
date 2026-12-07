# Phase-probe selection under bounded uncertainty (7 December 2026)

Research direction: Sergi Garcia Mecinas; AI-assisted research and checks.
This is a research snapshot, not a new stable version or a priority claim.

- [Invisible phases and bridge probes](invisible-phases/LEEME.md): exact synthetic index-two and index-three lattice examples, 32/33 auxiliary modes repair the binary ambiguity.
- [Bounded angular noise](noise/LEEME.md): cancellation requires a stable auxiliary phase; a bridge need not be cheaper than a direct measurement.
- [Exact joint selector](selector/LEEME.md): fixed minimum cost and adaptive finite-alphabet minimax, feasibility via lifted difference constraints and negative-cycle witnesses. The distinction between separating hypotheses and reconstructing a prescribed character is explicit. Drift must form a forest; cyclic observation graphs are supported. Calibration, amplitudes, order-dependent drift, continuous adaptive reports and general linear incidences remain outside the model.
- [Original results](selector/resultados.json) and [certificates](selector/certificados/). Source bytes and archive manifests preserved. Run the reproduction instructions in each LEEME.md.

The exact threshold for a bridge with two independent bounded angular errors and bounded differential drift is r1+r2+D < delta/2 for phase hypotheses separated by the minimal circular distance delta (equal uncertainty radii). In the equal-amplitude complex disk model r_i=asin(epsilon_i/A_i). This concerns the angular model; no measured sensitivity or FLRW experimental feasibility is claimed. For 2, 3 and 4 equally spaced hypotheses the thresholds are 90, 60 and 45 degrees. The illustrative bridge/direct cost ratios at amplitude 0.65 are 0.714, 1.071 and 1.219; the bridge is not universally preferable.

Related work: [cosmological homometry](https://github.com/sgarcia87/cosmological-homometry), [IA_m](https://github.com/sgarcia87/IA_m). Existing modular-word theorems remain unchanged.

## Global confidence selector

[Integrated fixed and adaptive selector](global-confidence/LEEME.md): bounded angular uncertainty or Gaussian calibration with a pathwise total-risk budget. Local regression: 98/98 records, 362 rejected mutations and 1,421 calibration controls. The Gaussian guarantee is sufficient and conditional on the declared noise model; optimality is restricted to the finite calibrated menu, not to all statistical strategies. The preceding selector is preserved.
