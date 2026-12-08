# R2 report — Section 3 (sec_fermion.tex, pp. 34–53 of build_R2/main.pdf), referee REF-PM-2

Build: `pdflatex` x2 into `paper_main/build_R2/`: 107 pages, 0 lines `^!`, 0 undefined references/citations.
Scripts and outputs: `rigor/council/paper_2026-12-07/R2/` (r2_closed_forms, r2_kernels, r2_phi_small_zeta, r2_phi_level4; `.py` + `.out`).

## (A) Verdict table
| label | line | verdict | reason |
|---|---|---|---|
| lem:fer-J | 22 | STANDS | f_w Fourier support, totality, J f_w = -w^{-1} f_{-1/w} rechecked; eq:fer-What rederived. |
| lem:fer-positive | 64 | STANDS | anticommutators are Fourier transforms of C_c^inf((0,inf)) functions; spectral support argument correct. |
| prop:petz-borchers | 101 | STANDS | Borchers Thm II.9(A), pp. 322–323, read: hypotheses (cyclic/separating, positive generator, invariance of Omega, Ad U(a)M ⊂ M for a ≥ 0) all verified in (1); J_N = U(2s*)J_M and Y_t = U(s*(1+e^{2pi t})) rederived. |
| rem:fer-st | 151 | STANDS | case (B) of II.9 (eq. 10a) gives e^{+2pi t} there, hence s*(1+e^{-2pi t}); s*, 2s* sign-independent. |
| thm:trace-norm | 169 | STANDS | kernels, Hankel form, Frullani integral rederived; Nyström trace norm agrees to ≤ 9e-12 in 3 configurations. |
| thm:normal | 243 | STANDS | PS Def 1.1 (pp. 3–4), Def 1.2 (p. 4), Lemma 4.1 (p. 21), Thm 5.1 (p. 25) read; every hypothesis checked (item B.4). |
| lem:fer-flow | 310 | STANDS | Picard–Lindelöf, invariance of [0, lBC], explicit solution mu_s. |
| lem:fer-HS | 332 | STANDS WITH REPAIR | l.343 "kappa extends continuously to the diagonal" is false at points where gamma'' jumps (see B.1); unused. |
| lem:implementer | 366 | STANDS | |
| rem:fer-halfline | 393 | STANDS | |
| lem:moebius-ff | 402 | STANDS | chart map factorisation, sign -1 from J on the negative axis, tau = zeta rederived. |
| def:Phi | 449 | STANDS | well defined by lem:moebius-ff. |
| prop:monotone | 458 | STANDS WITH REPAIR | relative-entropy monotonicity needs the AF hypothesis of eq:pre-relent-mono, not checked (B.2). |
| lem:fer-below | 484 | STANDS | Kaplansky + clamp theta, normality; correct (cites def:fidelity for monotonicity: MINOR B.6). |
| thm:qf-fidelity | 515 | STANDS | (1) validated against explicit 8x8 density matrices: max dev 5.8e-15; (2) faithfulness ⇒ 0<Q<1 correct. |
| thm:linear-bound | 542 | STANDS | det X identity, Re X = 1 - Xi/2, PS Lemma 4.1, NF Lemma 3.1 (p. 5, accretive) rechecked. |
| lem:legendre | 587 | STANDS | remainder bounds (|u| ≤ 1/4, log series) and the epsilon = zeta/2 bookkeeping rechecked. |
| prop:one-particle | 627 | STANDS | eq:fer-wick4 rederived from the CAR + determinant formula. |
| lem:fer-sinh | 658 | STANDS | partial-fraction expansion of tanh is stated in the text and true (30-digit check, 4 points incl. complex); domination correct. |
| lem:fer-modular | 671 | STANDS | h(t) = (2pi i)^{-1}(2 sinh(t/2))^{-1}, Fourier normalisation of F unitary, limit -1/2 tanh(kappa/2) rederived. |
| lem:fer-D1 | 695 | STANDS | coordinate change rederived; eq:fer-kernel confirmed by direct 2D Fourier integration of the x-space kernel (4 points, ≤ 8e-11, Im ≤ 2e-13). |
| prop:gB-fermion | 742 | STANDS | weighted-form identity and density argument correct; value 1/(3pi^2) confirmed twice (B.5 / C.6). |
| thm:lower-A | 797 | STANDS | |
| lem:fer-Gamma | 812 | STANDS | dominating function vartheta in L^2, P_+ G P_+ = 0 via trace norm O(s^2). |
| thm:overlap | 835 | STANDS | index hypothesis correctly removed: X*X = 1-V*V, XX* = 1-AA* invertible ⇒ X invertible; det pp* = det(1-V*V)^2 and Derez Thm 31(3), (57)–(58), p. 32 (exponent 1/4) read. |
| prop:uhlmann-ff | 849 | STANDS | |
| lem:fer-wick | 881 | STANDS | |
| prop:ff-infimum | 905 | STANDS | (1) all r; (2) conditional on its stated hypothesis, which sec_universality l.464–466 verifies via prop:fermion-stress(a),(b), lem:fermion-first-order. |
| thm:A | 939 | STANDS | both halves bound the same Phi (def:Phi, half-line chart, lBC = 1), same normalisation; limit r/(12 pi^2), c = r. |
| thm:index-zero | 969 | STANDS | Kato facts used (index additive under products, invariant under compact perturbations, bounded Fredholm operators on one space) are stated in the text and correct. |
| lem:group-bound | 989 | STANDS | |
| thm:global-bound | 1006 | STANDS | proved for r = 1, 0 ≤ zeta < pi sqrt 6; restriction r = 1 is not used by the proof (C.3). |
| cor:cubic | 1023 | STANDS | |

