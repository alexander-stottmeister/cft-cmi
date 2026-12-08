# Notation table for Paper I and Paper II (binding)

One table for both papers. Section numbers: Paper I §1 intro, §2 prelim, §3 fermion, §4 universality, §5 outlook;
Paper II §1 intro, §2 results of Part I, §3 networks, §4 optimality, §5 conjectures. Line numbers are paper_main
lines; the skeleton files are verbatim copies (Paper II sec_outlook: see SPLIT_PLAN (g)), so the same text is found
there by searching the quoted string. Labels are never renamed.

## 1. Macros (paper_main/macros.tex, identical in paper_I and paper_II)
| macro | expands to | meaning (single, both papers) | used in (paper §) |
|---|---|---|---|
| `\RR` | `\mathbb R` | real line | I §1,2,3,4; II §3,4,5 |
| `\CC` | `\mathbb C` | complex numbers | I §1,2,3,4; II §3,4 |
| `\NN` | `\mathbb N` | positive integers | I §2,5 |
| `\ZZ` | `\mathbb Z` | integers | I §2,4 |
| `\cA` | `\mathcal A` | a conformal net A (algebras A(K)) | I §1,2,4,5; II §3,5 |
| `\cF` | `\mathcal F` | free-fermion net F_r(K) | I §1,2,3,4; II §3,4,5 |
| `\cM` | `\mathcal M` | a generic von Neumann algebra | I §2,3,4,5; II §4 |
| `\cN` | `\mathcal N` | a von Neumann subalgebra / second algebra | I §2,3; II §4 |
| `\cH` | `\mathcal H` | the Hilbert space of a net (Fock space for the fermion) | I §1,2,3,4,5; II §4,5 |
| `\hh` | `\mathfrak h` | one-particle space L^2(R;C^r) | I §1,2,3; II §3,4 |
| `\Fock` | `\Gamma_{\mathrm a}` | antisymmetric Fock space functor | I §2,3; II §4 |
| `\HT` | `\mathcal H_T` | closed span of T(F)Omega (H_T) | I §1,4; II §3 |
| `\sa` | `\mathrm{sa}` | self-adjoint part | I §1,2,3,4,5; II §3 |
| `\lA` | `\ell_A` | length of A | I §1,2,3,4; II §3,4 |
| `\lB` | `\ell_B` | length of B | I §1,2,3; II §3 |
| `\lC` | `\ell_C` | length of C | I §1,2,3; II §3 |
| `\lBC` | `\ell_{BC}` | length of BC | I §1,2,3,4,5; II §3,4 |
| `\zcr` | `z` | cross ratio z (only meaning of z) | I §1,2,3; II §4,5 |
| `\sstar` | `s_*` | critical parameter s_* of the rotated family | I §1,2,3; II §3,4 |
| `\betaI` | `\beta_I` | modular inverse temperature function beta_I of I | II §3 |
| `\Schw` | `\{#1,x\}` | Schwarzian derivative | II §3 |
| `\gnet` | `\gamma_{\mathrm{net}}` | network composite map gamma_net | II §3 |
| `\Pp` | `P_+` | projection P_+ onto negative Fourier support | I §1,2,3; II §3,4 |
| `\Pm` | `P_-` | P_- = 1 - P_+ | I §2,3; II §3,4 |
| `\QK` | `Q_{#1}` | interval symbol Q_K = E_K P_+ E_K | I §2,3; II §3,4 |
| `\Dd` | `D` | symbol defect D | I §3; II §3,4 |
| `\Wpush` | `W_{#1}` | half-density push-forward W_gamma (one-particle) | I §2,3; II §3,4 |
| `\Lie` | `\mathfrak L_{#1}` | Lie derivative on half-densities L_f | I §2,3; II §3 |
| `\fc` | `f_{\mathrm c}` | compression field f_c | I §1,2,3,4,5; II §3 |
| `\Bor` | `U_{\mathrm B}(#1)` | Borchers unitary U_B(.) | I §1,3 |
| `\Klein` | `\Upsilon` | twist operator Upsilon | I §2,3,4 |
| `\Sone` | `\mathfrak S_1` | trace class S_1 | I §3 |
| `\Stwo` | `\mathfrak S_2` | Hilbert-Schmidt class S_2 | I §3; II §3,4 |
| `\Fid` | `F` | fidelity F | I §1,2,3,4; II §3,4,5 |
| `\relent` | `S(#1\,\Vert\,#2)` | relative entropy S(.||.) | I §1,2,3,5 |
| `\CMI` | `\mathrm{CMI}` | conditional mutual information | I §1,2 |
| `\gB` | `g_{\mathrm B}` | Bures form g_B(xi) (a function of a vector) | I §1,2,3,4; II §3 |
| `\gKM` | `g_{\mathrm{KM}}` | Kubo-Mori form | I §1,5 |
| `\gQ` | `g_Q` | second-order symbol functional g_Q(delta) | II §3,4 |
| `\ftwo` | `\Phi_2` | constant Phi_2 = c/(12 pi^2) | I §1,3,4,5; II §4,5 |
| `\dtwo` | `d_2` | relative-entropy coefficient d_2 | I §5 |
| `\Phinet` | `\Phi_{\mathrm{net}}` | network error Phi_net(s) | II §3,5 |
| `\Phiopt` | `\Phi_{\mathrm{opt}}` | optimal error Phi_opt | II §4 |
| `\Ker` | `\Lambda` | corner kernel Lambda(y) | II §3,4,5 |
| `\Cqf` | `\mathcal C_{\mathrm{qf}}` | set of quasi-free channel parameters C_qf | II §4 |
| `\Nvis` | `N_{\mathrm{vis}}` | visible subspace N_vis | II §4 |
| `\Ext` | `\mathrm{Ext}` | extension subspace Ext | II §4 |
| `\thfr` | `\theta_{\mathrm{fr}}` | constant theta_fr | II §4 |
| `\Tr` | `Tr` | trace | I §2,3,5; II §3,4 |
| `\Ad` | `Ad` | adjoint action | I §1,2,3,4,5; II §3,4,5 |
| `\dist` | `dist` | distance | I §1,2,3,4; II §3 |
| `\Ran` | `Ran` | range | I §3; II §4 |
| `\Var` | `Var` | variance | I §2,3; II §4 |
| `\Exp` | `Exp` | flow (exponential) of a vector field | I §2,4 |
| `\supp` | `supp` | support | I §2,3,4 |
| `\ind` | `ind` | Fredholm index | I §3 |
| `\PSL` | `PSL` | PSL group | I §2,4 |
| `\Diff` | `Diff` | diffeomorphism group | I §1,2,4 |
| `\id` | `\mathrm{id}` | identity map | I §1,2,3; II §3,4 |
| `\one` | `\mathbf 1` | identity operator | I §2,3,4,5; II §3,4 |
| `\ip` | `\langle #1,#2\rangle` | inner product, antilinear in the first argument | I §2,3,4,5; II §3,4 |
| `\norm` | `\lVert #1\rVert` | norm | I §1,2,3,4,5; II §3,4 |
| `\abs` | `\lvert #1\rvert` | absolute value | I §2,3,4,5; II §3,4 |

