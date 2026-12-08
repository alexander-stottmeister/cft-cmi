# F1 notes (final editor) — not for the manuscript

Build: `cd cft_cmi/paper_main && mkdir -p build_F1 && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_F1 main.tex`

## F-1 Introduction and abstract against the sections
Every intro/abstract claim compared with its target as it reads now. Changes (sec_intro line numbers after the move of the theorem declarations, i.e. old minus 5):
1. sec_intro l.3-6 -> main.tex preamble: the four `\newtheorem*` (introA, introB, introthm, introconj) moved after `\newtheorem{conjecture}`, i.e. under `\theoremstyle{plain}`. Note: in their old place the active style was `definition` (the last `\theoremstyle` of the preamble), so the intro statements were set upright; they now match the body theorems (italic). Typographic only.
2. l.18-26 (thm:LX): old "computed ... for the r-component free chiral fermion [Thm 3.18] and transferred it to finite-index subnets and their finite-index extensions [Thm 4.2]. For these nets one obtains (thm:LX)" -> "computed ... [Thm 3.18]. For this net one obtains (thm:LX)"; subnets/extensions and the conjecture now in a separate sentence pointing to rem:LX-conjecture. Reason: thm:LX is for F_r only.
3. Global-bounds introthm: "For every r and every zeta>0 ... For r=1 and 0<=zeta<pi sqrt6" -> "For every r>=1 ... For every r>=1 and 0<=zeta<pi sqrt(6/r)". Reason: thm:global-bound, cor:cubic now for r>=1.
4. Implementation sentence: "maps A(I) onto A(I_s), acts as the identity on A(A) and as Ad U(mu_s) on A(BC) for s>=0" -> onto/identity "for every s in R", Ad U(mu_s) "for s>=0". Reason: thm:implementation (H1) has exactly these ranges.
5. "The ratio g_B/c is the same for all conformal nets and graded conformal nets" -> "c_2 g_B^(1) = c_1 g_B^(2), so g_B/c is the same for all of them with c>0". Reason: thm:c-linear.
6. "the free fermion with one component, a graded conformal net with c=1" -> "the one-component free fermion with reversed orientation, F_1^rho of prop:fermion-net, a graded conformal net with c=1". Reason: thm:B proof uses F_1^rho (positive energy only after orientation reversal).
7. Two-corner sentence: added "and in strengths from a compact set" (thm:two-corner-uniform quantifies over compact Z).
8. All-channel sentence: "the best second-order bound obtained in this way equals the minimum of a convex second-order functional over Cqf" -> lower bounds cite thm:all-channel(1),(2); the duality (3) stated as sup over test operators = min over Cqf, minimum attained, "an identity between two second-order functionals and makes no statement about -log F"; the upper bound is announced as "in exact fidelity".
9. exact-upper introthm: "Phi_opt(z) <= (1-theta)Phi_2 z^2(1+o(1))" -> "limsup_{z->0} z^{-2} Phi_opt(z) <= (1-theta) Phi_2"; "the angle" -> "the smallest angle". Reason: thm:exact-upper(2) and the definition of theta_fr.
10. Numerics after exact-upper: now "supported only numerically: a single computation in a spectral discretisation with an ultraviolet taper gives 0.0143, a single value with no uncertainty estimate and no proved direction; ... 0.384 +- 0.003 (single method, no proved direction)". Reason: rem:theta-numerics(1),(2).
11. KM sentence: "T(f_c) ... is not affiliated with A(I), so this identity does not apply" -> "we have not shown that it is affiliated with A(I), and the identity is not known to apply to this curve". Reason: rem:km-recovery (R5 B3).
12. s2 numerics: added "where the uncertainty is the spread of two extrapolations" for 0.0837(5) and "neither extrapolated value has a proved direction". Reason: rem:numerics(1),(2).
13. VWZ: "[eq. (2.13) and Fig. 5, p. 13]" -> "p. 12" (printed p.12 = PDF p.13, read with pdftotext from refs/VWZ_2307.14434.pdf); "[Sec. 5, p. 44]" -> "[Sec. 5, pp. 43--44]" (as in sec_networks); "the two-chirality law for a general two-dimensional theory is conj:2d" -> "For the tensor product of two chiral conformal nets, one for each light ray, the corresponding law, with a sign fixed by the orientation conventions, is conj:2d".
14. abstract.tex: "the compression is not second-order optimal if one explicit operator is nonzero, as numerics indicate" -> "An upper bound on the optimal error in exact fidelity shows that the compression is not optimal at second order if one explicit operator is nonzero; that it is nonzero is supported only numerically."
Checked OK without change: Theorem A display (thm:A); linear bound (thm:linear-bound); Theorem B display and finite-configuration sentence (thm:B, cor:B-finite); network-law display (thm:kernel, thm:network-ff, thm:network-c: canonical-order product, every net); protocol sentences are stated for the free fermion (thm:general-rule, thm:corner-calculus, thm:state-schwarzian, thm:rigidity); cor:vwz / conj:vwz; introthm(prop:petz-not-optimal, thm:two-chirality); conj:s2; defect c/6 z + O(z^2); abstract otherwise. The intro does not mention prop:network-global or rem:additivity (nothing to weaken).

