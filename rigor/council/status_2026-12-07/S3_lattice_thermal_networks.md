# S3 status digest: lattice-thermal (2026-12-07)

## Executive summary
Area `lattice-thermal`: 35 claim cards, none `refereed`; the network (multi-interval) part is `proved`: corner calculus, closed-form corner kernel, second-order network law at fixed configuration (`network-law-free-fermion`, `corner-kernel-closed-form`).
Lattice, thermal, gapped and massive laws are `numerical` only, mostly single method (`gap-law`, `thermal-shielding`, `rg-c-function`, `lattice-vwz-protocol-ratios`).
Open: uniform remainder (`network-remainder-uniformity` [open]), VWZ 1:2:4 limit (`vwz-protocol-ordering` [conjectural]), charged sectors (`sectors-o11` [open]).
Refuted: Hypothesis (U) (`hypothesis-u-natural-cone-fidelity` [refuted]). No card of this area changed after 2026-11-19.

## Established
Area `lattice-thermal` has 35 claim cards (`kb -p cft_cmi q --area lattice-thermal`), none with status `refereed`; all statuses below are the card's word.
- `corner-calculus` [proved]: one-sided zero-collar sequential recovery on adjacent intervals A_1..A_n composes to a Schwarzian of point masses at the junctions (under hypothesis (H); general transformation rule without it).
- `frame-strength-amplification` [proved]: for a corner (p, sigma) and I_step within I, the corner strength in the chain frame is zeta_step (1 + z').
- `protocol-corner-data-n4-n5` [proved]: corner data of all one-sided protocols with single-interval conditioning for n = 4 and n = 5 (starting block J_0 gives the holonomy).
- `vacuum-rigidity-exact-recovery` [proved]: the pulled-back vacuum is the vacuum iff the map is Moebius; no protocol recovers exactly.
- `corner-kernel-closed-form` [proved]: Ghat(Delta) = (1/12pi^2)[cosh(D/2) - sinh^2(D/2) log coth(|D|/4)], positive, decaying like e^{-|D|/2}; `corner-correlation-kernel` [proved] records the same question as answered (Phase 6, 2026-10-03/05).
- `network-law-free-fermion` [proved]: r-component free chiral fermion (c = r), corners q_1 < ... < q_M, fixed configuration: Phi_tot = s^2 c sum zeta_j zeta_k Ghat(y_j - y_k) + o(s^2) as s -> 0. `network-second-order-law` [proved] is the same law (law stated at fixed configuration; canonical composite).
- `network-law-c-linear` [proved] (changed 2026-11-19, re-passed REF-RP-2): c-linearity G = c Ghat for diffeomorphism-covariant nets under Theorem B's standing hypotheses, narrowed to canonical-order products and L->R chains whose step maps are the geometric compressions.
- `network-global-bound-coincident` [proved] (note 2026-11-19): Phi_tot(s) <= -(c/2) log(1 - 2 s^2 Z^2/(12 pi^2)) for free chiral fermion when 2 s^2 Z^2/(12 pi^2) < 1 AND s zeta_max < pi sqrt(3); the composite of distinct corners is not a flow.
- `network-upper-uniform-two-corners` [proved]: for M = 2 the upper half of the network law is uniform in the separation; asymptotically 1 <= Phi(2)/Phi(1) <= 2 for the VWZ protocols (a/b -> 0).
- `corner-separation-constraint` [proved]: all-weak L->R Petz chains have e^{Delta_k} >= 2/eps (sharp).
- `sequential-recovery-bound-type-iii` [proved]: Bures distances add along a chain of von Neumann inclusions (chordal and second-order forms, no Hypothesis (U)).
- `sequential-recovery-angle-form-under-u` [proved]: valid only UNDER Hypothesis (U), which is refuted; the card itself calls it vacuous. Do not count as a result.
- Dependencies of these on other areas (S1 digests them): `thm-a-quadratic-law` [refereed], `thm-b-universality` [refereed], `implementer-hypotheses` [refereed], `rate-of-remainder` [proved], `two-chirality-law` [proved].
- Not found in this area as `proved`/`refereed`: any thermal, gapped or massive result; those are `numerical` (next section).

## Numerical only
No `heuristic` card in this area. Numbers copied from card titles/statements; ranges as the card states them. Lattice cards are hopping chain, ordinary Petz, two chiralities, ball arithmetic unless noted.
- `two-branch-law-lattice` [numerical] (changed 2026-11-19, REF-RR-C fail then pass): exponents 1.986, 1.912, 1.635, 1.151 at lambda = 0, 0.5, 1, 1.5, up to 72 sites; ratio to two-branch law 1 - a/L with a = 0.15, 0.14, 0.14 at L = 4, 6, 8 (lambda = 0.5, eta_V <= 0.05 only); the card states no fixed-a law at lambda = 1.5.
- `gap-law` [numerical]: massless Dirac chain, I(A:C|B) = (1/3) log[(a+g+b)(g+b+c)/((g+b)(a+g+b+c))], -log F / I -> 0.09; massive chain -log F linear in CMI with ratio 0.10-0.17. No uncertainty on the card; no "single method" statement.
- `thermal-shielding` [numerical]: KMS states, L_B >> beta: shielding rate 2 pi (fidelity), pi (CMI) in thermal-length units; I_beta - I_vac = -pi^2 L_A L_C/(36 beta^2). Evidence lists the script, no output file token.
- `rg-c-function` [numerical]: staggered-mass Dirac chain, c_M >= c_E at every computed point; both fall monotonically from c = 1 toward 0; (c_M/c_E)/(mR) does not tend to 1 at fixed m (m = 0.4: 1.196, 1.077, 1.020, 1.003, 0.992, 0.972 at R = 6, 10, 16, 20, 24, 40).
- `lattice-lr-chains-cross-terms` [numerical], single method: chain error is 1.5-2.1 times the sum of step errors; amplification explains 4-18%, positive cross terms the rest; corners not weak (zeta_k 0.49-1.04).
- `lattice-vwz-protocol-ratios` [numerical], single method: Phi(3)/Phi(1) = Phi_A(2a/b)/Phi_A(a/b) to 0.7%; Phi(2)/Phi(1) = 2.2-2.5 for eta = 0.05-0.4; Phi1 < Phi2 < Phi3 in all 26 rows. Some values are [0-dof] fits (3 resolutions).
- `lattice-protocol3-equals-theorem-a` [numerical], single method: Protocol 3 matches the single Theorem-A step at zeta_eff = 2a/b to 0.3%.
- `lattice-general-rule-where-h-fails` [numerical], single method: general rule (displaced/swallowed corners) agrees to 0.1% (quadratic interpolation; 1.4% linear; table uncertainty 0.45%); the naive rule is off by a factor 2.
- `lattice-vwz-bounds-equal-block-chains` [numerical], single method: consistency checks of VWZ (5.3)-(5.5) (-log F/b <= 0.20 at finest sizes, <= 0.22 at all); equal-block L->R chains Phi_tot(n_blocks = 2..6) = 0, 0.0044, 0.0186, 0.0423, 0.0739. The card says these cannot fail on the lattice (identities/theorems).
- `lattice-vwz-1b-equals-1a` [numerical]: Protocol 1(B) = 1(A) to double precision at every size (operator identity on the lattice).
- `corner-kernel-two-frames` [numerical]: Ghat(Delta)/Ghat(0) agrees between two independent frames to <= 1.6e-4 at the nine points Delta in {0.5, 1, 1.5, 2, 3, 4, 5, 6, 8} only; positive and < 1 there.
- `corner-kernel-t0-frame` [numerical]: T0 frame, h-ladder 1/4 ... 1/128, extrapolated in h; local exponents drift (0.61 ... 1.07 at Delta = 1). `corner-kernel-box-frame` [numerical]: box frame, kappa_max up to 120, oscillating cut-off, so regulator-dependent (the card names the envelope kappa_max = 75-120).
- `two-corner-remainder-finite-zeta` [numerical]: box (60, 30), spectral window; coefficient c(Delta) of the cubic remainder decreases for Delta = 1, 2, 4, 8.
- `corner-kernel-pipeline-validation` [numerical]: T0 and box frames reproduce published single-corner values; three code-path defects found.
- Related exact result: `corner-kernel-closed-form` [proved] (see Established).

## Refuted or corrected
- `hypothesis-u-natural-cone-fidelity` [refuted] (reviewed 2026-09-24): Hypothesis (U), F(phi, psi) = <xi_phi, xi_psi> for natural-cone representatives, is false already for M = M_2 (pure states |0>, |+>: <xi, eta> = 1/2 against F = 0.7071). Replaced by `sequential-recovery-bound-type-iii` [proved], which needs no (U); `sequential-recovery-angle-form-under-u` [proved] survives only as a vacuous conditional.
- Since 2026-11-19 (card history, repair round): `network-law-c-linear` [proved] and `network-second-order-law` [proved] narrowed to canonical-order products / L->R chains whose step maps are the geometric compressions (REF-RP-2 passed); `network-global-bound-coincident` [proved] note: thm:T3 uses only the small-norm index range s zeta_max < pi sqrt 3 (REF-RP-2 passed); `two-branch-law-lattice` [numerical] quantifier fixed (lambda = 1 ratio range per L; REF-RR-C passed after a fail); `vwz-protocol-ordering` [conjectural] updated 2026-11-19.
- Lattice corrections stated on cards: VWZ's inequality f-prime < f is contradicted by the calculus (f-prime_3 = 4 f exactly) and on the lattice (`vwz-protocol-ordering` [conjectural], `lattice-vwz-protocol-ratios` [numerical]).
- No `superseded` card in this area. No card of this area changed after 2026-11-19.

## Open and conjectural
- `network-remainder-uniformity` [open]: for the free chiral fermion, is lim_{s->0} sup over separations and compact zeta of |Phi_tot(s)/s^2 - c sum zeta_j zeta_k Ghat(y_j - y_k)| = 0? Proved: pointwise (`network-law-free-fermion` [proved]) and the one-sided upper bound for M = 2 (`network-upper-uniform-two-corners` [proved]). Open: (U1) uniform lower bound for M >= 2, (U2) uniform upper bound for M >= 3. Next: prove (U1) for M = 2 as a new lemma in rigor/network_second_order.tex sec:T5, or measure Phi_tot(s; Delta)/s^2 at fixed small s for Delta in [0, 10] with numerics/networks/corner_kernel.py.
- `vwz-protocol-ordering` [conjectural]: VWZ four-interval protocols, Phi(1):Phi(2):Phi(3) -> 1:2:4 as eta -> 0. Proved parts: Phi(1):Phi(3) = Phi_A(a/b):Phi_A(2a/b) exactly, 1 <= liminf Phi(2)/Phi(1) <= limsup <= 2, middle-out worst (second-order coefficients of the scaled family, not values at s = 1). Conjectural: the limit Phi(2)/Phi(1) -> 2 (needs (U1)). Next: prove (U1) for M = 2; lattice run at eta <= 0.03 with numerics/networks/lattice_chain.py sweep.
- `multi-interval-networks` [open] (O10 second half): structure proved (corner calculus, law, kernel); open are uniformity of the remainder (above) and c-linearity for non-canonical orders (VWZ Protocol 3 at general c). Next: (1) (U1) for two corners; (2) the Moebius implementer step U_{h o Psi} for general c, or a counterexample (rigor/implementation_C11.tex Sec. 5(b), l. 824); (3) lattice sweep at eta <= 0.03.
- `sectors-o11` [open] (O11): charged sectors, state dependence, collar Gaussianity, deferred in Phases 1-3; the card has no statement beyond that. Next: sector-dependent Markov defect for the free fermion (quasi-free or finite rank); write the half-page collar-Gaussianity lemma.
- Related: `two-chirality-minimum-at-lambda-zero` [conjectural] and `two-chirality-law-general-cft` [conjectural] belong to area `theorem-a` (S1); they bear on the thermal/rotated-Petz laws here.
- O7 (massive/gapped): no open card; `gap-law` and `rg-c-function` are `numerical` with `next` empty, so no stated route to a proof.

## Weak links and risks
- The VWZ ratio 1:2:4 and every lattice statement of the ordering rest on `network-remainder-uniformity` [open] (U1): `vwz-protocol-ordering` [conjectural], `multi-interval-networks` [open].
- Lattice tests are `numerical`, single method (flint Gaussian pipeline, validated against exact 2^n at n <= 10): `lattice-lr-chains-cross-terms`, `lattice-vwz-protocol-ratios`, `lattice-protocol3-equals-theorem-a`, `lattice-general-rule-where-h-fails`, `lattice-vwz-bounds-equal-block-chains`; some ratios are 0-dof fits (3 resolutions), `lattice-vwz-protocol-ratios` [numerical].
- Thermal, gapped and massive laws (`thermal-shielding`, `gap-law`, `rg-c-function`, all [numerical]) have no proof card and no `next`; `thermal-shielding` and `rg-c-function` list a script but no saved-output token in evidence (card header), while the statement of `rg-c-function` cites petz_thermal_rg.out.
- `corner-kernel-box-frame` [numerical] has an oscillating cut-off (regulator-dependent); `corner-kernel-two-frames` [numerical] covers nine Delta values only.
- The network law holds at fixed configuration only (`network-law-free-fermion` [proved]); `network-global-bound-coincident` [proved] needs s zeta_max < pi sqrt 3 and holds for coincident-corner constant only; the c-linear extension (`network-law-c-linear` [proved]) is restricted to canonical-order products and L->R chains with geometric-compression step maps.
- `network-law-c-linear` [proved] depends on `thm-b-universality`, `implementer-hypotheses` (both [refereed]); `thermal-shielding`, `gap-law`, `two-branch-law-lattice` depend on `two-chirality-law` [proved] and `quasi-free-fidelity-formula` [proved].
- `sequential-recovery-angle-form-under-u` [proved] is vacuous because (U) is [refuted]; any use of it needs checking (`hypothesis-u-natural-cone-fidelity`).
- O11 (`sectors-o11` [open]) has no work behind it.

## Suggested priorities
1. Prove (U1) for M = 2 in rigor/network_second_order.tex sec:T5 (`network-remainder-uniformity` [open]; closes the 1:2:4 limit of `vwz-protocol-ordering` [conjectural]).
2. Lattice sweep at eta <= 0.03 with numerics/networks/lattice_chain.py to test Phi(2)/Phi(1) -> 2 (`vwz-protocol-ordering`, `multi-interval-networks`).
3. Moebius implementer step U_{h o Psi} for general c, or a counterexample (`multi-interval-networks` [open], rigor/implementation_C11.tex Sec. 5(b)).
4. Fixed-small-s measurement of Phi_tot(s; Delta)/s^2 for Delta in [0, 10] (`network-remainder-uniformity` [open]).
5. O11: sector-dependent Markov defect for the free fermion and the collar-Gaussianity lemma (`sectors-o11` [open]).
