# R3 report — Section 4 "Universality for conformal nets" (paper_main/sec_universality.tex)
Referee: REF-PM-3 (Opus). Date 2026-12-07. Stance: adversarial.

## (A) Verdict table
| label | verdict | reason (line) |
|---|---|---|
| def:field / eq:uni-fc | STANDS | flow claims l.38-46 checked (Picard-Lindeloef on S^1, stationarity on (-inf,0], uniqueness on [0,lBC]); I_s endpoint lBC/(1+s) recomputed |
| thm:regularity | STANDS | (a) F''(0+)=-1/lBC recomputed (l.63-69); (b) CDIT Prop 2.3 p.6 read, hypotheses met (l.71-72); (c) via lem:TT-norm(a),(b),(d) (l.74-78); norm identity checked numerically for two cutoffs |
| lem:uni-cklw | STANDS WITH REPAIR (minor) | (a) l.108-110: identification of the L_n of ss:pre-nets (built from CW) with the Virasoro rep pi of CKLW Thm 3.4 asserted, not argued; (b) "Stone's theorem [Teschl Thm 5.1]" (l.121): Stone is Thm 5.2, the step used is Thm 5.1(ii) |
| lem:uni-local | STANDS | every step checked (l.137-153); def:net(6) is exactly the form needed (identity on K), agrees with CDIT (10) p.22 and CKLW p.5 |
| thm:implementation | STANDS | (H1) l.179-200: semicontinuity is CDIT (9) p.22 in exactly the decreasing-family form used; (H2) Teschl 5.1(ii); (H2') l.205-207; (H3) remainder bound re-derived (l.209-213) |
| lem:ext-indep | STANDS WITH REPAIR (minor) | l.224 "hence K̄^f_s = K̄" is false for K̄ in (0,lBC) (K̄^f_s=[mu_s(a),b]); only the inclusion in I is needed, and holds |
| prop:lower-B | STANDS | = Step 3 of thm:second-variation (sec_prelim l.525-536), hypotheses checked |
| prop:upper-B | STANDS | = Step 2 of thm:second-variation (l.511-523); same quantity -log F(omega,omega_s) on A(I) |
| rem:uni-H3 | STANDS | true; needs also <Omega,eta_c>=0 (thm:regularity(c)) for eq:pre-three-sup; candidate for deletion |
| lem:HT-reduces | STANDS WITH REPAIR (minor) | CKLW Thm 6.10 p.54, (30),(31) p.19, p.5 read and applicable; continuity of gamma -> j gamma j (l.299-300) unsourced but one line; locator "modulo phases [CKLW p.15]" is p.16 |
| def:uni-graded | STANDS | items match prop:fermion-net(a)-(d) (sec_prelim l.987-1008) |
| lem:uni-graded | STANDS | twisted-separation computation, S^0 = S|H^0 and polar decomposition re-derived (l.353-387); Jones EP7 p.21 read: gives exactly what is used |
| thm:c-linear | STANDS | Steps 1-5 re-derived (l.400-438); Teschl locator "p.106 after eq. (3.52)" (l.432) is p.97 |
| thm:B / eq:gB-value | STANDS | chain thm:B <- prop:ff-infimum(2) <- thm:A, prop:fermion-stress(a),(b),(d), lem:fermion-first-order, prop:fermion-net(e) followed; no cycle; 2c/(3 pi^2) proved for every net of def:net with no extra condition (given Sections 2-3); value recomputed by an independent route |
| rem:additivity | STANDS WITH REPAIR (minor) | the "suppose" hypothesis always holds and the Virasoro identification L^(1)+L^(2) is asserted in one line (l.480-482) |
| prop:moebius-cov | STANDS | Steps 1-3 re-derived; CW Lemma 4.1 p.11 form k^2+k n^2+|n|^3 confirmed; Teschl Lemma 6.36 p.155 confirmed |
| thm:moebius-general | STANDS | geometry, mu_* f_mu = kappa f_mu, both 3/2-norm hypotheses (l.567-568) checked; Teschl locator as in thm:c-linear |
| cor:B-finite | STANDS | follows from thm:moebius-general(c) and thm:B; zeta = lA s/(lA+lBC) = eq:zeta |

## (B) Findings (failures first)
No FAILS. No GAP that affects a statement. Repairs and minor points:

1. [REPAIR] sec_universality.tex:108-110 — lem:uni-cklw(a) — "the operators $L_n$ of \cref{ss:pre-nets}, which are
   determined by $U$, form this representation" — ss:pre-nets builds L_n from CW (pp. 6-7, 10-11), whose relation
   e^{iT(f)}=V(Exp f) (CW eq. (10), p.7) is stated only for the irreducible V_(c,h); CKLW Thm 3.4 gives a unique pi with
   U = U_pi, but that the CW operators ARE pi(l_n) is the point to be shown, not a premise. Repair (replacement text):
   "By [CKLW, Thm 3.4, p.19] there is a unique positive-energy unitary representation pi of the Virasoro algebra on
   H_fin with U = U_pi; we take L_n := pi(l_n) in ss:pre-nets. The results of [CW, Sec. 4] used below (Thm 4.4, Prop 4.5)
   use only the Virasoro relations, L_n^* = L_{-n}, the invariant core H_fin and the estimate [CW, Lemma 4.1, p.11]
   (equivalently [CKLW, Prop 3.2, eq. (17), p.17]), so they hold for these L_n." The same change removes the
   reducible-case use of CW eq. (10) in sec_prelim l.81-83 (cross-section; W3 notes flag it).
2. [REPAIR] sec_universality.tex:224 — lem:ext-indep — "hence $\overline K^f_s=\overline K\subset I$" — false when
   K̄=[a,b]⊂(0,lBC): K̄^f_s=[mu_s(a),b]. Replacement: "hence $\overline K^f_s\subset\overline K\cup\{\mu_t(x):x\in\overline K\cap(0,\lBC),\,0\le t\le s\}\subset(-\infty,\max\overline K]\cap\overline{I}\setminus\{-1\}$, a compact subset of $I$".
   The conclusion is unaffected.
3. [MINOR] sec_universality.tex:299-300 — lem:HT-reduces — "$\gamma\mapsto j\gamma j$ is a continuous automorphism of
   $\Diff^+(S^1)$" — unsourced. One line suffices: a lift alpha+h(alpha) of gamma gives the lift alpha-h(-alpha) of
   j gamma j, and h -> -h(-.) is an isometry for every C^k norm of the C^infty topology [CKLW, Sec. 3.1, p.13].
4. [MINOR] sec_universality.tex:310 — lem:HT-reduces — "[CKLW, p.15]" for projective representations as homomorphisms
   into U(H)/T: the definition is at the start of CKLW Sec. 3.2, p.16.
5. [MINOR] sec_universality.tex:432 and :570 — thm:c-linear Step 4, thm:moebius-general — "[Teschl, p.106, after
   eq. (3.52)]": eq. (3.52) and the sentence "U P_A(f) = P_Ã(f) U" are on printed p.97 of refs/Teschl_MMQM.pdf (106 is
   the PDF page index; all other Teschl locators of the section are printed pages).
