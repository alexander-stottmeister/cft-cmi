# R4 referee report — Section 5 "Networks of compressions" (paper_main/sec_networks.tex)

Referee: REF-PM-4 (opus). Date 2026-12-07. Stance adversarial. Line numbers refer to sec_networks.tex as read on 2026-12-07.

## (A) Verdict table

| label | line | verdict | reason |
|---|---|---|---|
| def:protocol | 42 | STANDS | (ii) step map maps K∪C into K iff s ≥ ℓ_C/ℓ_B (checked l.248-250); (iv) well posed |
| lem:pm-schwarzian | 89 | STANDS | (a) v_μ'=½v_μ² for Möbius; (b) jumps −2σ both signs (rechecked k^- piece l.117); (c) jump rule; (d) 3-jet determines Möbius; counterexample l.138 correct |
| thm:general-rule | 142 | STANDS | downward induction with lem:pm-schwarzian(b),(c) |
| thm:corner-calculus | 166 | STANDS | (N) ⇒ x^(n) ≤ x^(n') ⇒ k_{n'} fixes x^(n) with derivative 1; (a),(b),(c) ⇒ (N) checked; example l.202-209: k_2((0,3))=(4/3,3) recomputed |
| lem:net-step | 225 | STANDS | reduction to thm:normal (valid for all s≥0); k^- = μ∘k^+ with μ: w↦w−σ, pole x+1/σ off closure of K_+ |
| thm:state-schwarzian | 259 | STANDS | (2) uses W_μ^{K_1}; (3) σβ_K(x)=ℓ_A s/(ℓ_A+ℓ_BC) recomputed |
| thm:rigidity | 313 | STANDS | (a) ODE argument, (b) off-diagonal kernel, (c) negative masses; MINOR: l.369 cites def:fidelity for "F=1 only if equal", which is lem:pre-fid-props(c) |
| lem:net-fiber | 423 | STANDS | prefactor algebra and eq:net-Vint rechecked; eq:net-Vint verified numerically at 5 values of a (R4/r4_kernel_check.out) |
| thm:kernel | 462 | STANDS | (a)-(e) re-derived line by line; closed form, Λ(0), Λ̂(0), weight, bounds, decay, pos.-def. recomputed at 30 digits; MINOR wording l.539, l.546 |
| lem:net-canon | 572 | STANDS | (b) parameter e^{y_k}σ = s m_k recomputed |
| lem:net-duhamel | 597 | STANDS | form identity ⇒ C=C*, S2-Bochner formula, block vanishing, (c); MINOR notation G vs G_σ |
| (paragraph l.632-647, interface repair) | 632 | STANDS | f_c(x)=ℓ_BC f(x/ℓ_BC) verified from eq:fer-fc; flow conjugated by x↦ℓx; dilation unitary commutes with P_+; form identity on D(G) by differentiating ⟨W̃φ,P_−W̃ψ⟩ |
| lem:net-product | 652 | STANDS | (a) functoriality + lem:net-canon(b); (b) telescoping G_tot; (d) o(s) via strong continuity of U_k(s) |
| lem:net-frame | 706 | STANDS | μ_K Möbius (det ℓ(b_+−b_−)>0), y∘μ_K=y_K, strength identity; MINOR notation ν (Möbius) vs ν (weight) |
| lem:net-legendre | 743 | STANDS | completion of square with matrix kernel; density argument |
| lem:net-infimum | 782 | STANDS WITH REPAIR | (a),(b) and the projection argument correct; the M=1 step applies prop:ff-infimum(1) (stated for ℓ_BC=1) in a general chart without saying why — one-sentence dilation repair, see B2 |
| thm:network-ff | 824 | STANDS | lower bound (AU inf + Wick) and upper bound (overlap formula) rechecked; fixed configuration only |
| prop:network-global | 889 | STANDS WITH REPAIR | form identity for X verified (E1 repair correct); hypothesis of thm:index-zero holds but the link via lem:net-duhamel(a) is not written (B1); hypothesis sζ_max<π√3 unused |
| thm:two-corner-uniform | 949 | STANDS | Step 2 verified: all bounds are invariant under conjugation by the dilations, so E(s) is independent of y_1,y_2 and of ζ∈𝒵 |
| cor:vwz | 1029 | STANDS | all strengths/positions recomputed; only 1 ≤ liminf ≤ limsup ≤ 2 claimed; VWZ eq. (5.9) p.47 and protocols pp.43-44 verified in the PDF |
| thm:network-c | 1079 | STANDS (statement) / REPAIR (remark l.1130-1136) | Step 4 sign/orientation verified; statement is about the canonical product U(s) only; the remark's claim that protocols of a general net reduce to U(s) is unproved (B3); s↓0 vs s→0 (B5) |