## F-2 Cross-section leftovers
1. sec_prelim l.67-69 (ss:pre-nets, before eq:pre-vir): old "The projective representation U of Diff+(S^1) determines operators L_n, n in Z, with the following properties [CW pp.6-7, 10-11]" -> "U arises from a unique positive-energy unitary representation of the Virasoro algebra on H_fin [CKLW Thm 3.4, p.19], and L_n denote the images of the Virasoro generators (lem:uni-cklw(a)). They have the following properties [CW ...]". Reason: same definition as l.81-85 and lem:uni-cklw(a). CHANGED.
2. sec_prelim l.74 (def:net area, eq:pre-vir): "for a number c>0" -> "for a number c, the central charge of the net. Since L_2 Omega = L_0 Omega = 0 (lem:TT-norm(a)), eq:pre-vir gives ||L_{-2}Omega||^2 = <Omega,[L_2,L_{-2}]Omega> = c/2, so c>=0." Reason: the trivial net (c=0) was not excluded; c>=0 is what the axioms give. Uses of c>0 checked: sec_intro l.133 and thm:c-linear (sec_universality l.409) say "with c>0" for the ratio g_B/c and handle c_k=0 separately (OK); sec_fermion l.669 and sec_networks l.109 use c for other objects (integration constant; Moebius entry, see F-3). No proof assumes c>0. CHANGED.
3. sec_optimality prop:petz-not-optimal(3) (l.46): "For r=1 and 0<=z<pi sqrt6" -> "For every r>=1 and 0<=z<pi sqrt(6/r)". Reason: its proof is "thm:global-bound at zeta=z", and thm:global-bound holds for r>=1. CHANGED. l.70 (proof) OK. thm:exact-upper "Let r=1, so Phi_2=1/(12 pi^2)" (l.783): OK, the theorem is for r=1 by design. No other r=1 form of the global bound found (grep sqrt6).
4. sec_universality rem:uni-H3: "the functional theta of Step 1" -> "the functional \dot\omega of Step 1" (thm:second-variation Step 1 defines \dot\omega). CHANGED.
5. Leftovers of the rename K -> X (symbol declared as X, used as K): sec_prelim l.335-336 (lem:pre-fid-props(c): e^{tK} -> e^{tX}); l.410 (S K Omega -> S X Omega); l.518-526 (e^{isK'} -> e^{isX'}); l.532-533 (1+sK, 1-sK -> X); sec_universality proof of prop:upper-B/lower-B (x=1+sK, K in A(I)_sa -> X); sec_fermion prop:ff-infimum proof l.929-931 (K in M_sa -> X). CHANGED (pure renaming of a bound variable to its declared name).
6. References to the unlabelled implementability / Reeh-Schlieder paragraphs and to rem:pre-fermion-c: sec_fermion l.124 "Reeh--Schlieder property in def:fermion" -> "Reeh--Schlieder paragraph of ss:pre-fermion"; l.385 "implementability criterion of def:fermion" -> "items (i) and (ii) of ss:pre-fermion"; l.814 "Lie f ... as in def:fermion" -> "as in rem:pre-fermion-c"; l.845 "p, q of def:fermion(iii)" -> "of item (iii) of the implementability paragraph in ss:pre-fermion"; l.867 "def:fermion(i)" -> "item (i) of the implementability paragraph in ss:pre-fermion"; sec_networks l.689 and sec_optimality l.737 likewise. Reason: wrong targets (the definition ends before these paragraphs). CHANGED.
7. Checked OK: refs to thm:LX (only intro, prelim), rem:additivity (conditional on strong continuity, stated in the remark), prop:network-global (hypothesis 2s^2 zeta_Sigma^2/(12 pi^2)<1, no pi sqrt3 anywhere), thm:network-c and the closing paragraph of sec_networks (protocols free fermion only), thm:c-linear uses (sec_universality l.471-487, sec_networks l.1118), thm:index-zero uses, conj:2d / conj:vwz / rem:km-recovery wording in sec_outlook.

