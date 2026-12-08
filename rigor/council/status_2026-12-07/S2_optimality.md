# S2 status digest: area `optimality` (2026-12-07)

## Executive summary
Area `optimality`: 37 claim cards (area card `optimality` [active]); statuses as of 2026-12-07; latest card changes 2026-11-27.
Directions throughout: "g_Q" = the second-order (SLD/Fisher) functional, "exact" = -log F (root fidelity); model = free chiral fermion, per chirality, z -> 0.
Second-order functional, all quasi-free channels (= all channels): min_F g_Q <= (1-theta) f2 z^2, theta = 0.384 +- 0.003, so the compression is not the minimiser: `compression-not-second-order-minimiser` [numerical].
Exact fidelity: E_rec <= (1-theta_fr) f2 z^2 (1+o(1)) is proved, but theta_fr > 0 rests on a numerical input, so non-optimality of the compression in exact fidelity is `compression-not-optimal-exact-fidelity` [numerical].
The exact value of the all-channel optimum (kappa_opt = 1 - theta) is NOT settled: `all-channel-optimum-value` [numerical], conditional on H1, H2, H3 (all `conjectural`).
The Petz map (s = 2 lambda) is proved worse than the compression by factor 4 at leading order: `petz-not-optimal` [proved].

## Established
Headline (all "proved"; one-sided statements named with direction):
- `petz-not-optimal` [proved]: per chirality, free fermion, zeta -> 0: compression -log F = Phi(z) = f2 z^2 (1+o(1)); ordinary Petz gives Phi(2z) = 4 f2 z^2 (1+o(1)); UPPER bound Phi(zeta) <= -(1/2) log(1 - 2 f2 zeta^2) for 2 f2 zeta^2 < 1 (exact quantity, free fermion).
- `uhlmann-upper-half-proved` [proved]: (UH) UPPER bound on the EXACT -log F: -log F <= -1/2 log det(1-V*V) <= -1/2 log(1-||V||_2^2) for every isometric quasi-free channel and index-zero unitary extension W~ with HS off-diagonal blocks; non-zero index excluded (Correction C3).
- `exterior-exhaust-invisible` [proved]: closure(Ext) = N^perp (real S_2(PH,P^perp H)); settles question (Q) YES.
- `all-channel-equals-quasi-free` [proved]: dual value sup_t Delta_z(t)_+^2/(8 V(t)) = min_F g_Q (Sion); every channel's error >= dual value up to remainder control (LOWER bound, second-order functional / dual form).
- `all-channels-symbol-feasible` [proved]: every normal unital CP even recovery channel has quasi-free-feasible recovered symbol.
- `quasi-free-sdp` [proved]: second-order problem over gauge-invariant quasi-free channels is a convex SDP, (X,Y) data, CP iff Y>=0 and XX*+Y<=1.
- `single-observable-bound` [proved]: Alberti-Uhlmann single-observable fidelity bound and reduction to the recovered symbol.
- `kkt-certificate` [proved]: exact KKT certificate at the compression for fixed trace-class t; Moebius rigidity E_D ddelta E_D = 0.
- `kkt-noise-sign-criterion` [proved]: orbit carries the all-channel second-order optimum iff (a) M_*>=0, M_*-tau_*>=0 and (e) E(zeta)>=0 for admissible zeta (criterion; its inputs are numerical).
- `tangent-problem-exact-parametrisation` [proved]: exact (N,Y,V) chart of F; tangent problem at the compression.
- `theta-wiener-hopf-frame` [proved]: 1-theta = inf_G g_Q([Q,d+G])/g_Q([Q,d]) in the modular frame of the half-line (second-order functional).
- `compression-defect-commutator-form` [proved]: ddelta = [Q, E_I D_chi E_I] (F1 Lemma 6.1).
- `ac-lower-bound-zero` [proved]: (Tcond) implies E_AC = 0 exactly (implication; instance on hopping chain is numerical, below).
Minor: `mobius-reduction-cross-ratio` [proved] (fidelity and relative entropy depend on (a,L,s) only via zeta = a s/(a+L)); `quasi-free-second-order-fidelity-expansion` [proved] (finite-dim SLD expansion).
No `refereed` card in this area.

