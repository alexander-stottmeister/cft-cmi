# cft_cmi — status overview, council of 2026-12-07

Sources: the digests `S1_core_theorems.md`, `S2_optimality.md`, `S3_lattice_thermal_networks.md`,
`S4_papers_infrastructure.md` and the audit `A1_audit.md` in this directory. Every statement names its card and
uses that card's status word; verify with `kb -p cft_cmi show <id>`. Where the audit corrected a digest, this file
uses the corrected wording. State of the base: 135 claims, 233 evidence cards; `kb -p cft_cmi lint`: 0 issues,
0 awaiting review, 22 dependency/locator warnings. Repositories: public `75eecc3`, private `beb15c8`, kb `c8157f2`.

## 1. Where the project stands
- The two headline theorems are `refereed`: Theorem A (`thm-a-quadratic-law`) and Theorem B (`thm-b-universality`,
  with its hypotheses on `implementer-hypotheses` [refereed]).
- The multi-interval network law is `proved` at fixed configuration, with the corner kernel in closed form
  (`network-law-free-fermion`, `corner-kernel-closed-form`).
- The optimality question has a one-sided answer: a proved upper bound, whose strictness rests on a numerical
  input (`compression-not-optimal-exact-fidelity` [numerical]). The value of the optimum is not settled.
- The Kubo-Mori half (s2 = c/12) is `conjectural` (`conj-s2`). Lattice, thermal, gapped and massive laws are
  `numerical` only.
- Both papers are refereed drafts that still cite internal documents (`paper1-status`, `paper2-status` [active]).

## 2. Established (proved or refereed)
- `thm-a-quadratic-law` [refereed]: free chiral fermion, zero-collar geometric compression:
  lim_{zeta->0} Phi/zeta^2 = c/(12 pi^2) = f2, Phi = -log F.
- `thm-b-universality` [refereed]: f2 = c/(12 pi^2) for every diffeomorphism-covariant net on S^1 (separable,
  CDIT axioms, Bisognano-Wichmann, Haag duality, Reeh-Schlieder), in the half-line chart. The card's Statement was
  rewritten on 2026-11-19 and passed review after two fails.
- `implementer-hypotheses` [refereed]: (H1)-(H3) hold for all diffeomorphism-covariant nets; extension independence
  for class E fields and s >= 0 only.
- `moebius-reduction-general-nets` [proved]: finite configuration (a, L, s) reduces to the half-line state at
  zeta = a s/(a+L), for class E(a,L) fields, with both 3/2-norm hypotheses.
- `const-gb-general-nets` [proved]: g_B = 2c/(3 pi^2) under Theorem B's standing hypotheses.
- Free-fermion bounds on the exact Phi: `rrr-bound-small-zeta` [proved] (Phi <= -1/2 log(1 - 2 f2 zeta^2) for
  0 <= zeta < pi sqrt 3); `rate-of-remainder` [proved] (range and condition (W) as on the card);
  `phi-unconditional-linear-bound` [proved]; `group-index-zero-large-s` [proved since 2026-11-19].
- `longo-xu-cmi` [proved]: I(A:C|B) = (r/6) log(1+z) for the free fermion net A_r, its finite-index subnets and
  the Longo-Xu extensions. `km-exact-identity` [proved]: exact relative-entropy identity on unitary orbits.
- Optimality: `petz-not-optimal` [proved] (free fermion, per chirality, zeta -> 0: ordinary Petz gives
  4 f2 z^2 (1+o(1)) against f2 z^2 (1+o(1)) for the compression); `uhlmann-upper-half-proved` [proved] (upper
  bound on the exact -log F for isometric quasi-free channels, index-zero extensions);
  `all-channel-equals-quasi-free`, `all-channels-symbol-feasible`, `quasi-free-sdp`, `kkt-certificate` [proved].
- Networks: `corner-calculus`, `corner-kernel-closed-form`, `network-law-free-fermion` (Phi_tot = s^2 c sum zeta_j
  zeta_k Ghat(y_j - y_k) + o(s^2), fixed configuration), `network-upper-uniform-two-corners` (M = 2, upper half
  only) [all proved]; `network-law-c-linear` [proved] for canonical-order products and L->R chains of geometric
  compressions only.

## 3. Numerical only
- `theta-value` [numerical]: theta = 0.384 +- 0.003, an extrapolation in h, single method, not a bound, no proved
  direction; every taper-free finite-mesh value is below 0.38.
- `compression-not-second-order-minimiser` [numerical]: min_F g_Q <= (0.616 +- 0.003) f2 z^2 (second-order
  functional, upper bound on the minimum).
- `compression-not-optimal-exact-fidelity` [numerical]: E_rec <= (1 - theta_fr) f2 z^2 (1+o(1)) is proved (exact
  fidelity, upper bound); theta_fr > 0 is numerical. The lower side is conditional on a test family.