6. [MINOR] sec_universality.tex:121 — lem:uni-cklw(b) — "Stone's theorem [Teschl, Thm 5.1, p.123]": Teschl's Stone
   theorem is Thm 5.2; the step used (a unitary group determines its generator) is Thm 5.1(ii), p.124. Say so.
7. [MINOR] sec_universality.tex:477-486 — rem:additivity — the hypothesis "suppose ... is a conformal net" always
   holds (ker(L0⊗1+1⊗L0)=CΩ⊗Ω since both L0≥0; the other items are immediate), and "Its Virasoro operators ... are
   $L^{(1)}_n\otimes\one+\one\otimes L^{(2)}_n$" needs the argument (e.g. U1⊗U2(Exp F) ∝ e^{iT1(F)}⊗e^{iT2(F)}, whose
   generator restricted to the algebraic tensor product of the H_fin is T1(F)⊗1+1⊗T2(F), then CKLW Thm 3.4
   uniqueness). For c only <Ω,[L_2,L_{-2}]Ω> = c/2 on Ω1⊗Ω2 is needed. Either add these lines or keep the remark
   explicitly conditional on both facts.
8. [MINOR] sec_prelim.tex:74 (used in thm:c-linear, which divides by c) — "for a number $c>0$": def:net does not
   exclude the trivial net H=CΩ (then L_n=0); CW p.11 also asserts c>0 without excluding it. Add "and H ≠ CΩ" to
   def:net or derive c>0 (if c=0 then L_{-2}Ω=0, so T(F)Ω=0 for all F, ...).