## Numerical only
- `theta-value` [numerical]: theta = sup_G cos^2(u,v_G) = 0.384 +- 0.003, 1-theta = 0.616 +- 0.003; extrapolation in h, single method (card wording), NOT a bound; only the h^p fit is admissible at tolerance 1e-4 (fixed after the data were known); five discretisations give 0.3835-0.3847. S10's 0.300 is taper-suppressed, no proved direction.
- `compression-not-second-order-minimiser` [numerical]: second-order functional g_Q, all quasi-free channels: min_F g_Q <= (1-theta) f2 z^2 = (0.616 +- 0.003) f2 z^2; no dual certificate for f2 z^2 exists; theta > 0 is numerical, not proved. Direction: UPPER bound on the minimum, so the compression is not the minimiser.
- `compression-not-optimal-exact-fidelity` [numerical]: EXACT fidelity, per chirality: E_rec <= (1-theta_fr) f2 z^2 (1+o(1)) PROVED (UPPER bound); theta_fr ~ 0.384 +- 0.003 is an extrapolated estimate, not a bound (all taper-free finite-mesh values < 0.38, largest 0.3789); card gives kappa_opt <= 0.616 +- 0.003. Explicit direction G = R_a gives theta_fr >= 0.0143 (explicit admissible HS direction, card's Remark 7.4(ii)). Lower side (sandwich Cor 7.5) is CONDITIONAL on an admissible test family.
- `exact-fidelity-optimality-open` [numerical]: question "is the compression beaten in exact fidelity?" answered 2026-09-15 yes modulo one numerical input; bracket for the all-channel optimum [D_z, (0.616 +- 0.003) f2 z^2].
- `all-channel-optimum-value` [numerical]: E^(2) = (0.616 +- 0.003) f2 z^2 per chirality for ALL quasi-free channels, numerically and conditional on H1, H2, H3; E(zeta_inf) >= 0 proved, E(zeta_inf) > 0 iff theta < 1 (numerical); at zeta_0 (e) is vacuous (E = +infinity, corner term +10.3 ... +37.2 at h = 0.24 ... 0.03).
- `kkt-noise-criterion-numerics` [numerical]: criterion (a) FAILS at every finite discretisation; violation lambda_min/||M_*|| = -4.1e-3 ... -3.7e-4 at h = 0.24 ... 0.03 (~h^1.15, 1/Ymax), extrapolates to 0^- as h -> 0, Ymax -> inf. Read the sign claim as an extrapolation.
- `tangent-sdp-noise-directions` [numerical]: circle model, orbit-only SDP reproduces (1-theta) g_Q(delta_c) to 1.1e-7 relative at L = 64 (cap 1e10); full optimum not resolvable (Gram cond 2.4e22).
- `galerkin-full-f-uninformative` [numerical]: full primal SDP min_F g_Q = 8.41 and 7.13 times g_Q(delta_c) at h = 0.4, 0.3; this is the S11 representability obstruction, not a statement about non-isometric channels; compares exact finite-s minimum with first-order references.
- `e2-exact-fidelity-optimised-extension` [numerical]: EXACT Uhlmann exponent UH (an upper bound on -log F) with optimised extension: UH_rot/((1/2)s^2|u|^2) = 0.70885, 0.71125, 0.71057, 0.70764 (L = 128, 192, 256, 384, s = 0.001) vs 1-theta = 0.70890, 0.71120, 0.71051, 0.70767; (UH) holds beyond first order in this NS-circle model only.
- `e2-optimised-uhlmann` [numerical]: NS-circle model: UB_c = (1/2) s^2|u|^2 to 1e-8; UB_rot/UB_c = 0.70885 ... 0.70766 = 1-theta to 4-5 digits; replaces the factor 4.3 (artefact of a bad exterior extension).
- `e2-ext-equals-nperp-circle` [numerical] and `e2-mpmath-distance-exactly-zero` [numerical]: Ext = N^perp exactly in the circle model; dist((1-Pi)M,Ext)^2 = -6.5e-60 (L=32), -2.5e-56 (L=48), +6.7e-72 (L=64), tracks working precision.
- `finite-dim-exterior-density` [numerical]: hopping chain n = 8..16, |I| = 3..7: Ext = N^perp exactly (dim |I|^2 for N).
- `ac-intertwiner-exists-hopping-chain` [numerical]: (4,8,2), (4,12,2), (4,16,2): Q_AB T = Q_AC to residual 3.6e-17, 1.8e-17, 1.8e-17; ||T|| = 0.5524, 0.3779, 0.2894.
- `optimal-channel-structure` [numerical]: lattice quasi-free optimum is a near-isometric squeeze (singular values 0.95-1.00); all-channel optimum on tiny chains Gaussian (to 1e-6, `all-channel-equals-quasi-free`).
Single method/regulator: theta cards state "single method" (`theta-value`); taper dependence stated in `theta-value` and `compression-not-second-order-minimiser`.
`spectral-model-uv-pollution` [verified]: lesson, spectral tapered models do not resolve exact fidelities (exact 2.95x, Uhlmann 4.3x exceed second-order value).

## Refuted or corrected
No `refuted` or `superseded` card in area `optimality` (checked in the area query). Corrections and replacements recorded on cards:
- `compression-not-second-order-minimiser` [numerical] (2026-11-27 review): S8's "consistent with optimal" is superseded at the second-order level; theta = 0.300(5) of S10 replaced by 0.384 +- 0.003 (S10's value taper-suppressed, no proved direction).
- `theta-value` [numerical], `compression-not-optimal-exact-fidelity` [numerical] (2026-11-19): the two published theta values are the same number at different resolutions; 0.384 is an extrapolation, not a bound.
- `uhlmann-upper-half-proved` [proved]: Def 1.1 corrected 2026-09-24 (C1, HS off-diagonal blocks), and index-zero restriction (C3); (UH) unaffected.
- `e2-optimised-uhlmann` [numerical]: factor 4.3 of the Gaussian-taper extension was an artefact of a bad exterior extension.
- `ac-intertwiner-exists-hopping-chain` [numerical]: tex residuals corrected 2026-09-24 to values scripts reproduce.
- `kkt-noise-criterion-numerics` [numerical]: card insists the sign claim is an extrapolation; `exact-fidelity-optimality-open` [numerical]: earlier state open (2026-09-10 to 14) superseded by exterior-extension route.