Counts: 33 labelled statements; STANDS 31, STANDS WITH REPAIR 2, FAILS 0.

## (B) Findings, failures first
No FAILS.

B.1 [REPAIR] sec_fermion.tex:343 — lem:fer-HS — "and $\kappa$ extends continuously to the diagonal." — False under the
lemma's hypotheses (gamma' only Lipschitz): with gamma'(x) = 1 + a x for x > 0, = 1 for x < 0 (the situation of
gamma = k~_s at x = 0, where f_c'' jumps), kappa(x,y) = (sqrt(gamma'(x)gamma'(y)) - m)/(m(x-y)), m the mean of gamma'
on [y,x], tends to a(-y)x/(2(x-y)^2) + o(1) for y < 0 < x, whose limit at (0,0) depends on the direction (a/8 along
x = -y, 0 along y = 0). Only the bound |kappa| ≤ 3Lambda/(2c) is used later, so nothing else is affected.
Repair: replace by "and $\kappa$ is bounded off the diagonal". Same proof, l.348–350: the excised sets
{|gamma(x)-gamma(y)| > eps} are symmetric about x up to O(eps^2) only with radius eps/gamma'(x), not eps; replace
"the deformed and the symmetric excisions" by "the deformed excision and the symmetric excision of radius
$\varepsilon/\gamma'(x)$", and add the sentence used in lem:fer-modular l.682 ("a symmetric excision of continuous positive
radius yields the same limit as a constant one, the principal-value kernel being odd").

B.2 [REPAIR] sec_fermion.tex:468–470 — prop:monotone — "so monotonicity of the fidelity and of the relative entropy under
restriction to a subalgebra (\cref{def:fidelity,def:relent}) gives" — Neither definition states monotonicity. For the
fidelity it is lem:pre-fid-props(a). For the relative entropy the manuscript's only monotonicity statement,
eq:pre-relent-mono (Araki76 eq. (1.6), Case gamma), requires the subalgebra to be approximately finite, and this
hypothesis is not checked. It holds: F_r(I^(1)) is generated by the increasing finite-dimensional algebras CAR(h_n),
h_n ⊂ h_{I^(1)} (proof of thm:qf-fidelity(2)). Repair: "... under restriction to a subalgebra (\cref{lem:pre-fid-props}(a)
and \eqref{eq:pre-relent-mono}, which applies because $\cF_r(I^{(1)})$ is generated by the increasing finite-dimensional
algebras $\mathrm{CAR}(\hh_n)$ of the proof of \cref{thm:qf-fidelity}(2)) gives". The faithfulness needed by def:relent
holds by the argument of thm:linear-bound l.550–552.

