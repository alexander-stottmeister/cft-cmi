# S1 status digest — areas foundations, theorem-a, universality, kubo-mori (2026-12-07)

## Executive summary
Theorem A `thm-a-quadratic-law` [refereed] (free chiral fermion, f2 = c/(12 pi^2)) and Theorem B `thm-b-universality` [refereed] (all diffeomorphism-covariant nets, assuming `implementer-hypotheses` [refereed]) stand after the 2026-11-19 repair round; `moebius-reduction-general-nets` [proved] supplies the reduction.
The free-fermion remainder is bounded above (`rate-of-remainder` [proved]); its c3, c4 values are only `remainder-c3-c4-values` [heuristic].
Large-zeta values and the 0.0085 bound on [0.8868, 1] are numerical and use an uncertified quadrature (`dhat-quadrature-certification` [open]).
Refuted: monotone Phi' (`phi-derivative-nondecreasing` [refuted]) and the Kubo-Mori gauge lemma (`km-gauge-lemma-refuted` [refuted]).
Open in my areas: the two-chirality minimum, g_KM = c/6, s2 = c/12, and the general-c Longo-Xu formula (all [conjectural]).

## Established
Headline results
- `thm-a-quadratic-law` [refereed] (Theorem A): for the zero-collar geometric compression of the free chiral fermion, lim_{zeta->0} Phi/zeta^2 = c/(12 pi^2) = f2 = g_B/8, Phi = -log F; lower bound by SLD/data processing, upper bound by Uhlmann with a Bogoliubov extension; review passed 2026-09-23.
- `thm-b-universality` [refereed] (Theorem B): f2 = c/(12 pi^2) for every diffeomorphism-covariant net on S^1 (separable, CDIT axioms, BW, Haag duality, Reeh-Schlieder), assuming (H1)-(H3) of `implementer-hypotheses`, in the half-line chart; review passed 2026-11-19.
- `implementer-hypotheses` [refereed]: (H1)-(H3) hold for all diffeomorphism-covariant nets; (H1) in the (C7) form; independence of omega_s of the extension is proved for class E fields and s >= 0 only.
- `moebius-reduction-general-nets` [proved]: for every conformal net on S^1 (CDIT axioms, Haag duality), all a, L > 0, class E(a,L) fields, the recovered state at (a,L,s) is the half-line state at zeta = a s/(a+L); needs ||f||_{3/2} and ||g_* f||_{3/2} finite (both hypotheses of prop:cov); (b) extension independence for s >= 0 only. Depends on `thm-b-universality`.
- `const-gb-general-nets` [proved]: g_B = 2c/(3 pi^2) for the compression direction of every net satisfying Theorem B's standing hypotheses.
- `const-f2` [proved], `const-gb` [proved]: f2 = c/(12 pi^2); free fermion g_B = 2r/(3 pi^2), g_KM = r/6 (c = r).
Free-fermion remainder and bounds (single chirality, r complex components where stated)
- `rrr-bound-small-zeta` [proved]: Phi(zeta) <= -1/2 log(1 - 2 f2 zeta^2) for 0 <= zeta < pi sqrt(3).
- `rate-of-remainder` [proved]: global upper bound Phi <= -(1/2) log(1 - 2 f2 zeta^2) (range as the card states, extended to pi sqrt 6 via index zero); c3 <= 0 as a limsup; no positive log^-2 term.
- `group-index-zero-large-s` [proved]: Fredholm index 0 of P_+ e^{sK} P_+ for every real s ([P_-,K] Hilbert-Schmidt, form sense on a core); blocks have equal nonzero singular values. `pushforward-blocks-equal-singular-values` [proved]: same, for fields satisfying condition (W) only.
- `phi-unconditional-linear-bound` [proved]: Phi(zeta) <= tau/(1-tau), tau = (r/2 pi) log(1+zeta) < 1; a linear upper bound on the exact Phi, no hypothesis on the remainder.
- `phi-monotone-in-zeta` [proved]: Phi and D nondecreasing in zeta (free chiral fermion).
- `tail-bound` [proved]: shape of the UV tail bound for the windowed fidelity; its explicit constants 0.173, 0.88 rest on numerical inputs (see Weak links).
- `hellinger-coefficient-h2` [proved]: h2 = r log 2/(6 pi^2) = 2 log 2 f2 along the compression curve, r complex chiral fermions.
Structure and tools
- `petz-zero-collar-channel` [proved]: zero-collar Petz map of the free fermion is a geometric compression. `c11-extension-implementer` [proved]: C^{1,1} extension implementable on Fock space.
- `quasi-free-fidelity-formula` [proved]: exact root fidelity of two gauge-invariant quasi-free CAR states, finite-dimensional one-particle space. `w-hat-mellin-formula` [proved]: Mellin transform of the <TT> kernel and its KMS relation. `stress-tensor-normalisation` [proved]: <TT> = (c/8 pi^2)(x-y-i0)^-4.
- `two-chirality-law` [proved]: massless Dirac fermion, -log F^(lambda) = Phi(z(1+e^{-pi lambda})) + Phi(z(1+e^{pi lambda})), even in lambda.
- `longo-xu-cmi` [proved]: I(A:C|B) = (r/6) log(1+z) for adjacent intervals, free fermion net A_r, finite-index subnets and the Longo-Xu extensions, under strong additivity.
- `cmi-markov-defect-interpretation` [proved] (finite dimensions: CMI as the data-processing defect), `bures-three-faces` [proved] (type III, Im<Omega,a> = 0), `second-variation-lemma` [proved] (fidelity half, under vector hypothesis (V)).
- `km-exact-identity` [proved]: D(omega||omega_s) = ||h(Delta)^{1/2}(u_s - 1)Omega||^2 on unitary orbits for bounded generators, and affiliated generators with Omega in D(A); D = (s^2/2) g_KM + o(s^2) under (U_eps).
- Lessons `cross-ratio-conventions` [verified], `fidelity-formula-correction` [verified], `note5-numerics-verified` [verified].

