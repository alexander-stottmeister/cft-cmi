# RI — referee report on Paper I (split round, 2026-12-08)

Referee: REF-SPLIT-1 (Opus). Object: `paper_I/` against `paper_main/`. Brief: `SPLIT_REFEREE_BRIEF.md`.

## 1. Verdict table (checklist items 1–12)
| # | Item | Verdict | Locator / reason |
|---|---|---|---|
| 1 | Nothing lost | STANDS | `RI/labels_diff.out`: only conj:2d, conj:vwz (Paper II) and eq:fer-wick4 (cut C3) missing; 26 text differences, all notation or pointers |
| 2 | Nothing strengthened (abstract, intro, outlook) | STANDS | every constant, range, direction matches thm:A, thm:linear-bound, thm:global-bound, cor:cubic, thm:B, cor:B-finite, thm:km, conj:s2, rem:numerics; thm:km now described exactly (sec_intro.tex:136-145). SHOULD S5, S6 |
| 3 | Cuts | STANDS | no cut replaces a proof by a literature citation (EI E2); C3, C10 internal and correct; Derez locators of the seam proposition and of eq:pre-wick4 opened in the PDF. SHOULD S4 |
| 4 | New labelled statements | STANDS | prop:pre-implementability (sec_prelim.tex:674-711) and lem:uni-intertwiner (sec_universality.tex:405-469): every clause proved, nothing added; proof of thm:c-linear (l.478-487) uses only (a), (b), (c) |
| 5 | Seam, Paper I side | STANDS | `RI/seam_check.out`: 47/47 seam labels and all 52 distinct I-labels used in paper_II are \newlabel'ed in paper_I; Paper I cites PartII only by name (sec_intro.tex:134, sec_outlook.tex:151) |
| 6 | Order | STANDS | lem:uni-intertwiner before thm:c-linear; eta_c defined l.55; N21 pointers all point backwards (lem:fer-flow, R(theta), T_a, H^(1,1)); sec_prelim.tex:1296 gives the formula in place |
| 7 | Notation | STANDS WITH REPAIR | N1-N3, N7, N9, N10, N20, N21 applied (old forms grep 0); N9 incomplete in thm:km step (5); collisions of OPEN 2-4 and of F,G in lem:fer-modular: MUST FIX M1-M5 |
| 8 | Disclosure | STANDS WITH REPAIR | footnote true; provenance: two sentences not supported by the record, one true only after commit (SHOULD S7); Paper II section not yet written, comparison not possible |
| 9 | Citations | STANDS | 26 cited keys = 26 bibitems; PartII "preprint, 2026", no publication data; title matches paper_II/main.tex |
| 10 | Clean manuscript | STANDS | no `%` comment, no split/draft vocabulary; negative sentences (sec_outlook.tex:122-133, sec_universality.tex:654) are scope statements |
| 11 | Build | STANDS | build_RI, 3 runs: 0 `^! [A-Z]`, 0 undefined/multiply defined, max overfull 4.44pt, 73 pages |
| 12 | Numbers | STANDS | new or rewritten closed forms recomputed (`RI/numbers.py` -> `RI/numbers.out`, tol 1e-25, all OK); numerical values traced to R5_report.md l.209 (0.083(2), 0.0782-0.0824, 0.0837(5)) and R7_report.md l.144 (VWZ 0.070) |

Summary: 0 FAILS; 2 items STANDS WITH REPAIR (7, 8); 5 MUST FIX (M1-M5, all notation, all local renamings with no
change of mathematical content); 9 SHOULD FIX. NEEDS ORCHESTRATOR: commit of the reports and logs before the
provenance sentence main.tex:66-67 is true; S1 must be coordinated with EII; S8, S9 concern NOTATION.md;
delete `split/RI/venv` before the commit (split/RI/tmp was not needed and is removed).

## 2. Item details
- Item 11 (build): `paper_I/build_RI/main.log`, three runs, exit 0 each: 0 lines `^! [A-Z]`, 0 undefined or multiply
  defined references, largest overfull hbox 4.44pt; 73 pages.
