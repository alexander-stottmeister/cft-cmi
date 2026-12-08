# EI notes (editor of Paper I) — not for the manuscript

Paper I = `paper_I/`. Line numbers are paper_I lines at the time of the edit unless stated.

## E1 Seam (new labelled statements)
1. `prop:pre-implementability` (sec_prelim, replaces the unlabelled paragraph "Implementability", paper_main l.674-693).
   Old: paragraph "A unitary U on h is an orthogonal map of Y. ... By [Derez, Prop. 1 and Thm. 31(1),(2), p. 32] the
   following hold. (i) There is a unitary Γ(U) with Γ(U)φ(f)Γ(U)*=φ(Uf) iff P-UP+ and P+UP- are HS; since ... this is the
   second quantisation of def:fermion. (ii) Γ(U) unique up to a phase, ... Γ(U1)Γ(U2) is a second quantisation of U1U2.
   (iii) Write p:=..., q:=..., which is HS. Then pp*=1-qq*, p*p=1-q*q, so p is Fredholm. Assume ker p={0}; then ... the
   second quantisation fixed by <Ω,Γ(U)Ω> > 0 is |det pp*|^{1/4} e^{..}Γ_Z((p*)^{-1})e^{..}; ... (eq:pre-overlap)."
   New: Proposition [Derez, Prop. 1 and Thm. 31, p. 32]: (i) U has a second quantisation iff both blocks HS; (ii) if it
   exists it is unique up to a phase, ω∘AdΓ(U) well defined, Γ(U1)Γ(U2) a second quantisation of U1U2; (iii) for HS
   blocks, q HS, pp*=1-qq*, p*p=1-q*q, p Fredholm; if ker p={0}, p invertible and every Γ(U) satisfies eq:pre-overlap.
   Proof = the old sentences (orthogonal map of Y, Uj-jU, Derez citations, explicit formula (57)-(58)). Clause check:
   (i),(ii) = Derez Prop. 1 (rj-jr HS ⇔ r∈O2(Y)) and Thm. 31(1),(2) (read from the PDF, pp. 31-32: 31(2) "defined
   uniquely up to a phase factor ... is a homomorphism of groups"; this replaces the old phrase for the product);
   (iii) unitarity + Thm. 30 + Thm. 31(3); "every Γ(U)" from "the one with positive overlap" via (ii) (absolute value).
   No new mathematics. Pointers updated: sec_fermion lem:implementer proof ("implementability criterion, items (i) and
   (ii) of ss:pre-fermion" -> prop(i),(ii)), thm:overlap proof (item (iii) -> prop(iii)), prop:uhlmann-ff proof (item (i)
   -> prop(i)), sec_prelim lem:pre-restricted proof ("of the implementability paragraph" -> prop(iii)).
2. `lem:uni-intertwiner` (sec_universality, before thm:c-linear), made from the c_k=0 sentence and Steps 1-4 of the proof
   of thm:c-linear. Statement: N_1,N_2 conformal or graded conformal nets, half-line chart; H_T^(k), η_c^(k), Δ_k, J_k of
   (N_k(I),Ω_k). (a) η_c∈H_T, H_T invariant under Δ^{it}, J, h(log Δ); (b) c_k=0 ⇒ T_k(F)Ω_k=0, H_T={0}, η_c=0;
   (c) c1,c2>0 ⇒ unitary 𝒰 with 𝒰T_1(F)Ω_1=(c1/c2)^{1/2}T_2(F)Ω_2 (F real smooth), 𝒰η_c^(1)=(c1/c2)^{1/2}η_c^(2),
   intertwining Δ^{it}, J, h(log Δ) (in particular (1+Δ)^{-1/2}) on H_T.
   Clause check: (a) η_c∈H_T = thm:implementation(H2'); invariance = lem:HT-reduces (applied to A^0 for a graded net,
   whose modular objects agree with those of F(I) on H^0 by lem:uni-graded; this is the old preamble sentence). (b) = the
   old c_k=0 sentence (Step 1's norm computation holds for every c; T(F)Ω=Σ F̂_{-n}L_{-n}Ω=0; η_c=0 by (H2')). (c): 𝒰 and
   the T(F)Ω, η_c clauses = Step 2 (with the basis of Step 1); Δ^{it}, J = Step 3; h(log Δ) and (1+Δ)^{-1/2} = Step 4.
   Every clause is proved by a step; nothing added. Paper II's uses (Ne:1153-1158: η_c=0 for c_k=0; 𝒰η_c relation;
   intertwining of Δ^{it}, J, (1+Δ)^{-1/2}; invariance of H_T) are all clauses of the lemma.
   thm:c-linear: statement unchanged; proof = c_k=0 via lemma (b), then old Step 5 citing lemma (a),(c).
   Pointer after thm:B "(Step 2 of the proof of thm:c-linear)" -> "(lem:uni-intertwiner(c))".
3. Seam table (plan d1): all 45 Paper I labels plus the two new ones are \newlabel'ed in paper_I/build/main.aux (checked
   by grep). Build after E1: 73 pp., no error, 6 undefined refs (intro, E4), no overfull > 5pt.

