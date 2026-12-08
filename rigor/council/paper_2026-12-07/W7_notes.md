# W7 notes (sec_prelim.tex subsection 2.5: fermion-net foundation) — not for the manuscript

Build: `cd cft_cmi/paper_main && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_W7 -jobname=drv_W7 drv_W1.tex`; last run 28 pages, no `^!` line. Undefined: refs to sec_fermion/sec_universality labels (driver builds sec_prelim alone) and citations CKL07, CKLW, Teschl (bib entries requested below).

## Orientation finding (affects FN1-FN4 and all users)
The free fermion of def:fermion (P_+ = 1_{(-inf,0)}(p)) has POSITIVE energy for the REVERSED orientation of R: Gamma(T_{-a}) has nonnegative generator (lem:fer-positive), and the rotation modes give W~_{M_theta} e_n^± = e^{±i(n+1/2)theta} e_n^±, so the rotation generator for the paper's orientation is <= 0. So F_r with Gamma(W~_M) is NOT a conformal net in the sense of ss:pre-nets as it stands. The fix in sec_prelim: rho(x) = -x, F^rho_r(K) := F_r(rho K), U^rho(g) := Gamma(W~_{q(g)^rho}), M^rho = [[a,-b],[-c,d]], and the antiunitary Theta (lem:pre-Theta) with Theta F_r(K) Theta^* = F^rho_r(K).

## FN1 (prop:fermion-net)
(a) Moebius covariance of F^rho_r under U^rho of the universal cover, U^rho(R(2pi)) = Gamma(-1), grading, cyclicity, graded locality. (b) L_0 has spectrum in (1/2)N_0, ker L_0 = C Omega (explicit basis e_n^±). (c) Diff^+(S^1) covariance on H^0 (even part), built from lem:pre-restricted, lem:pre-jump, lem:pre-pushforward, fragmentation. (d) c = r. (e) Theta transport. All proved in the text; (d) via lem:TT-norm(c) and prop:fermion-stress(c). Conclusion sentence: (F^rho_r, U^rho, Omega, Gamma(-1)) is a graded conformal net (def:uni-graded) with central charge r.

## FN2 (prop:fermion-stress)
T_F(f) := T^rho(rho_* f), rho_*f(x) = -f(-x), f in class S (C^1, compact support, piecewise smooth). (a) ||.||_{3/2} finite, T_F(f) self-adjoint on H^0, Omega in D, <Omega,T Omega> = 0. (b) e^{isT_F(f)} = lambda_s Gamma(W_push Exp(sf))|_{H^0}; for f = f_c this is W~_s of lem:implementer. (c) for smooth f: T_F(f)Omega = i iota(P_- L_f P_+), norm^2 = r/(48 pi^2) int_0^inf p^3 |f^(p)|^2 dp (matrix-element proof). (d) Theta^* T^rho(f) Theta = -T_F(f). (c) is NOT stated for f_c (not needed: prop:ff-infimum(2) needs only the implementing property).

## FN3 (prop:fermion-BW)
(a) (Delta^rho_K)^{it} = U^rho(delta~_K(-2 pi t)) = Gamma(W~_{D_K(-2pi t)^rho}) from CKL07 Thm 2(i) p.7, hypotheses checked against CKL07 pp.5-6 via prop:fermion-net(a),(b). (b) Delta_K^{it} (of F_r(K), chart of def:fermion) = Gamma(W~_{D_K(+2 pi t)}): OPPOSITE sign to (BW) of ss:pre-nets. Sign checked independently with Borchers Thm II.9(A)(a), pp.322-323, for M = F_r((-inf,0)), U(a) = Gamma(T_{-a}); consistent with prop:petz-borchers(2). D_K(u) in SL(2,R) is the lift of delta_K(u).

## FN4 (lem:fermion-first-order)
With Gamma(W~_sigma) the second quantisation whose restriction to H^0 is e^{i sigma T_F(f_c)}: ||Gamma(W~_sigma)^* Omega - Omega + i sigma T_F(f_c) Omega|| = o(sigma), by Teschl Thm 5.1(ii), p.124.