9. [MINOR] notation (guideline 3), sec_universality.tex: (i) mu is at once the Moebius map of ss:uni-moebius
   (l.541), the generic element of PSL(2,R) (l.99, 279, 295) and the label of f_mu, mu_s (l.14), and
   l.562 writes "(\mu_*f_\mu)(y)=\kappa f_\mu(y)" with the two unrelated mu's in one formula; (ii) K' is the
   complement interval (l.280) and an element of A(I)'_sa (l.264); (iii) kappa is a character exponent (l.120, 315) and
   lA/(lA+lBC) (l.541); (iv) b is the cutoff (l.28) and the lift of mu^{-1} (l.514); (v) Lambda is a Lipschitz constant
   (l.142) while ORCH_DECISIONS 4 reserves Lambda(y) for the corner kernel; (vi) j (reflection, l.278) vs the complex
   structure j of ss:pre-fermion (sec_prelim l.618).
10. [MINOR] sec_universality.tex:606-607 — "The statement concerns the fidelity only. ... it uses no property of other
   divergences." — scope/defensive phrasing in the sense of guideline 6.2-6.3; delete or state affirmatively.
11. [MINOR] sec_universality.tex — the finite-configuration analogue of (H1) (Ad e^{isT(f)}, f∈E(lA), is the identity
   on A(A), Ad U(mu_s) on A(BC), maps A(K) onto A(k_s K)) is nowhere stated, so the geometric meaning of omega^f_s
   in cor:B-finite is implicit. It follows in one line from the covariance step of thm:moebius-general and (H1) for
   f̂ (mu^{-1} mu_zeta mu = mu_s, checked in R3/r3_numbers.out); add it before cor:B-finite.

## (C) Checklist items 2–8
### 2. Direction ledger
- prop:lower-B: quantity liminf s^-2(-log F(omega|A(I),omega_s)), exact fidelity, every net of def:net, direction >= gB/8.
  Proof: Step 3 of thm:second-variation, -log F >= (1/2)(1-F^2) and the AU infimum eq:pre-AU-inf (an upper bound on F^2
  for each x), so a lower bound on -log F: direction correct.
- prop:upper-B: limsup of the same exact quantity, <= gB/8. Proof: Step 2, F >= Re<e^{isK'}Omega, xi_s> (F is a sup over
  representatives), so an upper bound on 1-F: direction correct. Both halves bound the same quantity on the same algebra,
  so thm:B's equality is legitimate (not a ratio of one-sided bounds).
- eq:gB-value: an equality between gB(net)/c and gB(F_1^rho)/1 (thm:c-linear, an isometric intertwiner, exact) and an
  equality for the fermion (prop:ff-infimum(2), which itself is the equality thm:A obtained from two matching bounds).