## F-3 Notation audit
Table (object class -> symbol used manuscript-wide; macro in macros.tex where one exists):
| object | symbol | macro / where introduced |
|---|---|---|
| cross ratio | z | \zcr, eq:z (intro l.11 with forward ref) |
| recovery variable | zeta | eq:zeta (intro l.72) |
| Petz-to-compression parameter s* = l_C/l_B | s_* | \sstar (intro l.53) |
| compression family / maps | k_s, alpha_s, mu_s | intro l.61-67, thm:normal |
| rotated Petz maps, Petz map | alpha^P_t, alpha^P | prop:petz-borchers |
| Borchers unitaries | U_B(sigma) | \Bor |
| compression field | f_c | \fc, eq:uni-fc / intro l.88 |
| frame function | beta_I | \betaI (intro l.151) |
| network error / kernel | Phi_net, Lambda(y) | \Phinet, \Ker (intro l.152-160) |
| Phi_2 = c/(12 pi^2) | Phi_2 | \ftwo (intro Theorem A) |
| Bures / KM / Q forms | g_B, g_KM, g_Q | \gB, \gKM, \gQ |
| optimal error, feasible set, theta | Phi_opt, C_qf, theta_fr | \Phiopt, \Cqf, \thfr |
| fidelity, relative entropy, CMI | F, S(.||.), I(A:C|B) | \Fid, \relent, \CMI |
| interval symbol | Q_K | \QK |
| Hardy projections | P_+, P_- | \Pp, \Pm |
| half-density push-forward | W_gamma | \Wpush |
| Lie derivative on half-densities | frak L_f | \Lie (rem:pre-fermion-c) |
| HS limit of P - W*PW | frak G | (lem:fer-Gamma) |
| Moebius matrix entries | sans-serif a,b,c,d | sec_prelim, sec_networks |
| self-adjoint test elements of M / M' | X, X' | thm:second-variation, thm:three-faces |
Changes (all renamings of bound variables or local symbols; no statement content changed):
1. sec_prelim lem:pre-fid-props(b) proof (l.325-326) and thm:three-faces Step 3 (l.445-451): vector zeta -> v (zeta is the recovery variable).
2. sec_outlook thm:km(5) proof (l.99-107): vector zeta -> chi.
3. sec_prelim kernel bounds before lem:pre-pushforward (l.939-956) and in its proof: kappa_gamma -> \varkappa_gamma, Lambda -> eta_2, eta -> eta_0, delta -> eta_1 (lambda_0 kept), aligned with lem:fer-HS; Lambda is reserved for the corner kernel, delta for point masses.
4. sec_fermion lem:fer-HS: c:=inf gamma' -> lambda_0 (c is the central charge).
5. sec_prelim proof of prop:fermion-stress(c) (l.1189, 1195): alpha_s:=Ad Gamma(W_push Exp(sf)) -> beta_s (alpha_s is the compression).
6. sec_networks proof of lem:pm-schwarzian (l.109-110, 139): italic a,b,c,d,c_0 -> sans-serif (as at l.214; c is the central charge).
7. sec_networks l.654, 670, 699: E_I G_sigma E_I, E_I G_tot E_I -> \mathfrak G (declared as \mathfrak G at l.609, 658).
8. sec_optimality l.253, 333: set variables X,Y in Q_{XY} -> \mathcal X, \mathcal Y (X,Y are channel data in the same paragraph); blocks Q^alpha now indexed by \mathcal X,\mathcal Y in {A,BC}.
9. sec_optimality thm:UH proof (l.735, 748, 752): "PR_z P" -> "P\mathsf R_z P" (R_z was renamed \mathsf R_z, three leftovers).
10. sec_optimality thm:exact-upper(3) proof: Lambda_u -> \mathsf L_u (Lambda is the corner kernel).
11. K -> X leftovers: see F-2 item 5.
Left as is (recorded): Lambda_K (lift of the dilation group, sec_prelim l.1244-1246, local to prop:fermion-BW); X for one-particle operators P_+UP_+ in thm:overlap/thm:index-zero and sec_networks l.385 (local, declared); zeta and z both used in the proof of thm:exact-upper (equal in the half-line chart with l_BC=1, stated at the start of ss:opt-exact). No new macros were needed.