## Wick formula and omega_Q (W5 requests)
Paragraph "Existence and four-point function" after the definition of omega_Q: existence and uniqueness of omega_Q for 0 <= Q <= 1 from Derez Thm 43(1),(4), pp.47-48 and Sec. 10.1 p.46 (uniqueness by density of polynomials); eq:pre-wick4: omega_Q(a^*(f)a(g)a^*(h)a(k)) = <g,Qf><k,Qh> + <k,Qf><g,(1-Q)h>.

## Sources read
- CKL07 (refs/CKL07_0705.3609.pdf): axioms pp.5-6, twisted locality p.6, Thm 2 (BW) p.7, Prop 7-8 p.8. Its Lambda_I refers to [5] = BGL; the identification with delta_K uses the paragraph after (BW) in ss:pre-nets, and the sign is re-derived by Borchers.
- Borchers92 (refs/Borchers92_CMP143.pdf): Thm II.9, pp.322-323.
- Teschl (refs/Teschl_MMQM.pdf): Thm 5.1(ii), p.124 (statement begins p.123).
- CKLW (refs/CKLW18_1503.01260.pdf): Sec 3.1 p.13; Thm 3.4 p.19; eq.(25) p.18.
- CW: Thm 4.4 p.13, Prop 4.5 p.14. CDIT: Prop 2.3 p.6. Derez: Thm 28 p.29, Thm 30-31 pp.31-32, Sec 10.1 p.46, Thm 43 pp.47-48.
- Wassermann98 (math/9806031): Sec 3 p.10, Sec 14-15 pp.20-21: read, NOT cited (its conventions differ; the continuity lemma is proved directly in lem:pre-restricted).

## Edits for the integrator
1. sec_universality.tex, proof of thm:B (l.457-460). Replace
   "the free fermion net $\mathcal F_1$ of \cref{def:fermion}, a graded conformal net in the sense of \cref{def:uni-graded} with central charge $1$; by \cref{prop:ff-infimum}, $4\dist(T(\fc)\Omega,\overline{\mathcal F_1(I)'_\sa\Omega})^2=2/(3\pi^2)$."
   by
   "the free fermion net $\cF_1^\rho$ of \cref{prop:fermion-net}, a graded conformal net in the sense of \cref{def:uni-graded} with central charge $1$ and stress tensor $T^\rho$. The antiunitary $\Theta$ fixes $\Omega$ and maps $\cF_1(I)$ onto $\cF_1^\rho(I)$ (\cref{prop:fermion-net}(e)), hence $\cF_1(I)'_\sa$ onto $\cF_1^\rho(I)'_\sa$, and $\Theta^*T^\rho(\fc)\Omega=-T_\cF(\fc)\Omega$ (\cref{prop:fermion-stress}(d)); so $\dist(T^\rho(\fc)\Omega,\overline{\cF_1^\rho(I)'_\sa\Omega})=\dist(T_\cF(\fc)\Omega,\overline{\cF_1(I)'_\sa\Omega})$. By \cref{prop:fermion-stress}(a),(b) and \cref{lem:fermion-first-order}, $T=T_\cF(\fc)$ satisfies the hypothesis of \cref{prop:ff-infimum}(2), which gives $4\dist(T_\cF(\fc)\Omega,\overline{\cF_1(I)'_\sa\Omega})^2=2/(3\pi^2)$."
2. sec_fermion.tex, prop:ff-infimum(2). Replace
   "let $T$ be a self-adjoint operator on $\cH$ with $\Omega\in D(T)$"
   by "let $T$ be a self-adjoint operator on $\cH$ or on $\cH^0$ (\cref{ss:pre-fermion}) with $\Omega\in D(T)$",
   and replace "for instance $T=T(\fc)$, the stress tensor of the free fermion, whenever $e^{isT(\fc)}$ implements the flow of $\fc$ as in \cref{lem:implementer}."
   by "for instance $T=T_\cF(\fc)$ of \cref{prop:fermion-stress}, by \cref{prop:fermion-stress}(b) and \cref{lem:fermion-first-order}."
   (Check that the proof of (2) uses only e^{-isT}Omega and Omega in D(T); then H^0 suffices.)
