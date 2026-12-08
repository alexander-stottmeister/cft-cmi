# A1 audit of the status digests S1-S4 (REF-STATUS-1207, 2026-12-07)

Method: every `id [status]` and every research sentence of S1-S4 compared with
`/Users/alex/Documents/claude-team/kb/bin/kb -p cft_cmi show <id>` as rendered on 2026-12-07. No KB writes.

## Findings (failures first)
- [OVERCLAIM] S2_optimality.md:13 — petz-not-optimal — digest gives the upper bound Phi(zeta) <= -(1/2) log(1 - 2 f2 zeta^2) as proved on all of 2 f2 zeta^2 < 1; the card says it is settled only for zeta < pi sqrt(3) = 5.44 and that pi sqrt(3) <= zeta < pi sqrt(6) "rests on the conjectural card group-index-zero-large-s". The card is stale (that card is [proved] since 2026-11-19; rate-of-remainder [proved] gives the range for PA's field), but the digest does not match the card it cites.
- [OVERCLAIM] S2_optimality.md:21 — kkt-noise-sign-criterion — "orbit carries the all-channel second-order optimum iff (a) ... and (e)" drops the card's `assumes: tangent-h1, tangent-h2, tangent-h3`: per the card, (a)+(e) give T = (1-theta) g_Q(ddelta); E^(2) = (1-theta) f2 z^2 (1+o(1)) holds under H1 and H2; the reduction of (e) to two directions is H3.
- [OVERCLAIM] S2_optimality.md:26 — mobius-reduction-cross-ratio — model dropped: the card is for the chiral free fermion; for general nets only fidelity is reduced (moebius-reduction-general-nets: "Not covered: ... relative entropy").
- [OVERCLAIM] S3_lattice_thermal_networks.md:59 — vwz-protocol-ordering — "The VWZ ratio 1:2:4 and every lattice statement of the ordering rest on (U1)": the card says only the limit Phi(2)/Phi(1) -> 2 needs (U1); 1:4 is exact (Theorem A twice), middle-out-worst is proved for the second-order coefficients, and the lattice statements are numerical (lattice-vwz-protocol-ratios) and do not rest on (U1).
- [OVERCLAIM] S1_core_theorems.md:20 — rate-of-remainder — range and hypothesis left out ("range as the card states"): the card gives Phi <= -(1/2) log(1 - 2 f2 zeta^2) for zeta < (2 f2)^{-1/2} = pi sqrt(6) = 7.70 for PA's field; for a general admissible chi beyond (4 f2^chi)^{-1/2} only under condition (W) (pushforward-blocks-equal-singular-values).
- [MISMATCH] S1_core_theorems.md:47 — thm-b-universality — "Theorem B's statement and proof unchanged": the card's Statement was rewritten on 2026-11-19 (events 14:14, 14:16, 14:29: (H1) in the (C7) form, locality clause removed, half-line chart named). REF-RP-1 says Theorem B and its proof are "unaffected", which is a content claim, not "statement unchanged". Review: failed twice (REF-RP-1, REF-RR-A), then passed (REF-RR-C).
- [MISMATCH] S1_core_theorems.md:49 — group-index-zero-large-s — "(created 2026-11-19)": the card was created 2026-09-24 as [conjectural] (AUTH-DOCFIX) and raised to [proved] 2026-11-19 (rigor/index_zero.tex).
- [MISMATCH] S1_core_theorems.md:44 — "the one project-wide [superseded], strategy-note-6": the project has two superseded cards, strategy-note-6 and note3-collar-removal-programme (`kb q --status superseded`).
- [MISMATCH] S3_lattice_thermal_networks.md:61 — rg-c-function — "list a script but no saved-output token in evidence": rg-c-function's evidence holds `num:numerics/lattice/petz_thermal_rg.out`. The sentence is true for thermal-shielding only.
- [MISMATCH] S4_papers_infrastructure.md:49 — kb deps --check — "3 on kkt-noise-criterion-numerics, 5 on tangent-sdp-noise-directions ... one more ... counted among the 8" gives 9. The output today: 3 on kkt-noise-criterion-numerics (H1, H2 via kkt-noise-sign-criterion; H1 via tangent-problem-exact-parametrisation; no H3), 4 on tangent-sdp-noise-directions, 1 on sequential-recovery-angle-form-under-u = 8.
- [NUMBER] S2_optimality.md:39 — e2-optimised-uhlmann — "UB_c = (1/2) s^2|u|^2 to 1e-8": the card's values are 1.00000000, 0.99999999, 1.00000000, 0.99999998 at L = 128, 192, 256, 384, a deviation up to 2e-8.

Card-level discrepancies found (not digest failures; NEEDS ORCHESTRATOR, no KB write made here):
- petz-not-optimal, uhlmann-upper-half-proved and network-global-bound-coincident still call group-index-zero-large-s "conjectural" / "open" in their Statements; it is [proved] since 2026-11-19 (review passed REF-RR-C).
- paper1-status / paper2-status say 30 pp / 26 pp "(paper*/main.log, 2026-11-19)"; on disk paper1/main.log and paper2/main.log are dated 24 Sep and say "Output written on main.pdf (29 pages" and "(25 pages"; 0 lines match `^!` or `(Reference|Citation).*undefined` in either. The cards' page counts cannot be checked against the files they name (S4:6, S4:45 report this correctly).
- paper1-status says theta = 0.384 +- 0.003 comes "from two independent discretisations agreeing to 3e-4"; theta-value labels the same number "single method".
- compression-not-optimal-exact-fidelity: Remark 7.4(ii) "G = R_a gives theta_fr >= 0.0143" sits next to the title "theta_fr > 0 rests on the numerical E_D u E_D != 0". The card does not say whether 0.0143 is analytic or numerical. If it is analytic, theta_fr > 0 is proved and the title understates it. If it is numerical, the card has to say so.

## Checklist 1: status mismatches
- [OK] all files — 276 `id` [status] pairs extracted by regex from S1-S4 and compared with `kb -p cft_cmi q` (144 cards): 0 mismatches. Every backticked id in S1-S4 is an existing card. Grouped statuses (S2:69, S3:61, S4:20) checked by hand: all agree.
- [OK] counts: S2 "37 claim cards" = 38 in area optimality minus the area card; S3 "35 claim cards" = 36 minus the area card (phase6-plan [active] included); S4 "7 papers cards, 15 infrastructure cards" agrees.
- [OK] `kb -p cft_cmi lint` today: 0 issues, 0 awaiting review, 22 dependency/locator warnings.

## Checklist 2: overclaims
The five OVERCLAIM lines are listed under Findings. Author caveats tested first:
- [OK] S1:23, 25, 27, 28 — phi-monotone-in-zeta, hellinger-coefficient-h2, petz-zero-collar-channel, c11-extension-implementer, quasi-free-fidelity-formula, w-hat-mellin-formula: the Statements say what S1 wrote, which S1 had taken from the titles. Notes: h2 is an upper-functional constant (the card says it is not the coefficient of Phi), which S1 does not say but does not contradict; c11's (E1)-(E4) hold for s >= 0 only, and S1 does not claim more.
- [OK, qualified] S1:49 — "group-index-zero-large-s closes the earlier gap for |s| ||[P_-,K]||_2 >= 1": true for item (1) of rate-of-remainder and for the f2-bound with PA's field; for a general admissible chi it holds only under condition (W) (pushforward-blocks-equal-singular-values). The creation date is wrong (see Findings).
- [OK] S2:38-43 — e2-*, optimal-channel-structure: these Statements were read in full; except for the 1e-8 (NUMBER) they agree.
- [OK] S3:22, 45, 65 — sequential-recovery-angle-form-under-u: the card says "Since (U) is false, this proof establishes nothing; ... so that the knowledge base shows it as vacuous", and `kb deps --check` warns "vacuous as stated". S3 is right.
- [OK] S4:6, 45 — page counts: confirmed from the files (see the card-level list under Findings).
- [OK] the other Established lines of S1-S4 keep the model, the hypotheses and the ranges of their cards (S1:12-17, 19, 21-22, 24, 29-33; S2:14-20, 22-25; S3:11-21; S4:12-21).

## Checklist 3: direction ledger
Format: digest line: quantity; model; direction on the card. Then whether the digest keeps all three.
- S1:12 thm-a: exact -log F, limit Phi/zeta^2; free chiral fermion, zero-collar compression; equality (lower bound by SLD/data processing, upper bound by Uhlmann). Kept.
- S1:13 thm-b: exact -log F to second order; diffeomorphism-covariant nets, half-line chart, (H1)-(H3); equality at O(s^2). Kept.
- S1:19-22, 38 rrr, rate-of-remainder, phi-unconditional-linear-bound, phi-below-0085: exact Phi; free fermion, single chirality; upper bounds. Kept. The range on S1:20 is left vague (Findings).
- S1:37 large-zeta: extrapolations above the windowed lower bounds; uncertainties estimated, not certified. Kept.
- S1:45 phi-derivative-nondecreasing: Phi <= (r/6) log(1+zeta/2) is an upper bound on exact Phi. Kept.
- S1:57 conj-s2: bracket on the REVERSED relative entropy D(omega_s||omega), conditional at both ends; not a bound on s2. Kept.
- S2:9, 13 petz-not-optimal: leading coefficients f2 against 4 f2, both equalities for exact -log F (Theorem A), per chirality. Kept. The range of the side upper bound is overclaimed (Findings).
- S2:6, 31 compression-not-second-order-minimiser: the second-order functional g_Q, quasi-free channels; upper bound on min_F g_Q, theta numerical and extrapolated with no proved direction. Kept ("UPPER bound", "numerical, not proved").
- S2:7, 32, 67-68 compression-not-optimal-exact-fidelity: exact E_rec; per chirality, isometric quasi-free channels; proved upper bound (1 - theta_fr) f2 z^2 (1+o(1)), theta_fr > 0 numerical, lower side conditional. Kept.
- S2:8, 34 all-channel-optimum-value: the second-order value E^(2); quasi-free channels; equality, numerical and conditional on H1-H3. Kept.
- S2:16 all-channel-equals-quasi-free: dual value; all channels; lower bound up to remainder control. Kept.
- S2:38 e2-exact: UH is an upper bound on -log F, NS-circle model only. Kept.
- S2:30 theta-value: an extrapolation, "NOT a bound". Kept. S2:49 and S4:24: S10's 0.300 has "no proved direction". Kept.
- S3:18 network-global-bound-coincident: upper bound with the coincident-corner constant, free fermion, two range conditions. Kept.
- S3:19 network-upper-uniform-two-corners: upper bound uniform in the separation, M = 2; 1 <= liminf <= limsup <= 2 as a/b -> 0. Kept.
- S3:20 corner-separation-constraint: e^{Delta_k} >= 2/eps, sharp, all-weak L->R Petz chains. Kept.
- S3:31 rg-c-function: c_M >= c_E at the computed points, numerical. Kept.
- S3:36 lattice-vwz-bounds: -log F/b <= 0.20 (finest), <= 0.22 (all), consistency checks. Kept.

## Checklist 4: omissions
- [OK] `kb q --status open` (5), `conjectural` (9), `refuted` (3), `heuristic` (1), `superseded` (2): every card appears in at least one digest. open: dhat (S1), theta-modular-wiener-hopf (S2), network-remainder-uniformity, multi-interval-networks, sectors-o11 (S3). conjectural: longo-xu-cmi-general-c, const-gkm-general-nets, conj-s2, two-chirality-law-general-cft, two-chirality-minimum-at-lambda-zero (S1); tangent-h1/h2/h3 (S2); vwz-protocol-ordering (S3). refuted: phi-derivative-nondecreasing, km-gauge-lemma-refuted (S1), hypothesis-u-natural-cone-fidelity (S3). heuristic: remainder-c3-c4-values (S1). No omission.

## Checklist 5: numbers
Compared digit by digit with the card Statement or title:
- [OK] S1: f2 = c/(12 pi^2); g_B = 2c/(3 pi^2); pi sqrt(3), pi sqrt(6); 5.6e-18, 1.20, 0.71%, 1.01%; the five large-zeta values; 0.0085, 0.8868, 4.41(2)e-3; A_1 2.0, A_3 0.0374, C_1 0.051, C_2 0.47, 0.0372; boson 0.00844(2), 0.083(2), 0.0810-0.0824, 0.0782-0.0785; c3 -0.99 +- 0.01, c4 +0.9(1); 0.0084112 -> 0.0084111; (11+5 sqrt5) c/12 = 11.09 c/6; 0.034 c, 0.924 c; 0.0837(5); 0.173, 0.88.
- [OK] S2: 0.384 +- 0.003, 0.616 +- 0.003, 0.3835-0.3847, tolerance 1e-4; 0.3789; 0.0143; +10.3 ... +37.2 at h = 0.24 ... 0.03; -4.1e-3 ... -3.7e-4, h^1.15; 1.1e-7 at L = 64; 2.4e22; 8.41, 7.13; the e2 ratios 0.70885/0.71125/0.71057/0.70764 against 0.70890/0.71120/0.71051/0.70767; -6.5e-60, -2.5e-56, +6.7e-72; 3.6e-17, 1.8e-17, 1.8e-17; 0.5524, 0.3779, 0.2894; 0.95-1.00; 2.95x, 4.3x.
- [NUMBER] S2:39: "to 1e-8" (Findings).
- [OK] S3: 1.986, 1.912, 1.635, 1.151; a = 0.15, 0.14, 0.14; 0.09, 0.10-0.17; 2 pi, pi, -pi^2 L_A L_C/(36 beta^2); 1.196 ... 0.972 at R = 6 ... 40; 1.5-2.1, 4-18%, 0.49-1.04; 0.7%, 2.2-2.5 (the card's R21 values run 2.2118-2.455), 26 rows; 0.3%; 0.1%, 1.4%, 0.45%, factor 2 (2.005); 0.20, 0.22, 0, 0.0044, 0.0186, 0.0423, 0.0739; 1.6e-4 at nine points; 0.61 ... 1.07; kappa_max 75-120; the M_2 example 1/2 against 0.7071.
- [OK] S4: 30/26 pp (card) against 29/25 (logs); 140 errata, 230 entries; 24 failing runs; 17 slides, 47 pictures; 8 + 14 = 22 warnings (the per-card split is a MISMATCH, Findings).

## Checklist 6: headline claims side by side
1. Theorem A. Digest S1:12: "for the zero-collar geometric compression of the free chiral fermion, lim_{zeta->0} Phi/zeta^2 = c/(12 pi^2) = f2 = g_B/8, Phi = -log F; lower bound by SLD/data processing, upper bound by Uhlmann with a Bogoliubov extension". Card thm-a-quadratic-law [refereed, passed 2026-09-23 REF-DEP-CFT-B8]: "For the zero-collar geometric compression of the free chiral fermion, Phi(zeta) := -log F(omega, omega^beta) satisfies lim_{zeta->0} Phi/zeta^2 = c/(12 pi^2) = f2 = g_B/8. Lower bound: Legendre form of the SLD metric plus data processing. Upper bound: Uhlmann with a Bogoliubov extension ...". STANDS.
2. Theorem B. Digest S1:13: "f2 = c/(12 pi^2) for every diffeomorphism-covariant net on S^1 (separable, CDIT axioms, BW, Haag duality, Reeh-Schlieder), assuming (H1)-(H3) of implementer-hypotheses, in the half-line chart". Card thm-b-universality [refereed, assumes implementer-hypotheses, passed 2026-11-19 REF-RR-C]: "For every diffeomorphism-covariant net on S^1 (separable, CDIT axioms, Bisognano-Wichmann, Haag duality, Reeh-Schlieder) with (H1) ... (C7) form ..., (H2) ..., (H3) ...: -log F = (s^2/8) g_B + o(s^2) in the half-line chart A = (-inf, 0), where zeta = s, with g_B = ... = 2c/(3 pi^2)". STANDS (f2 = g_B/8 = c/(12 pi^2)). Finite configurations: moebius-reduction-general-nets [proved], s -> 0+ and class E(a,L); S1:15, 61 say so.
3. Optimality verdict. Digest S2:7: "Exact fidelity: E_rec <= (1-theta_fr) f2 z^2 (1+o(1)) is proved, but theta_fr > 0 rests on a numerical input, so non-optimality of the compression in exact fidelity is compression-not-optimal-exact-fidelity [numerical]"; S2:8: "The exact value of the all-channel optimum (kappa_opt = 1 - theta) is NOT settled". Card compression-not-optimal-exact-fidelity [numerical, passed 2026-11-19 REF-RR-B]: "PROVED (no numerical input): per chirality E_rec <= (1 - theta_fr) f2 z^2 (1+o(1)) (Thm 7.3) ... NUMERICAL: theta_fr ~ 0.384 +- 0.003 (extrapolated estimate, not a bound ...), hence kappa_opt <= 0.616 +- 0.003 < 1, i.e. the zero-collar compression is beaten in EXACT fidelity"; next: "Do not record kappa_opt = 1 - theta as settled." STANDS. (The 0.0143 tension is listed under Findings, card level.)

## Corrected wording
- S2:13: "... UPPER bound Phi(zeta) <= -(1/2) log(1 - 2 f2 zeta^2), which the card settles for zeta < pi sqrt(3) and on pi sqrt(3) <= zeta < pi sqrt(6) attributes to group-index-zero-large-s, called conjectural there (that card is proved since 2026-11-19: stale wording on petz-not-optimal)."
- S2:21: "`kkt-noise-sign-criterion` [proved], assuming H1, H2, H3 (card field assumes): if (a) and (e) hold, the tangent value is (1-theta) g_Q(ddelta); under H1 and H2 this is E^(2) = (1-theta) f2 z^2 (1+o(1)); (e) reduces to two model directions only under H3."
- S2:26: "`mobius-reduction-cross-ratio` [proved]: for the chiral free fermion, fidelity and relative entropy depend on (a,L,s) only through zeta = a s/(a+L)."
- S3:59: "The limit Phi(2)/Phi(1) -> 2 (the middle entry of 1:2:4) rests on (U1) of `network-remainder-uniformity` [open]; 1:4 is exact and middle-out-worst is proved (`vwz-protocol-ordering` [conjectural]); the lattice ratios are numerical."
- S1:20: "`rate-of-remainder` [proved]: free chiral fermion, PA's field: Phi(zeta) <= -(1/2) log(1 - 2 f2 zeta^2) for 0 <= zeta < pi sqrt(6) = 7.70 (beyond pi sqrt(3) via index zero, group-index-zero-large-s); for a general admissible chi beyond (4 f2^chi)^{-1/2} only under condition (W); limsup (Phi - f2 zeta^2)/zeta^3 <= 0; no positive log^-2 term."
- S1:47: "`thm-b-universality` [refereed]: the Statement was rewritten on 2026-11-19 ((H1) in the (C7) form, locality clause removed, half-line chart named); REF-RP-1 found Theorem B and its proof unaffected; review failed twice (REF-RP-1, REF-RR-A), then passed (REF-RR-C)."
- S1:49: "`group-index-zero-large-s` (created 2026-09-24 as conjectural, proved 2026-11-19 in rigor/index_zero.tex) closes the gap for |s| ||[P_-,K]||_2 >= 1 in item (1) of `rate-of-remainder` and, for PA's field, in its f2-bound; for a general admissible chi condition (W) is needed."
- S1:44: "No `superseded` card lies in my four areas (the project's two, `strategy-note-6` and `note3-collar-removal-programme` [superseded], are in area papers)."
- S3:61: "`thermal-shielding` lists a script but no saved-output token in its evidence; `rg-c-function` lists `numerics/lattice/petz_thermal_rg.out`."
- S4:49: "8 dependency warnings: 3 on `kkt-noise-criterion-numerics` (H1, H2), 4 on `tangent-sdp-noise-directions` (H1, H2, H3), 1 on `sequential-recovery-angle-form-under-u` (assumes the refuted (U), vacuous)."
- S2:39: "UB_c/((1/2) s^2 |u|^2) = 1.00000000, 0.99999999, 1.00000000, 0.99999998 (L = 128 ... 384), i.e. within 2e-8."

## Counts
Digest lines that state a research fact with a card id: S1 57, S2 65, S3 58, S4 40, total 220 (276 id-status pairs). Failures: 11 lines (5 OVERCLAIM, 5 MISMATCH, 1 NUMBER). Standing: 209 of 220. Card-level discrepancies for the orchestrator: 4 (three stale "conjectural" references to group-index-zero-large-s, page counts against logs, theta "single method" against "two independent discretisations", the unexplained 0.0143 lower bound). No KB write, no git, no recomputation made by A1.
