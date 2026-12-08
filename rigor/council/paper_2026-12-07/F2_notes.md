# F2 notes (author-editor applying R6/R7) — not for the manuscript

Build: `cd cft_cmi/paper_main && mkdir -p build_F2 && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_F2 main.tex`

## A. R7 M1 (LX "6r")
Checked: refs/LongoXu_1712.07283.pdf rendered at 150 dpi (scratchpad lx/lx22.png, lx25.png), looked at: Thm 4.1(4) p.22
prints "G(a,b) = (r/6) ln|b-a|"; Thm 4.2(1) p.25 prints "G_B((a,b)) = (r/6) ln|b-a|". No "6r". R7 M1 is correct. APPLIED.
- sec_prelim rem:LX-conjecture: old "...\cite[Thm 4.1(3),(6), pp.21--22, and Thm 4.2(1), p.25]{LX}; the coefficient is printed
  as $6r$ in [Thm 4.1(4) and Thm 4.2(1)], while the formula for $G$ displayed in [Thm 4.1(4)] has the coefficient r/6, in
  agreement with [Def 3.17, Thm 3.18]" -> new "...\cite[Thm 4.1(3),(4),(6), pp.21--22, and Thm 4.2(1), p.25]{LX}, in agreement
  with \cite[Def 3.17 and Thm 3.18, p.21]{LX}."
- Same remark and sec_intro l.25: locator "[Rem.~4.3, p.~25]" -> "[p.~25, after Rem.~4.3]" (page image: the conjecture is the
  unnumbered paragraph after Rem. 4.3; Rem. 4.3 is about topological entropy). (= R7 §1 / §3 MINOR; counted under G too.)
- grep '6r|misprint|printed as' over all .tex: no other occurrence; no dependent sentence.
- Not changed: "graded subnet with finite index" (Thm 4.2 says "subnet ... finite index", Thm 4.1(6) "graded subnet"; the
  remark's hypothesis is the intersection of both, so the attribution is correct for the stated class).

## B. R7 M2, M3 (=R6 M1), M4, M7; R6 M3
- R7 M2 APPLIED. sec_fermion rem:fer-halfline: "$\beta=\lBC^{-1}$, $\alpha/\beta=s$" -> "$m_0=\lBC^{-1}$, $m_1/m_0=s$".
  Checked: thm:trace-norm proof defines m_1=s/lBC, m_0=1/lA+1/lBC; with lA=infinity, m_0=1/lBC and m_1/m_0=s.
- R7 M3 = R6 M1 APPLIED. sec_fermion proof of lem:fer-Gamma: "$c\ge C^{-1}$" -> "$\lambda_0\ge C^{-1}$".
- R7 M4 APPLIED. sec_networks after eq:net-frame: "for $K=I$ these are $y$ and $\betaI$ of \cref{def:geometry}" ->
  "for the interval $I$ of \cref{def:geometry} we write $y:=y_I$ and $\betaI$." (def:geometry defines neither.)
- R6 M3 APPLIED. sec_networks l.224: "(\cref{def:fermion})" -> ", by item~(i) of the implementability paragraph in
  \cref{ss:pre-fermion}, since $\Pm V\Pp=\Pp V\Pm=0$;" (paragraph has no label; same form as the seven references F1 fixed;
  no new label added since the paragraph is \emph{...}-headed, not an environment).
- R7 M7 APPLIED. Re-derived: kappa=(sqrt(g'(x)g'(y)) - mbar)/(mbar d), both means in [min,max] of g' on [y,x], max-min <=
  eta_2|d|, mbar >= lambda_0 => |kappa| <= eta_2/lambda_0 (sharper of the two; 3eta_2/(2lambda_0) was true but its proof
  was only sketched). Kept eta_2/lambda_0, stated once:
  * sec_fermion lem:fer-HS proof: "From (gamma(x)-gamma(y))/(x-y)=... >= lambda_0 and the Lipschitz bound on gamma' one gets
    |kappa| <= 3eta_2/(2lambda_0) off the diagonal" -> the mean argument above, concluding "|kappa| <= eta_2/lambda_0".
    Also "kernel of $\Pp$" -> "kernel \eqref{eq:pre-Pplus-kernel} of $\Pp$" (makes the dependency visible).
  * sec_prelim paragraph before lem:pre-pushforward (old l.952-968, 17 lines with derivations of (i)-(iii)) -> 6 lines:
    "By lem:fer-HS and its proof, which uses only eq:pre-Pplus-kernel, G_gamma is the HS integral operator with kernel
    (i/2pi) kappa_gamma, kappa_gamma the function kappa of that proof built from gamma. With eta_2,lambda_0,eta_0,eta_1 as
    there, that proof gives (i) |kappa_gamma|<=eta_2/lambda_0; (ii) =0 for x,y notin K_gamma; (iii) far-field bound."
  Circularity check: lem:fer-HS proof uses eq:pre-Pplus-kernel (sec_prelim l.598) and elementary calculus only; it cites no
  lemma of Sec. 2.5 after l.598, in particular not lem:pre-pushforward. Antisymmetry is covered by "by symmetry" in the proof.

