# Delivery report — merged paper (`paper_main/`), council of 2026-12-07/08

Manuscript: `paper_main/main.tex` (+ `macros.tex`, `refs.tex`, `abstract.tex`, `sec_*.tex`), PDF `paper_main/main.pdf`.
Title: *Recovery of the vacuum across adjacent intervals in chiral conformal field theory: a universal quadratic law*.
`amsart`, 114 pages. Build `paper_main/build_final/main.log` (three runs, 2026-12-08): 0 errors, 0 undefined or
multiply defined references, 0 overfull boxes wider than 5pt. Card: `paper-main-status` [active].

## 1. How it was made
| Step | Seats (all Opus) | Result |
|---|---|---|
| Plan | P0 | outline, theorem inventory (about 75 labels), notation and citation tables (`paper_main/PLAN.md`) |
| Sections | W1–W5, W7, W6 | Sections 2–7, the fermion-net foundation, introduction and abstract |
| Integration | E1 | orientation and sign fixes, interfaces, notation, bibliography |
| Referees | R1–R5 | 122 verdict-table entries (recount by REF-KB-1208): 105 stand, 17 with repair, 0 fail |
| Repairs | W1–W5 | every referee item applied or answered (`W*_notes.md`, "Repair round") |
| Final edit, audit | F1, R6, R7, F2 | re-review of changed mathematics (two passes, 0 fail); whole-manuscript audit (8 must-fix items, applied) |
Reports: `R1_report.md` … `R7_report.md`; change logs: `E1_notes.md`, `F1_notes.md`, `F2_notes.md`; scripts and saved
outputs of the referees: `R1/` … `R7/`.