## Open and conjectural
- `theta-modular-wiener-hopf` [open]: frame-free form 1-theta = inf_G g_Q([Q,d+G]) / g_Q([Q,d]) over BOUNDED anti-self-adjoint G supported in D (infimum, not min; theta_HS vs theta open); in the modular frame a parameter-free quadratic Wiener-Hopf problem. Next: "Solve or bound the Wiener-Hopf problem of Prop 6.2 and compare with theta = 0.384 +- 0.003; a closed form is open, and no candidate is to be fitted to the numerics".
- `tangent-h1-gq-differentiability` [conjectural]: g_Q(delta(s) - s delta^(1)) = o(s^2) as s -> 0 for the first-order datum; known for the isometric orbit and finite-rank N_1, Y_1 in a modular window. Next: prove H1 for general data (exact_optimum_tangent_problem.tex:1628-1636), controlling the remainder in the weighted g_Q-norm.
- `tangent-h2-minimiser-localisation` [conjectural]: minimisers of min_F g_Q(Q - Q_rec) exist in scaled-family form with ||N_1||+||Y_1|| <= C and uniform o(s^2) remainder ("the lower bound in disguise", unproved). Next: prove H2, or bypass by a finite-s dual certificate (one trace-class t with Delta_z(t) >= 0 whose multipliers satisfy the sign conditions).
- `tangent-h3-cone-hypothesis` [conjectural]: every admissible isometry generator with A(zeta,0,0) in F lies in the model cone modulo the linear class; proved for vector-field type, open for shift semigroups of multiplicity > 1 and unbounded skew-adjoint i m(y). Next: evaluate E(zeta) on those (exact_optimum_tangent_problem.tex:1633-1635, Rem. rem:H3), "the sharpest remaining analytic task".
Open inside numerical cards (their `next`):
- `exact-fidelity-optimality-open` [numerical]: exact all-channel optimum value (bracket [D_z, (0.616 +- 0.003) f2 z^2]) and an analytic proof that E_D u E_D is not self-adjoint (theta > 0). "kappa_opt = 1 - theta is NOT settled."
- `kkt-noise-sign-criterion` [proved] next: analytic proofs of (a) and of theta < 1 (both numerical now), and H3, H1 for general data, H2 or the finite-s certificate.
- `theta-value` [numerical]: theta > 0 and theta = 0.384 are numerical; a proved direction for the extrapolation is absent.