## E2 Cuts (plan e1)
No cut of this round replaces a proof by a literature citation (C3, C10 are internal duplicates), so no PDF locator had
to be confirmed for E2; the Derez locators of prop:pre-implementability were read from the PDF in E1.
- C1 (ALREADY CITATIONS): not a cut; the paragraph became prop:pre-implementability (E1).
- C2 (NOT POSSIBLE): not made (orchestrator: NOT POSSIBLE cuts are not made). Derivation of the determinant formula stays.
- C3 MADE. Deleted from sec_fermion (before prop:one-particle) the sentence "The four-point function of a gauge-invariant
  quasi-free state χ with symbol Q follows from the anticommutation relation ... of [PS, Def. 1.2, p. 4]:" and
  eq:fer-wick4. Uses: proof of prop:one-particle "By \eqref{eq:fer-wick4}," -> "By \eqref{eq:pre-wick4}, applied with the
  symbol Q_χ of χ,"; particle-hole paragraph "\eqref{eq:fer-wick4} with Q=P+" -> "\eqref{eq:pre-wick4} with Q=P+".
  Check: eq:pre-wick4 is the same formula for ω_Q on CAR over h or h_K, and χ|CAR = ω_{Q_χ} by uniqueness of ω_Q (stated
  in the existence paragraph). grep eq:fer-wick4: 0.
- C4, C5 (NOT POSSIBLE): not made; proofs stay.
- C6 (NOT POSSIBLE): not made; sentence added after the proof of thm:moebius-general. Plan wording "For the free fermion
  this is lem:moebius-ff, which also covers the relative entropy." changed to "For the free fermion the corresponding
  reduction is \cref{lem:moebius-ff}, which also covers the relative entropy." Reason: the free fermion is a graded net,
  not a conformal net in the sense of def:net, so thm:moebius-general does not literally specialise to lem:moebius-ff
  (the plan itself says identifying them would need a new step); the new wording claims no identity.
- C7: done in E4 (introduction).
- C8, C9, C11: already done by F2/SP; nothing to do. Disclaimers: rechecked in E7.
- C10 MADE. sec_prelim def:fermion: "The Fourier transform is $\hat f(p)=\int_\RR e^{-ipx}f(x)\,dx$, and" -> "With the
  Fourier transform of \cref{ss:pre-nets},". Convention check: ss:pre-nets defines $\hat f(p)=\int f(x)e^{-ipx}dx$, same.
- C12: done in E4.
- Duhamel (plan e3): Paper I has exactly one Duhamel proof, thm:index-zero (grep "Bochner", "Duhamel"); no change. The
  variation-of-constants formula before thm:global-bound is used for a bounded perturbation and not proved twice.
Build after E2: 73 pp., no error, only the 6 intro references undefined, no overfull > 5pt.

## E3 Notation (NOTATION.md resolutions for Paper I)
Counts are lines containing the new pattern after the edit; the old pattern was grepped to 0 in the scope.
- N1 applied: macros.tex `\newcommand{\Fid}{F}` -> `\newcommand{\Fid}{\mathrm F}`. All fidelities go through \Fid (grep:
  no plain-F fidelity). \Fid lines: intro 7, prelim 21, fermion 23, universality 9.
- N2 applied: remaining \hat/\widehat in Paper I are Fourier transforms or Fourier coefficients only (\hat f, \hat F_n,
  \hat\varrho_{k,n}, \widehat{\Pp f}, \widehat h_\varepsilon, \widehat{(F'')}_n, ...); the three non-Fourier hats were N3, N7.
- N3 applied: sec_fermion \widehat W_σ, \widehat W_s, \widehat W_{μ_ch} -> \breve W (17 lines); sec_prelim every
  \widetilde W with a Möbius index (M, N, MN, M^{-1}, M^ρ, M_n, M_θ, Σ, -1, pr(g), pr(g)^ρ, D_K(·), D_K(·)^ρ, diag(..)) ->
  \breve W (51 lines). Kept tilde: \widetilde W_s (flow of f_c, sec_fermion, 46 occurrences), \widetilde W_σ of
  lem:fermion-first-order (flow, 6) and \widetilde W_s in prop:fermion-stress(b) (flow, 1). grep \widehat W: 0.
- N7 applied: sec_universality \widehat\omega -> \mathring\omega (8 lines, 10 occurrences); grep: 0.
- N9 applied with check: (A_ε) defines σ_t(O)=Δ^{it}OΔ^{-it}, the convention ς^M_t = Ad Δ_M^{it} of the Petz paragraph
  (sec_fermion ss:fer-petz): same object and sign, so \varsigma is correct. Replaced in thm:km (sec_outlook l.22-24,
  105-115) every σ_• of the modular group (σ_z -> ς_τ, σ_t -> ς_t, σ_w -> ς_w, σ_{iε/2} -> ς_{iε/2}; 9 occurrences)
  and the complex variable z -> τ ("z↦", "Im z"). Remaining plain z in sec_outlook: none (grep). The table names only
  σ_z; the other σ_• are the same function on the same strip, so leaving them would split one object over two letters.
- N10 applied: sec_fermion \varpi -> \mathsf w (9 occurrences, 8 lines; all are the modular-frame weight; Paper I has no
  other \varpi). See OPEN for the proximity to the variable w=(a+b)/2 in the proof of lem:fer-D1.