- Item 1 (nothing lost): `split/RI/labels_diff.py` (output `split/RI/labels_diff.out`) extracts every labelled
  environment of paper_main (sec_intro/prelim/fermion/universality/outlook) and of paper_I. Missing from paper_I:
  `conj:2d`, `conj:vwz` (allocated to Paper II, plan (g)), `eq:fer-wick4` (cut C3). New: `prop:pre-implementability`,
  `lem:uni-intertwiner`. 26 labelled statements differ in text; each difference read with the script's diff mode:
  all are N3 (\breve W), N7 (\mathring\omega), N10 (\mathsf w), N20 (\gB(\eta_c) or the number written out),
  N21 (pointer instead of second definition), C10 (Fourier pointer), the deletion of rem:numerics item (3) (Paper II)
  and the split of thm:c-linear's proof into lem:uni-intertwiner. No hypothesis, range, constant, direction or
  quantifier changed. thm:lower-A: `>= \gB/8` -> `>= r/(12\pi^2)`, the same number by prop:gB-fermion.
- Item 4, prop:pre-implementability: statement (i)-(iii) = the old items verbatim in content; proof = the old
  sentences. Locators opened in `refs/Derezinski_CCRCAR_math-ph-0511030.pdf`: Prop. 1 (PDF p. 32: rj-jr in B2 iff
  r in O2(Y)), Thm. 30 (p. 31: Ker p = {0} iff Ker p* = {0}), Thm. 31 (p. 32: (1) implementability iff r in O2(Y),
  (2) "defined uniquely up to a phase factor ... homomorphism of groups", (3) eq. (57)-(58) with |det pp*|^{1/4} and
  (Omega|U Omega) > 0). (iii) "every Gamma(U)" follows from the positive-overlap one by (ii) and the absolute value.
  Uses (sec_fermion.tex:389, 862, 884; sec_prelim.tex:946) cite the items they need. STANDS.
- Item 4, lem:uni-intertwiner: (a) = thm:implementation(H2') (eta_c in H_T) + lem:HT-reduces (invariance under
  Delta^{it}, J and, via P_T commuting with h(log Delta), every bounded Borel h); graded case through the preamble
  (A^0, lem:uni-graded), as in paper_main. (b) = old c_k=0 sentence. (c) = old Steps 1-4 verbatim. thm:c-linear proof:
  (b) for c_k=0; (a) for (1-J_1)(1+Delta_1)^{-1/2}eta^(1) in H_T^(1); (c) for the image; isometry. Nothing else used.
- Item 3: C3 (eq:fer-wick4 -> eq:pre-wick4, sec_prelim.tex:638, same formula; chi|CAR = omega_{Q_chi} by the
  uniqueness sentence l.632-634), C10 (Fourier transform of sec_prelim.tex:103, same convention). Derez Thm. 43
  (PDF p. 47) checked as the source of the existence paragraph that now alone carries eq:pre-wick4.
- Item 2, abstract: CMI (c/6)log(1+z) = thm:LX (free fermion only, c = r); zero-collar compression has zeta = z
  (sec_prelim.tex:272), so its error c/(12 pi^2) z^2(1+o(1)) is Theorem A; "same second-order coefficient" = thm:B,
  cor:B-finite; relative entropy sentence = thm:km(1),(3),(4),(5) ((A_eps) contains O in M). Intro: Theorem A box,
  global-bounds box (r >= 1, rho < 1, zeta < pi sqrt 6, the cubic remainder), Theorem B box (half-line chart, the
  extension class, cor:B-finite with s -> 0^+), Petz value 4 Phi_2 z^2 = c z^2/(3 pi^2), z^2 = x^2 + O(x^3): exact.
- Item 8, sentence by sentence (main.tex:24-27, 51-71): footnote true (DR s.1). "Authors and referees were separate
  instances of Claude Opus, and no referee examined a text it had written": true (DR s.1, STATUS.md seat table).
  "a repair was often re-checked by the referee instance that had raised the objection": not in the record of this
  manuscript (R1-R5 repairs were re-reviewed by the separate seat R6; STATUS.md l.33) - S7. "every objection was applied
  or answered": DR s.1. "made afterwards, also by an agent": made by several agents (SP, EI) - S7. Ahlfors/Kato
  sentence: DR s.5; both are cited without theorem numbers (sec_fermion.tex:673, 1038). "no human has checked the proofs
  line by line": DR s.5. "kept in the project repository": the reports and logs are untracked (git status, DR s.6.6) -
  true only after the commit (NEEDS ORCHESTRATOR). Last paragraph: rem:numerics is labelled numerical; true. No
  e-mail, no ORCID, no internal vocabulary.