## Weak links and risks
- Headline verdict "compression not optimal in exact fidelity": proved upper bound E_rec <= (1-theta_fr) f2 z^2, but theta_fr > 0 is numerical (needs E_D u E_D != 0): `compression-not-optimal-exact-fidelity` [numerical], depends on `theta-value` [numerical]. The numerical value 0.384 is an extrapolation with no proved direction; every taper-free finite-mesh value is below 0.38 (`theta-value`, `compression-not-optimal-exact-fidelity`).
- Lower side of the sandwich (E_rec >= D_z(1-o(1))) is conditional on an admissible test family with ||t_z||_1^2/V(t_z) bounded and Delta_z(t_z)||t_z||_1/V(t_z) -> 0: `compression-not-optimal-exact-fidelity` [numerical], `exact-fidelity-optimality-open` [numerical].
- All-channel optimum kappa_opt = 1 - theta: numerical and conditional on H1, H2, H3, all `conjectural`: `all-channel-optimum-value` [numerical], `tangent-h1-gq-differentiability`, `tangent-h2-minimiser-localisation`, `tangent-h3-cone-hypothesis` [conjectural]. Not to be recorded as settled (`compression-not-optimal-exact-fidelity`).
- Criterion (a) fails at every finite h and is extrapolated to 0^-: `kkt-noise-criterion-numerics` [numerical]; (e) at zeta_0 holds only vacuously (E = +infinity): `all-channel-optimum-value` [numerical].
- Full SDP on the Galerkin frame is uninformative (factor 7-8 above the compression defect, a representability obstruction): `galerkin-full-f-uninformative` [numerical]; the fixed-geometry SDP cannot resolve the full optimum: `tangent-sdp-noise-directions` [numerical].
- Exact-fidelity checks beyond first order are in one NS-circle model only: `e2-exact-fidelity-optimised-extension` [numerical]; finite spectral models do not resolve exact fidelities: `spectral-model-uv-pollution` [verified].
- A-C zero-recovery is an implication proved, with instances only numerical on the hopping chain: `ac-lower-bound-zero` [proved], `ac-intertwiner-exists-hopping-chain` [numerical].
- Dependence `compression-not-optimal-exact-fidelity` on `const-gb` and `thm-a-quadratic-law` (outside this area; not opened here).

## Suggested priorities
1. Analytic proof of theta < 1 and criterion (a): `kkt-noise-sign-criterion` [proved] next.
2. Prove H3 by evaluating E(zeta) on multiplicity > 1 shift semigroups and unbounded skew-adjoint generators: `tangent-h3-cone-hypothesis` [conjectural].
3. Prove H1 for general data and H2 or a finite-s dual certificate: `tangent-h1-gq-differentiability`, `tangent-h2-minimiser-localisation` [conjectural].
4. Solve or bound the Wiener-Hopf problem of Prop 6.2 against 0.384 +- 0.003 (no fitted closed form): `theta-modular-wiener-hopf` [open].
5. Analytic proof that E_D u E_D is not self-adjoint (theta > 0): `exact-fidelity-optimality-open` [numerical].