## (B) Findings (failures first)

No FAILS. No statement of Section 5 is false or stronger than its proof, after the repairs below.

B1. [REPAIR] sec_networks.tex:908-909 — prop:network-global — "So $b_X:=\Pm C_X\Pp=b+i\Pm h'\Pp$, and \cref{lem:group-bound} gives ..." — lem:group-bound holds "under the hypotheses of thm:index-zero", i.e. σ^{-1}(P_+ − e^{σX*}P_+e^{σX}) → C in S2 (sec_fermion l.969-972). The text verifies only the FORM identity of lem:net-duhamel; the S2-differentiability follows from lem:net-duhamel(a) (‖G_σ−σC_X‖_2=o(σ), two-sided), which is never invoked. The hypothesis IS met; the link is missing. Repair (insert before "and \cref{lem:group-bound}"): "By \cref{lem:net-duhamel}(a), $\sigma^{-1}(\Pp-e^{\sigma X*}\Pp e^{\sigma X})\to C_X$ in $\Stwo$ as $\sigma\to0$, which is the hypothesis of \cref{thm:index-zero}; hence". The same implicit step is used in thm:two-corner-uniform Step 2 (l.978-979) and is covered by the same sentence.

B2. [REPAIR] sec_networks.tex:807-811 — lem:net-infimum(c) — "by \cref{prop:ff-infimum}, applied to each of the $r$ components ... $\le r\cdot2\cdot\frac{\gB}8|_{r=1}$" — prop:ff-infimum(1) is stated in the half-line chart with ℓ_BC=1 (sec_fermion l.907), and "b = −P_−L_{f_c}P_+ in the sense of lem:fer-Gamma" also refers to ℓ_BC=1, whereas ss:net-law works with general ℓ_BC (l.563). The transfer is true: the dilation D_ℓ g = ℓ^{-1/2}g(·/ℓ) commutes with P_+, maps h_{I'} (ℓ=1) onto h_{I'} (ℓ), conjugates the groups W̃_σ (l.635-637), hence conjugates b, and preserves ‖·‖_2 and the class of h' (finite rank or 𝒜'_I). Repair: add after "in the sense of \cref{lem:fer-Gamma}": "(for $\lBC\ne1$ after conjugation by the dilation $g\mapsto\lBC^{-1/2}g(\cdot/\lBC)$, which commutes with $\Pp$, maps $\hh_{(1,\infty)}$ onto $\hh_{I'}$ and carries $b$ for $\lBC=1$ to $b$; both sides of the inequality below are invariant under it)". Same remark for the identification D^(1)=E_ICE_I at l.645-647 (the modular kernel of D^(1) is dilation-invariant because 𝔐 is defined through y=−log(1−x/ℓ_BC); one clause suffices).