- My independent route (item 6) gives dist(eta_c, closure{T(h)Omega: supp h ⊂ I'}) — a distance to a SUBSET of
  R_{A(I)'} ∩ HT, hence an UPPER bound on gB in general; it returns exactly 2c/(3 pi^2), consistent with eq:gB-value.
- thm:regularity, 4||eta_c||^2 >= gB (distance to a set containing 0): checked numerically for two cutoffs (item 6).
### 3. Strength
- thm:B is stated for every conformal net of def:net, two-sided in s, with the value 2c/(3 pi^2): this is what the proof
  gives (given prop:ff-infimum(2), thm:A and the fermion-net propositions of Sections 2-3, refereed elsewhere). No extra
  condition (strong additivity, split, finite-dimensional L0 eigenspaces) is used. The only extension-dependent
  statement ("does not change if f_c is replaced by f∈E") is restricted to s>=0, as proved.
- thm:moebius-general(b), cor:B-finite: general f∈E(lA) only for s>=0 / s->0+; both signs only for f^flat: matches the
  proof (lem:ext-indep needs s>=0).
- Extension independence (iii): lem:ext-indep is cited only in thm:B (last sentence, s>=0) and thm:moebius-general(b)
  (s>=0); grep over all sections finds no other use. (H1) is proved for all s∈R and its later uses (sec_networks
  l.1074, sec_outlook l.149) need no extension independence.
- Unused hypotheses: lem:uni-local assumes f' C^1, only continuity and finite 3/2-norm of f' are used (f' enters only
  through f'_k = rho_k*f' and CW Prop 4.5). thm:regularity(a)'s H^2 statement is used only in ss:uni-moebius.
- Uniform in X: (H3) gives a remainder ||X|| o(s) with o(s) independent of X, as stated (l.212).
### 4. Circularity
Dependencies (internal labels, transitively; literature omitted):
- thm:regularity <- lem:TT-norm(a),(b),(d), eq:pre-energy-bound, eq:pre-line-field.
- lem:uni-cklw <- thm:regularity(c), def:net(5); lem:uni-local <- lem:uni-cklw(a), def:net(6).
- thm:implementation <- lem:uni-local, lem:uni-cklw(a), thm:regularity, def:net(6), eq:pre-energy-bound.
- lem:ext-indep <- lem:uni-local. prop:lower-B/upper-B <- thm:implementation(H2), thm:second-variation, thm:three-faces.
- lem:HT-reduces <- (BW), def:net(5),(6), lem:uni-cklw. lem:uni-graded <- def:uni-graded.
- thm:c-linear <- lem:TT-norm, eq:pre-vir, thm:implementation(H2'), lem:HT-reduces, lem:uni-graded, thm:three-faces.
- thm:B <- prop:lower-B/upper-B, thm:c-linear, prop:fermion-net(a)-(e), prop:fermion-stress(a),(b),(d),
  lem:fermion-first-order, prop:ff-infimum(2) <- thm:A <- thm:lower-A, prop:ff-infimum(1), prop:gB-fermion,
  thm:overlap, prop:uhlmann-ff, def:Phi, lem:implementer.
- prop:moebius-cov <- lem:uni-cklw(b); thm:moebius-general <- prop:moebius-cov, thm:regularity, lem:ext-indep,
  lem:pre-fid-props(b), def:net(3); cor:B-finite <- thm:moebius-general, thm:B.
grep: no \cref/\eqref in sec_prelim.tex or sec_fermion.tex points to a Section 4 label except def:uni-graded (a
definition, sec_prelim l.1007) and eq:uni-fc (a definition, l.1132). No cycle; in particular Theorem A does not depend
on Section 4.
### 5. Literature (all read from the PDFs in refs/ with pdftotext; page = printed page)
| citation (line) | found | says what is claimed | hypotheses checked in text |
|---|---|---|---|
| CDIT Prop 2.3 p.6 (l.72) | yes, p.6 | piecewise smooth + C^1 on S^1 => finite 3/2-norm (S_{3/2}) | yes (thm:regularity(a)) |
| CW Sec. 4, Thm 4.4 p.13, Prop 4.5 p.14 (l.85-88) | yes | Sec. 4 is for any positive-energy rep (p.10 "Throughout this section let V be a positive energy representation"); Thm 4.4: ess. s.a. on D_fin for sum |a_n||n|^{3/2}<inf; Prop 4.5: energy bound + strong resolvent convergence and e^{iT(f_n)}->e^{iT(f)} | yes |
| CW Lemma 4.6 and proof p.14 (l.92) | yes (proof ends p.15) | mollifier estimate exactly as used | yes |
| CKLW Thm 3.4 p.19, eq. (25) p.18, eq. (20) p.17 (l.108-112) | yes | (25): U_pi(Exp f)AU_pi(Exp f)^* = e^{pi(f)}Ae^{-pi(f)}, pi(f d/dtheta)=iL(f), all A∈B(H); Fourier convention (20) = paper's | yes, but see finding 1 (identification of L_n) |
| CDIT Sec. 4 (9) p.22 (l.188) | yes | semicontinuity for a DECREASING family I_n with I = (∩I_n)°: exactly the form used | yes |
| CDIT Sec. 4 (8) p.22 (l.194, 226) | yes | additivity A(I) ⊂ ∨A(I_alpha) for coverings | yes |
| Teschl Thm 5.1(i),(ii) pp.123-124 | yes | as used | yes |
| CKLW p.15 (l.280) | yes | j_K independent of mu, j_K K = K' | — |
| CKLW eqs (30),(31) p.19 (l.302-303) | yes | J_I A(I1)J_I = A(j_I I1); J_I U(gamma)J_I = U(j_I gamma j_I), gamma∈Moeb | yes |
| CKLW pp.4-5 (l.307) | yes, p.5 | irreducible iff Omega unique invariant vector | yes |
| CKLW Thm 6.10 p.54 (l.309) | yes | uniqueness of the Diff+ extension for an irreducible Moebius covariant net; conformal net in the sense of CKLW p.5 ("U(gamma)AU(gamma)^*=A, gamma∈Diff(I')", Diff(I') = identity on I), which matches def:net(6) | yes; continuity of tilde U needs finding 3 |
| CKLW p.15 "modulo phases" (l.310) | definition is on p.16 (Sec. 3.2) | yes | finding 4 |
| Teschl Lemma 4.9 p.117, Lemma 4.5 p.116, Cor 4.6 p.116 (l.323, 427) | yes | as used | yes |
| Jones Sec. 3.4 EP7 pp.20-21 (l.365) | yes (EP7 on p.21) | p∈M projection: pMp=(M'p)' and (pMp)'=M'p on pH, both vN algebras; applied with M=F^0(K)', p=P^0: gives F^0(K)P^0 a vN algebra on H^0 | yes |
| Teschl eq. (2.94) p.79, Lemma 2.24 p.80, Thm 3.7 p.96 (l.384-385) | yes | as used | yes |
| Teschl "p.106, after eq. (3.52)" (l.432, 570) | eq. (3.52) is on p.97 | content correct (U P_A(f) = P_Ã(f) U) | finding 5 |
| Teschl Thm 5.1(ii) p.124 (l.203, 313, 431) | yes | as used | yes |
| CW Lemma 4.1 p.11 (l.506) | yes | ||L_n v_k||^2 <= r^2(k^2+k|n|^2+|n|^3)||v_k||^2, r depends on c only | yes |
| CW Thm 4.4 p.13 (l.524) | yes | H_fin core | yes |
| Teschl Lemma 6.36 p.155 (l.525) | yes | core D0 of A with A_n psi -> A psi => strong resolvent convergence | yes (H_fin ⊂ D(T(F_k)) by CW Prop 4.2) |
| "Stone's theorem [Teschl Thm 5.1]" (l.121) | Stone = Thm 5.2 p.124 | step used is Thm 5.1(ii) | finding 6 |
Every citation in Section 4 is to a PDF in refs/; no theorem number to a source not in refs/.
### 6. Numbers
Scripts (own, tolerances fixed in the scripts before the runs), interpreter = scratchpad venv (mpmath 1.4.1, numpy, scipy):
`cd rigor/council/paper_2026-12-07 && $PYTHON R3/r3_numbers.py > R3/r3_numbers.out` (25 PASS, 0 FAIL) and
`$PYTHON R3/r3_field.py > R3/r3_field.out`.
- 30 digits (mpmath, dps 40, tol 1e-30): gB/8 = (2/(3 pi^2))/8 = 1/(12 pi^2) = 0.0084434319701948142869899552674773;
  c/(8 pi^2) divided by int_0^inf p^3 e^{-p}dp = 6 gives c/(48 pi^2) (lem:TT-norm(c), used in thm:regularity(c));
  Abel constant 2c r^2/(pi^2(1+r)^4) -> c/(8 pi^2); sum_{n>=2}(n^3-n)w^n = 6w^2/(1-w)^4.
- Geometry at three random (lA,lBC,y,s), tol 1e-30: mu_*f_mu = kappa f_mu; mu(lBC) = lBC; flow equation of mu_s;
  1+zeta = cr(-lA,0,lBC/(1+s),lBC) with zeta = lA s/(lA+lBC); mu^{-1} mu_zeta mu = mu_s on BC (supports finding 11);
  j_I(y) = 2lBC - y; F''(0+) = -1/lBC.
- Independent route to eq:gB-value (different algorithm from the manuscript's, which goes through the fermion and
  thm:A). By lem:TT-norm(c),(d), ||T(u)Omega||^2 = (c/(96 pi^2)) D(u'), D(v) := iint |v(x)-v(y)|^2/(x-y)^2 =
  int|p||v^|^2. Translate I to (-inf,0) (lBC = 1). Then 4 dist(eta_c, closure{T(h)Omega: supp h ⊂ [0,inf)})^2 =
  (c/(24 pi^2)) min{D(v): v = f_c'(.+1) = -2(y+1)1_{[-1,0)} on (-inf,0)}, which depends on f_c only on I (no cutoff b).
  The minimiser is the H^{1/2} mixed problem; z = w^2 and even reflection give min D = D(phi)/2 with
  phi(t) = -2(1-t^2)1_{|t|<=1}. D(phi) = 32 exactly (piecewise-polynomial double integral: 32/3 + 64/3; mpmath, tol
  1e-30; second method int_0^inf (sin k - k cos k)^2/k^5 dk = 1/4 by quadosc, agrees to 4.9e-10 < 1e-9). Hence
  value = 16 c/(24 pi^2) = 2c/(3 pi^2), equal to eq:gB-value at 30 digits. Direction: an upper bound on gB in general
  (subset), equality under the standard-subspace identification of (D).
- Field data of f_c (lBC = 1, cutoffs b1 = smooth step e^{-1/t}, b2 = b1(2.)), R3/r3_field.out, 12 PASS, 0 FAIL,
  tol 1e-6 relative (double precision, single method each):
  thm:regularity(a): |F_n| 2 pi n^3 -> 1 at n = 3000 (|1-ratio| < 3e-4), i.e. the F'' jump is -1/lBC;
  (b): ||F_c||_{3/2} partial sums 19.6567 (b1), 29.4719 (b2) at N = 3000, tail <= 1.2e-2 (n^{-3/2} summable): finite;
  H^2: partial 50.64 (b1), 127.25 (b2), tail 1.7e-5: finite;
  (c): (c/12) sum_{n>=2}(n^3-n)|F_n|^2 = (c/48 pi^2) int_0^inf p^3|f^|^2: 0.1947699503 vs 0.1947699503 (rel 4.4e-11, b1),
  0.3558893948 vs 0.3558893957 (rel 2.7e-9, b2) — this also checks the <TT> normalisation c/(8 pi^2) of lem:TT-norm(c)
  against the Virasoro normalisation (n^3-n)c/12;
  gB <= 4||eta_c||^2: 4||eta_c||^2/c = 0.7791 (b1), 1.4236 (b2) >= 2/(3 pi^2) = 0.0675475 (cutoff-dependent norm,
  cutoff-independent gB, as the theorem asserts);
  ss:uni-moebius (lA = lBC = 1): hat f = kappa^{-1} mu_* f equals f_mu on [0,lBC] and its circle coefficients decay as
  1/(2 pi n^3) (ratio within 3e-4), so ||mu_* f||_{3/2} < inf, the second hypothesis of prop:moebius-cov.
- Numbers quoted in remarks of Section 4: none.
### 7. Guideline conformity
- Build: `pdflatex` twice of main.tex into paper_main/build_R3: 0 lines `^!`, 0 undefined references/citations,
  107 pages; Section 4 occupies pp. 54-65.
- Forbidden filler (clearly, obviously, straightforward, well known, ...): none in sec_universality.tex (grep).
- Revision leakage/defensive phrasing: l.606-607 (finding 10); l.483-486 ("not of a direct-sum decomposition ...
  would not give it") is mathematical content and may stay. No draft markers, no comments.
- Notation collisions: finding 9 (mu, K', kappa, b, Lambda, j). Undefined symbols: none found; \HT, P_T, \mathcal E,
  \mathcal E(\lA), \widehat I, U^f_s, xi_s, omega_s are defined before use.
- Order: every result is stated after what it uses (thm:regularity(c) before lem:uni-cklw(b) which cites it; HT
  defined at l.161 before thm:implementation(H2')). Forward reference: the section opening cites ss:uni-moebius (fine).
### 8. Economy (does not count against verdicts)
- prop:lower-B and prop:upper-B are thm:second-variation verbatim; replace both and their joint proof (l.240-265) by
  one sentence in the proof of thm:B ("thm:second-variation with xi_s = U_s^*Omega and (H2)"); delete rem:uni-H3.
  Saves ~0.6 page.
- (H3) of thm:implementation is used only by rem:uni-H3 (and possibly other sections: sec_networks/outlook cite
  (H1),(H2) only, by grep); if rem:uni-H3 goes, (H3) and its proof (l.172-174, 209-213) can go. ~0.3 page.
- lem:uni-graded's modular part re-proves a standard fact (restriction of modular objects to a reducing subspace
  given by a symmetry fixing Omega); a citation with locator would do, if one is in refs/. ~0.4 page.
- The paragraph after thm:B (l.471-475) repeats Step 2 of thm:c-linear. ~0.1 page.
- Section 4 is ~12 pp. against a 9-page budget (W3 notes); the cuts above give ~1.4 pp.

## (D) Not checked, and why
- The correctness of the results of Sections 2-3 that thm:B uses (prop:fermion-net (a)-(e), prop:fermion-stress
  (a),(b),(d), lem:fermion-first-order, prop:ff-infimum(2), thm:A and its inputs, thm:second-variation,
  thm:three-faces, lem:TT-norm): read as far as Section 4 cites them and their statements checked against the use
  made here; their proofs belong to the referees of those sections. I re-derived thm:second-variation, thm:three-faces
  Steps 1-6 and lem:TT-norm(c) (constants) only.
- (BW) for every Moebius covariant net (sec_prelim l.52-62, BGL/Borchers): taken as given (sec_prelim).
- CDIT's list (6)-(9) is quoted by CDIT from [GF93], [FJ96]; I did not open those (not needed: CDIT is in refs/).
- The equality (not only the upper bound) in my independent route to 2c/(3 pi^2) rests on the identification
  R_{A(I)'} ∩ HT = closure{T(h)Omega : h real smooth, supp h ⊂ I'} (BGL uniqueness of the standard subspace in the
  h=2 representation); I did not prove it. The upper bound gB <= 2c/(3 pi^2) from that route is unconditional given
  that T(h), supp h ⊂ I', is affiliated with A(I') (def:net(6), (HD)).