- Item 7: old patterns counted in paper_I sec_*.tex + abstract: `\widehat W` 0, `\widehat\omega` 0, `\varpi` 0,
  `\sigma_z` 0, `\gB` without argument 0, `eq:fer-wick4` 0. Shared macros: `diff paper_I/macros.tex
  paper_II/macros.tex` shows only additions/removals, no macro defined differently. Paper I's \ftwo is c/(12 pi^2)
  (eq:f2), as in paper_II/sec_prelim.tex:489; NOTATION.md l.50 says 1/(12 pi^2) (table error, S9).


## 3. Editor's OPEN items 1–6 (EI_notes.md)
Rule used: MUST FIX when two object classes share a letter in the same proof or formula, or when NOTATION.md section 2
fixes the letter for another class (guideline section 3: distinct notation for states, vectors, maps, measures);
SHOULD FIX when only the typeface separates two symbols that are each defined at their use. Replacement symbols
were grepped in paper_I/*.tex and paper_II/*.tex (0 occurrences) and are not in NOTATION.md.
1. `\mathsf F` (modular-frame Fourier transform) vs `\mathrm F` (fidelity): SHOULD FIX S1 (`\mathfrak F`). But the
   vectors F=Vf, G=Vg of the proof of lem:fer-modular (sec_fermion.tex:684-697, giving "\mathsf FF") use the
   letters NOTATION.md section 2 reserves for real functions on S^1: MUST FIX M4.
2. `\mathsf w(a,b)` next to the variable w=(a+b)/2 in one display (sec_fermion.tex:722-724): MUST FIX M3.
3. mu = spectral measure of O Omega (ss:out-km) vs mu, mu_s, mu_A Moebius maps (NOTATION.md section 2: "mu
   (Moebius)"): MUST FIX M2.
4. F(E_1,E_2), G(E), F_B, G_B (Longo-Xu's functions, sec_prelim.tex:865-887) vs F, G real functions on S^1
   (NOTATION.md section 2) and the fidelity: MUST FIX M5.
5. Variation-of-constants formula without source or proof (sec_fermion.tex:1059-1061): not a notation item; no
   obtained PDF in refs/ states it (Teschl, Jones searched for "Duhamel", "variation of constants": 0 hits). SHOULD
   FIX S2 (two-line derivation in place).
6. dGamma defined for self-adjoint finite-rank l (sec_fermion.tex:627) and again for finite-rank m (l.893), consistent
   extension: SHOULD FIX S3.


## 4. MUST FIX
M1. sec_outlook.tex:105-111 (proof of thm:km, step (5)). "$g_1(w):=\ip{\Delta^{-i\bar w}\chi}{x\Omega}=\int\lambda^{iw}
    \dots$, $g_2(w):=\ip\chi{\varsigma_w(x)\Omega}$ ... at $w=i\epsilon/2$". N9 is incomplete: the strip variable is tau in
    (A_eps) and in the same step ("an extension $\varsigma_\tau(x)$"), but w here, and w also denotes the vector
    w_s=(u_s-1)Omega of the theorem; chi is a vector here, a state elsewhere (NOTATION.md section 2: chi = state).
    Repair: replace w by tau in g_1, g_2, lambda^{iw}, Delta^{-i bar w}, varsigma_w, "at w=" (6 places), and chi by
    eta (generic vector, NOTATION.md section 2; no eta in sec_outlook) in l.106-111.
M2. sec_outlook.tex:11 "let $\mu$ be the spectral measure of $O\Omega$ with respect to $\Delta$" and its 26 further
    occurrences in ss:out-km (thm:km(2), proof (2)-(4); 27 in all, l.11-102). Repair: `\mu` -> `\mathfrak m` in
    sec_outlook.tex (every `\mu` there is this measure; grep checked); the scalar m=\int\lambda d\mu of the proof may stay.
M3. sec_fermion.tex:722-748 (proof of lem:fer-D1(2)). "With $w=\frac{a+b}2$, $d=\frac{a-b}2$ ... $\mathsf
    w=\frac{\cosh w-\cosh d}{2\sinh^2w}$". Repair: w -> a_+, d -> a_- (a_\pm:=(a\pm b)/2, related to a, b; unused
    in both papers), including "dd" -> "da_-" and the final integral in a_+; u, v are taken (eq:fer-kernel).
M4. sec_fermion.tex:684, 690, 697 (proof of lem:fer-modular). "compare the forms on $F=Vf$, $G=Vg$" ...
    "$\int\overline{(\mathsf FG)(\kappa)}\,\widehat h_\varepsilon(\kappa)\,(\mathsf FF)(\kappa)$". Repair: F -> xi, G -> eta
    (generic vectors, NOTATION.md section 2) in these three lines.
M5. sec_prelim.tex:864-887 (proof of thm:LX, rem:LX-conjecture). "where $F(E_1,E_2):=S(\omega,\omega_1\otimes_2\omega_2)$",
    "$G((a,b))=\frac16\log(b-a)$", "$F_{\mathcal B}$, $G_{\mathcal B}$". Repair: F -> \mathrm{MI}, G -> \mathrm H
    (with subscripts B kept), and one clause "(the functions F and G of \cite{LX})" at the first use, so the reader
    can match the source.


## 5. SHOULD FIX
S1. sec_fermion.tex:656, 678, 690, 697, 705, 728, 774: `\mathsf F` -> `\mathfrak F` (fits Paper II's frame
    operator `\mathfrak M`, whose relation `\mathfrak MV_{\lBC}=\mathsf FV` NOTATION.md l.128 records). Must be made
    together with Paper II (paper_II/sec_prelim.tex 4 and sec_networks.tex 2 occurrences) and NOTATION.md l.128.
S2. sec_fermion.tex:1059-1060, "the variation-of-constants formula $U^h_sf-\widetilde W_sf=\int_0^sU^h_{s-t}\,ih\,
    \widetilde W_tf\,dt$". Add: "for f in the domain D of the generator -L of W~ (which is that of -L+ih, h being
    bounded), t -> U^h_{s-t}W~_t f is differentiable with derivative -U^h_{s-t} ih W~_t f; integrate over [0,s] and
    extend to all f by continuity" (sign checked: d/dt = U^h_{s-t}((L-ih)-L)W~_t f).
S3. sec_fermion.tex:893, "put $\mathrm d\Gamma(m):=\sum_{ij}c_{ij}a^*(f_i)a(g_j)$": write "extend $\mathrm d\Gamma$ of
    \cref{prop:one-particle} to finite-rank m by ..., which for self-adjoint m is the earlier definition".
S4. sec_fermion.tex:641-643, "With $\chi(a^*(f)a(g))=\ip g{Q_\chi f}$": after cut C3 chi is not introduced. Write
    "For chi in {phi} u {psi_zeta} let Q_chi be its symbol, so that chi(a*(f)a(g)) = <g, Q_chi f> and, by the uniqueness
    in \cref{ss:pre-fermion}, chi|CAR(h_K) = omega_{Q_chi}".
S5. sec_intro.tex:199-200, "implements the compression in an arbitrary conformal net proves Theorem~B": comma
    missing ("conformal net, proves").
S6. sec_intro.tex:130, "Theorem~A for $r=1$ fixes the universal constant of Theorem~B": the proof of thm:B
    (sec_universality.tex:503-517) uses prop:ff-infimum(2), not the statement of Theorem A. Write "the value
    2/(3 pi^2) of its Bures form (prop:ff-infimum), which also gives Theorem A for r=1, fixes ...". (Unchanged
    from paper_main; listed because the paragraph was rewritten.)
S7. main.tex:56-58 "a repair was often re-checked by the referee instance that had raised the objection rather than
    by a fresh one": not in the record of this manuscript (R1-R5 repairs re-reviewed by the separate seat R6); write
    "repairs were re-checked by a referee, not always a fresh one". main.tex:61 "also by an agent" -> "also by
    agents". main.tex:66-67 "kept in the project repository": the reports, logs and scripts are uncommitted;
    true only after the commit (NEEDS ORCHESTRATOR).
S8. sec_universality.tex def:uni-graded: `\mathcal F` (\cF) denotes a generic graded net, while NOTATION.md l.16
    gives \cF the single meaning "free-fermion net F_r(K)". The free fermion F_r is an instance of a graded net, so the
    shared base letter is a genuine relation; record it in NOTATION.md l.16 (\mathcal G is not free: Paper II uses it
    25 times).
S9. NOTATION.md l.50 (not a manuscript file): \ftwo is c/(12 pi^2) in both papers (eq:f2), not 1/(12 pi^2).


## 6. Not checked (with reasons)
- The mathematics carried over unchanged (R1-R7) was not re-refereed (brief section 1).
- Paper II's "Provenance and AI use" section and footnote do not exist yet (grep of paper_II/*.tex: no
  "Provenance", no \thanks); the consistency of the two disclosures could not be compared.
- Paper II side of the seam (agreement of Paper II's restatements with Paper I): RII's task; checked here only that
  every I-label it uses exists in Paper I.
- A complete symbol audit of Paper I beyond the NOTATION.md resolutions and the editor's OPEN items: not done.
  Seen in passing and not classified: h (bounded Borel function, function h(lambda) of thm:km, finite-rank operator
  h on h_{I'}), x (coordinate; element of M in thm:km step (5)), w (spectral variable in rem:numerics(2)),
  tau (modular coordinate in ss:fer-lower; strip variable in ss:out-km; tau_a in sec_fermion.tex:82).
- Ahlfors and Kato: not in refs/ (NOT OBTAINED, as the manuscript says).
- Literature locators of unchanged sentences were not re-opened; opened here: Derez Prop. 1, Thms. 30, 31, 43.
- Paper I mentions VWZ's lattice results (sec_intro.tex:174-180, unchanged); their PDF was not re-opened (R7 l.144).


## 7. Scripts and outputs
- `split/RI/labels_diff.py` -> `split/RI/labels_diff.out` (`python3 labels_diff.py [label ...]` for the diffs).
- `split/RI/seam_check.sh` -> `split/RI/seam_check.out` (needs `paper_I/build_RI/main.aux`).
- `split/RI/numbers.py` -> `split/RI/numbers.out` (`split/RI/venv/bin/python -I numbers.py`; mpmath, 40 digits).
- `split/RI/pdfgrep.py` (pymupdf text search of refs/ PDFs; venv `split/RI/venv`, to be deleted with tmp/).
- Build: `paper_I/build_RI/main.log`, `main.pdf` (73 pp).


## Re-review (repair round)
Object: paper_I after the "Repair round" of EI_notes.md (P1-P6). Earlier sources were not kept; the renamed regions
were word-diffed against paper_main (`git diff --no-index --word-diff`, read only).
| # | Item | Verdict | Locator / reason |
|---|---|---|---|
| 3 | eq:fer-voc | STANDS WITH REPAIR | derivation correct for s >= 0, but the formula is now stated for s >= 0 only while the next sentence uses it for both signs (MUST FIX M6) |
| 1 | M1-M5 applied | STANDS | old forms 0 (outlook: \mu, \chi, g_1(w), \varsigma_w; fermion: \mathsf F, w/d of lem:fer-D1, F/G of lem:fer-modular; prelim: F(E, G((a, F_B, G_B); word-diff shows letter changes only, no formula changed |
| 2 | lem:moebius-chart | STANDS | (a)-(d) each proved by the matching proof paragraph; hypotheses complete; lem:moebius-ff uses only (c),(d); numerics OK |
| 4 | renames, pointers, rewording | STANDS | \mathfrak F 7, \mathsf F 0; b_{\rm cut} 5, remaining bare b are Fock operators/variables; dGamma pointer and chi correct; intro l.130 sentence exact |
| 5 | Provenance and AI use | STANDS | each sentence true of the record (details below); repository sentence true after the commit |
| 6 | Build | STANDS | build_RI, aux removed, 3 runs exit 0: 0 `^! [A-Z]`, 0 undefined/multiply defined, max overfull 4.44pt, 0 `%` comments, 74 pages |

Details.
- Item 2. (a) factor chain x -> x+lA -> -1/(x+lA) -> -lA/(x+lA) -> 1-lA/(x+lA), then dilation = mu_ch; sign -1 from J.
  (b) Moebius map fixing 0 with derivative 1, parameter fixed by mu_ch(lBC/(1+s)) = 1/(1+zeta); lA = inf gives
  tau = s = zeta (eq:zeta, half-line convention). (c) existence: blocks of W_breve are 0 (prop:pre-implementability(i));
  phase: p unitary, ker p = {0}, eq:pre-overlap gives |<Omega,Gamma Omega>| = 1, so Gamma Omega is a phase times Omega;
  evenness: by (ii) Gamma(-1)U_ch Gamma(-1) is a second quantisation of (-1)W_breve(-1) = W_breve, fixes Omega, hence
  = U_ch by uniqueness up to a phase. (d) on generators: both sides send a(f) to a(-W_{mu_ch}W_{k_s}f) = a(-W_{k'}W_{mu_ch}f)
  by (b); normality. Numerical instance: `split/RI/moebius_chart.py` -> `split/RI/moebius_chart.out` (mpmath 50 digits,
  tol 1e-30): (lA,lBC,s) = (0.7,1.9,0.8), (3,0.5,2.5), (inf,2.2,0.6): max |mu_ch k_s mu_ch^{-1} - k'| <= 1e-48 on 29
  points of (-inf,1); mu_ch(0) = 0, mu_ch(lBC) = 1, mu_ch(-lA^+) -> -inf, increasing, sup = (lA+lBC)/lBC; and
  W_breve f = -W_{mu_ch} f at 41 points (max deviation 2e-50). ALL OK.
- Item 3. Bounded perturbation (h finite rank) gives D(-L) = D(-L+ih); the difference-quotient split is an identity;
  the first term converges because the U^h are uniformly bounded and strongly continuous, the second by the generator
  of U^h on W_t f in D; the derivative -U^h_{s-t} ih W_t f is continuous; the fundamental theorem of calculus for a
  C^1 Hilbert-space-valued function gives the integral (not named; acceptable); extension by density and boundedness of
  both sides (integrand norm <= ||h|| ||f||). Sign: W_s f - U_s f = -int U_{s-t} ih W_t f. Correct for s >= 0.
- Item 5. "the repairs were re-examined by a further referee instance, separate from the authors and from the referees
  of the first round": R6 (REF-PM-6) re-reviewed the repaired items of R1-R5 (R6_report.md items 1-10, item 8 covers
  every R5 repair) and the F2 repairs (STATUS.md: "R6 second re-review: 0 FAIL"); true. "also by agents; the new
  statements and the edits of this division were examined by a further referee instance": SP, EI, EII; RI_report.md
  and this re-review (lem:moebius-chart and eq:fer-voc included); true. Remaining sentences unchanged and checked before.

MUST FIX (repair round)
M6. sec_fermion.tex:1094-1097 "For $s\ge0$ and every $f$ in the one-particle space, [eq:fer-voc]" and l.1099 "For
    $f\in D$ and $0\le t\le s$": l.1108-1109 then uses "$\norm{U^h_s-\widetilde W_s}_1\le\abs s\norm h_1$ and
    $s^{-1}(U^h_s-\widetilde W_s)\to ih$", i.e. both signs of s, as thm:index-zero requires (limit s -> 0). paper_main
    did not restrict the formula; the restriction is new. Repair: "For every $s\in\RR$" (with $\int_0^s=-\int_s^0$ for
    $s<0$) and "for $t$ between $0$ and $s$"; the derivation holds verbatim. The consequence $U^h_sf=\widetilde W_sf$ keeps
    "$s\ge0$" (it uses $I_t\subset I$).

Seen, not classified (outside the repair): sec_fermion.tex:826-833 (proof of prop:gB-fermion) uses omega and w as real
variables ("Letting $\omega\to0$", "$(\cosh w+\cosh a)^{-1}$"); omega is the vacuum state (NOTATION.md section 2).

Remaining MUST FIX after the repair round: 1 (M6). M1-M5 closed. SHOULD S1-S7 applied; S8, S9 concern NOTATION.md.