- `all-channel-optimum-value` [numerical]: (0.616 +- 0.003) f2 z^2, conditional on H1, H2, H3 [all conjectural].
- `large-zeta-values`, `certified-numerics`, `phi-below-0085-zeta2-numerical`, `tail-constants-numerical`
  [numerical]: they use the uncertified D-hat quadrature. `boson-check` [numerical]: f2 = 0.00844(2), s2 = 0.083(2)
  for the U(1) current net; s2 rests on the p = 1 tail law. `remainder-c3-c4-values` [heuristic]: scripts not in
  the repository.
- Lattice and thermal: `two-branch-law-lattice`, `gap-law`, `thermal-shielding`, `rg-c-function`, and the five
  `lattice-*` network tests (single method) [all numerical].

## 4. Refuted and corrected
- `phi-derivative-nondecreasing` [refuted]: Phi' is not nondecreasing; the minimum at lambda = 0 lost its proof
  (`two-chirality-minimum-at-lambda-zero` [conjectural]).
- `km-gauge-lemma-refuted` [refuted]: restriction to A(K) gives (11 + 5 sqrt 5) c/12, not c/6.
- `hypothesis-u-natural-cone-fidelity` [refuted]: replaced by `sequential-recovery-bound-type-iii` [proved];
  `sequential-recovery-angle-form-under-u` [proved] is vacuous and counts as no result.
- 2026-11-27: S10's theta = 0.300 is taper-suppressed with no proved direction (`theta-value`,
  `compression-not-second-order-minimiser`).
- Superseded: `note3-collar-removal-programme`, `strategy-note-6`.

## 5. Open and conjectural
- [open] `dhat-quadrature-certification` (a user decision on step (1) is pending since 2026-10-05),
  `theta-modular-wiener-hopf`, `network-remainder-uniformity`, `multi-interval-networks`, `sectors-o11`.
- [conjectural] `conj-s2`, `const-gkm-general-nets`, `longo-xu-cmi-general-c`, `two-chirality-law-general-cft`,
  `two-chirality-minimum-at-lambda-zero`, `vwz-protocol-ordering` (only the limit Phi(2)/Phi(1) -> 2 needs the
  uniform lower bound (U1)), `tangent-h1-gq-differentiability`, `tangent-h2-minimiser-localisation`,
  `tangent-h3-cone-hypothesis`.

## 6. Weak links
- The exact-fidelity non-optimality verdict needs theta_fr > 0, which is numerical
  (`compression-not-optimal-exact-fidelity`).
- `kkt-noise-sign-criterion` [proved] is a criterion under H1-H3; its inputs (criterion (a), theta < 1) are numerical
  and (a) fails at every finite discretisation (`kkt-noise-criterion-numerics` [numerical]).
- The explicit tail constants 0.173 and 0.88 of `tail-bound` [proved in shape] rest on two numerical cards.
- Thermal, gapped and massive laws have no proof card and no `next` (`gap-law`, `thermal-shielding`, `rg-c-function`).
- `sectors-o11` [open] has no work behind it.

## 7. Papers and infrastructure
- `paper1-status` [active]: 30 pp on the card; `paper2-status` [active]: 26 pp on the card. The logs on disk
  (24 Sep) read 29 and 25 pp, with no error or undefined-reference line. Not recompiled in this council.
- Pending before submission: replace the internal bibitems in both papers; re-referee the rewritten optimality
  passages of paper 1; wording at `paper2/sec_intro.tex:21`; Note 5 Cor. 5.1 and S8 Q3 wording (`notes-errata`).
- `repo-split-public-private` [active], `presentation-decks` [active], `ci-green` [done] (five GitHub actions to bump).

## 8. Priorities the cards already name
1. `dhat-quadrature-certification`: cancellation-free beta_I, rerun (120, 45); then interval quadrature.
2. `network-remainder-uniformity`: prove (U1) for M = 2 (also settles the limit in `vwz-protocol-ordering`).
3. `exact-fidelity-optimality-open` / `kkt-noise-sign-criterion`: analytic proof of theta > 0 and theta < 1; then H3.
4. `conj-s2` with `const-gkm-general-nets`: gauge lemma modulo the commutant orbit.
5. `paper1-status`, `paper2-status`: citable references, then the re-referee of paper 1's optimality passages.

## 9. Audit result (`A1_audit.md`, Opus)
- 220 digest lines checked, 209 stand; all 276 card-id/status pairs match; no open, conjectural, refuted or
  heuristic card is missing. The 11 failures (5 overclaims, 5 mismatches, 1 digit) are corrected above;
  the digests themselves are unchanged.
- Card maintenance the audit found (not done; each is a KB write that re-opens review):
  `petz-not-optimal`, `uhlmann-upper-half-proved` and `network-global-bound-coincident` still call
  `group-index-zero-large-s` conjectural or open; `paper1-status` says "two independent discretisations" for theta
  while `theta-value` says "single method"; `compression-not-optimal-exact-fidelity` does not say whether
  theta_fr >= 0.0143 is analytic or numerical; the page counts of both paper cards do not match the logs on disk.
