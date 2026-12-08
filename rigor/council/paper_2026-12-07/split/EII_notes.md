# EII notes (editor of Paper II) — not for the manuscript

## T1 Preliminaries (restated results, Paper I label, compared)
paper_II/sec_prelim.tex, section "Setting and results of Part I" (sec:prelim), subsections geometry, nets,
fidelity, free fermion, Petz maps and compression, conformal structure, second order. Each restatement is a numbered
environment whose optional argument is `\cite[Kind~\ref{I-label}]{PartI}`; same label name inside Paper II (no
clash: Paper I labels carry the prefix I-). Length about 9 pp. (plan: about 5): every item of plan (f) is restated
verbatim in content; shortening would mean paraphrase. Decision recorded; orchestrator accepted length > plan.
Compared against paper_I/ as of the times noted (first pass 02:20, final pass 02:35: paper_I sec_prelim/sec_fermion unchanged since 02:20; sec_universality changed 02:25, its four items re-read verbatim; similarity script over all 34 environments, every value below 0.9 explained by the partial restatement noted in the row):
| Paper II restatement | Paper I label | compared (first) | final |
|---|---|---|---|
| def:geometry (+eq:zeta) | def:geometry, eq:zeta | yes | yes (02:35) |
| mu_sigma sentence | eq:fer-mu | yes | yes (02:35) |
| lem:cross-ratio | lem:cross-ratio | yes | yes (02:35) |
| def:net | def:net | yes (verbatim) | yes (02:35) |
| (RS),(HD),(BW), delta_K | ss:pre-nets text (pointer) | yes | yes (02:35) |
| stress tensor, H_T | ss:pre-nets text, def of H_T (sec_universality) | yes | yes (02:35) |
| def:uni-graded | def:uni-graded | yes (verbatim) | yes (02:35) |
| f_c (eq:fer-fc), class E | eq:fer-fc, def:field | yes | yes (02:35) |
| thm:implementation | thm:implementation | yes; "conformal net in half-line chart" made explicit (section context in I) | yes (02:35) |
| def:fidelity, AU (1),(3) | def:fidelity; AU PDF p.6 Thm 2 read | yes | yes (02:35) |
| lem:pre-fid-props (a),(c) | lem:pre-fid-props | yes | yes (02:35) |
| def:bures | def:bures | yes | yes (02:35) |
| thm:three-faces (eq:pre-three only) | thm:three-faces | yes | yes (02:35) |
| thm:second-variation | thm:second-variation | yes | yes (02:35) |
| thm:B | thm:B, eq:gB-value | yes; gB written gB(eta_c) (N20) | yes (02:35) |
| def:fermion | def:fermion | yes (kernel formula and Fock construction omitted: not used) | yes (02:35) |
| prop:pre-implementability (i),(ii) | prop:pre-implementability (created by EI) | yes | yes (02:35) |
| lem:moebius-vacuum | lem:moebius-vacuum | yes; breve W (N3) | yes (02:35) |
| eq:fer-What, lem:fer-J, U_B | eq:fer-What, lem:fer-J, text | yes; breve (N3) | yes (02:35) |
| Petz / rotated Petz definition | ss:fer-petz text (FHSW eqs (21),(25)) | yes | yes (02:35) |
| prop:petz-borchers | prop:petz-borchers | yes | yes (02:35) |
| beta_s, thm:normal | thm:normal | yes | yes (02:35) |
| lem:fer-flow | lem:fer-flow | yes | yes (02:35) |
| lem:implementer | lem:implementer | yes | yes (02:35) |
| rem:fer-halfline | rem:fer-halfline | content restated (thm:trace-norm part omitted) | yes (02:35) |
| lem:moebius-ff | lem:moebius-ff | fidelity part; relative-entropy part said to exist | yes (02:35) |
| def:Phi | def:Phi | yes | yes (02:35) |
| prop:monotone | prop:monotone | Phi part only | yes (02:35) |
| thm:index-zero, lem:group-bound | same | yes | yes (02:35) |
| thm:global-bound, cor:cubic | same | yes | yes (02:35) |
| rho, F^rho, U^rho, Theta, T_F | lem:pre-Theta, text before prop:fermion-net, prop:fermion-net (last sentence, (e)), prop:fermion-stress (d) | yes | yes (02:35) |
| D_K, prop:fermion-BW | prop:fermion-BW | yes | yes (02:35) |
| lem:fermion-first-order | lem:fermion-first-order | yes | yes (02:35) |
| L_f, lem:fer-Gamma | rem:pre-fermion-c, lem:fer-Gamma | yes | yes (02:35) |
| prop:one-particle | prop:one-particle | yes | yes (02:35) |
| modular frame V, F, q, lem:fer-modular | text before lem:fer-modular, lem:fer-modular | yes | yes (02:35) |
| lem:fer-D1 (1) existence, (2) | lem:fer-D1 | kernel K of (1) omitted, said so | yes (02:35) |
| prop:gB-fermion | prop:gB-fermion | sup L written without the symbol gB (N20) | yes (02:35) |
| thm:overlap | thm:overlap | yes | yes (02:35) |
| prop:ff-infimum | prop:ff-infimum | values written without gB (N20) | yes (02:35) |
| thm:A | thm:A | "=gB/8" moved to a sentence after it | yes (02:35) |