B3. [REPAIR] sec_networks.tex:1130-1133 — remark after thm:network-c — "A protocol satisfying (N) whose steps are right compressions taken from left to right, such as Protocols 1 and 2 above, has a product of step implementers of this form after the Möbius change of frame of lem:net-frame." — For a general net this is asserted without proof: lem:net-frame is a free-fermion statement (one-particle push-forwards), the step maps of a protocol are never defined for a general net, and the identification of a step implementer conjugated by U(μ_K) with Δ_I^{it_k}U_{sζ_k}Δ_I^{-it_k} up to a unitary commuting with 𝒜(I) (which would need Diff-covariance + Haag duality, and the fact that μ_K∘k^+_{x,σ}∘μ_K^{-1} = k^+_{μ_K(x),σ/μ_K'(x)} on I) is not carried out. The theorem itself is correctly stated for the canonical product U(s) only (and the intro, sec_intro l.157-170, says so). Repair: replace the sentence by "For the free fermion, a protocol satisfying (N) whose steps are right compressions taken from left to right, such as Protocols 1 and 2, realises $\omega\circ\alpha_{\Psi_1}$ after the change of frame of \cref{lem:net-frame}; for a general net the identification of a protocol's step implementers with $U(s)$ is not used here." Also l.10 ("proves this law, first for the free fermion and then for every conformal net") should read "... and, for the canonical product of implementers, for every conformal net".

B4. [MINOR] sec_networks.tex:7-8 — section opening — "it equals the vacuum only if the measure vanishes, which never happens" — contradicts l.372-376 (a single step conditioning on the whole block recovers the vacuum). Repair: "which never happens when the last step keeps a non-empty part of the block".

B5. [MINOR] sec_networks.tex:1089-1096 — thm:network-c Steps 1-2 — Step 1 proves ‖ξ_s−Ω+isη_tot‖=o(s) "as s↓0", but thm:second-variation (sec_prelim l.490-493) needs a family (ξ_s)_{|s|<s_0} norm-differentiable at 0 (two-sided). U(s) is defined for all real s and (H2) of thm:implementation and lem:fermion-first-order are two-sided, so the induction works verbatim for s→0. Repair: replace "s↓0" by "s→0" in Step 1 and in Step 4 (l.1120-1121), and say "for s∈ℝ" in the definition of U(s) (l.1071).

B6. [MINOR] sec_networks.tex:369 — thm:rigidity(c) — "$\Fid(\varphi,\psi)=1$ only for $\varphi=\psi$ (\cref{def:fidelity})" — the statement is lem:pre-fid-props(c), not def:fidelity. Repair: cite \cref{lem:pre-fid-props}(c).

B7. [MINOR] sec_networks.tex:539 — thm:kernel(d) — "using $e^{-a_ny}<e^{-3y/2}$ for $n\ge1$" — equality holds for n=1 (a_1=3/2); the strict final inequality is still true (strict for n≥2). Repair: "$e^{-a_ny}\le e^{-3y/2}$ for $n\ge1$, with strict inequality for $n\ge2$". l.546: "bounded by $a_ne^{-a_n\epsilon}$" fails for n=0 (factor |1−a_0²|^{-1}=4/3); harmless (one term). Repair: "by $\frac43a_ne^{-a_n\epsilon}$".

B8. [MINOR] sec_networks.tex:416-419 — eq:net-D1 — "$\pm$ ... the sign depending only on the orientation convention for defects" — a defined object should carry one sign; prop:gB-fermion fixes D^(1) through eq:fer-kernel. Repair: state the sign of eq:fer-kernel (or write the kernel of |D^(1)|² only, which is all that is used).

B9. [MINOR] sec_networks.tex:891-892 — prop:network-global — the hypothesis $s\zeta_{\max}<\pi\sqrt3$ is not used in the proof (only $2s^2\zeta_\Sigma^2/(12\pi^2)<1$, i.e. $s\zeta_\Sigma<\pi\sqrt6$, enters Step 3; lem:group-bound holds for all real σ). Not an error; dropping it gives a stronger, still proved statement.

## (C) Checklist items 2-8

### 2. Direction ledger
| statement | quantity | model | direction claimed | direction proved |
|---|---|---|---|---|
| thm:state-schwarzian(3) | −log F (exact) | F_r, one parabolic step | equality with Φ(σβ_K(x)) | equality (Möbius transport) |
| thm:rigidity(c) | −log F (exact) | F_r, any one-sided protocol, last step keeps part | > 0 | > 0 (Schwarzian ≠ 0 ⇒ two-point functions differ ⇒ F<1) |
| thm:kernel(c) | Λ(y) | closed form | two-sided bounds | two-sided (series with b_0>0, b_n<0, Σ_{n≥1}|b_n|=2/3) |
| thm:network-ff | Φ_net(s), exact | F_r, fixed corner data | equality to o(s²) | lower: AU-inf + Wick, liminf ≥ g_Q; upper: overlap formula, limsup ≤ g_Q; both for the exact quantity |
| prop:network-global | Φ_net(s), exact | F_r, all s in range | upper bound | upper (det formula, lem:group-bound, Π(1−v²)≥1−Σv²) |
| thm:two-corner-uniform | Φ_net(s), exact | F_r, M=2 | upper, uniform in y, ζ∈𝒵 | upper only; no uniform lower bound claimed |
| cor:vwz | ratio Φ^(2)/Φ^(1) of two exact quantities | F_r, VWZ protocols 1,2, a/b→0 | 1 ≤ liminf, limsup ≤ 2 | limsup: uniform UPPER bound on Φ^(2) / exact asymptotic of Φ^(1) (thm:A, a limit, not a one-sided bound) — admissible; liminf: LOWER bound on Φ^(2) by restriction (lem:pre-fid-props(a)) / exact asymptotic of Φ^(1) — admissible. No ratio of two one-sided bounds of the same side is used. |
| thm:network-c | −log F (exact) | any conformal net, canonical product U(s), fixed data | equality to o(s²) | equality (second variation + net-independence of g_B/c + value from thm:network-ff) |
The remark l.1063-1065 correctly says that the limit 2 is not proved (the lower half of the law is not uniform in the separation).

### 3. Strength
- No statement is stronger than its proof (after B1-B3). The network law (thm:network-ff, thm:network-c) is at FIXED corner data; the only uniform statement is thm:two-corner-uniform (upper half, M=2), and cor:vwz uses uniformity only through it (upper bound); the lower bound of cor:vwz uses only the single-corner thm:A. No other statement or proof in Section 5 uses uniformity of the o(s²) in the separations (checked: l.884-887, 1044-1065, thm:network-c Steps 1-4).
- Unused hypothesis: prop:network-global, sζ_max < π√3 (B9).
- thm:network-c is stated for the canonical product U(s) (class stated precisely in the theorem through the displayed definition l.1070-1072); the extension to protocols of general nets is only in a remark and is unproved (B3). The section opening l.10 slightly overstates (B3).
- Hypothesis (N): used exactly in thm:corner-calculus, thm:state-schwarzian(2) second sentence, lem:net-frame last sentence, cor:vwz (verified for Protocol 2: a ∉ (a+b, 2a+2b)); not needed and not assumed in thm:general-rule, thm:state-schwarzian(1),(3), thm:rigidity. Correct.
- W_μ^K := ε_K W̃_M: checked at every use — lem:net-step (x ∉ K case; k^- case with K_+), thm:state-schwarzian(2) (K_1=γ_1(K)), thm:rigidity(b) (via (2)), lem:net-frame (W^K_{μ_K}, pole b_− ∉ K; W^{I_1}_ν), cor:vwz lower bound (W_μ^{k_2(K_0)}, pole a−b ∉ K_0). In each case K is open and contains no pole, so a−cy ≠ 0 on μ(K) (argument l.213-214, valid also for unbounded μ(K)), W_μ^K commutes with P_+ (lem:moebius-vacuum(a)) and agrees with W_μ on h_K. Correct. (Note: the paragraph l.211-218 does not need lem:moebius-vacuum(b), whose hypothesis "no pole in the closure" would fail for μ_K; the paragraph re-proves (b) for open K. Good.)

### 4. Circularity
No label of Section 5 is cited in sec_prelim, sec_fermion or sec_universality (grep of all 30 Section-5 labels). Dependencies (transitively outside Section 5):
- thm:kernel ← lem:net-fiber ← prop:gB-fermion (value 1/(3π²), modular kernel of D^(1)), lem:fer-modular; prop:fermion-net(d) (name c=r only).
- thm:network-ff ← lem:net-product ← lem:net-duhamel, lem:fer-Gamma, lem:implementer, lem:fer-flow, eq:fer-fc; lem:net-legendre; lem:net-infimum ← prop:ff-infimum(1) ← prop:gB-fermion, lem:fer-wick, thm:three-faces; thm:overlap; eq:pre-wick4; eq:pre-AU-inf; def:fidelity.
- prop:network-global ← thm:index-zero, lem:group-bound, lem:net-duhamel, lem:net-infimum, thm:overlap, Teschl Thm 5.1.
- thm:two-corner-uniform ← proof of prop:network-global, lem:net-infimum, lem:net-duhamel(c), lem:group-bound, eq:net-gQtot.
- cor:vwz ← thm:two-corner-uniform, thm:kernel(c), thm:A, lem:net-frame, thm:state-schwarzian(3), lem:net-step, lem:pre-fid-props(a).
- thm:network-c ← thm:implementation(H1),(H2), (BW) [BGL], thm:second-variation, thm:c-linear Steps 1-5, lem:HT-reduces, thm:three-faces, prop:fermion-net(a),(d),(e), prop:fermion-BW(a),(b), prop:fermion-stress(d), lem:fermion-first-order, lem:net-product(c), thm:network-ff.
thm:A, thm:c-linear, thm:B and the fermion-net results do not depend on Section 5. No cycle.

### 5. Literature
Citations with a locator in Section 5 (4), all checked in refs/ with pdftotext:
- \cite[Thm. 5.1, pp. 123--124]{Teschl} (l.905) and \cite[Thm. 5.1 (ii),(iii)]{Teschl} (l.918): refs/Teschl_MMQM.pdf, PDF pp.135-136 = printed pp.123-124. "Theorem 5.1. Let A be self-adjoint and let U(t)=exp(−itA). (i) U(t) is a strongly continuous one-parameter unitary group. (ii) The limit lim_{t→0} t^{-1}(U(t)ψ−ψ) exists iff ψ∈D(A), in which case it is −iAψ. (iii) U(t)D(A)=D(A) and AU(t)=U(t)A." Used with A=iX (self-adjoint by the Kato–Rellich-free argument l.901-903, correct since h' is bounded). Hypotheses met. MATCH.
- \cite[Sec. 5, pp. 43--44, Fig. 24]{VWZ} (l.1019): refs/VWZ_2307.14434.pdf, printed pp.43-44: Protocol 1(A) = P_{B→BCD} applied to ρ_AB ("with CD playing the role of C"); Protocol 2 = P_{B→BC} then P_{C→CD}; Fig. 24 on p.45 (printed; the figure follows p.44). MATCH with l.1023-1024. Locator "Fig. 24" correct; the figure itself is on printed p.45, the text pp.43-44 — acceptable.
- \cite[eq. (5.9), p. 47]{VWZ} (l.1022): printed p.47: η = L_A(L_C+L_D)/((L_A+L_B)(L_B+L_C+L_D)), free fermion, λ=0, L_A=L_D, L_B=L_C. With L_A=L_D=a, L_B=L_C=b this is a/(a+2b) (recomputed, R4 script). MATCH. VWZ's own claim (5.10) is a numerical statement "−log F(2) ≈ −log F(3) ∝ f'cη²"; the manuscript makes no claim about VWZ's numerics beyond the protocols' definitions, and claims only 1 ≤ liminf ≤ limsup ≤ 2 (l.1031), not the limit 2 (l.1063-1065 says it is not established). Correct.
No citation in Section 5 to a source outside refs/.

### 6. Numbers
Own script: rigor/council/paper_2026-12-07/R4/r4_kernel_check.py (mpmath, 30 digits; tolerances fixed in the header before the run: 1e-25 closed forms, 1e-20 1D quadrature, 1e-10 nested 2D quadrature at 15 digits), output R4/r4_kernel_check.out. Command: `cd …/R4 && $PYTHON -u r4_kernel_check.py > r4_kernel_check.out`.
- Λ(0)=1/(12π²)=0.00844343197019481428699: closed form, series Σb_n=2 and total weight ∫Λ̂ all agree (|diff| = 0 at 30 digits).
- Λ̂(0)=1/(48π)=0.006631455962162305657: limit p→0 agrees (2.8e-26).
- Closed form eq:net-kernel-closed vs series of (b) vs spectral integral of (a): y = 1e-6, 1e-3, 0.1, 0.5, 1, 2, 5, 10, 20, 40, −3: max deviation ≤ 1e-30 at y ≥ 0.1; spectral at y=1e-6: 7e-23 (tol 1e-20).
- y=1e-3, spectral vs closed: 8.1e-17 > tol 1e-20 (the only FAIL line in the final output). One diagnostic attempt: the spectral integrand ~p^{-3}cos(10^{-3}p) oscillates inside the quadrature panels beyond p~10³; two different meshes (decimal, dyadic) give 7.0e-17 and 8.1e-17, quadosc gives 2.4e-5 (unreliable at ω=1e-3). Closed form vs series at y=1e-3: 1.1e-15 (nsum-limited). Diagnosis: quadrature error, not the formula, which matches to 30 digits at y=1e-6 and at all y≥0.1 and was re-derived by hand. Reported, not hidden.
- Numerical caveat (not a manuscript error): eq:net-kernel-closed cancels to relative size e^{−|y|}; at fixed 30 digits it loses all digits by |y|≈80. The script raises the working precision by |y|/ln 10 digits; the series (b) is the stable form for large |y|.
- Decay: Λ(y)·e^{|y|/2}·9π² = 0.999991 (y=10), 1 − 4e-10 (y=20), 1 − 9e-19 (y=40): rate e^{−|y|/2} with constant 1/(9π²), as in thm:kernel(c).
- Bounds of (c) and strict decrease (d) on y∈[0,40], step 0.1: OK.
- eq:net-Vint at a = 0.01, 0.5, 1, 3, 10: |diff| ≤ 2e-30.
- Λ from its DEFINITION (1/4)Re∬|D^(1)|²/ν e^{−iκ_−y/2π} (eq:net-D1 kernel, stable form of ν and q_κ−q_κ', nested quadrature, independent of lem:net-fiber): mpmath, y=0: 2.1e-11 (tol 1e-10) OK, hence ∬|D^(1)|²/ν = 1/(3π²) to 8.4e-11 (value of prop:gB-fermion). Second, double-precision implementation R4/r4_kernel_def_scipy.py (output r4_kernel_def_scipy.out; tol 1e-8 relative to Λ(0); the fiber asymptotics is used only for the tail u>4000, of size <3e-9): y = 0, 0.5, 1, 4: |diff|/Λ(0) = 1.0e-9, 2.6e-9, 1.9e-9, 7.1e-10, all OK.
- Strict positive definiteness: min eigenvalue of [Λ(y_j−y_k)] over 200 random configurations (M=2..8, including near-coincident points 0, 1e-3, 2e-3): 1.95e-9 > 0 (30-digit arithmetic).
- Corner arithmetic: example l.202-209, k^-_{2,1}(0)=4/3; cor:vwz strengths t, t(t+2)/(2(t+1)), t, position log(t/(t+2)), β_{K_0}(a+b)=b(a+b)/(a+2b), lower-bound strength 2t/(t+2), VWZ x=a/(a+2b): exact at two (a,b).
- Constants: π√6=(2·(12π²)^{-1})^{-1/2}; 2g_Q(D^(1))|_{r=1}=1/(6π²)=2/(12π²); π√3 appears only in the unused hypothesis (B9).
- Author script paper_main/build_W4/check_kernel.py rerun (stdout to R4/W4_check_kernel_rerun.out): closed form vs spectral ≤ 6.2e-26, fiber integral ratio 1 to 1e-19. Agrees with mine.
- No number in Section 5 comes from a card (no numerical remarks in this section).

### 7. Guideline conformity
Notation collisions (guideline 3), all MINOR, all inside Section 5:
- c: central charge vs Möbius entry c (l.211-217) vs the unitary c(s):=W_tot^*U(s) in prop:network-global Step 2 (l.925), whose statement and last line use c=r. Rename the unitary (e.g. Y(s)).
- Ψ: canonical composite Ψ_s (eq:net-canonical) vs the unitary Ψ: H_T^(1)→H_T^(2) of thm:c-linear in thm:network-c Step 3 (l.1100). Rename the latter (e.g. Υ).
- ν: SLD weight ν(κ,κ') (l.392) vs the Möbius map ν in lem:net-frame (l.724-725).
- G: generator G of U_σ vs G_σ = P_+ − U_σ^*P_+U_σ, G_tot (lem:net-duhamel l.598-601, l.639): G_σ is not a function of G at σ.
- M: number of corners vs the SL(2,ℝ) matrix M in W̃_M (l.211, used in the same section).
- b: operator b=P_−CP_+ (l.605, 644) vs lengths a,b in cor:vwz (l.1020) vs endpoints b_± vs coefficients b_n (thm:kernel) vs the cutoff b of eq:fer-fc; a: a(f) vs lengths a vs a_n vs a in eq:net-Vint vs Möbius entry a.
- δ: dilation δ_k vs Dirac δ_x vs the approximation parameter δ in thm:two-corner-uniform Step 1 (l.967), used in the same formula as δ_j (dilation index).
- η: function η(σ) (thm:two-corner-uniform Step 2) vs vectors η_c, η_tot (same section); θ(σ) vs grading θ.
- K: intervals K vs operator K_τ (thm:network-ff l.838).
- ϖ = e^{−|y|/2} (thm:kernel) vs ϖ(a,b) of sec_fermion (E1 rename T5.7).
Filler / leakage (guideline 2.3, 6): none of the forbidden words. "although the separation varies with t" (l.1046-1047) and "The proof of (c) uses neither (N) nor any second-order information" (l.376) are scope statements, acceptable. eq:net-D1 "±, the sign depending only on the orientation convention" is imprecise (B8). Section opening l.7-10 overstates (B3, B4). Results are stated after what they use, except thm:corner-calculus's discussion l.209 citing thm:state-schwarzian "below" (harmless forward reference in a remark).

### 8. Economy (not counted against verdicts)
- lem:net-fiber's proof of eq:net-Vint (l.443-455) repeats verbatim item (ii) of the proof of prop:gB-fermion (sec_fermion, "With v=2w, a=u/2 ..."), including the π²/12 series. Cite it: saves ~0.3 page.
- Lower bound of thm:network-ff (l.837-854) is prop:one-particle applied with 𝒟=D_tot (hypothesis supplied by lem:net-product(d), S2 ⇒ weak convergence) plus lem:net-legendre: saves ~0.4 page.
- lem:net-legendre repeats the completion of the square and density argument of prop:gB-fermion (weighted form + density). Could be stated as "prop:gB-fermion's proof with D^(1) replaced by A": ~0.3 page.
- lem:net-duhamel overlaps with thm:index-zero (Bochner formula, bound) and with the S2-differentiability argument before thm:global-bound (U^h_s). One lemma "form identity on a core ⇒ hypothesis of thm:index-zero" placed in sec_fermion would serve thm:global-bound, ss:opt-exact (E1 T3.1) and Section 5: ~0.4 page.
- thm:kernel(d) non-twice-differentiability at 0 is not used anywhere (cosmetic): ~0.2 page.
Estimated saving ~1.5 pages.

## (D) Not checked, and why
- numerics/networks/corner_kernel.py was NOT rerun: it writes its output files into its own directory (line 40, os.path.join(_HERE, name)), so a rerun would overwrite reviewed output; redirecting would require editing the script, which referees may not do. The kernel identities it serves are covered by my own script and by the rerun of paper_main/build_W4/check_kernel.py (stdout only; output R4/W4_check_kernel_rerun.out, agrees with closed form to 6e-26).
- Results of other sections used by Section 5 (prop:gB-fermion, prop:ff-infimum, thm:index-zero, lem:group-bound, thm:overlap, lem:fer-Gamma, thm:implementation, thm:c-linear, prop:fermion-BW, prop:fermion-stress, lem:fermion-first-order, thm:second-variation, thm:three-faces) were checked only as far as their STATEMENTS match the use made here (hypotheses read, sign conventions traced); their proofs are other referees' remit. In particular the orientation chain Θ^*(Δ^ρ_I)^{it}Θ = Γ(W̃_{D_I(−2πt)}) was checked against prop:fermion-BW(a),(b) and prop:fermion-net(e) as stated, not against CKL07.
- The proof of thm:c-linear for a GRADED net (F_1^ρ in Step 3-4 of thm:network-c) relies on lem:uni-graded (sec_universality), not re-verified here.