## F-4 Literature
- Cited keys (grep of every \cite in abstract.tex, sec_*.tex) = bibitem keys of refs.tex: 26 = 26, no uncited entry, no missing key. Order alphabetical by first author (Ahlfors, Alberti-Uhlmann, Araki, Baumgaertel..., Borchers, Brunetti..., Carpi-Del Vecchio..., Carpi-Kawahigashi-Longo, CKLW, Carpi-Weiner, Derezinski, Faulkner..., Fawzi-Renner, Jencova-Petz, Jones, Junge..., Kato, Longo-Xu, Nasiri-Furuichi, Powers-Stormer, Sion, Swingle-Wang, Teschl, Uhlmann, Vardhan-Wei-Zou, Wiesbrock): OK.
- Referee locators: R2 B.3 FHSW eq.(8) p.4 (applied before F1, sec_fermion l.57: OK); R3 Teschl "p.97 after eq.(3.52)" (applied: OK), CKLW Sec.3.2 p.16 (applied: OK); R5 B13 VWZ eq.(1.3) p.3, Fig.5 p.12 in sec_optimality/sec_outlook (applied: OK), BJL Lemma 3.3 + Prop 3.4 p.10 and Cor 5.4 pp.22-23 (applied: OK); R4 VWZ Sec.5 pp.43-44, Fig.24, eq.(5.9) p.47 (OK).
- CHANGED: sec_intro VWZ "[eq.~(2.13) and Fig.~5, p.~13]" -> "p.~12" (verified: refs/VWZ_2307.14434.pdf, PDF p.13 carries footer "- 12 -", eq.(2.13) and Figure 5 caption on it); "[Sec.~5, p.~44]" -> "[Sec.~5, pp.~43--44]".
- Ahlfors (sec_fermion l.671: partial-fraction expansion of tanh, stated) and Kato (l.988: additivity of the Fredholm index under products, invariance under compact perturbations, stated) are cited without theorem numbers: OK.
- No internal documents in the bibliography. No citation added.

## F-5 Clean-manuscript and style pass
Grep sweep over abstract.tex, sec_*.tex for: plan, card, phase, seat, referee, repair(ed), corrected, previously, TODO, clearly, obviously, easy to see, standard argument, well known, straightforward, it can be shown, follows immediately, trivially, remarkable, crucial, notably, note that, recall that, LaTeX comments (%), signposting ("in this section we", "we now turn"), promotional words. Hits only "up to a phase" (technical), "essentially self-adjoint" (technical), "indeed" (followed by the argument), "single method" (plain description in rem:theta-numerics, rem:numerics, intro). No LaTeX comments.
Changes:
1. sec_fermion l.19-20: "on the whole line eq:fer-What carries the sign of 1-sigma x/l_BC, which is what makes the following lemma true" -> "on the whole line the factor in eq:fer-What carries the sign of 1-sigma x/l_BC, and the following lemma uses this sign".
2. sec_intro l.47: "Natural candidates are" -> "Candidates are".
3. sec_networks l.221: "we simply write" -> "we write".
4. sec_prelim l.1176: "(note rho_* rho_* f = f)" -> "(with rho_* rho_* f = f)".
5. sec_intro: "these statements are not used here" (my own interim wording) not kept.
Kept on purpose: scope sentences "not established here" (sec_networks l.1080, 1156), "not settled here" (sec_optimality l.245), "not proved here" (sec_outlook l.130, 149), "we have not shown" (sec_outlook l.122, intro): they state the proved range of a result, which the mandate forbids strengthening. No proof shortened.