## Numerical only
- `certified-numerics` [numerical]: ball-arithmetic enclosure of the compressed vacuum symbol (5.6e-18 per entry); Phi_W <= Phi^box <= 1.20 Phi_W a priori; 60-digit enclosures of the box value of width 0.71% (zeta = 1/120) to 1.01% (zeta = 8/15). Not certified: the 2-D defect-matrix quadrature and the box cutoff beyond kappa_max (see `dhat-quadrature-certification`).
- `large-zeta-values` [numerical]: Phi(1.07) = 4.410(20)e-3, Phi(2.13) = 1.0797(50)e-2, Phi(4.27) = 2.241(14)e-2, Phi(8.53) = 3.974(72)e-2, Phi(17.1) = 6.41(43)e-2; kappa_c -> infinity extrapolations above windowed lower bounds, uncertainties estimated not certified, computed with the uncertified double-precision D-hat quadrature; window exponent drifts 2.5 to 1.2.
- `phi-below-0085-zeta2-numerical` [numerical]: Phi(zeta) <= 0.0085 zeta^2 on (0, 1]; rigorous on (0, 0.8868] (via `rrr-bound-small-zeta`), numerical on [0.8868, 1] (rests on Phi(1.0667) = 4.41(2)e-3, upper side not certified).
- `tail-constants-numerical` [numerical]: A_1 <= 2.0 and A_3 <= 0.0374 (hence C_1 <= 0.051, C_2 <= 0.47); A_3 is a limit zeta -> 0, numerically about 0.0372.
- `boson-check` [numerical]: U(1) current net, c = 1: f2 = 0.00844(2) and s2 = 0.083(2) against 0.0084434 and 0.083333; s2 rests on the p = 1 tail law (free p gives 0.0810-0.0824, p = 2 gives 0.0782-0.0785). The card does not say "single method" or regulator-dependent in those words; the tail-law dependence is the stated caveat.
- `remainder-c3-c4-values` [heuristic]: c3 = -0.99 +- 0.01, c4 = +0.9(1) in Phi = f2 zeta^2 (1 + c3 zeta + c4 zeta^2 + ...); scripts not in the repository, so not re-runnable; existence of the expansion not proved; lower side conditional on a measured cutoff-uniform cubic constant.