## T2 Seam inside the proofs
- Done: 3 implementability pointers (Ne:224, Ne:709, Op:748) -> Prop. I-prop:pre-implementability(i).
- Done: thm:network-c Step 3 -> Lemma I-lem:uni-intertwiner (b), (c), (a); "as in Step 5 of the proof of
  thm:c-linear" kept (applies thm:three-faces). Checked: (a) gives eta_c in H_T and invariance under
  h(log Delta), which covers (1+Delta)^{-1/2}; (b) c_k=0 => eta_c=0; (c) the unitary and intertwining.
- Done: lem:net-duhamel kept with proof; sentence on thm:index-zero added after it.
- Done: lem:opt-duhamel (2) by lem:fer-Gamma (W*PW-P=-G_t, C_0=-G; same chart l_BC=1, r=1, two-sided limit);
  (3) first clauses by lem:fer-Gamma (G s.a., P+GP+=P-GP-=0), p_t kept as definition, EC_0E=0 proof kept.
- Done: Ne:697, Ne:959 cite also lem:fer-flow (the step uses k~_s|_I=k_s and k~_s(I)=I_s, which is lem:fer-flow,
  not lem:implementer). Ne:889 I-eq:pre-AU-inf -> local eq:AU-inf (AU cited directly).
- PROOF-INTERNAL USE (not patched): sec_optimality, paragraph after thm:exact-upper (paper_main sec_optimality
  l.849-855): uses the map mu_ch and the unitary Gamma(breve W_{mu_ch}) "constructed there", i.e. inside the PROOF
  of Paper I lem:moebius-ff (paper_I/sec_fermion.tex, proof of lem:moebius-ff, l.~418-445): that it fixes Omega,
  commutes with the grading, maps F(K) onto F(mu_ch(K)) for every interval K in (-l_A,infty), and conjugates k_s to
  the half-line compression. lem:moebius-vacuum(b),(c) does not cover it (pole -l_A lies in the closure of A and
  of I). See Requests to EI.
- Full pass (51 distinct Paper I labels, 160 uses): every label is a statement, equation, definition or
  subsection label; none lies inside a proof environment of Paper I (script check of the enclosing environments).
- Textual proof pointers: "as in Step 5 of the proof of I-thm:c-linear" (Ne:1160): Paper I's proof no longer has
  steps (EI rewrote it); replaced by the explicit three-line argument of that proof (thm:three-faces + the unitary of
  I-lem:uni-intertwiner(c) is isometric), followed by "as in the proof of I-thm:c-linear". Not a new result.
  Remaining proof pointers in Paper II are to Paper II's own proofs. Only O1 (mu_ch) remains.

## T3 Cuts
- C1 (second g_Q): not cut (plan: NOT POSSIBLE); resolved by N15.
- C2 (lem:opt-duhamel): made. (2) replaced by quotation of I-lem:fer-Gamma (convergence s^-1 G_s -> G; C_0=-G);
  (3) first clauses by I-lem:fer-Gamma (G s.a., P+GP+=P-GP-=0), proof of EC_0E=0 kept; (1) already quoted
  I-thm:index-zero; (4) unchanged except N14. Replacing citation is Paper I, no external PDF needed.
- C3 (re-derivation of lem:moebius-vacuum(b),(c), sec_networks): not made (plan: NOT POSSIBLE; pole at endpoint).
- C4 disclaimers: already done (F2). C5 eq:net-Vint: not a cut, stays.
- Citations quoted directly from PDFs in the preliminaries: AU Thm 2 (1),(3), p.6 (refs PDF read via pdftotext);
  FHSW eqs (8), (16), (21), (25), pp.4-6 (read). Sion Cor 3.3 p.174 already in sec_optimality (unchanged).

