# P0 notes (architect) — not for the manuscript

## Decisions
- Scope (a)-(f) of the brief kept in full; nothing of the brief's list dropped. Dropped/demoted material outside
  the list: PLAN.md Sec. 6. Page budget 50 pp (intro 5, prelim 8, fermion 12, universality 9, networks 8,
  optimality 6, outlook 3, refs 2); estimates only, nothing written yet.
- thm:exact-upper rests on card `compression-not-optimal-exact-fidelity`, whose STATUS is numerical; the
  inventory uses only the part the card labels "PROVED (no numerical input)" (EF thm:main), together with
  `uhlmann-upper-half-proved` [proved] and `kkt-certificate` [proved]. Needs orchestrator confirmation.
- A1's open question on 0.0143: it is numerical. RS/sdp_dual_certificate.tex l. 839: "theta >= ||E_D u E_D||_2^2/||u||_2^2
  (>0 numerically: 0.0143)"; l. 860, 910; RS/exact_fidelity_upper_half.tex l. 839 "numerically >= 0.0143". So
  theta_fr > 0 is numerical, the card title is right; rem:theta-numerics says so.
- Stale card text: `petz-not-optimal` still calls `group-index-zero-large-s` conjectural; the plan uses the proved
  range zeta < pi sqrt 6 via `rate-of-remainder` [proved] (Correction C3 settled by RS/index_zero.tex).
- thm:global-bound and cor:cubic for r = 1 only: the cards are per component; the passage to r components needs
  factorisation of the fidelity over a GRADED tensor product, which no card states.
- Theorem B is two-sided in s for a fixed extension (RS/universality_theorem_B.tex thm:B; implementation thm:main
  for real s); extension independence only for s >= 0 (lem:ext-indep).
- Def. of nets: [CDIT, p. 22] states that Reeh-Schlieder (6) and Haag duality (7) follow from axioms (1)-(5)
  (citing GF93, FJ96, not in refs/). So (RS), (HD) need not be assumed; Bisognano-Wichmann from [BGL, Thm 2.3,
  d = 1 case in the proof of Lemma 2.1]. W1 must check that BGL's "pre-cosheaf on S^1" setting matches def:net.
- Notation renamings forced by guideline Sec. 3 (collisions in the sources): lengths a, b, c -> l_A, l_B, l_C
  (c is the central charge, a(f) the CAR operator); L -> l_BC (L_n Virasoro); f_2 -> Phi_2 (f is a vector
  field); g in PSL(2,R) -> mu (g_B, g_KM, g_Q metrics); region D -> BC (D defect); relative entropy D -> S;
  J_s -> I_s (J modular conjugation); recovery maps beta -> alpha (beta_I modular velocity); xi coordinate -> y
  (xi vectors); network corner masses kappa -> m (kappa modular mode); corner kernel Ghat(Delta) -> Lambda(y)
  (Delta modular operator); Schwarzian S(Phi) -> {gamma, x}; Klein twist Z -> Upsilon (Z channel data);
  Note-1 eta and VWZ eta not used as symbols (conversion formulas only).
- Hardy convention: paper1's (P_+ = 1_{(-inf,0)}(p), kernel (2 pi i)^{-1}(x-y-i0)^{-1}), consistent with
  <TT> ~ (x-y-i0)^{-4}. Paper2 uses the opposite labelling Pi_+ = 1_{(0,inf)}(p); RS/uhlmann_upper_bound.tex uses
  P_+ = 1_{k>0} after x -> -x. Conversions in PLAN 4.3; HS norms agree by index zero.
- abstract.tex created as instructed in the spawn message (it is not in P0's row of the brief, Sec. 1).
- Test builds: build_W1 ... build_W6 were created for a compile test of the drivers and deleted again.

## Doubts about sources
- [FHSW, Sec. 4.2, eq. (167), p. 31]: RS/check_note4.tex thm:fhsw167 (l. 485) finds two sign errors (the hsm
  inequality direction and (167) itself). The plan tells W2 to prove the identification of the rotated Petz map
  in our conventions and to cite FHSW only for the definition (eq. (16), (25)) and Thm 1. Whether the manuscript
  should mention the discrepancy is an editorial decision (a neutral remark is allowed by guideline 6.2).
- [Araki76] p. 809: the text layer of eq. (1.2) is garbled; the order convention S(phi/psi) vs our S(psi||phi) must
  be read off the page image by W1.
- Free fermion and Theorem B's value step: the fermion is a graded net (twisted duality [BJL], Haag duality fails).
  paper2 rem:graded cites "Foit" for twisted duality (not in refs/) and assumes (BW) for the fermion. W3 must find
  the (BW) input for the fermion in an obtained source or in a proof (e.g. via the one-particle modular structure);
  if not, it is a gap in the value step of Theorem B.
- Card `all-channel-equals-quasi-free`: its Statement ("up to the remainder control") is vaguer than OA thm:main;
  the plan states OA thm:main items (1) and (3) precisely and item (2) only with its family hypotheses.
- Card `network-global-bound-coincident`: range condition s zeta_max < pi sqrt 3 dates from before the index-zero
  proof; it may be removable but the plan keeps it (no card says otherwise).
- Card `petz-zero-collar-channel` gives the implementer in the half-line chart only (c11-extension-implementer);
  the finite-configuration statement of lem:implementer must go through lem:moebius-ff.

## Verification limits
- NOT OBTAINED: Reed-Simon I (Stone's theorem; Thm VIII.21, VIII.25(a), VIII.31 Trotter) used by
  RS/implementation_C11.tex for (H1) and by the extension-independence lemma. This touches headline item (c).
- MSC 2020 codes in main.tex (81T40; 46L60, 81T05, 81P45) are not read from a source: no MSC 2020 list is in
  refs/. To be confirmed by the user.
- Journal data omitted where the PDF (arXiv version) does not show it and refs/REFERENCES.md gives only an
  abbreviation: CDIT, CW, FH, AU, JP, JRSWW, CH pages. BGL, LX, FHSW, FR, VWZ, BJL: volume/year from
  refs/REFERENCES.md, pages omitted where not given there.
- Printed page numbers of PS, Sion, Wiesbrock were inferred from running heads in the text layer.
- I re-verified statements against cards and theorem headers, not the proofs: every proof is to be re-verified
  by its author seat (brief Sec. 4).