## Refuted or corrected
No `superseded` card lies in my four areas (the one project-wide, `strategy-note-6` [superseded], is not mine).
- `phi-derivative-nondecreasing` [refuted] (review passed 2026-11-19): "Phi' nondecreasing on (0, infinity)" (prop:chirality step <1>8) is false. Reason on the card: the FHSW bound gives Phi(zeta) <= (r/6) log(1 + zeta/2) (upper bound on the exact Phi), which contradicts convexity; numerically Phi/zeta decreases at zeta = 4.27, 8.53, 17.1 (`large-zeta-values` [numerical]). Consequence: the minimum at lambda = 0 in `two-chirality-minimum-at-lambda-zero` [conjectural] has no proof.
- `km-gauge-lemma-refuted` [refuted] (2026-09-14): restricting to A(K) gives inf = (11+5 sqrt5) c/12 = 11.09 c/6, not c/6; Kosaki and Petz-Donald expressions are suprema (lower bounds only); Note 7's c/6 is an analytic continuation of a divergent integral.
- Corrections since 2026-11-19 (cards updated that day, all review passed): `thm-b-universality` [refereed]: (H1) restated in the (C7) form, locality clause for non-smooth maps removed, lem:ext restricted to class E_inf; Theorem B's statement and proof unchanged. `moebius-reduction-general-nets` [proved] (new card): Statement now carries both hypotheses ||f||_{3/2} and ||g_* f||_{3/2} finite. `implementer-hypotheses` [refereed]: statement adds that extension independence holds for class E, s >= 0 only. `conj-s2` [conjectural]: bracket is for the REVERSED relative entropy and conditional at both ends; until 2026-09-24 the card called it proved.
- Earlier correction: `fidelity-formula-correction` [verified]: the Delta^(1/2) fidelity formula computed the Wigner-Yanase overlap, not the Uhlmann root fidelity; replaced.
- `group-index-zero-large-s` [proved] (created 2026-11-19) closes the earlier gap for s with |s| ||[P_-,K]||_2 >= 1 in `rate-of-remainder` [proved].

## Open and conjectural
- `longo-xu-cmi-general-c` [conjectural]: for every rational conformal net of central charge c, I(A:C|B) = (c/6) log(1+z) for adjacent intervals; proved only for A_r, its finite-index subnets and Longo-Xu extensions (`longo-xu-cmi`); the project does not use the general claim. Next: prove it beyond the free-fermion class (e.g. finite-index extension of a Virasoro net) or find a counterexample.
- `dhat-quadrature-certification` [open]: the 2-D defect-matrix quadrature and the box cutoff at kappa_max are uncertified; a cancellation finding moves the (120, 45) line value of f2 from 0.0084112 to 0.0084111. Next: (1) replace the beta_I evaluation in numerics/defect_matrix.py by the cancellation-free form of numerics/networks/corner_kernel.py box_corner and rerun (120, 45) (user decision pending since 2026-10-05); (2) interval-arithmetic 2-D quadrature plus a rigorous bound beyond kappa_max.
- `two-chirality-law-general-cft` [conjectural]: for a 2D CFT with c = c-bar, -log F^(lambda) = Phi_c(z(1+e^{-pi lambda})) + Phi_c-bar(z(1+e^{pi lambda})); rests on an unproved chiral factorisation and on a per-chirality Phi_c defined only for the free fermion. Next: prove the factorisation for A_chiral x A-bar_chiral nets (decide the non-tensor case) and the zero-collar collapse for a general chiral net.
- `two-chirality-minimum-at-lambda-zero` [conjectural]: massless Dirac fermion, g(lambda) >= g(0) = 2 Phi(2z) for all real lambda and all z > 0; known: g even, and g(lambda) > g(0) for each fixed lambda != 0 at small z (via Theorem A, not uniform in lambda). Next: prove zeta Phi'(zeta) nondecreasing on (0, infinity), or bound g(lambda) - g(0) from below with certified Phi on a grid plus monotonicity.
- `const-gkm-general-nets` [conjectural]: g_KM = c/6 for the compression direction of a general diffeomorphism-covariant net; only the formal analytically continued value exists. Next: decide gauge independence and equality to c/6 (gauge lemma modulo the commutant orbit) or give a counterexample.
- `conj-s2` [conjectural]: s2 = c/12 for D(omega||omega_s); the bracket 0.034 c <= liminf s^-2 D(omega_s||omega) <= limsup <= 0.924 c is for the REVERSED relative entropy and conditional at both ends (hypothesis (V), Gap RK1; Araki expansion, Gap RK2). Next: renormalised/collar route for a gauge lemma modulo the commutant orbit; until then paper 2 states s2 = c/12 as a conjecture with the bracket.
- `remainder-c3-c4-values` [heuristic]: see Numerical only. Next: store the c3/c4 fit scripts in the repository, re-run against eq:c3 and sec:c3eval, then raise the status to numerical.