## T4 Notation resolutions (counts before -> after, Paper II files)
- N1: macros.tex \Fid F -> \mathrm F (1 -> 0 old form); equal to paper_I/macros.tex.
- N2: remaining \hat/\widehat are Fourier transforms only (\hat F_n, \hat f, \hat h_w, \widehat\Ker,
  \widehat{Pp f}, \widehat{Kf}); non-Fourier hats: 0 after. Beyond N3-N7: antiunitary \widehat{\mathsf K}
  -> \Theta_{\mathsf K} (8 -> 0), sec_optimality.
- N3: \widetilde W_{\mathsf M} -> \breve (3), \widetilde W_{D_I(..)} -> \breve (2) [networks]; \widehat W_s
  -> \breve (4), \widehat W_{\mu_ch} -> \breve (1) [optimality]; prelim written with \breve.
- N4: \hat b, \hat b_j -> b_X, b_{X,j} (all occurrences in proof of thm:two-corner-uniform; 0 after).
- N5: \hat\zeta -> \check\zeta (9 -> 0). N6: \widehat U(s) -> U^\circ(s) (4 -> 0).
- N8: \varsigma -> \epsilon_{\rm b} (7 -> 0).
- N11: grading theta -> Ad Gamma(-1) (sec_optimality; 0 theta-as-grading after). Also Upsilon_+ / Upsilon_1
  (grading unitaries) -> Gamma_+(-1), Gamma_1(-1); \Klein removed from prelim and macros (not used in Paper II).
- N12: \Phi^{(1)},\Phi^{(2)},\Phi^{(i)} -> \Phinet^{[.]} (networks 12, outlook 2; 0 after).
- N13: ss:opt-exact: definition sentence deleted; P^\perp -> \Pm (61); P -> \Pp (72 by regex + 40 glued tokens by
  a math-mode tokenizer); 0 standalone P after.
- N14: M -> b (33 + 1, including M_lambda -> b_lambda). SIGN CHECK: lem:opt-duhamel(2) gives C_0=-G
  (W_t^*PW_t-P=-G_t); so b=-Pm C_0 Pp = Pm G Pp, which is b of prop:ff-infimum / networks, and equals
  -Pm L_{fc} Pp of I-lem:fer-Gamma (G=L_{fc} restricted, sign as in that lemma). Passed. lem:opt-duhamel(4) now says so.
- N15: sup-form -> \gQ^{\sup} at l.495, 501, 524, 595, 599, 604, 605 (7); l.501 states \gQ^{\sup}=\gQ of
  eq:net-gQ (r=1) on the class; l.504 keeps \gQ (it is eq:net-gQ). Remaining bare \gQ in sec_optimality: 2 (l.501, 504).
- N16: \mathsf B -> \phi_{\rm sd} (15). Also \mathsf M(q) -> \cM_{\rm sd}(q) (3) (collided with Moebius M).
- N17: \mathcal E -> \mathcal Q (3). N18: \iota -> \jmath (4). N19: \mathsf L_u -> \mathsf N_u (7).
- N20: 2 bare gB removed (networks l.435, l.849); prelim without bare gB.
- N21 (frames): prelim states M V_l = F V after lem:fer-modular.
- Extra (mine): theta_y in thm:kernel(d) -> y'; typo a^*(Cg) -> a^*(\mathsf Kg); cutoff b in eq:fer-fc (prelim)
  -> b_{\rm cut} (collided with operator b); Paper I has the same collision (see Requests to EI, R2).
- macros.tex: 6 unused removed (Sone, relent, CMI, gKM, dtwo, ind); 56 macros, every one used; no comments;
  all 45 shared with Paper I identical in meaning and definition; 11 Paper II only.