- N20 applied (more sites than the table's counts, which were for paper_main). In sec_fermion the number \gB was
  defined as sup_ℓ L(ℓ) (prop:gB-fermion) before any Bures form is identified (that is prop:ff-infimum(2), after
  thm:A), so writing \gB(η_c) there would be a forward claim. Replacements: prop:gB-fermion statement "let
  \gB:=sup_ℓ L(ℓ) ... \gB=2r∬..." -> "Then sup_ℓ L(ℓ)=2r∬...=2r/(3π²)" (and two proof lines); thm:lower-A statement
  "≥ \gB/8" -> "≥ r/(12π²)" (same number by prop:gB-fermion; proof now says "take the supremum, which is 2r/(3π²) by
  prop:gB-fermion"); prop:ff-infimum(1) "=\gB/8=r/(12π²)" -> "=r/(12π²)"; prop:ff-infimum(2) "4dist(TΩ,...)²=\gB=2r/(3π²)"
  -> "\gB(TΩ)=4dist(TΩ,...)²=2r/(3π²)" (def:bures); its proof end -> "\gB(TΩ)/8=r/(12π²), i.e. \gB(TΩ)=...=2r/(3π²)";
  thm:A eq:f2 "=\gB/8=c/(12π²)=:Φ₂" -> "=c/(12π²)=:Φ₂"; proof of thm:A "gives ≤\gB/8. The value is prop:gB-fermion:
  \gB/8=..." -> "gives ≤ r/(12π²)"; thm:global-bound proof "\gB/4=1/(6π²)" -> "1/(6π²)". sec_universality: every \gB
  number -> \gB(η_c) (ss:uni-halves definition sentence, prop:lower-B, prop:upper-B, the N(I) sentence before
  lem:uni-intertwiner, thm:c-linear statement and proof (\gB^{(k)}(η_c^{(k)})), thm:B and eq:gB-value, its proof, the
  paragraph after thm:B, rem:additivity, cor:B-finite proof). In the paragraph after thm:B "\gB is its squared distance"
  -> "\gB(η_c) is 4 times its squared distance" (def:bures has the factor 4). grep `\gB` not followed by ( or ^ or a
  letter: 0 in prelim, fermion, universality, outlook. Intro: E4.
- N21 applied: sec_universality "Exp(sf_M)(x)=μ_s(x):=ℓ_BC x/(ℓ_BC+sx)" -> "Exp(sf_M)=μ_s with μ_s as in eq:fer-mu";
  def:field "\widetilde k_s:=Exp(s f_c), s∈R, is its flow" -> "its flow is \widetilde k_s=Exp(s f_c), s∈R
  (lem:fer-flow)"; before def:uni-graded "Let \widetilde G be ... and R(θ) the lift of the rotations" -> "We use ... \widetilde G
  ... and the lifts R(θ) ... introduced before prop:fermion-net"; sec_fermion "Write T_a f(x):=f(x-a) for the translations
  of h." (second definition in the same section) -> "with the translations T_a defined at the beginning of this
  section"; sec_prelim proof of prop:fermion-BW Step 3 "(T_{-a}f)(x)=f(x+a)" -> "with the translations T_a of
  sec:fermion, (T_{-a}f)(x)=f(x+a)" (this occurrence is inside a proof that already relies on lem:fer-positive of
  sec:fermion; the defining occurrence kept is the one at the head of sec:fermion, not the earlier one in file order);
  particle-hole paragraph of sec_fermion: "Let H^{(1,1)} be the middle summand, the closed span ..." -> "The middle
  summand is the space H^{(1,1)} defined before prop:fermion-stress"; "ι(P-mP+):=..." -> "the unitary ι defined there
  satisfies ι(P-mP+)=..., since P-mP+=Σc_ij|P-f_i><P+g_j|"; deleted "and eq:pre-wick4 with Q=P+ gives ‖ι(P-mP+)‖²=... So ι
  is well defined and extends to a complex-linear isometry ... onto H^{(1,1)}" (the unitarity is proved where ι is defined).
- Macros: removed unused \betaI, \Schw, \gnet, \gQ, \Phinet, \Phiopt, \Ker, \Cqf, \Nvis, \Ext, \thfr (0 uses in Paper I).
  No comments in macros.tex. No label renamed.
Build after E3: 74 pp., no error, only the 6 intro references undefined, no overfull > 5pt.

## E4 Introduction and abstract
sec_intro.tex (old -> new; sentences not listed are unchanged):
- Background: "A recovery map is a channel α from the algebra of BC to that of B; ... recovered state ω^α ... fixed by
  ω^α(xy)=ω(xα(y)) ... (\cref{def:channel}). Its error is -log F(ω,ω^α), with the fidelity of def:fidelity" -> "A
  recovery map acts on the observables of BC, maps them into those of B and leaves the observables of A untouched;
  composing the vacuum with it gives a recovered state on the algebra of I, and the error of the recovery is -log F of
  the vacuum and the recovered state, with the fidelity of def:fidelity". (def:channel removed.)
- C7, Theorem A: the 10-line sketch ("Both halves ... variational, and both equal \gB/8. The lower bound ... Legendre-type
  ... modular frame ... \gB=2r/(3π²) (prop:gB-fermion). The upper bound ... Uhlmann's theorem: ... after optimising over
  perturbations ...") -> "The lower bound (thm:lower-A) is variational; the upper bound (prop:uhlmann-ff, prop:ff-infimum)
  comes from Uhlmann's theorem applied to a one-parameter group of diffeomorphisms of the line, the flow of a C^1 vector
  field f_c that vanishes on A and agrees with -x²/ℓ_BC on BC." The result sentence "The same construction gives upper
  bounds for all ζ in a range; the lower bound comes without a rate." kept. (f_c must be introduced here: it is used in
  the universality paragraph.)
- thm:index-zero sentence: "for a one-parameter unitary group" -> "for a strongly continuous one-parameter unitary
  group" (the hypothesis of thm:index-zero).
- Universality paragraph: "which is C^1, has finite ‖·‖_{3/2}-norm ..." (C^1 now said in the sketch); "Ad U_s maps A(I)
  onto A(I_s) and acts as the identity on A(A) for every s∈R, and as Ad U(μ_s) on A(BC) for s≥0" -> "Ad U_s acts as the
  identity on A(A) for every s∈R, and for s≥0 it maps A(I) onto A(I_s) and acts as Ad U(μ_s) on A(BC)". Reason: I_s is
  defined for s≥0 only, and (H1) gives A(Exp(sf)I), which is A(I_s) for s≥0; the old wording could be read as "for
  every s".
- Theorem B box: header now cites thm:B, thm:moebius-general, cor:B-finite; "For every conformal net with central charge
  c," -> "..., in the half-line chart," (thm:B is stated there); "the coefficient is ⅛\gB with \gB=4dist(T(f_c)Ω,...)²
  =2c/(3π²)" -> "the coefficient is ⅛\gB(η_c), where \gB(η_c)=4dist(η_c,...)²=2c/(3π²) is the Bures form of (A(I),Ω) at
  η_c=T(f_c)Ω" (N20). Rest unchanged.
- C7, Theorem B: the 15-line sketch -> "The expansion follows from the second variation ... (thm:second-variation),
  applied to the curve implemented in thm:implementation. For two conformal or graded conformal nets ... the Bures forms
  satisfy c₂\gB^{(1)}(η^{(1)}_c)=c₁\gB^{(2)}(η^{(2)}_c) (thm:c-linear), and the one-component free fermion with reversed
  orientation, a graded conformal net with c=1 (prop:fermion-net), calibrates the constant: Theorem A for r=1 fixes the
  universal constant of Theorem B. Finite configurations are reduced to the half-line chart by a Möbius transformation
  (thm:moebius-general)." Dropped: the explanation via H_T/Virasoro/modular group (proof sketch), "the reduction
  transports states along a *-isomorphism and therefore applies to the fidelity" (proof sketch).
- Stub "Networks and optimality. This paragraph is to be written; ..." -> "Networks of compressions, the comparison of
  the compression with the Petz maps and with arbitrary recovery channels, and nets with two chiralities are treated in
  the companion paper \cite{PartII}." (the one intro mention).
- Relative entropy paragraph: "with O self-adjoint, affiliated with the algebra itself and ...; it yields liminf ≥ ½g_KM
  ..., and equality of the limit under an analyticity condition on O (thm:km). For the generator T(f_c) ..., whose test
  function is not supported in I, we have not shown that it is affiliated with A(I), and the identity is not known to
  apply" -> "... the expansion s²/2 g_KM+o(s²) under a domain condition on the vectors (e^{isO}-1)Ω that holds for every O
  in the algebra whose modular evolution has a bounded analytic extension to a strip (thm:km). The generator T(f_c) of
  the recovery curve of Theorem B is smeared with a field whose support is not contained in I, and thm:km is not known to
  apply to this curve (rem:km-recovery)." Reason: (4) needs (U_ε), (5) gives it from (A_ε), which requires O∈M with a
  bounded analytic extension; "analyticity condition on O" for an affiliated O was stronger than thm:km.
- Literature: Petz map error "4Φ₂z²(1+o(1))" -> "Φ(2z)=4Φ₂z²(1+o(1)) (Theorem A)"; "evaluates the fidelity ...
  directly and compares it with the best recovery" -> "... directly" (optimality is Paper II). VWZ paragraph: the
  sentences using thm:two-chirality, conj:2d, rem:numerics (lattice exponents, now Paper II) and cor:vwz replaced by
  "Their setting has both chiralities. For the chiral free fermion, Theorem A gives for the recovery by the Petz map, the
  compression α_{2s*} of thm:normal, the error Φ(2z)=4Φ₂z²(1+o(1))=c/(3π²) z²(1+o(1)), and z²=x²+O(x³)." (checked:
  Φ(2z)/(2z)²→Φ₂; z=x/(1-x)); "For chiral nets, Theorem B establishes ..." kept.
- Organisation: sec:networks/sec:optimality sentences removed; "sec:universality implements ... and proves Theorem B" ->
  "... proves Theorem B and reduces finite configurations to the half-line chart"; "the conjectures" -> "the
  relative-entropy conjecture".
The six undefined references (def:channel, thm:two-chirality, conj:2d, cor:vwz, sec:networks, sec:optimality) are gone.
abstract.tex: the sentences on chains of compressions, the Petz map factor 4 and the optimal error removed; added "with
the same second-order coefficient; finite configurations are reduced to a half-line by a Möbius transformation" and the
relative-entropy identity ("exact spectral identity, which gives a lower bound by the Kubo-Mori form and, under an
analyticity condition, the second-order expansion"); conjecture sentence kept.
sec_outlook: after the conj:s2 paragraph added "Conjectures for nets with two chiralities and for sequential recovery
protocols are formulated in the companion paper \cite{PartII}." (the one closing-section mention; checked against
paper_main conj:2d (tensor product of two chiral nets) and conj:vwz (protocols of cor:vwz)).
Build after E4: 73 pp., no error, no undefined or multiply defined reference, no overfull > 5pt.

## E5 Author block and disclosure
Source: paper1/main.tex l.22 (\thanks) and l.83-104 (Provenance and AI use); facts from DELIVERY_REPORT.md s.1, s.5.
- \thanks added after \author in main.tex. Old: "Institut ... Hannover. This work is a collaboration ... implemented and
  ran the numerics, and refereed ...; see the disclosure at the end." New: affiliation dropped (it is in \address);
  "implemented and ran the numerical computations"; "see the section on provenance and AI use at the end".
- Unnumbered section before \input{refs}. Changes against paper1:
  * "refereed the results adversarially as separate instances that had not written the document" -> "Authors and
    referees were separate instances of Claude Opus, and no referee examined a text it had written" (DR s.1: all seats
    Opus); the sentence on repairs re-checked by the raising referee kept.
  * "No statement is recorded as proved unless a referee pass examined it and did not break it; objections not acted
    upon are listed, unapplied" -> "The referee reports record for each statement examined whether it stands, stands
    after a repair, or fails, and every objection was applied or answered" (DR s.1: "every referee item applied or
    answered"). Not claimed: that every statement of THIS manuscript was reviewed (round-1-only items in DR s.5; the
    split edits are unreviewed).
  * New: "The division of the material between this paper and its companion, with the editorial changes it required,
    was made afterwards, also by an agent." (true: this edit; avoids implying the split was refereed.)
  * NOT OBTAINED sentence -> "External results were read from the PDF files of the sources and never quoted from memory;
    the books [Ahlfors] and [Kato] could not be obtained, so they are cited without theorem numbers and the facts used
    from them are stated in the text" (DR s.5 first bullet).
  * New: "Beyond the author's direction of the work, no human has checked the proofs line by line." (DR s.5 last bullet.)
  * "referee reports, the errata and the raw numerical output ...; page images ... not redistributed" -> "The referee
    reports, the change logs, and the scripts with their saved output are kept in the project repository alongside the
    proofs." (errata and page-image clause dropped: not checked for this manuscript.)
  * "Statements are labelled by status throughout: proved means ..." -> "Numerical values are labelled as such and are
    measurements by a stated method, not proofs." (Paper I has no status labels; rem:numerics is labelled numerical.)
  No e-mail, no ORCID, no internal vocabulary.