Change: `\Fid` -> `\mathrm F` (N1).

## 2. Symbols without a macro (single meaning in both papers)
Conventions not changed by the split: inner product antilinear in the first argument; Fourier transform
$\hat f(p)=\int e^{-ipx}f(x)\,dx$ (defined once, sec_prelim l.103; see C10 of the plan); states are restricted to the
algebra named by `|`.
| class | symbol(s) | meaning | papers |
|---|---|---|---|
| regions | A, B, C, BC, I=ABC, K, O, E (open sets) | intervals / open sets of R (def:geometry) | I, II |
| algebras | $\cA(K)$, $\cF_r(K)$, $\cM$, $\cN$, $\mathcal B(X)$ | von Neumann algebras; $\mathcal B(X)$ only for tensor products of two chiral nets (conj:2d) | I, II |
| states | $\omega$ (vacuum), $\omega_Q$ (quasi-free), $\varphi,\psi,\chi$ (generic), $\omega^\alpha$ (recovered) | states | I, II |
| vectors | $\Omega$ (vacuum), $\xi,\eta$ (generic), $\eta_{\mathrm c}$, $\eta_{\rm tot}$ | unit or tangent vectors | I, II |
| parameters | $s$ (compression), $\zeta$ (recovery variable, eq:zeta), $t$ (rotation / time), $\sigma$ (corner strength in II, group parameter in I) | real parameters | I, II |
| maps of R | $\gamma$ (diffeomorphisms), $\mu$ (Moebius), $k_s$, $\widetilde k_s$ (compression flow), $\delta_I(t)$ (dilations of I) | | I, II |
| one-particle unitaries | $W_\gamma$ (push-forward), $\widetilde W_s$ (flow of $\fc$; parameter letter s, σ, t or z), $\breve W_\bullet$ (Moebius unitaries commuting with $\Pp$: eq:fer-What, $\mu_{\rm ch}$, $\mathsf M$), $W_{\rm tot}$ (network product) | see N3 | I, II |
| second quantisation | $\Gamma(U)$ | implementer of U | I, II |
| one-particle operators | $\mathfrak G_s$, $\mathfrak G$ (lem:fer-Gamma), $b:=\Pm\mathfrak G\Pp$, $C$ (generator defect, lem:net-duhamel), $E_K$ | | I, II |
| modular objects | $\Delta$, $J$, $S$ (Tomita operator), $\varsigma_t$ (modular automorphism group) | | I, II |
| channels | $\alpha$, $\alpha_s$ (compression), $\alpha^{\rm P}$, $\alpha^{\rm P}_t$ (Petz, rotated Petz) | | I, II |
| errors | $\Phi$ (def:Phi), $\Phi_\cA$, $\Phinet$, $\Phinet^{[k]}$ (N12), $\Phiopt$, constant $\ftwo$ | | I, II |
| stress tensor | $T(F)$, $T(f)$; $F,G$ real functions on $S^1$ | | I (II via thm:B) |
| grading | $\Ad\Gamma(-\one)$ (no separate letter, N11) | | I, II |