## T5 Introduction, abstract, title, closing section
- sec_intro.tex new: Background (recovery problem; JP Thm 1 p.7 + Sec 6 p.24; FR Thm 5.1 p.15 (2^{-I/2}, bits);
  JRSWW Cor 4.1 p.16; LX via I-thm:LX; Part I in 3 sentences with thm:A, thm:B restated locally; VWZ Sec 5
  pp.43-47, eqs (5.3)-(5.5) p.44, (5.10) p.47), Networks (from paper_main intro l.146-196, Phi^(i) -> Phinet^[i]),
  Optimality (paper_main l.198-226; added "not a bound on Phiopt itself" after the duality), Relation to the
  literature (VWZ Abstract, eq (1.8) p.4 (eta = z/(1+z), checked: z/(1+z)=lA lC/((lA+lB)(lB+lC))), eq (2.13) and
  Fig 5 p.12; FHSW Thm 1 p.6 (PDF p.3, printed 6); LX order comparison), Organisation. All locators read in the
  PDFs (pdftotext) on 2026-12-08. Each intro theorem compared with the current labelled statement: network law =
  thm:kernel(b),(d),(e) + thm:network-ff + thm:network-c; Petz theorem = prop:petz-not-optimal(1),(2) +
  thm:two-chirality(2); exact-upper = thm:exact-upper(2),(3) + definition of thfr (l.778-782). No stronger claim.
- abstract.tex new (no claim of impossibility of exact recovery for general nets; Part I coefficient stated as
  c/(12 pi^2) of the recovery parameter).
- Title: working title kept (plan (i)1; it names exactly Sections 3-4). Running head unchanged.
- sec_outlook: opening sentence added; rem:numerics written without enumerate (one item); x = z/(1+z) used in
  intro and outlook alike. conj:2d, conj:vwz unchanged.