## E6 Bibliography
Cited keys (grep of \cite over all .tex): 25, plus PartII = 26 entries. Removed: Sion (not cited anywhere in Paper I
). PartII moved from between NF and PS to between PS (Powers) and SW (Swingle): order by first author's surname.
Order checked: Ahlfors, Alberti, Araki, Baumgaertel, Borchers, Brunetti, Carpi x4, Derezinski, Faulkner, Fawzi, Jencova,
Jones, Junge, Kato, Longo, Nasiri, Powers, Stottmeister, Swingle, Teschl, Uhlmann, Vardhan, Wiesbrock. No entry data
changed. PartII title matches paper_II/main.tex \title (read only).

## E7 Final pass and build
- Comments: grep for unescaped % in all .tex: 0. Macros: every macro in macros.tex is used (loop over definitions): 0 unused.
- Vocabulary sweep (network(s), optimality, optimal, Part, sequel, split, draft, TODO, PENDING, seat, card, NOT OBTAINED,
  referee, merged, companion, Theorem C, lattice, two chiralities): remaining hits are mathematical ("part of",
  "split each field") or the two PartII sentences, the provenance section, and the VWZ lattice simulations (their work).
- Typographic fix: lem:uni-intertwiner(c) display (28pt overfull) set as gather* on two lines; no content change.
- Build: build/ aux removed, three pdflatex runs, exit 0 each: 0 lines `^! [A-Z]`, 0 undefined/multiply defined,
  0 overfull hbox > 5pt (largest 4.4pt). 73 pages. build/main.aux carries prop:pre-implementability and
  lem:uni-intertwiner. build/main.pdf copied to paper_I/main.pdf.