## 3. Collision resolutions (old -> new, scope)
Binding for EI (Paper I files) and EII (Paper II files). "paper_main l." = locate in the copy by the quoted string.
Apply as literal replacements inside the scope only; after each, build and grep the old pattern (expected count 0
in the scope). Sources: R7 §2 items 1-6, F2 task E/OPEN, and SP's grep of the split papers.

| # | old | new | meaning | scope (paper_main lines) | editor |
|---|---|---|---|---|---|
| N1 | `\newcommand{\Fid}{F}` | `\newcommand{\Fid}{\mathrm F}` | fidelity; plain F stays the real function on S^1 (T(F)) | macros.tex of both papers (all fidelities go through \Fid: grep shows no plain-F fidelity) | EI, EII |
| N2 | `\hat`, `\widehat` on anything but a Fourier transform | see N3-N7 | hat = Fourier transform only ($\hat f$, $\hat F_n$, $\widehat\Ker$) | all files | EI, EII |
| N3 | `\widehat W_\sigma`, `\widehat W_{\mu_{\rm ch}}`, `\widetilde W_M` (any Moebius matrix index: M, M_\theta, M^\rho, \mathsf M) | `\breve W_\sigma`, `\breve W_{\mu_{\rm ch}}`, `\breve W_M`, `\breve W_{\mathsf M}` | one-particle Moebius unitaries; tilde is then reserved for $\widetilde W_s$ (flow of $\fc$) and $\widetilde Q_s$, $\widetilde k_s$ | sec_fermion l.11,14,16,18,23,37,40,41,46,164,186,188,294,423,427,431,443; sec_prelim l.755-809, 896, 909, 1019, 1038-1042, 1060, 1069-1070, 1080, 1099, 1101; sec_networks l.217,220,221; sec_optimality l.657-659, 851 | EI (prelim, fermion), EII (networks, optimality, and its §2) |
| N4 | `\hat b`, `\hat b_j` | `b_X`, `b_{X,j}` | already defined at l.1014 as "$\hat b:=b_X$": EII deletes "$\hat b:=b_X$ and" and keeps the definition of $b_{X,j}$ | sec_networks l.1014-1065 (proof of thm:two-corner-uniform) | EII |
| N5 | `\hat\zeta_1`, `\hat\zeta_2` | `\check\zeta_1`, `\check\zeta_2` | strengths of the two-step protocol | sec_networks l.1092-1114 | EII |
| N6 | `\widehat U(s)` | `U^\circ(s)` | relative unitary $W_{\rm tot}(s)^*U(s)$ | sec_networks l.969-985 | EII |
| N7 | `\widehat\omega` | `\mathring\omega` | state in the half-line chart after the Moebius map | sec_universality l.566-648 (8 lines) and every Paper II restatement | EI |
| N8 | `\varsigma` (tolerance) | `\epsilon_{\rm b}` | approximation tolerance in the proof of thm:two-corner-uniform; $\varsigma_t$ stays the modular automorphism group (sec_fermion l.56-57) | sec_networks l.1017,1021,1062,1065 | EII |
| N9 | `\sigma_z(O)`, `\sigma_z(x)` and the complex variable `z` | `\varsigma_\tau(O)`, `\varsigma_\tau(x)`, `\tau` | analytic extension of the modular group; z is only the cross ratio | sec_outlook l.20-24, 103-115 (thm:km hypothesis (A_eps) and proof step (5)); EI checks each remaining plain z in l.3-134 | EI |
| N10 | `\varpi(a,b)` | `\mathsf w(a,b)` | weight of the modular frame; $\varpi=e^{-\abs y/2}$ stays (corner kernel bounds) | sec_fermion l.665,710,711,727,731,734,738,739,743 | EI |
| N11 | `\theta` (grading) | `\Ad\Gamma(-\one)` | grading automorphism, $\Gamma(-\one)$ of def:fermion; $\theta$ stays the rotation angle (R(theta)) | sec_optimality l.9 (rewrite: "Write $\Ad\Gamma(-\one)$ for the grading ..."), l.13, l.229 | EII |
| N12 | `\Phi^{(1)}`, `\Phi^{(2)}` | `\Phinet^{[1]}`, `\Phinet^{[2]}` | errors of the one- and two-step protocols (cor:vwz); $\Phi_2=\ftwo$ stays the constant | sec_networks l.1082-1103; sec_outlook l.192 (conj:vwz, Paper II); paper_main intro l.180-181 (Paper II intro) | EII |
| N13 | `P`, `P^\perp` | `\Pp`, `\Pm` | the projections of def:fermion; delete "We write $P:=\Pp$, $P^\perp:=\Pm$," at l.613. Replace only the standalone tokens P and P^\perp (regex `(?<![A-Za-z\\])P(?![A-Za-z_{])` after replacing `P^\perp`); P^{1/2}, P^{-1/2} at l.287-290 are outside the scope | sec_optimality l.609-856 (ss:opt-exact up to rem:theta-numerics) | EII |
| N14 | `M` with $M:=-P^\perp C_0P$ | `b` | the same operator as $b=\Pm\mathfrak G\Pp$ of prop:ff-infimum, since $C_0=-\mathfrak G$ (l.616); EII writes "$b=-\Pm C_0\Pp$ is the operator b of [PartI, Prop. ff-infimum]" at lem:opt-duhamel(4) | sec_optimality l.609-856, every M that denotes this operator (not $\mathsf M$, not $M_\theta$) | EII |
| N15 | `\gQ(\delta):=\sup_{0\ne\tau\in\mathcal T}...` (second definition) | `\gQ^{\sup}(\delta):=...` and at l.501 "for $\iint\abs\delta^2/\nu<\infty$, $\gQ^{\sup}(\delta)=\gQ(\delta)$ of \eqref{eq:net-gQ} with r=1" | sup-form of the second-order functional; $\gQ$ stays eq:net-gQ | sec_optimality l.495, 501, 504, 524, 595, 599, 604, 605: EII decides at each use which of the two is meant (where the class condition is in force both are equal; write \gQ there) | EII |
| N16 | `\mathsf B` (self-dual field) | `\phi_{\rm sd}` | $\phi_{\rm sd}(f\oplus g)=a(f)+a^*(\mathsf Kg)$; $\mathsf B$ stays the chain of def:protocol | sec_optimality l.107-115, 182-183, 373, 401 | EII |
| N17 | `\mathcal E` (partial-trace map) | `\mathcal Q` | unital CP map $w\mapsto\Tr_E[(\one\otimes\rho_E)w]$; $\mathcal E$, $\mathcal E(\lA)$ stay the extension classes (sec_universality) | sec_optimality l.300, 302, 310 | EII |
| N18 | `\iota` (CAR embedding) | `\jmath` | embedding CAR(k_2) -> CAR(k_1+k_E); $\iota$ stays the map $\mathfrak V_O\to\cH^{(1,1)}$ of sec_prelim/sec_fermion | sec_optimality l.295, 302, 307, 308 | EII |
| N19 | `\mathsf L_u` | `\mathsf N_u` | $\mathsf N_u:=Eu^*E$; $\mathsf L(\ell)$ stays prop:one-particle | sec_optimality l.835-838 | EII |
| N20 | the number $\gB=2/(3\pi^2)$ (g_B without argument) | `\gB(\eta_{\mathrm c})` with the argument written, or "the value $2/(3\pi^2)$ of $\gB$" | $\gB$ is a function of a vector only | every `\gB` not followed by `(` or `^`: Paper I intro (3 lines), sec_fermion (5), sec_universality (7); Paper II sec_networks (2) | EI, EII |
| N21 | second definitions of $\mu_s$, $\widetilde k_s$, $\widetilde G$, $R(\theta)$, $T_a$, $\cH^{(1,1)}$, $\iota$ | the first definition stays; each later one becomes "as in \cref{...}" | R7 §2.5; F2 OPEN | grep `\\mu_s:=|\\widetilde k_s:=|\\widetilde G|R\(\\theta\)|T_a|T_\{-a\}|\\cH\^\{\(1,1\)\}|\\iota` in sec_prelim, sec_fermion, sec_universality; the sec_fermion l.896-907 particle-hole definitions point to sec_prelim l.1133-1144 | EI |
Kept on purpose (field standard or no collision inside either paper, after the split):
- $S$: Tomita operator, $\relent{}{}$, $S^1$, $\mathcal S_\pi$ - distinct fonts or arguments, all standard.
- $\mathfrak FV$ (Paper I, frame at $\lBC=1$) and $\mathfrak M$ (Paper II, frame for general $\lBC$) are different
  operators with $\mathfrak MV_{\lBC}=\mathfrak FV$ (sec_networks l.426); EII restates this relation in §2.