## T6 Author block and disclosure
- main.tex: \thanks = EI's wording (paper1 l.22 minus the affiliation, which is in \address). "Provenance and AI
  use" before \input{refs}: paper1 l.83-104 wording kept where true; changes: numerics pointer to
  rem:theta-numerics, rem:numerics; "No statement is recorded as proved unless ..." dropped (the split edits
  postdate the referee passes; RII's pass is pending); the split sentence added (DELIVERY section 1); "no human has
  checked the proofs line by line" added (DELIVERY section 5, last item); "numerical means a measurement with a
  stated error bar" replaced by "measurements by a stated method" (0.0143 has no error bar); NOT OBTAINED sentence
  dropped (every source cited in Paper II is in refs/). Same structure as EI's Paper I section.

## T7 Bibliography
- Cited keys (script over all .tex): AU, BJL, FHSW, FR, JP, JRSWW, LX, PartI, Sion, Teschl, VWZ (11). Removed 16
  uncited entries. Sorted by first author. Entry text unchanged (line-set comparison with the previous file: no
  new line).

## T8 Final pass and build
- Style/leakage: no LaTeX comment in any paper_II/*.tex; grep for draft/split/seat/card/referee/PENDING/TODO
  vocabulary in sec_*.tex, abstract.tex: none (the words "referee", "repair" occur only in the disclosure
  section). Two editorial sentences in the preliminaries ("... which is not used here") removed.
- Overfull boxes: SP's 21pt box at sec_networks l.887-896 no longer occurs (I-eq:pre-AU-inf replaced by local
  eq:AU-inf). New boxes from long citations removed: \emergencystretch=1.5em in main.tex (layout only); displays
  for cr (lem:cross-ratio), thm:three-faces, def:Phi, gQ^sup (sec_optimality); multline at sec_networks l.1043.
  Largest remaining overfull 3.2pt.
- Build 2026-12-08 02:36: sh refresh_partI.sh; three pdflatex runs: 0 lines `^! [A-Z]`, 0 undefined, 0 multiply
  defined, max overfull 3.20pt; 55 pages (intro pp.1-4, prelim pp.5-13, networks pp.14-36, optimality pp.37-52,
  outlook p.53-54, disclosure and references p.54-55). Copied to paper_II/main.pdf.
- Length: 55 pp. against the plan's about 50: intro 4 pp. (plan 3), preliminaries 9 pp. (plan 5).

## OPEN
- O1 (seam) CLOSED in the repair round: Paper II cites I-lem:moebius-chart (a)-(c).

## Requests to EI
- R1: promote to a statement of Paper I (e.g. a part of lem:moebius-ff or a new labelled lemma before it) the
  properties of mu_ch and U_ch=Gamma(breve W_{mu_ch}) proved inside the proof of lem:moebius-ff: U_ch Omega=Omega;
  Ad U_ch maps F_r(K) onto F_r(mu_ch(K)) for every interval K subset (-l_A,infty); mu_ch k_s mu_ch^{-1} is the
  half-line compression with s replaced by zeta; and Ad U_ch commutes with the grading (Paper II uses this).
  Paper II will then cite it in the paragraph after thm:exact-upper.
- R2: Paper I uses b both for the cutoff in eq:fer-fc and for P_-G P_+ (prop:ff-infimum). Paper II's restatement
  writes the cutoff b_{\rm cut}; EI may adopt it (no label or statement changes).

## Repair round (RII_report.md; EI_notes Repair round)
PartI.aux refreshed from paper_I/build/main.aux (74 pp., carries lem:moebius-chart) before every build.
### Q1 MUST FIX M1-M9
- M1: refresh_partI.sh run before every build (aux has lem:moebius-chart; numbers e.g. lem:fer-Gamma now 3.25).
- M2 sec_optimality after thm:exact-upper: old "under the map mu_ch of I-lem:moebius-ff, and the unitary
  Gamma(W_mu_ch) constructed there fixes Omega, commutes with the grading and maps ..." -> new: mu_ch, U_ch "as in
  I-lem:moebius-chart"; part (a): A -> (-inf,0), BC -> (0,1); part (b) at s=s_* (zeta=z by lem:cross-ratio,
  k_{s*}(BC)=mu_{s*}(BC)=B): B -> k'((0,1))=(0,1/(1+z)), so the image is def:channel's configuration with l_BC=1;
  part (c): U_ch Omega=Omega, commutes with Gamma(-1), F_1(K) -> F_1(mu_ch K) for open K in (-l_A,inf). (d) not used.
- M3 sec_intro l.17-19: "... >0 [I-thm:LX], so exact recovery is impossible, and the question is how small the error
  can be made" -> "... [I-thm:LX], which is strictly positive, and we ask how small the error of a recovery can be
  made" (inference deleted).
- M4 sec_intro l.124: added "the uncertainty does not cover the choice of fit law, and linear fits give
  0.3781--0.3810" (= rem:theta-numerics); 0.0143 already "a single value with no uncertainty estimate".
- M5 sec_intro l.33-34: "by the replica method [eq. (5.10), p.47]" -> "numerically, for the free fermion with Petz
  maps (lambda=0) on small lattice sizes, finding that the errors of the two-step protocols are again quadratic in
  their cross ratio [eq. (5.10) and Fig. 25, pp. 46-47]" (read in the PDF dump: Fig. 25 p.46, (5.9)-(5.10) p.47,
  footnote 12 "L_A, L_B <= 8").
- M7 \mathsf F -> \mathfrak F: sec_prelim 6, sec_networks 2 -> 0 \mathsf F. NOTATION.md (2 occurrences) is outside my
  paths: for the orchestrator.
- M8 abstract: "The Petz map has four times ..." -> "For the free fermion, the Petz map has four times ...".
- M9 sec_optimality l.288, 290, 500, 696, 697: \Ker (=Lambda) -> \ker, 7 -> 0; \Ker remains only for Lambda.
### Q2 Disclosure (M6, S7)
- \thanks: identical to paper_I/main.tex (diff empty).
- "Provenance and AI use" = EI P5 verbatim, except: \cref{ss:out-numerics} -> \cref{rem:theta-numerics,rem:numerics};
  "companion" -> "companion \cite{PartI}"; Ahlfors/Kato clause omitted (not cited in Paper II). Removed (old):
  "as separate instances that had not written the document under review, although a repair was often re-checked by
  the referee instance that had raised the objection rather than by a fresh one"; "also by an agent"; "page images of
  third-party publications are not redistributed with it". Division sentence now "also by agents; the new statements
  and the edits of this division were examined by a further referee instance" (true: RII_report.md, REF-SPLIT-2).
- Paper II numerical sentence: "Numerical values are labelled as such; each is a measurement by a single stated
  method, given with its uncertainty where one was estimated and with its caveats, not a proof, and none of them
  enters a statement." (0.0143 has no uncertainty: hence "where one was estimated".)
- S7: repository sentence kept; true once the orchestrator commits (orchestrator's instruction).
- Caveat: the edits of this repair round postdate RII; "examined by a further referee instance" covers them only
  after a re-review.
### Q3 SHOULD FIX S1-S12
- S1 thm:network-c Step 3: "Let N_1,N_2 be conformal or graded conformal nets with central charges c_1,c_2." ->
  "..., both in the half-line chart."; "; as U is isometric, so c_2 g..." -> ". As U is isometric, c_2 g...".
- S2 prelim: L_f paragraph + lem:fer-Gamma moved after lem:fer-D1 (no use in between); "the operator of
  \cref{lem:fer-D1} below" -> "the operator of \cref{lem:fer-D1}".
- S3 lem:fermion-first-order: added "; it exists by I-prop:fermion-stress(b)" (= Paper I's statement).
- S4 V: the overlap block V:=P_-UP_+ -> V_U (prelim thm:overlap 4; networks proof of prop:network-global 8, Step 3
  of thm:two-corner-uniform 5, V_1 -> V_{U,1}); V stays the modular-frame unitary as in Paper I. (The antiunitary
  is Theta, not V.) Paper I itself uses V for both (thm:overlap): not mine to change.
- S5 b: protocol lengths a,b -> \ell_a,\ell_b (networks VWZ paragraph, cor:vwz and proof: 84 tokens by the math
  tokenizer, all lengths, checked by dry run; intro 2, outlook conj:vwz 1). b now denotes only the operator.
- S6 abstract: "is parametrised by a convex set" -> "has a symbol of the form Q_rec(X,Z) with (X,Z) in a convex
  set"; "upper bound on the optimal error in exact fidelity" + "at second order".
- S7: see Q2.
- S8 intro: "sufficiency of the algebra of AB for a pair of states" -> "sufficiency of B(H_A) (x) B(H_B) for the pair
  rho_ABC, rho_A (x) rho_BC" (JP p.25 proof of Sec. 6).
- S9: the 4.73pt box (lines 915-924) was in RII's build; my T8 entry "max 3.2pt" was measured on my build before
  the stale/current aux change; final value see Q5.
- S10: (H3) of thm:implementation CUT (grep after: no (H3), \dot\omega in Paper II). thm:index-zero: Fredholm
  index and singular-value clauses CUT (Paper II's index-zero claims at Op:718/762, Ne:921/986 are proved there
  directly; uses of thm:index-zero: Op:641 formula, Ne:657 formula, Ne:956/1031 hypothesis only). eq:AU-sup KEPT:
  the label is referenced at prelim l.170 and the formula is part of the plan's restated AU pair.
- S11 def:fermion: "In the Fock representation on the Fock space H with vacuum vector Omega, the vacuum ..." ->
  "The vacuum representation is a representation pi of the CAR algebra on the antisymmetric Fock space H with vacuum
  vector Omega such that <Omega, pi(x) Omega> = omega_{P+}(x); we write a(f) for pi(a(f)). The vacuum ... is thus
  omega_{P+}". ("GNS" not written: cyclicity of Omega for the CAR is not stated in I-def:fermion.)
- S12 outlook: c/(12pi^2) zeta^2 (1+o(1)) -> c/(12pi^2) zeta^2 + o(zeta^2).
### Q4 Seam re-check against final Paper I (files 02:38-02:47)
- Script: every Paper I environment restated in sec_prelim compared (a) with Paper II's restatement and (b) with its
  paper_main version. Changes in Paper I since paper_main: def:field (b_cut, wording), thm:B and prop:gB-fermion,
  prop:ff-infimum, thm:A (gB written with its argument, N20), def:fermion (wording of the Fourier transform), breve
  W (N3) in lem:moebius-vacuum, lem:fer-J, lem:pre-Theta, prop:fermion-net, prop:fermion-BW, \mathfrak F in
  lem:fer-modular and lem:fer-D1, \mathsf w in the kernel of lem:fer-D1(1) (not restated). No content change.
- Updated: prop:ff-infimum(2) now "gB(T Omega) = 4 dist(...)^2 = 2r/(3 pi^2), with gB the Bures form of (F_r(I),Omega)"
  (as Paper I). \mathfrak F (Q1 M7). b_cut already. a_pm, xi/eta, \mathfrak m are in Paper I proofs/thm:km only:
  nothing restated. eq:fer-voc: not used by Paper II (grep 0).
- Every row of the T1 table re-ticked at 02:5x against the final Paper I: identical up to the omissions listed there,
  plus this round's: (H3) of thm:implementation and the Fredholm/singular-value clauses of thm:index-zero omitted
  (S10), V -> V_U in thm:overlap (S4), existence pointer added in lem:fermion-first-order (S3).
- New seam use: I-lem:moebius-chart (a),(b),(c) at sec_optimality after thm:exact-upper (M2). O1 closed.
### Q5 Final pass and build
- refresh_partI.sh (PartI.aux identical to paper_I/build/main.aux, cmp), build/main.aux removed, three pdflatex
  runs: 0 lines `^! [A-Z]`, 0 undefined, 0 multiply defined; largest overfull hbox 3.20pt (measured from the log;
  the 4.73pt box of RII's build does not occur in this build); 0 LaTeX comments; 55 pages. build/main.pdf copied
  to paper_II/main.pdf.
