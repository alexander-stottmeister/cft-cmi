# R7 report — whole-manuscript audit (REF-PM-7, opus), 2026-12-07

Object: /Users/alex/Documents/claude-team/cft_cmi/paper_main/ (main.tex and all inputs). Build: build_R7/.
Standard: USER_GUIDELINE.md; PAPER_BRIEF.md 5,6,8; REFEREE_BRIEF.md. Scripts/outputs: R7/.

## 0. Must fix before delivery
M1 [FALSE LITERATURE CLAIM] sec_prelim.tex:859-861 (rem:LX-conjecture) — "the coefficient is printed as $6r$ in
\cite[Thm.~4.1\,(4) and Thm.~4.2\,(1)]{LX}, while the formula for $G$ displayed in \cite[Thm.~4.1\,(4)]{LX} has the
coefficient $\frac r6$". The page images of refs/LongoXu_1712.07283.pdf print $\frac r6\ln|b-a|$ in both places
(R7/png/lx22zoom-22.png, R7/png/lx25zoom-25.png at 220 dpi). The text layer reads "r" and "6" on separate lines, which is
probably where "6r" came from (R1 F4, W1 and R6 all relied on the text layer). Replace with: "with
$G_{\mathcal B}((a,b))=\frac r6\log\abs{b-a}$ on intervals of the circle [Thm. 4.1(3),(4),(6), pp. 21-22, and
Thm. 4.2(1), p. 25], in agreement with [Def. 3.17 and Thm. 3.18, p. 21]."
M2 [UNDEFINED SYMBOLS] sec_fermion.tex:401 (rem:fer-halfline) — "$\beta=\lBC^{-1}$, $\alpha/\beta=s$": $\alpha$ and $\beta$ are not
defined (the proof of thm:trace-norm uses $m_0,m_1$), and both letters collide with $\alpha_s,\beta_s$. Replace with
"$m_0=\lBC^{-1}$, $m_1/m_0=s$".
M3 [LEFTOVER SYMBOL] sec_fermion.tex:849 (proof of lem:fer-Gamma) — "$c\ge C^{-1}$": $c$ is a leftover of the renaming
$\inf\gamma'\to\lambda_0$, and $c$ is the central charge. Replace with "$\lambda_0\ge C^{-1}$".
M4 [DANGLING POINTER] sec_networks.tex:45 — "for $K=I$ these are $y$ and $\betaI$ of \cref{def:geometry}": def:geometry
(sec_prelim) defines neither $y$ nor $\beta_I$. They appear first in sec_intro:153 and sec_networks:385. Either define
$y=\log(\ldots)$ and $\beta_I$ in def:geometry, or replace the pointer with "of \eqref{eq:net-frame}"
(\cref{ss:net-kernel}).
M5 [PROOF/DEFINITION MISMATCH] sec_prelim.tex:219-222 (lem:TT-norm(d) proof) — "$\frac{48\pi^2}c\norm{T(f_k)\Omega-\ldots}^2$"
divides by $c$, but def:net (l.74-78) now allows $c=0$. Add "If $c=0$ then $T(f)\Omega=0$ for all such $f$ and the claim
reduces to ...; let $c>0$." Or prove finiteness of $\int p^3|\hat f|^2$ directly from $\norm f_{3/2}<\infty$, which does
not involve $c$.
M6 [CROSS-PART INCONSISTENCY, the weaker bound advertised] thm:global-bound (sec_fermion.tex:1043-1058; intro
l.94-100) gives $\Phi(\zeta)\le-\frac12\log(1-r\zeta^2/(6\pi^2))$ on $\zeta<\pi\sqrt{6/r}$. prop:network-global
(sec_networks.tex:935-993; PDF p.87, Prop. 5.17), taken with $M=1$, gives
$\Phi(\zeta)\le-\frac r2\log(1-\zeta^2/(6\pi^2))$ on $\zeta<\pi\sqrt6$ for every $r$. Since $(1-x)^r\ge1-rx$, this is
the stronger bound for every $r\ge2$, and it holds on a range that does not shrink with $r$. The paper states both and
never relates them. The introduction, prop:petz-not-optimal(3) and cor:cubic all quote the weaker one. Repair: prove
thm:global-bound through the $r$-fold factorisation $\det(1-V^*V)=\det(1-V_1^*V_1)^r$ (as in Step 3 of
prop:network-global), state $-\frac r2\log(1-\zeta^2/(6\pi^2))$ on $[0,\pi\sqrt6)$, and adjust cor:cubic and the
intro. At minimum, add a remark that prop:network-global with $M=1$ improves thm:global-bound for $r\ge2$.
M7 [INCONSISTENT CONSTANT] The bound on $\abs{\varkappa}$ is stated twice for the same kernel:
"$\abs{\varkappa}\le3\eta_2/(2\lambda_0)$" (sec_fermion.tex:346, lem:fer-HS) and "$\abs{\varkappa_\gamma}\le\eta_2/\lambda_0$"
(sec_prelim.tex:958). Keep one (the prelim paragraph l.953-969 duplicates fermion l.342-366, so delete it and cite
lem:fer-HS), and make sure the constant is the one that is proved.
M8 [NOTATION COLLISIONS INSIDE ONE ARGUMENT] (guideline 3; the worst ones, renames in §2):
(a) sec_fermion.tex:905-949: $\mathfrak L_O$ (real subspace) and $\mathfrak L_f=\Lie f$ (Lie derivative) both occur in
the proof of prop:ff-infimum;
(b) sec_fermion.tex:908-929 (lem:fer-wick): $B\in\cF_r(O)_\sa$ next to the interval $B$, and $b\in\cF_r(I')_\sa$ next
to the Fock operators $b,b^*$;
(c) sec_optimality.tex:78: "$C$ denote complex conjugation" while $C$ is the interval of def:channel in the same
section;
(d) sec_optimality.tex:504-544 (thm:all-channel): "Let $r=1$" while $r$ is the summation index in
$\mathsf T(\tau)=\sum_r\tau_r\ldots$;
(e) sec_optimality.tex:620: $\mathcal H:=\mathfrak S_2(P\mathfrak h,P^\perp\mathfrak h)$ has the glyph of the Fock space
$\cH$ used in the same section;
(f) sec_outlook.tex:103-106 (proof of thm:km(5)): auxiliary functions $\Phi(w),\Psi(w)$ two paragraphs before
$\Phi_\cA$, and $\sigma_s$ (a spectral measure, l.79) next to $\sigma_z(O)$ (the modular extension) in the same theorem.

## 1. Abstract and introduction against the body
Checked statement by statement (label, hypotheses, range, constant):
- Abstract: $\frac c6\log(1+z)$ (= thm:LX with $c=r$), the $*$-isomorphism (thm:normal), $\frac c{12\pi^2}z^2$ (thm:A),
universality (thm:B), the network law with a positive definite kernel (thm:network-ff, thm:network-c, thm:kernel(e)), the
Petz factor 4 (prop:petz-not-optimal), the conditional non-optimality (thm:exact-upper, rem:theta-numerics) and conj:s2.
All OK.
- Intro: Theorem A, the global bounds, thm:index-zero, the implementation ranges, Theorem B with cor:B-finite,
thm:c-linear, the network law, thm:two-corner-uniform, cor:vwz, prop:petz-not-optimal, thm:two-chirality,
thm:all-channel(1)-(3), thm:exact-upper, thm:km (l.227-233), rem:km-recovery, conj:s2, rem:numerics (0.083(2), 0.0837(5),
l.240-243), conj:2d and conj:vwz all match the body. The one exception is M6: the intro global bound is the weaker of
the paper's two bounds.
- Intro l.268: $2\Phi(2z)=\frac2{3\pi^2}z^2(1+o(1))$ agrees with rem:numerics(3) at $t=0$:
$\Phi_2(4+4)=8/(12\pi^2)$.
- Literature claims in the intro (§3 has the locators) are faithful, except: l.25 "conjecture ... [Rem. 4.3, p. 25]".
The conjecture is the unnumbered paragraph after Remark 4.3 (Rem. 4.3 is about topological entropy). Replace with
"[p. 25, after Rem. 4.3]" here and at sec_prelim:863.
- MINOR abstract l.2 / intro l.7-9: "z the cross ratio", while intro l.9 says "$1+z$ is the cross ratio of the four
endpoints". Two different quantities are both called "cross ratio" (outlook l.227 adds a third, $\mathsf x$). Replace
the abstract with "$z=\ell_A\ell_C/(\ell_B(\ell_A+\ell_B+\ell_C))$" or "$z$ a cross-ratio variable".

## 2. Notation
I built my own symbol table while reading every file (R7/worklog.txt, about 60 entries). Collisions inside one argument are
listed in M8. The remaining collisions, by severity, with proposed renames:
1. Hat overload, sec_universality:571-598 and sec_networks: $\hat f$ is the Fourier transform, while $\widehat f$, $\widehat I$,
$\widehat\omega$ are transported objects; there are also $\widehat W_\sigma$, $\hat b$, $\hat\zeta_j$ and $\widehat U(s)$.
Rename the transported objects with a tilde-free subscript ($f^\mu$, $I^\mu$).
2. $\mathcal F$ is the Fourier unitary (sec_fermion:661ff) and also the glyph of $\cF_r$. Use $\mathscr F$ or $\mathcal U_{\rm F}$.
3. $W$ family: $\widetilde W_M$ (Möbius), $\widetilde W_s/\widetilde W_\sigma$ (implementer), $\widehat W_\sigma$ (Borchers),
$\widehat W_{\mu_{\rm ch}}$, $W_\gamma$, $W_t$. The same letter and the same kind of index carry different objects.
4. The same object has several names:
 - $P_-\mathfrak G P_+$ is called $b$ (fermion:946), $b$ (networks), $M$ (opt lem:opt-duhamel) and
 $-P_-\Lie{\fc}P_+$; $P,P^\perp$ also stand for $P_\pm$.
 - The modular frame is $\mathcal FV$ (fermion) and $\mathfrak M$ (networks:389).
 - The intertwiner is $\Psi$ (uni:432) and $\mathcal U$ (networks:1149).
 - The Klein twist is $\Upsilon$ (prelim:650) and $Z$ (uni:370).
5. Objects defined twice:
 - $g_Q$ (networks eq:net-gQ and opt eq:opt-gap); their equality is never stated.
 - $g_{\rm B}$, as a function of a vector (def:bures) and as a number (prop:gB-fermion:766).
 - $\mu_s$, $\widetilde k_s$, $\widetilde G$, $R(\theta)$, $T_a$, the Fourier transform (prelim:103 and :596), and
 eq:uni-fc = eq:fer-fc.
6. Letters with many meanings:
 - $F$: fidelity, vector field, LX's $F(E_1,E_2)$.
 - $\Phi,\Psi$: unit vectors (prelim:349) and the error function.
 - $S$: Tomita operator and $S(\cdot\|\cdot)$.
 - $z$: cross ratio, one-particle vector (prelim:612), circle point, sign $z(t)$.
 - $Z$: Derez $Z$, real space, $(X,Z)\in\mathcal C_{\rm qf}$, skew $Z$ in Ext.
 - $T$: stress tensor, $T_{-a}$, $T_k$.
 - $\delta$: dilation, element of $D_c$, Dirac mass; in lem:net-canon $\delta_k$ and $\delta_{x_k}$ appear together.
 - $V$: four operators.
 - $A,B,C$: intervals and operators ($A:=P_+UP_-$; $A_2,B_1$; $C$ conjugation; $C_i$).
 - $E$: five projections.
 - $c$: dummy variable at fermion:223, 536, 676 and BJL's $c(\cdot)$ at opt:186.
 - $\iota$: isometry and homomorphism.
 - $\mathcal E$: extension class and partial trace.
 - $\theta$ (grading) next to $\theta_{\rm fr}$.
 - $\varpi(a,b)$ (fermion:663) and $\varpi=e^{-|y|/2}$.
 - $\varsigma$: small parameter and modular group.
 - $\mathsf B$: chain and self-dual field.
 - $\mathsf L(\ell)$ and $\mathsf L_u$.
 - $\Phi_2$ (constant) and $\Phi^{(2)}$ (two-step error, cor:vwz).
 - $\Phi_2=0.00844(2)$ (rem:numerics(1)) also names the measured number, while $\Phi_2:=c/(12\pi^2)$.
 - $\eta_c$ with an italic $c$; $\omega$ as a real variable (fermion:666-679).
 - $f'$ as a second field (uni:135, 220) while the prime means derivative.
7. The notation table promised by F1 exists only in the council notes, not in the paper. For a 113-page paper, a
one-page table of the main symbols would help the reader.

## 3. Citations and bibliography
Method: R7/extract.py writes a per-page text layer of every refs/ PDF to R7/txt/; R7/loc.sh finds each locator by page.
I rendered page images (R7/render.py, R7/png/) wherever a formula mattered: LX pp. 21, 22, 25; VWZ p. 12; FHSW p. 5;
AU p. 6. Citations by file and line: R7/cites.txt (163 distinct citation strings, 26 keys).
- Bibitems: there are 26, and all 26 are cited. No key is cited without a bibitem (the build has 0 undefined citations).
Authors and titles were checked against the first page of the PDF for AU, BGL, CDIT (4th author Tanimoto, correct),
CKL07, CW, NF, SW, Jones, Sion, LX, VWZ and Wies93a. The other entries were checked only through their locator pages.
None is wrong. Incomplete entries:
 - Ahlfors and Kato give no publisher, edition or year (not in refs/; E1 OPEN 3).
 - Jones gives no URL or publisher.
 - BGL (CMP 156), LX (Adv. Math. 337) and FHSW (CMP 389) give the volume without pages.
 - CDIT is arXiv only, although refs/REFERENCES.md records AHP 22 (2021).
 - CW, CKL07 ("arXiv:0705.3609v2 (2008)"), AU, Derez and NF are arXiv only.
 Add a sentence to the bibliography: "Page numbers refer to the arXiv versions cited", since every locator into LX,
 CKLW, CW, CDIT, VWZ, FHSW, BJL, AU and Derez uses arXiv pagination.
- Ahlfors and Kato carry no locator. That is consistent with the rule for sources not in refs/, but a book citation
without a chapter or section is hard to use: add a section number or drop it.
- Introduction locators (all 20 checked):
 - OK: LX Thm 3.18 p. 21; LX Thm 4.2 p. 25; FR p. 1; FR Thm 5.1 p. 15; JP Thm 1 p. 7; JP Sec. 6 p. 24;
 JRSWW Cor. 4.1 p. 16; FHSW Thm 1 p. 6; FHSW eq. (25) p. 6; FHSW Sec. 4.2 (the half-sided modular example);
 Borchers Thm II.9 p. 322; CW Thm 4.4 p. 13 (essential self-adjointness on $D_{\rm fin}$ for
 $\sum|a_n||n|^{3/2}<\infty$); CW Prop. 4.5 p. 14 (strong resolvent continuity); CDIT Sec. 4 p. 22; SW Sec. IV p. 6.
 - Wies93a p. 83 is OK: the abstract defines half-sided modular inclusions with $t\ge0$ for $\Delta^{-it}$, which
 matches "negative parameter".
 - VWZ eq. (2.13) and Fig. 5 p. 12 is OK: $f_2\approx0.070$ multiplies $c\eta^2$, and the caption gives
 $p\approx2.0,1.9,1.7,1.2$ verbatim. VWZ Sec. 5 pp. 43-44 is OK.
 - MINOR: LX Rem. 4.3 (see §1).
 - Not opened at the page: VWZ "Abstract and p. 6".
- Sample of other locators: 52 checked, covering every distinct locator of LX, CW, CDIT, PS, NF, FHSW, Sion, Teschl, BJL,
AU, CKLW, Derez, CKL07, Jones and Araki76.
 - OK: Teschl (PDF page = printed page + 12) Thm 5.1 pp. 123-124, Cor. 4.6, Lem. 4.5 p. 116, Lem. 4.9 p. 117,
 Lem. 6.36 p. 155, Thm 3.7 p. 96, Lem. 2.24 p. 80, (2.94) p. 79, (3.52) p. 97.
 - OK: BJL Thm 2.1 p. 4, Prop. 2.4 p. 6, Cor. 2.5 p. 7, Lem. 3.3 and Prop. 3.4 p. 10, Lem. 4.10 p. 16, Prop. 5.3 and
 Cor. 5.4 p. 22, Thm 7.1 p. 27.
 - OK: PS Def. 1.1 p. 3, Def. 1.2 p. 4, Lem. 4.1 p. 21, Thm 5.1 p. 25.
 - OK: CKLW Thm 3.4 p. 19, (25) p. 18, Prop. 3.2 and (20) p. 17, (30)-(31) p. 19, Thm 6.10 p. 54.
 - OK: Derez Thm 28 p. 29, Thm 30 p. 31, Thm 31 p. 32, Thm 43 p. 47, Sec. 7.3 p. 31, Sec. 10.1 p. 46.
 - OK: CW Lem. 4.1 p. 11, Lem. 4.6 p. 14, Def. 2.1 p. 6; CDIT Prop. 2.3 p. 6; Sion Cor. 3.3 p. 174;
 NF Lem. 3.1 p. 5; FHSW (8) p. 4, (16) and (21) p. 5; AU Thm 2(1),(3) p. 6 and Def. 2 p. 4; CKL07 Thms 1, 2 p. 7;
 Jones EP7; Araki76 (1.1) p. 809, (1.3) and (1.6) p. 810; LX Def. 3.17 p. 21, Prop. 3.4 p. 12; VWZ (1.3) p. 3,
 (5.9) p. 47.
 - Mismatches:
 (i) LX Thm 4.1(4) and Thm 4.2(1): the paper claims a "6r" misprint that is not in the PDF (M1).
 (ii) VWZ "Sec. 5, pp. 43-44, Fig. 24" (networks:1066): Fig. 24 is on p. 45. Write "pp. 43-45".
 (iii) BGL "Lemma 2.1, p. 15" (prelim:57): the lemma is stated on p. 14 of the arXiv copy. Write "p. 14".
- Missing citations: none that are needed. (BW), (HD) and (RS) are cited to BGL, Borchers and CDIT; the Kubo-Mori form is
defined in the text. Optional: Petz's original papers for the Petz map, which is currently cited only through JP and FHSW.

## 4. Clean manuscript
Sweep: `sh R7/greps.sh` over all 11 input files; matching lines are in R7/greps.out. All patterns are case-insensitive
extended regexes. Counts:

| Pattern | Lines | Assessment |
|---|---|---|
| TODO\|FIXME\|XXX | 0 | |
| card(s) | 0 | |
| repair\|corrected\|previously\|earlier version | 0 | |
| numerical input | 0 | |
| note that | 0 | |
| rigor/\|kb\|.py\|script | 0 | |
| comment lines `^ *%` | 0 | |
| phase\|seat\|council\|referee | 12 | all "up to a phase" (mathematical) |
| clearly\|obviously\|...\|essentially | 2 | both "essentially self-adjoint" (exempt) |
| single method | 3 | legitimate disclosure in remarks and intro |
| not established here\|we have not shown\|is not known\|not known to | 8 | |
| we do not\|not asserted\|makes no statement | 4 | |
| exact quantity\|lower bound, an upper bound | 4 | |

No source-note labels, process words or comments survive. What remains is review-discipline language that addresses
a referee rather than a reader (guideline 6.2/6.4):
- C1 sec_optimality.tex:5-7: "Every comparison concerns the exact quantity $-\log\Fid$ unless a second-order functional
is named, and every inequality is labelled as a lower bound, an upper bound or an identity for the quantity it bounds."
Delete.
- C2 sec_optimality.tex:875 rem:theta-numerics(2) (PDF p. 107): "a tolerance chosen after the data were known".
This is an honest disclosure but reads like a lab note. Replace with: "the linear fit is admissible for three of the
five families only at tolerance $10^{-3}$; with this tolerance it gives 0.3781-0.3810".
- C3 sec_outlook.tex:118-119: "Item (3) holds for every $O$; item (4) follows from the identity (1) and uses no
variational formula." Item (3) already says it holds for every $O$. Delete the sentence.
- The 8 "not established / not known" hits are scope statements of open problems (rem:km-recovery, conj:2d, the
networks scope, the intro). They are legitimate. sec_networks.tex:1178-1189, however, is a 12-line paragraph whose
conclusion ("proved for the free fermion only") belongs in the statement of cor:vwz and in the first sentence of
the subsection (see §5, S7).

## 5. Style (the worst 20, each with a replacement)
S1. sec_optimality.tex:5-7: see C1. Delete.
S2. sec_optimality.tex:73-76: "Only the leading order is two-sided: (3) is an upper bound with a rate, and no lower bound
on $\Phi(z)-\Phi_2z^2$ with a rate is asserted. The bound $\Phiopt\le\Phi(z)$ is an upper bound on the optimum; whether
..." Replace with: "Item (3) gives a rate for the upper bound only. Whether the compression is optimal is the subject of
§6.2-6.3."
S3. sec_optimality.tex:528-530: "Items (1) and (2) are lower bounds on the exact quantity $\Phiopt$, valid for all
recovery channels, not only quasi-free ones. Item (3) is an identity between two second-order functionals; it makes no
statement about $-\log\Fid$." This repeats the theorem and intro l.206-207. Put "for every recovery channel $\alpha$"
into items (1)-(2), and delete the remark.
S4. sec_intro.tex:206-207: "this duality is an identity between two second-order functionals and makes no statement
about $-\log\Fid$". Replace with "this is a duality between two second-order functionals".
S5. sec_universality.tex:516-518 (rem:additivity): "This additivity is a consequence of (4.2), not of the orthogonal
decomposition of $T(f_c)\Omega$: $g_B$ is a squared distance to a real subspace, not a quadratic form in
$T(f_c)\Omega$, so additivity of $\|T(f_c)\Omega\|^2$ alone would not give it." This rebuts an objection nobody raised.
Replace with: "Additivity follows from (4.2), since $g_B$ is a squared distance to a real subspace."
S6. sec_networks.tex:1110-1112: "The ratio would tend to 2 if the lower bound of thm:network-ff held uniformly in the
separation of the corners; this uniformity is not established here." conj:vwz and the text after it (outlook
l.199-203) already say this. Delete one of the two.
S7. sec_networks.tex:1178-1189: a 12-line scope paragraph after the proof. Move the conclusion into the statements:
"cor:vwz (free fermion)" and "thm:network-c concerns the canonical product $U(s)$". Cut the rest to two sentences.
S8. sec_outlook.tex:118-119: see C3.
S9. sec_optimality.tex:875: see C2.
S10. Cross-references print in lower case ("(definition 2.12)", "(theorem 2.16)", PDF p. 2), while unnumbered intro
theorems mix cases ("Theorem (Proposition 6.2 and theorem 6.4)", PDF p. 6). Use
`\usepackage[capitalise,nameinlink]{cleveref}`.
S11. Abstract l.2: "$z$ the cross ratio", and intro l.9: "$1+z$ is the cross ratio". See §1: one name for each.
S12. rem:numerics(1) (outlook l.213-216): "0.083(2)" with the extrapolations listed as 0.0810-0.0824 (free $p$) and
0.0782-0.0785 ($p=2$). The quoted uncertainty does not cover the spread the item reports. Write
"0.083 for $p=1$; 0.078-0.083 over the tail laws tried", and the same in the intro at l.241.
S13. sec_prelim.tex:953-969 restates lem:fer-HS with a different constant (M7). Replace it with a pointer.
S14. eq:uni-fc (sec_universality) duplicates eq:fer-fc. Delete it and use \eqref{eq:fer-fc}.
S15. sec_networks.tex:216-228 re-derives lem:moebius-vacuum(b),(c). Replace with "by lem:moebius-vacuum(b),(c)".
S16. sec_outlook.tex:147-153: an 85-word conditional sentence ("If $T(f_c)$ could be replaced ... and if in addition ...
then ... would give ..."). It repeats rem:km-recovery, which follows immediately. Replace with "Remark 7.2 describes
what is missing for thm:km(4) to give $d_2=\frac12g_{\rm KM}$."
S17. sec_networks.tex:418: "$D^{(1)}$ ... of \cref{prop:gB-fermion}". $D^{(1)}$ is defined in lem:fer-D1, so point there.
S18. sec_optimality.tex:78: "Let $C$ denote complex conjugation" (M8c). Use $\mathsf K$ or $f\mapsto\bar f$.
S19. Intro l.43: "This paper studies the actual recovery error, in particular its leading behaviour as $z\to0$." This
follows two paragraphs on bounds. Replace with "We compute the recovery error itself, in particular ..."
S20. Intro, Theorem A paragraph (PDF p. 3-4) and Theorem B paragraph (p. 4-5): proof sketches of about 1.5 pages with
eight internal pointers. W6 already flagged them as cuttable. Keep one sentence each ("The lower bound is
variational; the upper bound comes from Uhlmann's theorem applied to a one-parameter group of diffeomorphisms.").

## 6. Structure and logical order
- Forward references into later sections (guideline 8.2):
 - sec_prelim's subsection "Conformal structure of the free fermion" (l.867-1305, ending on PDF p. 35) uses Section 3:
 lem:fer-HS (l.954, 997, 1100), lem:fer-flow, lem:implementer, eq:fer-fc, eq:uni-fc, prop:petz-borchers and
 def:uni-graded (l.1031). PDF p. 27 reads "By lemma 3.8 ... the first paragraph of its proof shows ...".
 - prop:monotone (sec_fermion) uses the proofs of the later thm:linear-bound and thm:qf-fidelity(2).
 - sec_networks:431 points forward to the paragraph before lem:net-product.
 None of these is circular: the cited lemmas do not depend on the citing results; I traced lem:fer-HS, lem:fer-flow and
 lem:implementer. The order is still wrong for a reader. Repair: move the conformal-structure subsection (or its proofs)
 after §3.2, or move lem:fer-HS and lem:fer-flow into §2.5.
- Numbering: theorem-like environments share one counter per section, and equations are numbered by section. All cross-references
resolve: the log has 0 undefined and 0 multiply defined labels. The environment `example` is
defined but never used; drop it.
- Introduction theorems are unnumbered (introA/introB/introthm/introconj) and carry body labels in their
headers. That is fine.
- Pointer kinds: sec_networks:418 (S17); sec_networks:45 (M4).
- Redundancy (details in §9):
 - Duhamel's formula is proved three times (thm:index-zero, lem:net-duhamel, lem:opt-duhamel), plus a variant in
 lem:fer-Gamma.
 - lem:moebius-ff and thm:moebius-general are parallel reductions ($\mu_{\rm ch}$ vs $\mu_A$).
 - eq:uni-fc = eq:fer-fc.
 - The bounds of lem:fer-HS are repeated in prelim.
 - $g_Q$ is defined twice.

## 7. Front matter and LaTeX
- Class: amsart 11pt. Front matter has title, short title, author, address (Institut für Theoretische Physik, Leibniz
Universität Hannover), MSC 2020, keywords and abstract. There is no e-mail and no \date. Add the e-mail if the author
wants one, since journals require it.
- MSC: Primary 81T40 (two-dimensional field theories, conformal field theories) is apt. Secondary 46L60 (applications of
self-adjoint operator algebras to physics), 81T05 (axiomatic QFT; operator algebras) and 81P45 (quantum information,
communication, networks) are plausible. I could not check the codes and their titles against the MSC2020 list (no
source in refs/), so this is unverified. 46L10 (general theory of von Neumann algebras) is a candidate if the modular
results (thm:km) are to be found by operator algebraists.
- Packages: amsmath, amssymb, mathtools, xcolor, hyperref, cleveref. mathtools is used once in the sections (one match
of its macros) and could be dropped. xcolor only feeds the hyperref link colours. There are no conflicting definitions,
and all 53 macros in macros.tex are used at least 3 times (R7/macros.sh).
- Build (three passes, build_R7/main.log): 113 pages; 0 errors; 0 undefined references or citations; 0 multiply
defined labels; 0 overfull boxes wider than 5pt; 21 overfull boxes of at most 5pt; 7 underfull boxes; no LaTeX
warnings. This passes guideline 7 and the AGENTS §4 log check.
- cleveref without `capitalise` (S10).

## 8. The PDF
I rendered 34 pages at dpi=70 (R7/pairs.py, side-by-side pairs in R7/png/m-*.png): pp. 1, 2, 3, 4, 6, 9, 12, 15, 19,
23, 27, 31, 35, 39, 43, 47, 51, 55, 59, 63, 67, 71, 75, 79, 83, 87, 91, 95, 99, 103, 107, 110, 111, 113. I looked at all
of them.
- Layout is clean: no text runs into the margin, displays are centred and fit, and theorem heads are consistent.
- The bibliography (p. 112-113) and the address block (p. 113) are fine.
- Visible defects: the lower-case cross-references (p. 2 "(definition 2.12)", "(theorem 2.16)") and the mixed case on
p. 6. The undefined $\alpha,\beta$ of M2 is visible on p. 43 (Remark 3.10).
- Density: pp. 12, 31, 35, 79, 83 and 87 are solid blocks of inline mathematics with no display for 30+ lines. Breaking
the longest inline chains into displays would help the reader (no error).

## 9. Economy
Current page ranges (from build_R7/main.aux):

| Section | Pages | Length |
|---|---|---|
| Intro | 1-8 | 7 pp. |
| Prelim | 8-35 | 27 pp. (2.5 free fermion: 19-35, 16 pp.) |
| Fermion | 35-57 | 22 pp. |
| Universality | 57-69 | 12 pp. |
| Networks | 69-92 | 23 pp. |
| Optimality | 92-108 | 16 pp. |
| Outlook | 108-112 | 4 pp. |

The total is 113 pp., against the brief's target of 40-55 pp. (PAPER_BRIEF l.38).

Cuts without loss of results (estimates):

| Cut | Saving |
|---|---|
| §2.5 standard Fock/CAR/quasi-free material (Wick, second quantisation, implementability): cite Derez, PS and BJL instead of reproving; keep the statements | about 5 pp. |
| §2.3 fidelity: the proofs of AU/Uhlmann-type facts and of the three faces | about 2 pp. |
| Duhamel's formula proved once (one lemma, cited three times) | about 1.5 pp. |
| One Möbius reduction (thm:moebius-general specialises to lem:moebius-ff) | about 1 pp. |
| Intro proof sketches (S20) | about 1.5 pp. |
| Duplicates: prelim l.953-969, eq:uni-fc, networks l.216-228, the second $g_Q$ definition | about 1 pp. |
| Disclaimers and scope paragraphs (S1-S7, S16) | about 1 pp. |

Total: about 13 pp., giving about 100 pp. That is still twice the target.

Recommendation: split into two papers. The seam is clean, because Sections 5-6 use Sections 3-4 only through stated
results (thm:A, thm:B, thm:c-linear, lem:fer-*, thm:index-zero, prop:petz-borchers).
- Paper I, "Recovery of the vacuum ... a universal quadratic law": Sections 1-4, plus §7.1 and conj:s2.
 - Content: free fermion, Theorem A, global bounds, Theorem B, Möbius reduction, the relative-entropy identity.
 - Length: about 55-60 pp. after the cuts.
- Paper II, "Networks of compressions and optimality of recovery": Sections 5-6, plus conj:2d, conj:vwz and
rem:numerics.
 - Content: corner calculus, kernel, network law, Petz vs compression, all-channel bounds, exact upper bound.
 - Length: about 40 pp. plus a 3-page summary of Paper I.
Each paper then has one main theorem and a coherent introduction. The alternative is to keep one paper and move §2.5,
the conformal-structure subsection and the kernel computations of §5.3 to appendices. That does not shorten the paper
but makes the main line about 60 pp. The choice is the author's.

## 10. Overall verdict (guideline 8) and items for the author
1. Mathematical correctness: I did not re-derive the proofs (R1-R6 did). The parts are consistent with each other except
for M5 (the case $c=0$), M6 (the weaker global bound advertised) and M7 (two constants for one bound). Spot checks
of thm:km (outlook) found no error. NOT YET.
2. Logical dependencies: there are no cycles, but prelim §2.5 uses Section 3 (§6). M2-M4 are undefined or dangling
symbols. NOT YET.
3. Notation: M8 lists six collisions inside single arguments, and §2 lists about 25 more. This is the weakest point.
NOT YET.
4. Literature: 72 locators checked, 3 minor mismatches, and one false claim about a source (M1). The bibliography is
incomplete for 10 entries (§3). NOT YET (M1).
5. Exposition: the paper is coherent and its main line is clear. It is too long (113 pp. against a target of 40-55;
§9). PASS WITH CHANGES.
6. Independence: no revision history and no comments; four review-discipline sentences (C1-C3, S2-S4). PASS after C1-C3.
7. Compilation: 0 errors, 0 undefined references, 0 overfull boxes above 5pt. PASS.
Recommendation: fix M1-M8 and C1-C3 before delivery (about one day's work, with no change to any theorem except M6,
which strengthens one). Present the split (§9) to the author as a decision.

Unresolved items compiled from W*_notes, E1_notes, F1_notes and R1-R6 (NOT DONE / OPEN / not checked), for the
author's report:
- E1 OPEN 3 and R2: Ahlfors and Kato are not in refs/. Their bibliographic data and locators are unverified; the facts
were checked mathematically by R2.
- E1 OPEN 4 and W6: length (now 113 pp.). W6 says the intro statements must follow any weakening of the quoted theorems;
none was weakened after W6.
- F1 OPEN 1: $c=0$ is now allowed, and Theorem B and thm:network-c are trivial for the trivial net. This is consistent
with the statements, but the proof of lem:TT-norm(d) still divides by $c$ (M5, found here).
- F1 OPEN 2-3 and E1 OPEN 5: local symbol clashes left in place ($\Lambda_K$; $\theta$ vs $\theta_{\rm fr}$; local $V$'s); the
post-hoc tolerance wording (C2).
- R1 (D): Uhl76 and Derez locators not opened by R1 (I checked Derez above); PS page numbers not read from images (I
checked the text-layer pages); the principal-value step of lem:fer-HS; BGL's orientation convention for $d=1$ (the
sign is fixed independently by Borchers); prop:fermion-net(c) Step 2 checked only qualitatively.
- R1 F4, W1 and R6: the LX "6r" misprint was accepted from the text layer. It is false (M1).
- R2 (D): PS Def. 1.2's determinant formula not read from the page image; the small-$\zeta$ numerical check is one-sided
to 3%; the card scripts were not rerun.
- R3 (D): the equality route to $2c/(3\pi^2)$ rests on an unproved identification of the real subspace (the upper bound
is unconditional; the paper's own proof does not use this route); CDIT's (6)-(9) taken from CDIT.
- R4 (D): numerics/networks/corner_kernel.py not rerun (it writes into its own directory). The kernel identities are
independently confirmed by R4 and by R7/kernel_check.py. lem:uni-graded was not re-verified for the graded case of
thm:network-c.
- R5 (D): no rerun of the $\theta_{\rm fr}$, boson or lattice computations; the numbers in rem:numerics and
rem:theta-numerics were checked against cards only.
- R6 (E): thm:km, thm:UH and thm:two-corner-uniform Steps 3-4 were refereed in round 1 only. lem:fer-D1(2) was checked
numerically at 4 points.
- Open mathematics stated in the paper: conj:s2, conj:2d and conj:vwz; whether $EuE\neq0$ (rem:theta-numerics);
uniformity of the network lower bound in the separation (sec_networks:1110); protocol results beyond the free fermion
(sec_networks:1178-1189).

## 11. What I did not check
- Proofs were not re-derived line by line (out of scope: R1-R6). I checked consistency between parts and spot-checked
the proof of thm:km.
- Numbers: R7/kernel_check.py (output R7/kernel_check.out, ALL PASS; tolerance $10^{-25}$ at 40 digits) confirms:
 - $\Lambda(0)=1/(12\pi^2)$ from the series of thm:kernel(b);
 - series = closed form (5.11) at 5 points;
 - series = Fourier integral at 3 points;
 - the bounds of thm:kernel(c) on a 399-point grid in $(0,10)$;
 - $2/(3\pi^2)=0.0675474558$, $1/(12\pi^2)=0.0084434320$, $\pi\sqrt6=7.6952989$.
 My first run used plain quadrature for the Fourier integral and missed the tolerance by $10^{-8}$; this was a method
 error, fixed with quadosc. No long numerical job was rerun, and the remark numbers were not compared with KB cards
 (R5 did that).
- MSC codes were not checked against an MSC2020 source.
- Literature not opened at the page: VWZ "Abstract and p. 6"; Uhl76 eq. (1), (4); Wies93b and the other refs/ files
not cited. The journal versions of arXiv-cited works (pagination may differ) were not consulted, and the LX journal
version could in principle differ from arXiv v1 on the "6r" point; M1 should then name the version it reads.
- 79 of 113 PDF pages were not rendered. All source lines were read.