B.3 [MINOR] sec_fermion.tex:57 — "\cite[eqs.~(8), (25), pp.~5--6]{FHSW}" — FHSW eq. (8) (modular flow
ς_t(a) = Δ^{it} a Δ^{-it}) is on p. 4 of refs/FHSW20_2006.08002.pdf; eq. (25) is on p. 6, eqs. (16), (21) on p. 5 (correct).
Repair: "eq.~(8), p.~4, and eq.~(25), p.~6".

B.4 [MINOR, checked OK] thm:normal, PS hypotheses one by one: Thm 5.1 (p. 25) is stated for gauge invariant generalized
free states of the CAR algebra over a separable K (h_I separable: OK); the operators required Hilbert–Schmidt are
A^{1/2}-B^{1/2} and (1-A)^{1/2}-(1-B)^{1/2} for the pair (omega_I, omega~_s), A = Q_I, B = Q~_s, as written in l.275–276
(via Lemma 4.1, p. 21, valid for arbitrary positive A, B); the conclusion is quasi-equivalence, which by Def 1.1 (pp. 3–4)
is exactly a *-isomorphism phi of pi_1(A)'' onto pi_2(A)'' with phi∘pi_1 = pi_2 — this is what l.282–284 uses; unitary
equivalence is neither needed nor claimed; the states are gauge invariant (Def 1.2). PS take f ↦ a(f) linear (p. 2); the
criterion is invariant under Q ↦ CQC and Q ↦ 1-Q, so the convention remark l.279–281 is harmless. Normality and
injectivity: automatic for a *-isomorphism of von Neumann algebras (l.286–287), image F_r(I_s) (l.284). OK.

B.5 [MINOR] sec_fermion.tex:475–481 — "the supremum formula of \cref{def:fidelity} gives Fid = sup_v ..." — def:fidelity
takes the supremum over all representations; restricting to the representation x ↦ x ⊗ 1 needs eq:pre-AU-sup.
Repair: cite \eqref{eq:pre-AU-sup}. (The formula Fid = Tr|rho^{1/2} sigma^{1/2}| is also quoted in sec_prelim l.284 from
Uhl76 eq. (1); the derivation could be replaced by that citation, C.8.)

B.6 [MINOR] sec_fermion.tex:491 (lem:fer-below) and :469 cite def:fidelity for monotonicity under restriction; the
statement is lem:pre-fid-props(a).