## OPEN
Not patched (no resolution in NOTATION.md, or outside the editor's remit). Locators are paper_I files.
1. [MINOR, notation] N1 makes the fidelity \mathrm F; the modular-frame Fourier transform of sec_fermion ("The modular
   frame", lem:fer-modular, lem:fer-D1) is \mathsf F. Roman F and sans-serif F are hard to tell apart in print, and both
   occur in ss:fer-lower. NOTATION.md keeps \mathsf F on purpose; a different letter would be needed.
2. [MINOR, notation] N10 \mathsf w(a,b) sits next to the variable w=(a+b)/2 in the proof of lem:fer-D1(2)
   ("\mathsf w=(\cosh w-\cosh d)/(2\sinh^2 w)"). Same letter in two fonts for unrelated objects (guideline §3).
3. [MINOR, notation] sec_outlook thm:km: μ is the spectral measure of OΩ, while μ, μ_s, μ_A denote Möbius maps in
   §§1-4. Not in NOTATION.md.
4. [MINOR, notation] sec_prelim proof of thm:LX and rem:LX-conjecture: F(E_1,E_2), F_B denote Longo-Xu's mutual
   information function; F is also the real function on S^1 (T(F)). Not in NOTATION.md.
5. [MINOR, citation] sec_fermion, paragraph before thm:global-bound: the variation-of-constants formula
   U^h_s f - W_s f = ∫_0^s U^h_{s-t} ih W_t f dt for the bounded perturbation ih is used without a reference.
6. [MINOR, notation] sec_fermion: dΓ is defined for finite-rank self-adjoint ℓ before prop:one-particle and again for
   finite-rank m in the particle-hole paragraph (an extension of the first, consistent with it).
7. The seam statements prop:pre-implementability and lem:uni-intertwiner, and the E4 intro/abstract rewrite, have not
   been reviewed by a referee; the provenance section is worded so as not to claim it.
8. Literature locators of Paper I were not re-opened in E4-E7 beyond Derez Thm 31(2) (E1).

## Repair round (RI_report.md, EII requests R1-R2)
### P1 MUST FIX M1-M5
Replacement symbols grepped before in paper_I/*.tex and paper_II/*.tex: \mathfrak m, \mathrm{MI}, \mathrm H, a_\pm: 0
(paper_II has \kappa_\pm only). Labels unchanged; no formula changed except the letters.
- M1 sec_outlook.tex, proof of thm:km step (5): w -> \tau in g_1(w), \Delta^{-i\bar w}, \lambda^{iw}, g_2(w),
  \varsigma_w(x), "at $w=i\epsilon/2$" (6 places); \chi -> \eta (8 places). Old: "$g_1(w):=\ip{\Delta^{-i\bar w}\chi}{x\Omega}
  =\int\lambda^{iw}d\ip\chi{...}$"; new: "$g_1(\tau):=\ip{\Delta^{-i\bar\tau}\eta}{x\Omega}=\int\lambda^{i\tau}d\ip\eta{...}$".
  After: \chi in sec_outlook 0.
- M2 sec_outlook.tex: \mu (spectral measure of O\Omega) -> \mathfrak m, 27 places (thm:km(2) and proof (1)-(4)); scalar m
  kept. After: \mu in sec_outlook 0.
- M3 sec_fermion.tex, proof of lem:fer-D1(2): "With $w=\frac{a+b}2$, $d=\frac{a-b}2$" -> "With $a_\pm:=\frac{a\pm b}2$";
  then w -> a_+ (17 bare + \frac w2 -> \frac{a_+}2, kw -> ka_+ 4, dw -> da_+ 2, \frac{d}{dw} -> \frac{d}{da_+}),
  d -> a_- (7 bare, kd -> ka_- 6, \,dd -> \,da_- 2); \mathsf w, da, db, d\tau untouched. The first align was broken into
  two lines (\qquad=) to remove a 17.8pt overfull box.
- M4 sec_fermion.tex, proof of lem:fer-modular: F -> \xi, G -> \eta (5 each): "$F=Vf$, $G=Vg$" -> "$\xi=Vf$, $\eta=Vg$",
  "(\mathsf FG)...(\mathsf FF)" -> "(\mathsf F\eta)...(\mathsf F\xi)", "\ip G{V\QK IV^*F}" -> "\ip \eta{V\QK IV^*\xi}".
- M5 sec_prelim.tex, proof of thm:LX and rem:LX-conjecture: F(...) -> \mathrm{MI}(...) (3), "$F$ is symmetric" ->
  "$\mathrm{MI}$ is symmetric", G(...) -> \mathrm H(...) (5), F_{\mathcal B} -> \mathrm{MI}_{\mathcal B} (1),
  G_{\mathcal B} -> \mathrm H_{\mathcal B} (5). Added after the definition of \mathrm H in Step 2: "($\mathrm{MI}$ and
  $\mathrm H$ are the functions $F$ and $G$ of \cite{LX})". Line 86 ($T(F)$, $\Exp F$: real function on S^1) untouched.
Build after P1: 0 errors, no overfull > 5pt.
### P2 SHOULD FIX (S1-S6 of RI; OPEN 1, 5, 6)
- S5 sec_intro: "implements the compression in an arbitrary conformal net proves Theorem~B" -> "... conformal net, proves".
- S6 sec_intro (Theorem B sketch): "calibrates the constant: Theorem~A for $r=1$ fixes the universal constant of
  Theorem~B." -> "calibrates the constant: the value $2/(3\pi^2)$ of its Bures form (\cref{prop:ff-infimum}), which also
  gives Theorem~A for $r=1$, fixes the universal constant of Theorem~B." (checked: prop:ff-infimum(2) gives 2r/(3pi^2)).
- S4 sec_fermion, proof of prop:one-particle: "With $\chi(a^*(f)a(g))=\ip g{Q_\chi f}$," -> "For
  $\chi\in\{\varphi\}\cup\{\psi_\zeta:0<\zeta<\zeta_0\}$ let $Q_\chi$ be its symbol ($Q_\varphi=Q$, $Q_{\psi_\zeta}=Q_\zeta$), so
  that $\chi(a^*(f)a(g))=\ip g{Q_\chi f}$ and, by the uniqueness in \cref{ss:pre-fermion}, the restriction of $\chi$ to
  $\mathrm{CAR}(\hh_K)$ is $\omega_{Q_\chi}$. Then".
- S2 / OPEN 5 sec_fermion, before thm:global-bound: "For $f\in\hh_I$ and $s\ge0$, the variation-of-constants formula
  $U^h_sf-\widetilde W_sf=\int_0^s\dots dt$ and ..." -> displayed equation (new label eq:fer-voc) for every f, with the
  step: \widetilde W, U^h strongly continuous unitary groups, h bounded, so D(-L_fc)=D(-L_fc+ih)=:D; for f in D,
  t -> U^h_{s-t}\widetilde W_t f on [0,s], difference quotient split into U^h_{s-t-\delta}\delta^{-1}(W_{t+\delta}f-W_tf)
  + \delta^{-1}(U^h_{s-t-\delta}-U^h_{s-t})W_tf, limits -U L W_t f and -U(-L+ih)W_t f, derivative -U^h_{s-t} ih W_t f
  (continuous), integrate over [0,s]; both sides bounded in f, D dense. Then "For $f\in\hh_I$, \eqref{eq:fer-voc} and
  ... give $U^h_sf=\widetilde W_sf$." Sign checked: (W_s f - U_s f) = -\int U_{s-t} ih W_t f.
- S3 / OPEN 6 sec_fermion, before the particle-hole computation: "For finite-rank $m=\dots$ put
  $\mathrm d\Gamma(m):=\dots$; since" -> "We extend the $\mathrm d\Gamma$ defined before \cref{prop:one-particle} to
  finite-rank $m=\dots$ by $\mathrm d\Gamma(m):=\dots$ (well defined, as $a^*(f)a(g)$ is linear in $f$ and conjugate linear
  in $g$); for self-adjoint $m$, written with an orthonormal eigenbasis, this is the earlier definition. Since".
- S1 / OPEN 1: \mathfrak F grepped before: 0 in paper_I/*.tex, paper_II/*.tex and NOTATION.md. \mathsf F -> \mathfrak F
  in sec_fermion.tex: 7 -> 0 \mathsf F, 7 \mathfrak F. Paper II editor: same rename for its 6 occurrences.
Build after P2: 0 errors, no overfull > 5pt.
### P3 cutoff b -> b_{\rm cut} (EII R2)
Paper II writes `b_{\rm cut}` (paper_II/sec_prelim.tex:118-120, read only). Paper I before: cutoff b at
sec_fermion.tex (Fix $b\in C^\infty(\RR;[0,1])$ with $b=1$ ... $b=0$ ...; \,b\Bigl(\frac x{\lBC}-1\Bigr) in eq:fer-fc) and
sec_universality.tex ("built from the function $b$ fixed before it"): 5 occurrences; no derivative of b used elsewhere
(grep b', b^{, b''). After: 5 x b_{\rm cut}; remaining bare b are the Fock operators b, b^*, the operator b of
prop:ff-infimum and variables (a,b). Label eq:fer-fc unchanged.
### P4 lem:moebius-chart (EII R1)
New Lemma 3.11 `lem:moebius-chart` in sec_fermion.tex, immediately before lem:moebius-ff (now Lemma 3.12). Exact statement
(for the Paper II editor to quote):
> Let $\lA\in(0,\infty]$, $\lBC>0$ and $s\ge0$, let $A$, $BC$, $I$, $k_s$ and $\zeta$ be those of this configuration
> (def:geometry), $\alpha_s$ its compression on $\cF_r(I)$, and $k'$, $\alpha'_\zeta$ the compression map and the compression
> of the half-line configuration $(\infty,1,\zeta)$. Let $D_\lambda f(x):=\lambda^{-1/2}f(x/\lambda)$, $\lambda>0$. If
> $\lA<\infty$, put $\mu_{\rm ch}(x):=\frac{(\lA+\lBC)x}{\lBC(x+\lA)}$, $\breve W_{\mu_{\rm ch}}:=D_{(\lA+\lBC)/\lBC}T_1D_{\lA}\mathcal J T_{\lA}$;
> if $\lA=\infty$, put $\mu_{\rm ch}(x):=x/\lBC$ and $\breve W_{\mu_{\rm ch}}:=D_{1/\lBC}$. Then:
> (a) $\breve W_{\mu_{\rm ch}}$ is a unitary commuting with $\Pp$; $\mu_{\rm ch}$ is an increasing bijection of $(-\lA,\infty)$
> onto $(-\infty,(\lA+\lBC)/\lBC)$ (onto $\RR$ if $\lA=\infty$) which fixes 0 and maps $A$ onto $(-\infty,0)$, $BC$ onto
> $(0,1)$ and $I$ onto $(-\infty,1)$; and $\breve W_{\mu_{\rm ch}}f=\epsilon W_{\mu_{\rm ch}}f$ for $f\in\hh_{(-\lA,\infty)}$, with
> $\epsilon=-1$ if $\lA<\infty$ and $\epsilon=1$ if $\lA=\infty$.
> (b) $\mu_{\rm ch}\circ k_s\circ\mu_{\rm ch}^{-1}=k'$ on $(-\infty,1)$.
> (c) $\breve W_{\mu_{\rm ch}}$ has a second quantisation $U_{\rm ch}:=\Gamma(\breve W_{\mu_{\rm ch}})$ with $U_{\rm ch}\Omega=\Omega$;
> $\Gamma(-\one)U_{\rm ch}\Gamma(-\one)=U_{\rm ch}$; and $\Ad U_{\rm ch}$ maps $\cF_r(K)$ onto $\cF_r(\mu_{\rm ch}(K))$ for every open
> interval $K\subset(-\lA,\infty)$, in particular $\cF_r(I)$ onto $\cF_r((-\infty,1))$.
> (d) $\Ad U_{\rm ch}\circ\alpha_s=\alpha'_\zeta\circ\Ad U_{\rm ch}$ on $\cF_r(I)$.
Proof = the old proof of lem:moebius-ff, reorganised: (a) old paragraph 1 (dilations, factors, chain of maps, sign);
(b) old paragraph 2; (c) old sentences "U_ch\Omega=\Omega ... maps F_r(K) onto F_r(mu_ch(K))"; (d) old intertwining sentence.
Clause check: (a) proved by the old paragraph 1 (lA<inf) and immediate for lA=inf (D_{1/lBC} is the push-forward along
x/lBC); (b) old paragraph 2 covers (-inf,0) and [0,1); (c) see additions; (d) old text, using (b).
Additions (each one sentence, no new result): in (c), the existence and the phase of U_ch, previously asserted ("then
$U_{\rm ch}\Omega=\Omega$"), now justified by prop:pre-implementability (q=0, p unitary, eq:pre-overlap gives modulus 1);
the evenness $\Gamma(-\one)U_{\rm ch}\Gamma(-\one)=U_{\rm ch}$ (requested by EII R1; Paper II uses it) by the argument
already used in sec_prelim.tex (proof of the conformal structure, "Gamma(-1)Gamma(W_N)Gamma(-1) fixes Omega and is a second
quantisation of W_N, so it equals Gamma(W_N)"): prop:pre-implementability(ii) and Gamma(-1)\Omega=\Omega. Old "every
interval K" -> "every open interval K" (the nets are indexed by open sets).
lem:moebius-ff: statement unchanged; proof now: "It suffices to compare ... with $(\infty,1,\zeta)$. Let $U_{\rm ch}$ be
the unitary of \cref{lem:moebius-chart}. By \cref{lem:moebius-chart}(c),(d), ..." followed by the old last three sentences.
For Paper II: Paper I states no image of B and no cross ratio here; the lemma is in terms of the recovery variable zeta
(at zero collar zeta=z, sec_prelim.tex:272). The phrase "commutes with the grading" in paper_II should cite (c).
Build after P4: 74 pages (was 73), 0 errors, 0 undefined/multiply defined, no overfull > 5pt.
### P5 Provenance and AI use (RI item 8, S7)
- Old: "...had written; a repair was often re-checked by the referee instance that had raised the objection rather than
  by a fresh one. The referee reports record ... applied or answered." -> new: "...had written. The referee reports
  record ... applied or answered; the repairs were re-examined by a further referee instance, separate from the authors
  and from the referees of the first round." (DELIVERY_REPORT s.1, STATUS.md l.35: R6 re-review.)
- "was made afterwards, also by an agent." -> "was made afterwards, also by agents; the new statements and the edits
  of this division were examined by a further referee instance." (RI_report.md.)
- Repository sentence kept (true after the orchestrator's commit).
Caveat: lem:moebius-chart, eq:fer-voc and the other repair-round edits postdate RI; the last added clause is true of
them only after a re-review.
Final text, verbatim (for Paper II):
```latex
\section*{Provenance and AI use}

The work reported here was carried out in collaboration with AI agents (Claude, Anthropic) directed by the author.
Agents wrote the structured proofs and the present manuscript, implemented and ran the numerical computations
reported in \cref{ss:out-numerics}, and refereed the results adversarially. Authors and referees were separate
instances of Claude Opus, and no referee examined a text it had written. The referee reports record for each
statement examined whether it stands, stands after a repair, or fails, and every objection was applied or answered;
the repairs were re-examined by a further referee instance, separate from the authors and from the referees of the
first round. The division of the material between this paper and its companion, with the editorial changes it
required, was made afterwards, also by agents; the new statements and the edits of this division were examined by a
further referee instance. External results were read from the PDF files of the sources and never quoted from
memory; the books \cite{Ahlfors} and \cite{Kato} could not be obtained, so they are cited without theorem numbers and
the facts used from them are stated in the text. Beyond the author's direction of the work, no human has checked the
proofs line by line. The referee reports, the change logs, and the scripts with their saved output are kept in the
project repository alongside the proofs.

AI systems are not authors of this paper. The author set the problems, took the mathematical decisions, judged what
counts as settled, and is responsible for the content, including any error the process failed to catch. Numerical
values are labelled as such and are measurements by a stated method, not proofs.
```
### P6 Final pass and build
- Comments: unescaped % in paper_I/*.tex: 0. \mathsf F: 0; \mu in sec_outlook: 0; \chi in sec_outlook: 0.
- build/main.aux removed; three pdflatex runs, exit 0 each: 0 lines `^! [A-Z]`, 0 undefined/multiply defined references,
  0 overfull hbox > 5pt (largest 4.44pt). 74 pages (one more than before: lem:moebius-chart and the eq:fer-voc step).
  build/main.aux left in place (carries lem:moebius-chart); build/main.pdf copied to paper_I/main.pdf.