## 2. What the paper states, and at which strength
- Theorem A, Theorem B (every net of the paper's definition, constant 2c/(3 pi^2) with no extra condition), the Moebius
  reduction, the closed-form corner kernel, the network law at fixed configuration (free fermion), its c-linear form for
  the canonical-order product (general nets), Petz worse by a factor 4 at second order, the quasi-free reduction, the
  upper bound in exact fidelity as a limsup, the exact relative-entropy identity.
- Conjectures only: s2 = c/12; the two-dimensional law (tensor products of two chiral nets); the limit 1:2:4.
- Numerical only, in remarks with their caveats: theta_fr > 0; theta = 0.384 +- 0.003; the boson and lattice values.

## 3. Differences from the knowledge base
Weaker in the manuscript than on the card:
- `thm:LX`: free fermion only (card `longo-xu-cmi` also covers subnets and extensions; Longo–Xu as cited do not give
  the formula needed for the subnet case in our orientation: `W1_notes.md`, Repair round, F2).
- The positive-collar clause of the normality theorem is omitted (no source for the graded split identification).
- `thm:UH`: finite-rank directions. `rem:additivity`: strong continuity of the product representation is a hypothesis.
- `conj:2d`: tensor products of two chiral nets, with an orientation sign.
New relative to the cards:
- `phi-additive-global-bound-all-r` [proved]: Phi is additive in the number of components; the global bound holds for
  every r on zeta < pi sqrt 6.
- The fermion-net foundation in Section 2.5: positive energy holds for the orientation-reversed net; c = r is proved in
  the manuscript; Bisognano–Wichmann from Carpi–Kawahigashi–Longo (arXiv:0705.3609), Thm 2(i).
- `prop:network-global` without the hypothesis s zeta_max < pi sqrt 3 (unused by the proof).

## 4. Errors found in the project's own sources (not yet corrected there)
- `rigor/check_note4.tex` l. 282–288: orientation of the rotated family; correct is s_t = s_*(1 + e^{+2 pi t}).
  Card `two-chirality-law` states e^{-2 pi t} and "nonincreasing" without naming its convention.
- `rigor/network_corner_calculus.tex` lem:moebius-inv, step <1>3: false for Moebius maps with a pole on the real line
  (counterexample mu = -1/x, f = 1/(x - i); confirmed numerically by R1).
- Cards `petz-not-optimal`, `uhlmann-upper-half-proved`, `network-global-bound-coincident` call
  `group-index-zero-large-s` conjectural; it is proved.
- Card `compression-not-optimal-exact-fidelity`: the "(1+o(1))" form over-claims when theta_fr = 1 (a limsup is what is
  proved); "theta_fr >= 0.0143" is one computation with an ultraviolet taper, without uncertainty.
- Card `theta-value`: the interval 0.3835–0.3847 belongs to the geometric extrapolation, not to the h^p fits
  (0.3839–0.3845); +-0.003 does not cover the choice of fit law (linear fits: 0.3781–0.3810).
- Smaller source errors repaired inside the proofs: `W5_notes.md` (sign in the single-observable lemma, an unjustified
  norm bound, a cited genericity lemma replaced by a proof); FHSW eq. (167) is not quoted.
A claim made during the council and withdrawn: "Longo–Xu print 6r for r/6". The page images show r/6; the PDF text
layer splits the fraction (R7 M1).

## 5. Verification limits
- Ahlfors and Kato are not in `refs/`: cited without theorem numbers; the facts used are stated in the text and were
  checked mathematically by R2; bibliographic data unverified.
- Literature locators refer to the arXiv versions (said in the paper); journal versions were not consulted.
- 72 locators were checked against PDF pages by R7 and more by R1–R6; not every locator in the paper was opened twice.
- Round-1-only review: `thm:km`, `thm:UH`, Steps 3–4 of `thm:two-corner-uniform` (R6 did not revisit them).
- No long numerical job was rerun. Numbers in remarks were checked against cards and saved outputs only. R2's independent
  small-zeta check confirms 1/(12 pi^2) one-sidedly to about 3%.
- The identification of the two forms of g_Q is proved for Hilbert–Schmidt delta with finite weighted norm; the
  "otherwise +infinity" step is not written (no statement needs it).
- MSC codes (81T40; 46L60, 81T05, 81P45) were written from memory and not checked against the MSC.
- The proofs are refereed by AI referees on Opus; no human has read them.

## 6. Decisions for the author
1. Length: 114 pages. R7 (section 9 of its report) estimates 13 pages of safe cuts and recommends a split: Paper I =
   Sections 1–4 with 7.1; Paper II = Sections 5–6. Nothing was cut or split.
2. Author block: name and affiliation only. The footnote and the "Provenance and AI use" section of `paper1/main.tex`
   are not in this manuscript.
3. Bibliography entries to complete (journal data not readable from our PDFs): list in `F2_notes.md`, task G.
4. Notation: about fifteen of R7's moderate collisions remain, each with its reason in `F2_notes.md`, task E; a
   consistent re-lettering would touch more than 100 formulas.
5. Duhamel's formula is proved three times (Sections 3, 5, 6); consolidation was left to the author.
6. Repository: `paper_main/`, `rigor/council/paper_2026-12-07/`, `rigor/council/status_2026-12-07/` are uncommitted;
   `refs/CKL07_0705.3609.pdf`, `refs/CKLW18_1503.01260.pdf`, `refs/Teschl_MMQM.pdf`, `refs/Jones_vNA.pdf` need `./pgit sync`.
   Build directories `paper_main/build_*` and the drivers `drv_W*.tex`, `PLAN.md` are working files, not part of the paper.

## 7. Split round (2026-12-08), after the author's decisions
Decisions: (1) split with the recommended cuts; (2) footnote and "Provenance and AI use" restored; (3) bibliography
entries left as they are; (4) notation collisions resolved across both papers; (5) commit and push.
Card: `paper-split-status` [active]. Brief `SPLIT_BRIEF.md`; plan `split/SPLIT_PLAN.md`; notation `split/NOTATION.md`.

| Paper | Directory | Pages | Content |
|---|---|---|---|
| I | `paper_I/` | 74 | Theorem A with the global bounds, Theorem B with the Moebius reduction, relative-entropy identity, conj:s2 |
| II | `paper_II/` | 55 | corner calculus, kernel, network law, Petz factor 4, quasi-free reduction, exact-fidelity upper bound, conj:2d, conj:vwz |
Builds (three runs each, 2026-12-08, orchestrator): 0 errors, 0 undefined or multiply defined references, largest
overfull box below 5pt, no LaTeX comments. Paper II refers to numbered statements of Paper I through `xr-hyper` and
`paper_II/PartI.aux` (a copy of `paper_I/build/main.aux`, refreshed by `paper_II/refresh_partI.sh`).

Seats (all Opus): planner SP; editors EI, EII; referees RI (`split/RI_report.md`), RII (`split/RII_report.md`), each with
a re-review of the repair round. Result: 0 FAILS; RI 6 must-fix items, RII 9, all applied; after the re-reviews 0 remain.
The last one (RI M6: the variation-of-constants formula `eq:fer-voc` stated for every real s) was applied by the
orchestrator as the referee specified; it was checked afterwards by the knowledge-base referee REF-KB-1208B.

Cuts (R7 section 9), with the reasons of `split/SPLIT_PLAN.md` section (e). Made: Paper I C3 and C10 (the duplicate
four-point formula and Fourier convention), C7 (the introduction's proof sketches), Paper II C2 (`lem:opt-duhamel`
(2), (3) quote Paper I's `lem:fer-Gamma`). Not made, Paper I: C2 (existence of omega_Q and the determinant formula),
C4 (fidelity facts), C5 (three faces, second variation): no PDF in `refs/` states the fact as used, so the proofs stay;
C6 (one Moebius reduction): `thm:moebius-general`(c) gives the fidelity only, `lem:moebius-ff` also the relative
entropy, and the free fermion is a graded net, so both stay. Not made, Paper II: C1 (second definition of g_Q: it is
defined on a larger class; now written g_Q^sup); C3 (re-derivation of `lem:moebius-vacuum`(b),(c): it allows a pole at
an endpoint, which the lemma excludes). Net effect: 114 pp became 74 + 55; Paper II's preliminaries restate Paper I's
definitions and results without proof.

New labelled statements in Paper I, made from existing proof text so that Paper II can cite them (no new mathematics;
refereed by RI): `prop:pre-implementability`, `lem:uni-intertwiner`, `lem:moebius-chart`.

Changes of wording that weaken a claim: the introduction of Paper I states thm:km with its actual condition; Paper II's
abstract restricts the Petz factor 4 to the free fermion; its introduction no longer says "exact recovery is
impossible" (no argument was given), describes Vardhan–Wei–Zou's eq. (5.10) as a numerical lattice comparison, and
carries the caveats of the theta values.

Verification limits added by this round: the unchanged mathematics was not re-refereed; no numerical job was rerun;
the locators of Sion, Teschl, BJL and Longo–Xu were not reopened by RII; `paper_main/` is kept as the refereed
predecessor (the reports R1–R7 cite its line numbers) and is no longer the manuscript.