3. sec_networks.tex, thm:network-c Step 4 (l.1097-1102). Replace
   "We evaluate the common value in the one-component free fermion $\mathcal F_1$, a graded conformal net with $c=1$ (\cref{thm:B}), using two of its properties: its modular group is $\Delta_I^{it}=\Gamma(\Wpush{\delta_I(-2\pi t)})$, and the phases of the implementers $\Gamma(\widetilde W_\sigma)$ of \cref{lem:implementer} can be chosen so that $\norm{\Gamma(\widetilde W_\sigma)^*\Omega-\Omega+i\sigma\eta_c}=o(\sigma)$, $\eta_c=T(\fc)\Omega$ being the vector of \cref{prop:ff-infimum}."
   by
   "We evaluate the common value in the one-component free fermion $\cF_1^\rho$, a graded conformal net with $c=1$ (\cref{prop:fermion-net}), transported by the antiunitary $\Theta$ to $\cF_1$; $\Theta$ fixes $\Omega$, so fidelities and $\gB$ are unchanged. Two properties are used: the transported modular group is $\Theta^*(\Delta_I^\rho)^{it}\Theta=\Gamma(\widetilde W_{D_I(-2\pi t)})$, the second quantisation fixing $\Omega$ of the M\"obius unitary of $\delta_I(-2\pi t)$ (\cref{prop:fermion-BW}(a),(b)), and the implementers $\Gamma(\widetilde W_\sigma)$ of \cref{lem:fermion-first-order} satisfy $\norm{\Gamma(\widetilde W_\sigma)^*\Omega-\Omega+i\sigma\eta_c}=o(\sigma)$ with $\eta_c=T_\cF(\fc)\Omega$, the vector of \cref{prop:ff-infimum}(2)."
   In the next sentence replace each "\Delta_I^{it_k}" by "\Gamma(\widetilde W_{D_I(-2\pi t_k)})" (and "\Delta_I^{-it_k}" by its adjoint). Note: in the chart of def:fermion, Delta_I^{it} of F_1(I) itself is Gamma(W~_{D_I(+2 pi t)}) (prop:fermion-BW(b)); the old clause had the wrong sign. Also the old "\Wpush{\delta_I(...)}" is not defined on all of hh for bounded I (delta_I has a pole); W~_{D_I} is.
4. sec_prelim.tex itself (not my subsection, not edited): lem:cross-ratio(c), l.253, defines s_t := s*(1+e^{-2 pi t}), while prop:petz-borchers(3) (eq:fer-st) has s_t := s*(1+e^{+2 pi t}). One of them must be aligned.
5. Forward references from Sec. 2 into later sections: lem:fer-HS, lem:fer-flow, lem:fer-positive, lem:implementer, prop:petz-borchers, eq:fer-fc (sec_fermion) and def:uni-graded, eq:uni-fc (sec_universality). Recommend moving lem:fer-HS, lem:fer-flow, lem:fer-positive before ss:pre-fermion, or accept forward references (no circularity: none of these use prop:fermion-*).
6. Symbol clashes: Theta is also a local symbol in sec_fermion (~l.567); rho is used locally elsewhere in sec_prelim. Rename one if they meet.
7. Every result that calls F_1 "a conformal net" with U = Gamma(W~_M) in the paper's orientation must go through F^rho_1 or Theta (orientation finding above).

## Cut-backs
- prop:fermion-stress(c) is stated for smooth compactly supported f only, not for f_c; not needed downstream.
- Wassermann98 not used (convention mismatch); continuity proved directly.
- No statement of the brief was dropped.

## Bibliography requests (data read from the PDFs)
- CKL07: S. Carpi, Y. Kawahigashi, R. Longo, Structure and classification of superconformal nets, arXiv:0705.3609v2 (3 Mar 2008). (Journal data not on the arXiv PDF; integrator to add if a PDF of the journal version is obtained.)
- CKLW: S. Carpi, Y. Kawahigashi, R. Longo, M. Weiner, From vertex operator algebras to conformal nets and back, arXiv:1503.01260v4 (8 Oct 2018).
- Teschl: G. Teschl, Mathematical Methods in Quantum Mechanics. With Applications to Schrödinger Operators, Graduate Studies in Mathematics 99, American Mathematical Society, Providence, RI, 2009.