B.7 [MINOR, notation, guideline 3] (i) kappa is the modular frequency (lem:fer-modular ff.) and also the kernel
kappa(x,y), kappa_s of lem:fer-HS, lem:fer-Gamma; (ii) alpha, beta are local constants in the proof of thm:trace-norm
(l.213) while alpha_s, alpha^P, beta_s are maps defined a few lines later; (iii) Lambda = ess sup|gamma''| (l.339) vs
Lambda h_0 (antisymmetric Fock space, l.505) vs the corner kernel Lambda(y) of PLAN 4.2; (iv) delta = ||(gamma')^{1/2}-1||
(l.340) vs delta_zeta = Q_I - Q~_zeta; (v) S = (a+b)/2 in lem:fer-D1 vs S for relative entropy; (vi) q (off-diagonal part
of U, thm:overlap) vs q_kappa; (vii) theta: clamp function (l.496), eigenvalues theta_j (l.572), grading.

B.8 [MINOR] sec_fermion.tex:667 — \cite{Ahlfors} without locator for tanh z = sum 2z/(z^2+(n+1/2)^2 pi^2). The fact is
stated in full and is true (C.6), so ORCH decision 2 is met; the book is not in refs/, so whether it contains the tanh form
(rather than only the pi cot(pi z) expansion, from which it follows) is NOT verified. Same for \cite{Kato}
(thm:index-zero): the two Fredholm facts used are stated and correct.

## (C) Checklist items 2-8
C.2 Direction ledger (quantity Phi = -log Fid(omega|F_r(I), omega∘alpha_s), exact, free fermion F_r, def:Phi):
- thm:lower-A: liminf Phi/zeta^2 ≥ gB/8. Direction from eq:pre-AU-inf (Fid^2 ≤ phi(x)psi(x^{-1}) gives a LOWER bound on
  -log Fid for every test x = e^{eps Y}); OK.
- thm:A upper half: Fid ≥ |<Omega, Gamma(U)^*Omega>| (def:fidelity, any vector representatives) gives an UPPER bound on Phi; OK.
  Both halves: same Phi, same chart (half-line, lBC = 1), same model and normalisation; the infima/suprema of the
  second-order functionals (prop:gB-fermion: sup_ell L, prop:ff-infimum(1): inf_h) are shown equal to gB/8, so the
  two one-sided bounds meet. No ratio of one-sided bounds is used.
- thm:linear-bound, thm:global-bound, cor:cubic: upper bounds on exact Phi via det X ≤ Fid (resp. Uhlmann); OK.
- prop:monotone: nondecreasing, via restriction monotonicity (direction correct; hypothesis gap B.2).
- lem:fer-below: finite-dimensional -log Fid increases to the full value (direction used correctly in thm:qf-fidelity(2)).
- prop:ff-infimum(2): equality, derived from the two-sided thm:A and the two-sided thm:second-variation.

C.3 Strength. No statement exceeds its proof. Unused generality: thm:global-bound and cor:cubic restrict to r = 1, but
every ingredient (lem:fer-Gamma, thm:index-zero, lem:group-bound, prop:uhlmann-ff, prop:ff-infimum(1)) holds for all r,
and the proof gives Phi(zeta) ≤ -(1/2)log(1 - 2 Phi_2 zeta^2) with Phi_2 = r/(12 pi^2) for zeta < pi sqrt(6/r). Not an error
(ORCH decision 5 keeps r = 1). Ranges: thm:global-bound proved exactly on 0 ≤ zeta < (2Phi_2)^{-1/2} = pi sqrt 6 (r = 1);
thm:linear-bound on (r/2pi)log(1+zeta) < 1; pi sqrt 3 does not occur in Section 3 (it is in sec_networks l.892).
Hypotheses: thm:qf-fidelity(2) assumes faithfulness, used (0 < Q < 1). lem:legendre's hypothesis psi_zeta(Y^2) → phi(Y^2)
is used. thm:normal holds for every s ≥ 0 (no s ≥ s* needed) — correct, proof uses only thm:trace-norm.

C.4 Circularity. thm:A ← thm:lower-A ← {prop:one-particle ← lem:legendre ← eq:pre-AU-inf; lem:fer-D1 ← thm:trace-norm;
prop:gB-fermion ← lem:fer-modular ← lem:fer-sinh}; upper half ← {lem:fer-Gamma ← lem:fer-HS ← lem:fer-flow;
thm:overlap ← eq:pre-overlap (Derez Thm 31); prop:uhlmann-ff; prop:ff-infimum(1) ← lem:fer-wick ← eq:pre-twisted-duality
(BJL), thm:three-faces}; def:Phi ← lem:moebius-ff ← thm:normal ← thm:trace-norm, PS. prop:ff-infimum(2) ← thm:A,
thm:second-variation, and (example) prop:fermion-stress(b) [sec_prelim], which itself cites lem:fer-flow, lem:fer-HS,
lem:implementer (forward references), none of which cites prop:fermion-stress or anything depending on it.
prop:petz-borchers ← lem:fer-J, lem:fer-positive, Borchers. No cycle.

C.5 Literature (opened in refs/): Borchers II.9 pp. 322–323 (OK, case (A)/(B) as used); FHSW eqs. (16), (21) p. 5, (25) p. 6
(OK), eq. (8) p. 4 (locator wrong, B.3); PS Def 1.1 pp. 3–4, Def 1.2 p. 4, Lemma 4.1 p. 21, Thm 5.1 p. 25 (OK, B.4); NF Lemma 3.1
p. 5 (det Re A ≤ |det A| for accretive A: OK, positive definite real part = accretive); Derez Thm 31(3), (57)–(58), p. 32
(OK, |det pp*|^{1/4}, via eq:pre-overlap). Ahlfors, Kato: not in refs/, cited without numbers, facts stated (B.8).
Araki71 is not cited in Section 3 (the spawn message mentions it; PS is the criterion actually used).

C.6 Numbers recomputed (own scripts; tolerances fixed in the scripts before the runs):
- `$PYTHON R2/r2_closed_forms.py` → R2/r2_closed_forms.out, mpmath 30 digits, ALL PASS (17/17): tanh partial fractions
  (z = 0.3, 1.7, 5, 0.4+0.9i; |diff| = 0); lem:fer-sinh at w = 0.5, 2, -3.5 (|diff| ≤ 2e-31); (i) pi^2/12; (ii) at u = 0.2, 1.3, 7;
  (iii) 1/pi^2; auxiliary integral and telescoping sum; iint |D1|^2/nu = 1/(3pi^2) by nested quadrature without the closed
  form of (ii) (|diff| 1.5e-10 < 1e-9); gB/8 = 1/(12pi^2) = 0.008443431970194814286989955; (2Phi_2)^{-1/2} = pi sqrt 6 =
  7.695298980971184573264218 (|diff| 0 < 1e-25).
- `$PYTHON R2/r2_kernels.py` → R2/r2_kernels.out: ||R_s||_1 by graded Nyström SVD = (1/2)log(1+zeta) for (lA,lBC,s) =
  (2,1,1.5), (0.7,1.3,0.4), (5,2,6): |diff| ≤ 9e-12 < 1e-4. eq:fer-kernel from a direct 2D Fourier integral of the x-space kernel
  (not using varpi or the (S,d) computation): 4 points, |diff| ≤ 8.2e-11 < 1e-7, imaginary part ≤ 1.9e-13. 2D integral of
  |D1|^2/nu in (kappa,kappa'): truncated squares L = 120, 240, 480 give increments with ratio 4.005 (1/L^2 tail measured);
  raw L = 480 misses tol 1e-6 by truncation (|diff| 1.1e-6, FAIL as raw), 1/L^2-extrapolated value 0.0337737283 vs
  1/(3pi^2) = 0.0337737279, |diff| 3.7e-10 < 1e-6.
- Independent small-zeta check, one component (`R2/r2_phi_small_zeta.py`, `R2/r2_phi_level4.py` → `.out`): own method —
  orthonormal x-space box functions on (-inf,1), Q_I from the closed-form PV double integral of (2pi i)^{-1}(x-y)^{-1},
  Q~_s on A x BC from the definition <e_i, P_+ W_{mu_s} e_j> (no use of eq:fer-Rs or of the modular frame); fidelity by
  thm:qf-fidelity(1), validated first against explicit 2^3-dimensional density matrices (max dev 5.8e-15 < 1e-10).
  By lem:pre-fid-props(a) each value is a LOWER bound of Phi(zeta). Results Phi_n(zeta)/(zeta^2 Phi_2), Phi_2 = 1/(12pi^2):
  zeta = 0.05: N = 24, 64, 160, 384 → 0.7534, 0.8540, 0.9061, 0.9296; zeta = 0.02: N = 160, 384 → 0.9329, 0.9706;
  zeta = 0.1: 0.7177, 0.8138, 0.8638, 0.8886. Increasing in N and as zeta ↓ 0, never above 1. Resolved: tau = -log(1-x) in
  [-T, T] (T ≤ 12) at box width h ≥ 1/16 in tau; cut off: |tau| > T and structure below h (high modular frequencies). No
  convergence fit is admissible from these levels (resolution and T change together), so the check gives the lower bound
  Phi(0.02)/0.02^2 ≥ 0.9706 Phi_2 (single method, float64, numerical) and no contradiction with thm:A; it does not by
  itself resolve the constant beyond 3%. Consistency with the proved upper bounds: at zeta = 1, 3, 7 (N = 64)
  Phi_n < -(1/2)log(1-2Phi_2 zeta^2) and Phi_n < rho/(1-rho) where applicable (both True).
- Numbers quoted in remarks of Section 3: none (the section has no numerical remark).

C.7 Guideline conformity. Notation collisions B.7. No draft markers, no forbidden filler (grep: clearly, obviously,
straightforward, well known, standard argument: 0 hits in sec_fermion). Scope sentences l.329–330 and l.1036 are
informative, not defensive. "which is what makes the following lemma true" (l.19–20) is informal but harmless.
Forward use: rem:fer-st and def:Phi cite lem:cross-ratio (Sec. 2, earlier): OK. f_c is defined in Sec. 3 before its use in
Sec. 2's prop:fermion-stress(b) only by forward reference (recorded by E1 T4).

C.8 Economy (does not affect verdicts). (a) lem:fer-positive (36 lines) can be replaced by the one-particle statement: on
Z the generator of T_{-a} is p on P_-h and, with the conjugated complex structure, -p > 0 on P_+h; the Fock second
quantisation of a nonnegative one-particle generator is nonnegative (~0.5 p.). (b) The finite-dimensional fidelity formula
(l.475–481) is the cited Uhl76 eq. (1) (prelim l.284) (~0.2 p.). (c) The singular-value argument appears three times
(thm:overlap, prop:uhlmann-ff, thm:index-zero); state it once as a lemma (~0.3 p.). (d) The evaluation in prop:gB-fermion
(i)–(iii) could go to an appendix (~0.7 p.). (e) prop:monotone's relative-entropy clause is used nowhere in the manuscript (grep: only the Phi clause is cited, sec_intro l.79, sec_optimality l.63, 173); dropping it also removes B.2's second half. Total
~1.5–2 pp. of the 20-page section.

## (D) Not checked
- Sec. 2 results cited by Section 3 were checked only as far as their statements are used (def:fidelity, eq:pre-AU-inf/-sup,
  lem:pre-fid-props, eq:pre-relent-mono, thm:three-faces, thm:second-variation, def:fermion incl. eq:pre-overlap,
  eq:pre-twisted-duality, prop:fermion-stress(b), lem:fermion-first-order); their proofs and the BJL/LX/Araki76/AU/Uhl76
  locators belong to the Sec. 2 referee. I did read Derez Thm 31(3) because thm:overlap rests on it.
- PS Def 1.2's determinant formula is garbled in the text layer of the PDF (p. 4); index order/linearity not read from the
  page image. Immaterial: the criterion of Thm 5.1 is invariant under Q ↦ CQC and Q ↦ 1-Q (B.4).
- Ahlfors and Kato: books not in refs/; locators not verifiable (facts verified mathematically/numerically).
- The small-zeta numerical check resolves the constant only to a one-sided 3% (C.6); no convergence fit.
- Scripts named in the cards certified-numerics / thm-a-quadratic-law were not rerun: my checks are independent
  recomputations; no number from those cards appears in a statement of Section 3 other than 1/(12 pi^2), 2/(3 pi^2) and pi sqrt 6,
  all recomputed above.