## Weak links and risks
- `thm-b-universality` [refereed] assumes `implementer-hypotheses` [refereed]; the (H1) extension independence is proved for class E and s >= 0 only, and the statement is in the half-line chart; finite configurations come through `moebius-reduction-general-nets` [proved], which needs ||g_* f||_{3/2} finite as a separate hypothesis and depends on `thm-b-universality`.
- `thm-a-quadratic-law` [refereed] is for the free chiral fermion only; its card carries a dependency finding (Note 5 Lemma 1.1 assumes bounded g(I)), handled by `mobius-reduction-cross-ratio` as added 2026-09-23.
- `tail-bound` [proved]: shape proved, but explicit constants 0.173, 0.88 rest on `tail-constants-numerical` [numerical] and `phi-below-0085-zeta2-numerical` [numerical]; its `depends` names both.
- `certified-numerics` [numerical] and `large-zeta-values` [numerical] use the uncertified D-hat quadrature (`dhat-quadrature-certification` [open]); large-zeta uncertainties are estimated, not certified.
- `phi-below-0085-zeta2-numerical` [numerical]: range [0.8868, 1] rests on Phi(1.0667) = 4.41(2)e-3, upper side not certified.
- `remainder-c3-c4-values` [heuristic]: scripts absent from the repository; not re-runnable.
- `two-chirality-law-general-cft` [conjectural] and `two-chirality-minimum-at-lambda-zero` [conjectural]: Paper statements of the minimum hold only at leading order (card says Note 5 and paper 1 were corrected on 2026-09-24).
- `const-gkm-general-nets` [conjectural] and `conj-s2` [conjectural]: the Kubo-Mori coefficient c/6 and s2 = c/12 are unproved for general nets; numerics (fermion 0.0837(5), boson `boson-check` [numerical] 0.083(2)) support, but `boson-check` s2 depends on a p = 1 tail law.
- `km-exact-identity` [proved]: the second variation for generators not affiliated with the interval algebra is open (Gap QK2, named on `const-gkm-general-nets`).

## Suggested priorities
1. `dhat-quadrature-certification` [open]: switch to the cancellation-free beta_I and rerun (120, 45); then interval-arithmetic quadrature (removes the uncertified step under `certified-numerics`, `large-zeta-values`).
2. `two-chirality-minimum-at-lambda-zero` [conjectural]: prove zeta Phi'(zeta) nondecreasing, or certified grid bound on g(lambda) - g(0).
3. `conj-s2` [conjectural] with `const-gkm-general-nets` [conjectural]: renormalised/collar gauge lemma modulo the commutant orbit.
4. `remainder-c3-c4-values` [heuristic]: store the c3/c4 scripts and re-run, then raise to numerical.
5. `longo-xu-cmi-general-c` [conjectural]: prove beyond the free-fermion class or find a counterexample.