## F-6 Typesetting
Baseline: 89 overfull hboxes wider than 5pt (log parsed with file attribution). All removed; final: 0 wider than 5pt (21 boxes of at most 5pt remain).
Means used (no \sloppy, no font changes, no change of math content): \[..\] -> align*/gather*/multline*/split where a display was too wide (sec_prelim lem:TT-norm(b) proof, eq. after (1-w)^4, cross-ratio lemma (b), Fid definition, thm:three-faces Steps 1/3, thm:LX display, proof of lem:pre-restricted-type kernel argument; sec_fermion eqs. at l.86-91, 143-146, 215, 227, 275, 564, 647, 733, 739, 796; sec_universality l.160, 435, 554, 602 (multline), sec_networks eq:net-parabolic (\dfrac -> \frac), eq:net-frame (gathered inside the labelled equation, label kept), l.395, 739, 1014, 1048, 1107; sec_optimality eq:opt-Cqf (split inside the labelled equation), eq:opt-gram (gathered), l.426, 461, 541, 611, 789, 829); long inline formulas moved to unnumbered displays (about 35 sites in all sections); about 15 sentences reflowed (word order only). The D^(1)/nu expression in sec_networks (proof of thm:kernel) is now written as a fraction instead of [..]^{-1} (same expression). In thm:all-channel(3) the clause "the minimum being attained" now precedes the displayed identity ("The minimum below is attained, and"). In the definition of theta_fr the "\in[0,1]" moved from the display into the following text ("a number in [0,1]").
Labels: no duplicates (sort|uniq -d on all \label); no label renamed; equation numbering by section (\numberwithin), theorem-like environments share the theorem counter within sections. \cref/\Cref: no plain \ref; no sentence-initial lowercase \cref. Keywords and MSC 2020 present in main.tex.
Clarifications made while reflowing (wording only): sec_outlook thm:km(5) proof "let n in N and chi in E_Delta([1/n,n])H" (n was implicit); sec_prelim prop:fermion-net Step 3 "Let D_c be as in lem:fer-HS".

## F-7 Final build
Three pdflatex runs in paper_main/build_F1: 0 lines '^! [A-Z]', 0 '(Reference|Citation).*undefined', 0 'multiply defined', 0 overfull hbox wider than 5pt (21 overfull boxes of at most 5pt, 7 underfull). No other LaTeX warnings in the final run. 113 pages (baseline 110; the increase comes from the new displays). Nothing copied outside paper_main/.
Late change: abstract.tex "the second-order error is a positive definite quadratic form in the corner strengths with an explicit kernel" -> "is c times a quadratic form in the corner strengths with an explicit positive definite kernel" (with c >= 0 allowed in def:net, the form vanishes for c = 0; thm:kernel proves positive definiteness of the kernel).

## OPEN
No mathematical problem that needs a change of a statement or proof was found in this pass. Items for the orchestrator:
1. MINOR sec_universality / sec_networks: with c = 0 now allowed (def:net), Theorem B and thm:network-c hold trivially for the trivial net; no statement claims c > 0 except "g_B/c ... with c > 0" (thm:c-linear), which is correct. No action needed; recorded because def:net changed.
2. MINOR sec_prelim prop:fermion-BW (l.~1255): Lambda_K denotes the lift of the dilation group while Lambda is the corner kernel elsewhere; local, left as is.
3. MINOR rem:theta-numerics(2): "a tolerance chosen after the data were known" is a disclosure that the h^p fit selection is post hoc; content unchanged (not a typesetting matter).