- $Z$: real Fock space $Z$ of sec_prelim (Derez's notation) and $Z$ in thm:all-channel (l.393) are in different
  papers; $\mathcal Z$ (sec_networks l.1095) is a set. No change.
- $A,B,C$: intervals everywhere; matrix blocks $A_s$ (sec_fermion l.1042) carry a subscript. No change.
- $T$, $\delta$, $V$, $E$, $c$: $T(\cdot)$ stress tensor vs $T_a$ translation (subscript); $\delta_I(t)$ dilations vs
  $\delta_\zeta$ symbol defect (different arguments) - R7 item 6 lists them as moderate; a re-lettering would touch
  more than 100 formulas (F2 OPEN); kept, with the meaning fixed by the argument type as stated in §2.
- $\thfr$ vs the angle $\theta$: different symbols (subscript fr). No change.


## Changes after the referee round (2026-12-08)
- `\mathsf F` (frame operator, Paper I) became `\mathfrak F` in both papers (RI OPEN 1, RII M7).
- The cutoff of eq:fer-fc is `b_{\rm cut}`; `b` is only the operator $P_-\mathfrak GP_+$.
- Paper I: thm:km strip variable $\tau$, vector $\eta$, spectral measure $\mathfrak m$; lem:fer-D1 local variables $a_\pm$; vectors $\xi,\eta$ before the frame; Longo--Xu's pair written $MI$, $H$ (RI M1--M5).
- Paper II: overlap block $V_U$; protocol lengths $\ell_a,\ell_b$; null spaces `\ker`, `\Ker` only for the kernel $\Lambda$ (RII M9, S4, S5).
- $\Phi_2=c/(12\pi^2)$ (the table had $1/(12\pi^2)$).