## C. c = 0 (R7 M5, R6 M2, grep)
- R7 M5 APPLIED (R7's second option: a c-free argument). sec_prelim proof of lem:TT-norm(d): old "By (b) applied to F_k-F
  ... ||T(F_k)Omega-T(F)Omega||^2 <= (c/12)||F_k-F||^2 -> 0. By (c) applied to f_k-f_l, int p^3|f_k^-f_l^|^2 =
  (48pi^2/c)||T(f_k)Omega-T(f_l)Omega||^2 -> 0 ... = lim (48pi^2/c)||T(f_k)Omega||^2 = (48pi^2/c)||T(f)Omega||^2" -> new:
  the computation of (c) from eq:pre-TT-circle on carries the common factor c and is otherwise net-independent; without it,
  int_0^inf p^3|g^|^2 = 4pi^2 sum_{n>=2}(n^3-n)|G^_n|^2 for real g in C_c^inf; Cauchy in L^2 via ||F_k-F_l||_{3/2};
  int p^3|f^|^2 = 4pi^2 sum (n^3-n)|F^_n|^2 < inf; then (b) gives eq:pre-TT-norm for every c >= 0. Checked: constant
  (1/12)S = (1/(48pi^2))I => I = 4pi^2 S; weighted-l^2 continuity of the sum. No division by c remains.
- R6 M2 APPLIED. sec_networks thm:network-c Step 3: title "gB(eta_tot)/c does not depend on the net" -> "comparison of two
  nets"; added "We show c_2 gB^(1)(eta^(1)_tot) = c_1 gB^(2)(eta^(2)_tot). If c_k=0, then eta^(k)_c=0 (proof of thm:c-linear),
  so eta^(k)_tot=0, gB^(k)(eta^(k)_tot)=0, and both sides vanish. Let c_1,c_2>0, and let U ..."; conclusion
  "gB^(1)/c_1 = gB^(2)/c_2" -> "c_2 gB^(1)(eta^(1)_tot) = c_1 gB^(2)(eta^(2)_tot)". Step 4 unchanged (c_2=1 gives gB=c*...).
- Manuscript grep (divisions by c, c>0, /Phi_2, /g_B, (c_1/c_2), frac{..}c): further changes
  * sec_intro l.174 "since $\Ker(0)=\ftwo/c$" -> "since $c\Ker(0)=\ftwo$".
  * sec_universality after thm:B: "$\gB/c$ is a number determined by the Virasoro data ... one model with known $\gB$ fixes
    it" -> "$\gB$ is $c$ times a number determined by ... one model with $c>0$ and known $\gB$ fixes this number".
  * Left (correct for c>=0): intro l.133 and thm:c-linear "gB/c ... with c>0" (explicitly restricted); (c_1/c_2)^{1/2} in
    thm:c-linear Steps 2-5 and thm:network-c Step 3 (both now after "c_1,c_2>0"); sec_networks l.478 Ker := gQ/c with c=r>=1
    (free fermion); sec_fermion l.223, 678 (c is an integration constant / dummy, see E).

## D. Bound on Phi (R7 M6, R6 M4)
Route taken: ADDITIVITY PROVED, theorem restated. Additivity was nowhere proved or used in the manuscript (grep). Instead
of the graded tensor product of the local algebras (whose identification with F_1(I)^{(x)r} needs the grading to be inner
in F_1(I), which I could not verify), the proof uses thm:qf-fidelity(2): -log F of two faithful normal states with
gauge-invariant quasi-free restrictions is the limit, for ANY increasing sequence of finite-dim subspaces with dense union,
of the explicit spectral expression (1) in the compressed symbols. With h_n = h^1_n (x) C^r and symbols Q (x) 1 (P_+, E_I,
push-forwards act componentwise), every eigenvalue in (1) gets multiplicity r, so the expression is r times the r=1 one;
limits give Phi_r(zeta) = r Phi_1(zeta) exactly, every zeta >= 0 (values in [0,inf]). Hypotheses (faithful, symbols Q_I,
Q~_s) verified as in the proof of thm:linear-bound (cited).
Changes:
- NEW sec_fermion lem:Phi-additive (start of ss:fer-global; statement + 2-paragraph proof as above).
- thm:global-bound: old "Let r>=1 and Phi_2=r/(12pi^2) as in eq:f2. For 0<=zeta<(2Phi_2)^{-1/2}=pi sqrt(6/r),
  Phi(zeta) <= -1/2 log(1-2Phi_2 zeta^2)" -> "Let r>=1. For 0<=zeta<pi sqrt6, Phi(zeta) <= -(r/2) log(1-zeta^2/(6pi^2))".
  Proof: first sentence "By lem:Phi-additive it suffices to prove the bound for r=1, where Phi_2=1/(12pi^2) ... Let r=1";
  end "gB/4=r/(6pi^2)=2Phi_2; for zeta<(2Phi_2)^{-1/2} ... tends to -1/2 log(1-2Phi_2 zeta^2)" -> "gB/4=1/(6pi^2)=2Phi_2;
  for zeta<pi sqrt6 ... the norm tends to 1/(6pi^2) ... -1/2 log(1-zeta^2/(6pi^2))". Rest of proof unchanged (it is the r=1 case).
- cor:cubic: range pi sqrt(6/r) -> pi sqrt6; bound Phi_2^2 zeta^4/(1-2Phi_2 zeta^2) -> Phi_2^2 zeta^4/(r(1-zeta^2/(6pi^2)))
  (re-derived: x=zeta^2/(6pi^2), r x/2 = Phi_2 zeta^2, r x^2/4 = r zeta^4/(144pi^4) = Phi_2^2 zeta^4/r; new <= old since
  r(1-x) >= 1-rx). Proof rewritten accordingly.
- sec_optimality prop:petz-not-optimal(3): "0<=z<pi sqrt(6/r): Phi(z)<=-1/2 log(1-2Phi_2 z^2)" -> "0<=z<pi sqrt6:
  Phi(z) <= -(r/2) log(1-z^2/(6pi^2))". Proof "(3) This is thm:global-bound at zeta=z" unchanged.
- sec_intro introthm Global bounds: range and both displays as in thm:global-bound/cor:cubic; sentence "The second bound
  rests on thm:index-zero:" -> "The second bound reduces to r=1, since Phi is r times its value for one component
  (lem:Phi-additive), and rests on thm:index-zero:".
- sec_networks after the proof of prop:network-global: one sentence "For one corner at x_1=0 with zeta_1=1 we have delta_1=id,
  W_tot(s)=W~_s and, by lem:net-product(c) and rem:fer-halfline, Phinet(s)=Phi(s); in this case prop:network-global is
  thm:global-bound." Checked: zeta_1=m_1 beta_I(0)=m_1 lBC=1 gives Psi_s=k^+_{0,s/lBC}=k_s; -(c/2)log(1-2s^2/(12pi^2)) =
  -(r/2)log(1-s^2/(6pi^2)).
- abstract: does not quote the bound; unchanged. No other quotation (grep sqrt{6/r}, 2\ftwo\zeta, global-bound).

## E. Notation (R7 M8, R7 §2, R6 M5, cross ratio)
Every rename: grep of the symbol in its scope before/after; labels untouched; intro checked (none of these symbols occurs there).
- M8(a) APPLIED. sec_fermion: real subspace \mathfrak L_O, \mathfrak L_{I'}, \mathfrak L_I (8 occurrences, particle-hole
  paragraph, lem:fer-wick, prop:ff-infimum proof) -> \mathfrak V_O etc. (\mathfrak V unused elsewhere); \Lie (=\mathfrak L_f) kept.
- M8(b) APPLIED. lem:fer-wick statement+proof: B, B', B_k (operators) -> X, X', X_k; b in F_r(I')_sa -> X_0. (X, X' are the
  manuscript's self-adjoint test elements; the next proof already uses EX Omega.) Fock operators b, b^* untouched.
- M8(c) APPLIED. sec_optimality: complex conjugation C -> \mathsf K (l.78-122 self-dual form, Step 2 of the Dirac argument,
  thm proof with K h_B = h_B); its Fock lift \hat C -> \widehat{\mathsf K} (8). C as an HS operator (l.642-647, as in
  thm:index-zero) and the interval C untouched.
- M8(d) APPLIED. thm:all-channel and proof (sec_optimality ~l.504-544): summation index r -> j (tau_j, f_j, n_j, sum_{j,q}).
- M8(e) APPLIED. sec_optimality ss:opt-exact: \mathcal H := S_2(Ph, P^perp h) -> \mathfrak H (4 lines); Fock space \cH kept.
- M8(f) = R6 M5 APPLIED. sec_outlook proof of thm:km(5): Phi(w), Psi(w), Phi(t), Psi(t), Phi=Psi -> g_1, g_2; proof of (4):
  spectral measure sigma_s -> nu_s (8), so sigma_z keeps the modular-extension meaning.
- §2.1 PARTLY. sec_universality thm:moebius-general block (l.560-660): transported field \widehat f -> f^\mu,
  \widehat{f^\flat} -> (f^\flat)^\mu, interval \widehat I -> I^\mu (22 lines). NOT changed: \widehat\omega^g_\zeta (a state; no
  Fourier transform of states exists, so no clash in meaning; renaming would need a second superscript next to g).
  \widehat W_\sigma, \hat b, \hat\zeta_j, \widehat U(s) in sec_networks: NOT changed (no Fourier transform of these objects is
  used; each is local to one proof).
- §2.2 APPLIED. Fourier unitary \mathcal F -> \mathsf F (sec_fermion 7 lines, sec_networks l.424-426); \cF_r (net) unchanged.
- §2.3 (W family) NOT APPLIED: no rename proposed by R7; all are one-particle unitaries implementing point maps (a genuine family);
  a consistent re-lettering touches >100 formulas in 4 sections (author's decision; listed under OPEN).
- §2.4 PARTLY. Intertwiner of thm:c-linear Psi -> \mathcal U (sec_universality Steps 2-5), now the same name as in thm:network-c
  Step 3 (Psi_s is the canonical composite in Sec. 5). Klein twist in lem:uni-graded proof Z -> \Klein (=\Upsilon; same
  definition (1+i Gamma)/(1+i) as sec_prelim l.658). NOT changed: b / M / -P_-Lie P_+ and P,P^perp vs P_pm (sec_optimality
  fixes P:=P_+, P^perp:=P_- explicitly; M is local to lem:opt-duhamel); frame FV vs \mathfrak M (sec_networks l.426 states
  \mathfrak M V_lBC = FV, a defined relation).
- §2.5 NOT APPLIED: g_Q (eq:net-gQ, modular-kernel integral) vs g_Q (eq:opt-gap, sup over tau). Their equality is not proved
  in the manuscript; renaming one is the author's choice of which is primary -> OPEN. g_B as a function and its value: kept
  (value = g_B(eta_c), standard abuse, stated at prop:gB-fermion).
- §2.6 PARTLY. eta_c (italic c, central-charge clash) -> \eta_{\mathrm c} everywhere (44 occurrences, sec_networks,
  sec_universality; consistent with \fc = f_{\mathrm c}). Dummy c: sec_fermion proof of thm:trace-norm "int e^{-c rho} = c^{-1}"
  -> "int e^{-u rho} = u^{-1}, u>0"; lem:fer-sinh: omega -> lambda, c -> u. f' as a second field (sec_universality lem:uni-local,
  its use at l.196, lem:ext-indep) -> g, f'_k -> g_k. NOT changed (local, indexed or standard; each listed by R7 as
  "letters with many meanings", no concrete rename): F, Phi/Psi unit vectors (prelim), S, z, Z, T, delta, V, A/B/C, E, c_i in
  the proof of thm:qf-fidelity, iota, \mathcal E, theta vs theta_fr, varpi(a,b), varsigma, \mathsf B, \mathsf L, Phi^{(2)}.
- "cross ratio": z keeps the name (def:geometry); cr(x_1..x_4) of lem:cross-ratio is now "the four-point ratio" (lem
  statement \emph{four-point ratio}; intro l.11 "1+z is the four-point ratio of the endpoints"); outlook: "x=z/(1+z) is the
  cross ratio used in [VWZ]" -> "is the variable used in [VWZ]"; intro roadmap "the two cross-ratio variables z and zeta" ->
  "the cross ratio z and the recovery variable zeta". Abstract "z the cross ratio" now unambiguous; unchanged.

## F. Clean manuscript and style (R7 C1-C3, S1-S20)
- C1 = S1 APPLIED. sec_optimality opening: deleted "Every comparison concerns the exact quantity -log F unless a second-order
  functional is named, and every inequality is labelled as a lower bound, an upper bound or an identity for the quantity it bounds."
- S2 APPLIED (adapted). After prop:petz-not-optimal: "Only the leading order is two-sided: (3) is an upper bound with a rate,
  and no lower bound on Phi(z)-Phi_2 z^2 with a rate is asserted. The bound Phi_opt<=Phi(z) is an upper bound on the optimum;
  whether ..." -> "A rate is available only for the upper bound (item (3) and cor:cubic). Whether the compression is optimal
  is the subject of ..." (R7's "Item (3) gives a rate" adapted: the rate is in cor:cubic).
- S3 APPLIED. Deleted the remark after thm:all-channel ("Items (1) and (2) are lower bounds on the exact quantity ... makes no
  statement about -log F"). Item (1) already says "for every recovery channel alpha"; item (2) bounds Phi_opt, the infimum
  over all channels (def:channel l.19).
- S4 APPLIED. sec_intro: "this duality is an identity between two second-order functionals and makes no statement about
  -log F" -> "this is a duality between two second-order functionals."
- S5 APPLIED. rem:additivity: "This additivity is a consequence of eq:gB-value, not of the orthogonal decomposition ... alone
  would not give it." -> "This additivity follows from eq:gB-value, since gB is a squared distance to a real subspace and
  not a quadratic form in T(fc)Omega."
- S6 APPLIED. sec_networks after cor:vwz proof: "The ratio would tend to 2 if the lower bound of thm:network-ff held
  uniformly in the separation of the corners; this uniformity is not established here." -> "...separation grows; that the
  ratio tends to 2 is conj:vwz." (outlook text after conj:vwz keeps the explanation).
- S7 APPLIED. sec_networks paragraph after thm:network-c proof (12 lines -> 6): kept the first two sentences; replaced
  "For a general net the recovered state ... is not established here for other nets. The protocol statements ... are
  therefore proved for the free fermion only." by "This identification uses the one-particle form of the free fermion's
  implementers (thm:state-schwarzian), and the protocol statements of this section, cor:vwz included, are proved for the
  free fermion only." cor:vwz statement already reads "For the r-component free fermion" (unchanged).
- C3 = S8 APPLIED. sec_outlook after proof of thm:km: deleted "Item (3) holds for every O; item (4) follows from the identity
  (1) and uses no variational formula."
- C2 = S9 APPLIED (task F wording). rem:theta-numerics(2): old "only h^p has residuals within 1e-4 at the three finest meshes,
  a tolerance chosen after the data were known; at tolerance 1e-3 the linear fit is also admissible for three of the five
  families and gives 0.3781--0.3810 for them." -> "only h^p has residuals within 1e-4 at the three finest meshes; with it the
  five families extrapolate to 0.3835--0.3847, and the stated uncertainty refers to these extrapolations. With the residual
  tolerance 1e-3 the linear fit in h is also admissible for three of the five families and gives 0.3781--0.3810 for them,
  outside that interval." Numbers: card theta-value Statement (0.384+-0.003; 0.3835-0.3847; 0.3781-0.3810);
  numerics/optimality_all/theta_three_fits.out SUMMARY confirms only h^p admissible at TOL=1e-4 (5 families) and 1/L
  admissible at TOL2 for A, C, C'. "no proved direction" kept (unchanged sentences before/after).
- S10 -> H.  S11 -> E (z is now the only "cross ratio"; abstract unchanged).
- S12 APPLIED (task F). Card boson-check: "s2 = 0.083(2) ... rests on the p = 1 tail law: free p gives 0.0810-0.0824, p = 2
  gives 0.0782-0.0785". rem:numerics(1): now "the value 0.00844(2) for the second-order coefficient of the recovery error,
  against Phi_2=1/(12pi^2)=0.0084434 (also removes R7 §2.6 'Phi_2 names the measured number'), and the value 0.083(2) for the
  relative-entropy coefficient ... obtained with a tail law of exponent p=1 in the extrapolation, and its uncertainty does
  not include the dependence on this law: with p fitted freely ... 0.0810--0.0824, and with p=2 ... 0.0782--0.0785."
  Intro: "0.083(2) for the U(1) current, a value that depends on the extrapolation law" -> "0.083(2) for the U(1) current
  with a tail law of exponent 1 in the extrapolation (other tail laws give values from 0.0782 to 0.0824)".
- S13 -> B (M7).  S18 -> E (M8c).
- S14 APPLIED. sec_universality def (extension class): eq:uni-fc (identical to eq:fer-fc) removed; now "The compression
  field is the field fc of eq:fer-fc, built from the function b fixed before it, and k~_s := Exp(s fc)". sec_prelim l.~1154
  "of eq:fer-fc, equivalently of eq:uni-fc" -> "of eq:fer-fc". Label eq:uni-fc no longer exists (no remaining \eqref).
- S15 NOT APPLIED: sec_networks l.214-229 assumes only that K does not contain the pole of mu (pole at an endpoint allowed),
  while lem:moebius-vacuum(b) assumes no pole in the closure of K; a bare pointer would change the hypothesis.
- S16 APPLIED. sec_outlook after conj:s2: the 85-word conditional sentence -> "rem:km-recovery describes what is missing for
  thm:km(4) to give d_2 = (1/2) g_KM." (rem:km-recovery precedes it and names both missing steps.)
- S17 APPLIED. sec_networks l.419 and l.672: "D^(1) ... of prop:gB-fermion" -> "of lem:fer-D1" (where D^(1) is defined).
- S19 APPLIED. sec_intro l.43: "This paper studies the actual recovery error" -> "We compute the recovery error itself".
- S20 NOT APPLIED: the two intro paragraphs are ~10 lines each (PDF), not 1.5 pp; they are the only statement of the proof
  strategy and the intro refers back to "the same construction" (global-bounds paragraph). A cut is an author decision.

## G. Citations
Page images rendered with pymupdf (scratchpad g/, lx/) and looked at.
- LX "after Rem. 4.3" APPLIED (see A): LX p.25 image: Rem. 4.3 is about topological entropy; the conjecture is the next,
  unnumbered paragraph. sec_intro l.25 and rem:LX-conjecture: "[Rem.~4.3, p.~25]" -> "[p.~25, after Rem.~4.3]".
- VWZ Fig. 24 APPLIED. refs/VWZ_2307.14434.pdf PDF p.46 (printed "- 45 -") carries Figure 24 (protocols 1(A),1(B),2,3).
  sec_networks l.1070 "[Sec.~5, pp.~43--44, Fig.~24]" -> "pp.~43--45"; sec_intro l.275 "[Sec.~5, pp.~43--44]" -> "pp.~43--45".
- BGL Lemma 2.1 APPLIED (adapted). refs/BGL93 PDF p.14: "2.1 Lemma." stated on p.14; its proof ends on p.15 with the d=1
  (S^1) case "we consider the tensor product of A~_0 with itself, and we get a chiral two-dimensional theory", which is
  exactly what sec_prelim l.57 cites ("reduced there ... in the proof of Lemma 2.1"). R7's "p. 14" would point to the
  statement only; changed "[Lemma~2.1, p.~15]" -> "[Lemma~2.1, pp.~14--15]".
- Pagination sentence APPLIED, end of the introduction (Organisation): "Page numbers in citations of works listed with an
  arXiv number refer to the arXiv version." (thebibliography does not accept text before the first \bibitem.)
- Bibliography completion: only CDIT completed: "arXiv:1808.02384." -> "Ann. Henri Poincar\'e \textbf{22} (2021);
  arXiv:1808.02384." (refs/REFERENCES.md l.35: "AHP 22 (2021)"; journal abbreviation as in the JRSWW entry).
  Checked the first pages of the PDFs of BGL, LX, CKL07, CW, AU, Derez, NF, FHSW, Jones: no journal pages or publisher data.
### Bibliographic data to be completed by the author
  Ahlfors (publisher, edition, year; no locator; not in refs/); Kato (same); Jones (URL/publisher; refs/Jones_vNA.pdf shows
  only "October 1, 2009"); BGL CMP 156 (pages); LX Adv. Math. 337 (pages); FHSW CMP 389 (pages); CDIT AHP 22 (pages);
  CW, CKL07, AU, Derez, NF (journal versions, if any; arXiv only in refs/).

## H. Structure (local)
- S10 APPLIED. main.tex: \usepackage[nameinlink]{cleveref} -> \usepackage[capitalise,nameinlink]{cleveref}; fixes
  "(definition 2.12)", "(theorem 2.16)" and the mixed case in the intro theorem headers. Source check: no sentence-initial
  lowercase \cref remains (regex over all inputs: 0 hits; F1 had already converted them).
- R7 §6 APPLIED. main.tex: unused \newtheorem{example} removed (grep: no \begin{example}).
- NOT APPLIED (not one-line reorderings): sec_networks l.431 "(paragraph before lem:net-product)" points ~230 lines ahead
  (dilation conjugation, uses only lem:fer-Gamma and eq:fer-fc; not circular); prelim "Conformal structure of the free
  fermion" -> Sec. 3 forward references (lem:fer-HS, lem:fer-flow, lem:implementer, prop:petz-borchers, def:uni-graded);
  prop:monotone -> proofs of thm:linear-bound / thm:qf-fidelity(2). Moving subsections or results is the author's decision.
- Per brief NOT done: consolidation of the Duhamel proofs, moving/cutting proofs, splitting the paper (R7 §9).

## I. Final build and leakage greps
Three pdflatex runs (aux removed first) in paper_main/build_F2: 0 lines '^! [A-Z]', 0 '(Reference|Citation).*undefined',
0 'multiply defined', 0 LaTeX warnings, 0 overfull hbox > 5pt (22 of at most 5pt). 114 pages (113 before; +1 from
lem:Phi-additive and the new displays).
Overfull boxes created by these edits and removed: lem:TT-norm(d) display (align*), prop:fermion-net(c) "satisfies condition
(6) of def:net", prop:ff-infimum(1) proof ("since, by lem:fer-Gamma, ..."), thm:km(4) lower-tail estimate (multline*),
sec_networks l.431 ("see the paragraph before") — the last four came from the wider capitalised cleveref names.
R7/greps.sh rerun (counts of matching lines, before R7 -> now): TODO 0; cards 0; phase|seat|council|referee 12 -> 12 (all
"up to a phase"); repair|corrected|previously 0; single method 3 -> 3; numerical input 0; not established/not proved/we have
not shown/is not known 8 -> 5; we do not|not asserted|makes no statement|no statement 4 -> 2 ("enter no statement" in the
intro numerics sentence; "we do not know whether" in rem:km-recovery: both factual scope statements); clearly...|essentially
2 -> 2 (essentially self-adjoint); note that 0; rigor/|kb|.py|script 0; exact quantity|lower bound, an upper bound 4 -> 1
(thm:exact-upper "bounds the exact quantity Phi_opt from above", factual); comment lines 0. No control characters in any input.
kb -p cft_cmi lint: 0 issues, 0 awaiting review (22 dependency/locator warnings, pre-existing).

## OPEN
1. [author] g_Q is defined twice (sec_networks eq:net-gQ, modular-kernel integral; sec_optimality eq:opt-gap, sup over tau);
   equality is not stated or proved in the manuscript. Either prove it or rename one (R7 §2.5).
2. [author] W family (\widetilde W_M, \widetilde W_s, \widehat W_sigma, W_gamma, W_t) and the remaining "letters with many
   meanings" of R7 §2.6 (F, S, z, Z, T, delta, V, A/B/C, E, iota, \mathcal E, theta vs theta_fr, varpi(a,b), varsigma,
   \mathsf B, \mathsf L, Phi^{(2)}, c_i in the proof of thm:qf-fidelity, \widehat\omega in Sec. 4.4): left; no rename proposed.
3. [author] R7 §2.7: a table of main symbols in the paper (not done; a new section is outside this mandate).
4. [author] S15 (sec_networks l.214-229 vs lem:moebius-vacuum(b)): hypotheses differ (pole at an endpoint of K); a pointer
   would need lem:moebius-vacuum(b) to be extended to that case.
5. [author] S20 (shorten intro sketches), forward references of R7 §6 (prelim conformal-structure subsection, prop:monotone,
   sec_networks l.431), Duhamel consolidation, length/split (R7 §9): structural decisions, not taken.
6. [author] Bibliographic data: see G (Ahlfors, Kato, Jones; pages for BGL, LX, FHSW, CDIT; journal versions of CW, CKL07,
   AU, Derez, NF). Not in refs/.
7. [orchestrator] Card discrepancy reported by R6 (compression-not-optimal-exact-fidelity Statement stronger than the proof
   when theta_fr = 1; 0.0143 without taper caveat): not a manuscript matter; unchanged here.
8. [orchestrator] New result in the manuscript: lem:Phi-additive (Phi for r components = r Phi for one component, every
   zeta) and the strengthened thm:global-bound / cor:cubic / prop:petz-not-optimal(3). Cards rrr-bound-small-zeta and
   rate-of-remainder state the bound for ONE component (r=1, range up to pi sqrt6); no card states an r >= 2 version (KB query
   "network global", "global bound r components": 0 cards), so the r >= 2 statements (before F2: pi sqrt(6/r); now
   -(r/2)log(1-zeta^2/(6pi^2)) on [0, pi sqrt6)) rest on the manuscript's own proof, now via lem:Phi-additive. A card for
   lem:Phi-additive and the r-component bound, and a referee check of lem:Phi-additive, are needed (AGENTS §2).
9. [verify] The ±0.003 of theta-value: the card does not say how it was formed; the manuscript now says only that it
   "refers to" the h^p extrapolations (0.3835-0.3847 per the card); theta_three_fits.out gives 0.38388-0.38445 for the same
   fits (slightly different from the card's range).

## Last repairs (orchestrator, after R6 second re-review)
(1) rem:theta-numerics(2), sec_optimality: each interval now carries its method: h^p fit 0.3839-0.3845 (five families;
    theta_three_fits.out SUMMARY 0.38388-0.38445 raw, 0.38393-0.38436 ycorr); geometric extrapolation 0.3835-0.3847 over
    families and windows, 0.3831-0.3854 for ratio in [0.55,0.62] (F3_RESULTS.md l.170-172); ±0.003 stated to cover these and
    NOT the fit law (linear-in-h fits admissible at threshold 1e-3 for 3 of 5 families: 0.3781-0.3810, raw 0.37812-0.38046,
    ycorr 0.37867-0.38101); "threshold fixed after the data had been inspected" stated. APPLIED.
(2) rem:numerics(1), sec_outlook: both values are power-tail extrapolations; uncertainty excludes the tail law. f2 uses free p
    (p=1: 0.00855-0.00856, p=2: 0.00845-0.00846); s2 uses p=1 (free p: 0.0810-0.0824, p=2: 0.0782-0.0785). Source
    numerics/boson/boson_recovery.out, three configurations each. No reason for the choices given. APPLIED.
(3) g_Q: sentence added after the definition of V in sec_optimality (before the definition of T): in the half-line chart, for
    delta Hilbert-Schmidt with iint|delta|^2/nu < inf, the sup form equals eq:net-gQ with r=1 (t-scaling, V>0 for tau != 0,
    V = Tr(Q tau (1-Q) tau) by cyclicity, lem:net-legendre with A=delta). RESTRICTED to that class; the "otherwise +inf"
    step NOT written. Uses checked: sec_optimality uses only the sup form (thm:all-channel(3), its proof, the remark after
    it); sec_networks only the integral form; no statement combines them. Section r=1 (l.248), lem:net-legendre needs
    the half-line chart, which is the chart of Phi_opt(zeta). APPLIED (restricted). OPEN item 1 resolved for that class.
(4) lem:fer-wick: finite-rank n -> m (as in the particle-hole paragraph before the lemma; n stays the word length);
    X_0 -> \widetilde X (no other \widetilde X in sec_fermion). APPLIED.
Final build (3 pdflatex runs, build_F2): 114 pages; 0 '^! [A-Z]'; 0 undefined; 0 multiply defined; 0 overfull > 5pt
(22 <= 5pt). Copied to paper_main/main.pdf (new sentence of (3) on p.102).
