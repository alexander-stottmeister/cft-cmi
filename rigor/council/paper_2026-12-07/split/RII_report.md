# RII — referee report on Paper II (split round), 2026-12-08

Referee: REF-SPLIT-2 (Opus). Object: `paper_II/` (55 pp.) against `paper_main/` (read-only, refereed R1–R7) and
`paper_I/` as it stood at 02:47 (it changed during this review: EI repair round P1–P6, `EI_notes.md` l.237–355).
Brief: `SPLIT_REFEREE_BRIEF.md`. Scripts and outputs: `split/RII/` (reproduce with `cd split/RII && $PYTHON <script>`;
pymupdf scripts need `split/RII/venv/bin/python`). Third-party text dumps only in `split/RII/tmp/`. No KB write.

## 0. Verdict table
| # | item | verdict | locator |
|---|---|---|---|
| 1 | Nothing lost | STANDS | label sets of sec_networks/sec_optimality identical to paper_main, in order; masked word diffs `RII/worddiff_*.out` show only references, NOTATION renames and the edits of §5c |
| 2 | Nothing strengthened | STANDS WITH REPAIR | M3 (sec_intro.tex:18), M4 (sec_intro.tex:124), M8 (abstract.tex:10); S6 |
| 3 | Cuts | STANDS | C2 (lem:opt-duhamel) replaced by Paper I statements whose hypotheses match; no external PDF involved (§3) |
| 4 | New labelled statements | STANDS | none created in Paper II; uses of I-prop:pre-implementability(i), I-lem:uni-intertwiner(a)–(c), I-lem:moebius-chart use only their clauses (§4) |
| 5 | Seam | STANDS WITH REPAIR | M1 (stale PartI.aux), M2 (sec_optimality.tex:842–848 cites a proof of Paper I); table §5a |
| 6 | Order | STANDS WITH REPAIR | S2 (sec_prelim.tex:429–434 forward reference to lem:fer-D1) |
| 7 | Notation | STANDS WITH REPAIR | M7 (𝖥 vs Paper I 𝔉), M9 (`\Ker`=Λ used for null spaces); S4, S5 |
| 8 | Disclosure | STANDS WITH REPAIR | M6 (contradiction with Paper I's revised section), S7 |
| 9 | Citations | STANDS WITH REPAIR | M5 (VWZ eq. (5.10) is numerical, not replica); all other locators confirmed in PDFs (§9) |
| 10 | Clean manuscript | STANDS | no `%`, no leakage vocabulary, no defensive phrasing found (§10) |
| 11 | Build | STANDS | 0 errors, 0 undefined/multiply defined, max overfull 4.73pt, 55 pp. (both aux versions); shipped main.pdf has stale Paper I numbers (M1) (§11) |
| 12 | Numbers | STANDS | `RII/kernel_check.out`; 0.0143, 0.384 traced (§12) |

## 1. Nothing lost
- `\label` lists of `sec_networks.tex` and `sec_optimality.tex` are identical (same labels, same order) in paper_main and
  paper_II; `sec_outlook.tex` of Paper II carries exactly the II-allocated labels `ss:out-conjectures`, `conj:2d`,
  `conj:vwz`, `ss:out-numerics`, `rem:numerics` (plan (c), (g)); conj:2d and conj:vwz are verbatim up to references and
  N12 (diff of outlook l.160–200 vs II l.16–56).
- `RII/worddiff.py` (word diff after masking `\cref`/`\cite[..]{PartI}` and applying N3–N19) leaves, besides references:
  N20 removals of bare g_B (networks l.433, l.849: same numbers, 2/(3π²)·(1/8)=1/(12π²)); θ_y→y′ (l.573); the sentence
  after lem:net-duhamel (l.657); Step 3 of thm:network-c (§5c); lem:opt-duhamel (2),(3) (§5c); the grading sentence of
  def:channel (N11); a^*(Cg)→a^*(𝖪g) at sec_optimality.tex:~180 (a typo fix: φ_sd(f⊕g):=a(f)+a^*(𝖪g) at l.107);
  g_Q→g_Q^sup with the class identity at l.501 (same content as paper_main l.499–501); \mathsf M(q)→\cM_sd(q).
  No hypothesis, range, constant, direction or quantifier changed.

## 2. Nothing strengthened (abstract, introduction, outlook)
Checked against the labelled statements (direction ledger: all intro/abstract results are equalities, upper bounds or
lower bounds exactly as in thm:kernel, thm:network-ff, thm:network-c, thm:two-corner-uniform, cor:vwz,
prop:petz-not-optimal, thm:two-chirality, thm:symbol-feasible, thm:all-channel, thm:exact-upper):
- Network law (intro l.56–69): free fermion at fixed corner data (thm:network-ff); canonical-order product for every
  net of def:net (thm:network-c); Λ even, strictly decreasing in |y|, strictly positive definite (thm:kernel(d),(e)). OK.
- Two corners, upper half uniform (l.74–76) = thm:two-corner-uniform; 1 ≤ liminf ≤ limsup ≤ 2 (l.78) = cor:vwz;
  limit 2 called a conjecture (conj:vwz). OK.
- Petz theorem (l.89–98) = prop:petz-not-optimal(1),(2) + thm:two-chirality(2). OK.
- Exact-fidelity bound (l.111–119) = thm:exact-upper(2),(3) as a limsup; θ_fr in [0,1] with its definition. OK.
- Outlook: unchanged from paper_main apart from references and N12.
FAILURES: M3 (unproved inference "so exact recovery is impossible"), M4 (missing caveat on ±0.003), M8 (abstract: Petz
factor 4 not restricted to the free fermion). SHOULD: S6 (abstract wording of thm:symbol-feasible and of the
upper bound).

## 3. Cuts
Made by EII (EII_notes T3): only C2 (lem:opt-duhamel). The replacing citation is Paper I, not a source in `refs/`, so no
PDF of `refs/` applies; I read the cited statements in `paper_I/sec_fermion.tex` (lem:fer-Gamma l.866ff, thm:index-zero)
and their numbers in `paper_I/build/main.pdf` (Lemma 3.24 in paper_II/PartI.aux, Lemma 3.25 in the current build/main.aux: M1).
- (2): I-lem:fer-Gamma states s^{-1}𝔊_s → 𝔊 in S_2 as s → 0 (two-sided), 𝔊_s := P_+ − W̃_s^*P_+W̃_s, in the half-line
  chart with ℓ_BC = 1 (Paper I: "We keep the half-line chart with ℓ_BC=1", l. before the lemma), for W̃_s on
  L²(R;C^r); ss:opt-exact has r = 1, ℓ_BC = 1. Since W̃_t^*P_+W̃_t − P_+ = −𝔊_t and C_0 := −𝔊, (2) is exactly that
  convergence. Hypotheses match.
- (3): self-adjointness and P_+𝔊P_+ = P_−𝔊P_− = 0 are clauses of I-lem:fer-Gamma; with C_0 = −𝔊 they give the first two
  claims. The proof of EC_0E = 0 (kept) needs only (2) and p_t, which is now defined in the proof. Complete.
- (1) quotes I-thm:index-zero with C = 𝔊 (hypothesis supplied by I-lem:fer-Gamma); (4) uses only (2),(3). Sign: (4)
  b := −P_−C_0P_+ = P_−𝔊P_+ = −P_−𝔏_{f_c}P_+ (I-lem:fer-Gamma's convention P_−𝔏P_+ := −P_−𝔊P_+), equal to b of
  lem:net-duhamel (C = 𝔊 there, sec_networks.tex:665–671) and to b of Paper I's proof of prop:ff-infimum. Passed.
Not cut (plan e2: C1, C3, C5 not possible; C4 already done): confirmed in the text.

## 4. New labelled statements
Paper II creates none. Its uses of the Paper I statements created in this round:
- I-prop:pre-implementability(i) at sec_networks.tex:224, 711 and sec_optimality.tex:741: each use needs "Γ(U) exists if
  P_−UP_+, P_+UP_− are HS", which is (i). OK.
- I-lem:uni-intertwiner (Step 3 of thm:network-c): (b) for c_k = 0 ⇒ η_c = 0; (c) the unitary 𝒰 with
  𝒰η_c^(1) = (c_1/c_2)^{1/2}η_c^(2) intertwining Δ^{it}, J, (1+Δ)^{-1/2}; (a) η_c ∈ H_T and invariance of H_T under
  Δ^{it}, J, h(log Δ). These are exactly the clauses of the lemma as stated in paper_I/sec_universality.tex:405–428.
  The lemma assumes the half-line chart; thm:network-c is in that chart (sec_networks.tex:1118–1120). OK.
- I-lem:moebius-chart (created after EII's request R1, 02:42) is not yet cited by Paper II: M2.

## 5. Seam
### 5a. Restatements in sec_prelim.tex vs current Paper I (`RII/seam_diff.py` → `RII/seam_diff.out`)
All 33 labelled environments and the unlabelled restatements agree with the current Paper I statement up to omitted
clauses; no clause is strengthened, no hypothesis dropped from a clause that is used.
| Paper II env | difference to Paper I | verdict |
|---|---|---|
| def:fermion | Fock construction, Υ, P_+ kernel omitted | OK (S11) |
| prop:pre-implementability | (iii) omitted | OK |
| thm:three-faces | sup formula omitted | OK |
| lem:moebius-ff, prop:monotone | relative-entropy part omitted | OK |
| lem:fer-D1 | kernel K omitted | OK |
| prop:fermion-BW | δ̃_K definition moved into the statement (= Paper I l.1259); "In particular" omitted | OK |
| lem:implementer | vector-representative wording, equivalent | OK |
| lem:fer-Gamma | "half-line chart, ℓ_BC=1" added = Paper I's context sentence | OK |
| lem:fermion-first-order | existence pointer to prop:fermion-stress(b) omitted | OK (S3) |
| thm:implementation | "half-line chart" added | OK |
| thm:A | identical | OK |
| all other 21 | identical up to N-renames and references | OK |
"Graded conformal net of central charge r" comes from the text after I-prop:fermion-net (outside a proof). OK.
### 5b. External references inside proofs
Every `\ref{I-…}` in a proof points to a labelled statement, except **sec_optimality.tex:842–848**: µ_ch, W̆, U_ch and
their properties are taken as "constructed there" from the proof of I-thm:B/ss:fermion construction (M2). Paper I now
states them as I-lem:moebius-chart (Lemma 3.11): (a) W̆_µch unitary commuting with P_+, µ_ch increasing bijection fixing
0 mapping A, BC, I onto (−∞,0), (0,1), (−∞,1), W̆ = εW_µch on h_(−ℓA,∞); (b) µ_ch∘k_s∘µ_ch^{-1} = k′; (c) U_ch = Γ(W̆),
U_chΩ = Ω, Γ(−1)U_chΓ(−1) = U_ch, Ad U_ch: F_r(K) → F_r(µ_ch K); (d) Ad U_ch intertwines α_s, α′_ζ. Paper II uses
exactly (a)–(c) and µ_ch(B) = (0, 1/(1+z)), which follows from (b) at s = s_*, ζ = z (k_{s*}(BC) = B); checked
numerically, µ_ch(ℓ_B) − 1/(1+z) = −2e-31 (`RII/kernel_check.out` l.14). I read the proof of (c): correct.
### 5c. Edited proofs
- lem:opt-duhamel (2),(3): §3, passed.
- thm:network-c Step 3: complete; matches I-lem:uni-intertwiner (§4). Grammar "; as 𝒰 is isometric, so …" and the
  missing "half-line chart" for N_k: S1. Word diff: the inline argument is the only change from paper_main.
- Renames (N3–N19, Θ_K, Γ_±(−1), cM_sd, y′, b_cut): all applied, grep finds 0 old forms. Sign N13/N14: C_0 = −𝔊,
  b = P_−𝔊P_+ (§3); networks C = 𝔊, b = P_−CP_+ consistent. N15 g_Q^sup with the class identity at l.501: OK.
### 5d. Aux
`paper_II/PartI.aux` (02:36) is not the current `paper_I/build/main.aux` (02:43): numbers shift (lem:moebius-ff
3.11→3.12, def:Phi 3.12→3.13, lem:fer-Gamma 3.24→3.25, cor:cubic 3.34→3.35) and lem:moebius-chart, eq:fer-voc are new.
Built with both in `paper_II/build_RII/` (stale) and `build_RII/cur/` (current): both clean. M1.

## 6. Order
Definitions precede uses except sec_prelim.tex:429–434 (lem:fer-Gamma's text refers to lem:fer-D1 at l.456): S2.

## 7. Notation (against split/NOTATION.md and Paper I)
- M7: 𝖥 at sec_prelim.tex:452–454, 458 and sec_networks.tex:424, 426; Paper I renamed it 𝔉 (EI_notes P2 S1); 𝖥 also
  collides visually with the fidelity F.
- M9: `\Ker` (= Λ, the kernel function) used for null spaces at sec_optimality.tex:288, 290, 500, 696–697: renders
  "ΛQ", "ΛA′". Inherited from paper_main.
- S4: V = antiunitary (prelim l.396), modular-frame unitary (l.451), V := P_−UP_+ (thm:overlap l.476).
- S5: b = a length (intro l.77; networks l.1076ff) and an operator (networks l.630; optimality l.634).
- Θ vs Θ_K: both antiunitary implementers, acceptable.

## 8. Disclosure (paper_II/main.tex:55–72 vs paper_I/main.tex:54–70, sentence by sentence)
- S1 "carried out in collaboration…": identical. OK.
- S2 "Agents wrote…": II cites rem:theta-numerics, rem:numerics (both in Paper II, correct); I cites ss:out-numerics. OK.
- II l.60–61 "although a repair was often re-checked by the referee instance that had raised the objection rather than by
  a fresh one" vs I l.59–60 "the repairs were re-examined by a further referee instance, separate from … the referees of
  the first round": the two papers describe the same process incompatibly. M6. (Which of the two is true is a fact about
  the process I cannot check from the manuscript; the papers must agree.)
- II l.64–65 "also by an agent" vs I l.61–63 "also by agents; the new statements and the edits of this division were
  examined by a further referee instance": inconsistent (EII, EI, RI, RII are four agents). M6.
- II l.68 "page images of third-party publications are not redistributed with it": dropped by EI as not verifiable
  (EI_notes P5). M6.
- II l.72 "none of them enters a statement": true (sec_optimality.tex:851 says the same; rem:numerics is outside every
  statement). OK.
- II l.66–67 "kept in the project repository": `rigor/council/paper_2026-12-07/` and `paper_II/` are untracked in git
  status at session start; true only after the orchestrator commits. S7.
- Ahlfors/Kato sentence: correctly absent (Paper II cites neither).
- Author footnote: identical to Paper I's; no e-mail, no ORCID. OK.

## 9. Citations (PDFs in `refs/`, text dumps in `RII/tmp/`)
Cited keys = bibitems: AU, BJL, FHSW, FR, JP, JRSWW, LX, PartI, Sion, Teschl, VWZ; PartI "preprint, 2026".
Locators confirmed in the PDFs: FR Thm 5.1 p.15 (eq. (102); F = ‖√ρ√σ‖_1, root fidelity, footnote 1 p.2; I in bits);
JP Thm 1 p.7, Sec 6 p.24; JRSWW Cor 4.1 p.16; FHSW Thm 1 p.6, eqs (8) p.4, (16),(21) p.5, (25) p.6; AU Thm 2(1),(3)
p.6; VWZ (printed = PDF page − 1): eq (1.8) p.4 (η = z/(1+z)), eq (2.13), f_2 ≈ 0.070 and Fig 5 p.12, eqs (5.3)–(5.5)
p.44, Fig 24 p.45, eqs (5.9),(5.10) p.47; abstract "twirled Petz map".
- M5: sec_intro.tex:33–34 says VWZ compare one- and two-step protocols "by the replica method [eq. (5.10), p.47]". On
  p.47 eq. (5.10) is a numerical lattice comparison (free fermion, Fig. 25, sizes ≤ 8, footnote 12); the replica
  argument (p.46) concerns universality only.
- S8: sec_intro.tex:10–12, the JP sentence does not name the pair (ρ_ABC, ρ_A⊗ρ_BC), which paper_main l.27–31 did.
- Sion, Teschl, BJL, LX: locators unchanged from paper_main (refereed R1–R7); not reopened.

## 10. Clean manuscript
`grep -n '%'` on paper_II/*.tex: no comment lines. Leakage grep (card ids, "referee", "council", "UNREFEREED", "kb ",
"agent" outside main.tex provenance, "R1"–"R7", "F1"–"F9"): clean. "Part I" appears only with `\cite{PartI}`. No
defensive or hedging phrases ("clearly", "it can be shown", …) introduced by the split. STANDS.

## 11. Build
`cd paper_II/build_RII/cur && TEXINPUTS=.:../..: pdflatex main` ×3 (current Paper I aux copied in as PartI.aux), and the
same in `build_RII/` with the shipped stale aux: both logs have 0 lines matching `^!`, 0
`(Reference|Citation).*undefined`, 0 multiply defined; 55 pages. Overfull hboxes: 4.73pt (paragraph at lines 915–924),
3.20pt, 1.06pt; EII reported max 3.2pt (S9). `\emergencystretch=1.5em` only changes line breaking: harmless. The editors'
`paper_II/main.pdf` carries the stale Paper I numbers (M1).

## 12. Numbers (`cd split/RII && venv/bin/python kernel_check.py > kernel_check.out`; tolerance 1e-12 rel., 1e-15 abs.)
- Λ closed form = series = Fourier integral, max rel. dev. < 1e-12; Λ(0) = 1/(12π²) (thm:kernel).
- thm:kernel(c) bounds on a y-grid: min margin −3.9e-17 (float round-off, < tol 1e-15; grid contains y=1 twice, hence
  "min decrement 0.0" in (d)); (d) monotone decrease; (e) sampled positive definiteness, min eigenvalue 4.9e-8 over
  200 configurations (evidence, not proof; the proof is thm:kernel(e)).
- 2/(3π²) = 0.06755; 2/(3π²)·(1/8) = 1/(12π²); z/(1+z) = VWZ η; µ_ch(ℓ_B) = 1/(1+z) (−2e-31).
- 0.0143 and 0.384 ± 0.003 (rem:theta-numerics, intro l.124): traced to the cards of DELIVERY_REPORT §4; single method;
  not recomputed (Not checked). The ±0.003 lacks the fit-law caveat: M4.

## MUST FIX (9)
- M1 paper_II/PartI.aux (02:36) ≠ paper_I/build/main.aux (02:43): stale numbers in paper_II/main.pdf (e.g. "Lemma 3.24"
  for lem:fer-Gamma, now 3.25; lem:moebius-ff 3.11→3.12; cor:cubic 3.34→3.35). Repair: refresh_partI.sh after Paper I is
  final, rebuild ×3, recheck the log.
- M2 sec_optimality.tex:843–846 "under the map $\mu_{\rm ch}$ of \cite[Lemma~\ref{I-lem:moebius-ff}]{PartI}, and the
  unitary $\Gamma(\breve W_{\mu_{\rm ch}})$ constructed there fixes $\Omega$, …": µ_ch and these properties are not in
  the statement of I-lem:moebius-ff (they came from a proof). Repair: cite \cite[Lemma~\ref{I-lem:moebius-chart}(a)–(c)]
  {PartI}, and add "µ_ch(B) = (0,1/(1+ζ)) by (b) with s = s_*".
- M3 sec_intro.tex:17–18 "is $\frac r6\log(1+\zcr)>0$ \cite[…I-thm:LX]{PartI}, so exact recovery is impossible": the
  inference is not argued or cited anywhere in Paper II. Repair: add the one-line argument (exact recovery R(ω_AB)=ω_ABC
  on B gives, by monotonicity of Araki's relative entropy under R, CMI ≤ 0) with a citation whose hypotheses (split, LX
  definition) are checked, or drop "so exact recovery is impossible".
- M4 sec_intro.tex:124 "extrapolate to $\thfr\approx0.384\pm0.003$ (single method, no proved direction)": add, as in
  rem:theta-numerics/card, that ±0.003 does not cover the choice of fit law (linear fits give 0.3781–0.3810).
- M5 sec_intro.tex:34 "compare one-step and two-step protocols … by the replica method \cite[eq.~(5.10), p.~47]{VWZ}":
  (5.10) is a numerical free-fermion lattice comparison (Fig. 25, sizes ≤ 8). Repair: "compare … numerically in a lattice
  free fermion [eq. (5.10), Fig. 25, p. 47]".
- M6 main.tex:60–61, 64–65, 67–68: provenance contradicts Paper I (main.tex:59–63) on re-examination of repairs and on
  who examined the division, and keeps the "not redistributed" clause EI dropped. Repair: take Paper I's paragraph
  verbatim, with \cref{rem:theta-numerics,rem:numerics} and without the Ahlfors/Kato clause; keep "none of them enters a
  statement".
- M7 sec_prelim.tex:452–454, 458; sec_networks.tex:424, 426 "$(\mathsf Fg)(\kappa):=…$": Paper I now writes 𝔉. Repair:
  \mathsf F → \mathfrak F in Paper II (and NOTATION.md).
- M8 abstract.tex:9–10 "…in every conformal net. The Petz map has four times the error of the compression at second
  order.": the factor 4 is proved for the free fermion only (prop:petz-not-optimal). Repair: "For the free fermion, the
  Petz map …".
- M9 sec_optimality.tex:288, 290, 500, 696–697 "$\Ker P\subset\Ker Y$": \Ker is \Lambda (macros.tex:38) and prints
  "ΛP ⊂ ΛY". Repair: \ker for null spaces.

## SHOULD FIX
- S1 sec_networks.tex Step 3 of thm:network-c: "; as 𝒰 is isometric, so …" ungrammatical; say N_k is in the half-line chart.
- S2 sec_prelim.tex:429–434: forward reference to lem:fer-D1 (l.456); move lem:fer-D1 before lem:fer-Gamma or reword.
- S3 lem:fermion-first-order (prelim): restore the existence pointer to I-prop:fermion-stress(b).
- S4 V overloaded (prelim l.396, l.451, l.476): rename one (e.g. V_mod).
- S5 b overloaded (length: intro l.77, networks l.1076ff; operator: networks l.630, optimality l.634).
- S6 abstract.tex:10–12 "is parametrised by a convex set": "is Q_rec(X,Z) with (X,Z) in a convex set"; and "upper bound
  on the optimal error in exact fidelity at second order".
- S7 main.tex:66–67 "kept in the project repository": true only once the orchestrator commits the untracked folders.
- S8 sec_intro.tex:10–12: name the pair (ρ_ABC, ρ_A⊗ρ_BC) in the JP sentence (paper_main l.27–31).
- S9 EII_notes: max overfull is 4.73pt (lines 915–924), not 3.2pt.
- S10 prelim cut candidates: (H3) of thm:implementation (l.142–144) unused; Fredholm/singular-value clauses of
  thm:index-zero unused; label eq:AU-sup unreferenced.
- S11 def:fermion: say the Fock representation is the GNS representation of ω_{P_+}.
- S12 sec_outlook.tex:12 "Φ_A = c/(12π²)ζ²(1+o(1))" is the wrong form when c = 0 (inherited); write c/(12π²)ζ² + o(ζ²).

## Not checked
- Numerical jobs behind 0.0143 and 0.384 and the scripts of rem:theta-numerics, rem:numerics: not rerun (long jobs; out
  of the split brief's scope; values traced to their cards only).
- Unchanged mathematics of paper_main (refereed R1–R7): not re-refereed, per brief; only diffs were checked.
- Sion, Teschl, BJL, LX locators: unchanged from paper_main, not reopened.
- Proof of Paper I's new lem:moebius-chart: RI's remit; I read (c) and found it correct, (a),(b),(d) not checked.
- Whether "repairs re-examined by a further referee instance" (Paper I) or "often re-checked by the same instance"
  (Paper II) is the true account: a process fact not checkable from the manuscripts (M6 asks only for agreement).

## Re-review (repair round), 2026-12-08
### R1. M1-M9 (editor's log: EII_notes.md "Repair round" Q1-Q5)
- M1 APPLIED. `cmp paper_II/PartI.aux paper_I/build/main.aux`: identical (Paper I build 02:47, copy 02:57).
- M2 APPLIED, derivation correct. sec_optimality.tex:842–852 cites I-lem:moebius-chart; checked against its statement
  (paper_I/sec_fermion.tex, lem:moebius-chart): (a) gives µ_ch(A)=(−∞,0), µ_ch(BC)=(0,1). (b) µ_ch∘k_s∘µ_ch^{-1}=k′ on
  (−∞,1); at s=s_* lem:cross-ratio(c) gives ζ=z, and k_{s*}(BC)=µ_{s*}(BC)=B (prelim l.34–36, I-eq:fer-mu); hence
  µ_ch(B)=µ_ch(k_{s*}(BC))=k′(µ_ch(BC))=k′((0,1))=(0,1/(1+z)), k′(x)=x/(1+zx) by def:geometry (half-line chart,
  ℓ_BC=1). Agrees with my numerical check µ_ch(ℓ_B)−1/(1+z)=−2e-31 (`RII/kernel_check.out` l.14). (c) is quoted
  exactly (U_chΩ=Ω, commutes with Γ(−1), F_1(K)→F_1(µ_ch K) for open K⊂(−ℓ_A,∞)); (d) is not used. STANDS.
- M3 APPLIED. sec_intro.tex:17–20: the inference is deleted; "which is strictly positive, and we ask how small the
  error … can be made" asserts only what I-thm:LX gives. STANDS.
- M4 APPLIED. sec_intro.tex:124–128 now carries "single method, no proved direction; the uncertainty does not cover the
  choice of fit law, and linear fits give 0.3781–0.3810"; 0.0143, 0.384±0.003 and 0.3781–0.3810 are identical to
  rem:theta-numerics (sec_optimality.tex:858, 866, 874). STANDS.
- M5 APPLIED. sec_intro.tex:34–36 "compare … numerically, for the free fermion with Petz maps (λ=0) on small lattice
  sizes, … again quadratic in their cross ratio [eq. (5.10) and Fig. 25, pp. 46–47]". VWZ PDF p.48 (printed 47): "we
  compare F(1),F(2),F(3) in the free fermion CFT, taking λ=0 for each Petz map"; (5.10) −log F(2)≈−log F(3)∝f′cη²;
  footnote 12 "L_A, L_B ≤ 8"; Fig. 25 is on printed p.46 (`RII/tmp/VWZ_p47.txt`, `VWZ_p1_48.txt`). The remaining
  "using the replica method" at sec_intro.tex:133 concerns universality (printed p.46), correct. STANDS.
- M6 APPLIED: see R4.
- M7 APPLIED. 0 occurrences of `\mathsf F` in paper_II/*.tex and paper_I/*.tex. NOTATION.md still has 2 (editor:
  outside its paths; orchestrator). STANDS.
- M8 APPLIED. abstract.tex:9 "For the free fermion, the Petz map has four times the error …". STANDS.
- M9 APPLIED. `\Ker` remains only for Λ (sec_networks.tex:478ff, sec_outlook.tex:53–54); null spaces use `\ker`
  (grep). STANDS.
### R2. S1-S12
- S10 APPLIED, safe. Restated thm:index-zero (sec_prelim.tex:360–365) now keeps only the Bochner formula and
  ‖𝔊_s‖_2 ≤ |s|‖C‖_2. Every use: sec_optimality.tex:641 (formula), sec_networks.tex:657 (formula), :956 and :1031
  (hypothesis only). The index-zero claims at sec_networks.tex:918–921 (and the editor's Op:718/762, Ne:986) are
  proved in place (P_+UP_+ invertible on P_+h because both off-diagonal blocks have norm < 1); none cites a Fredholm or
  singular-value clause (grep "Fredholm": 0; "singular values" at Ne:922, 1060 are of V_U and R, computed there).
  (H3) of thm:implementation: grep "(H3)" and "\dot\omega" in paper_II: 0; uses are (H1) at Ne:1126 and (H2) at
  Ne:1140. eq:AU-sup kept (referenced at prelim l.170): fine. STANDS.
- S4 APPLIED. V_U := P_−UP_+ in thm:overlap (prelim l.474), Ne:910, 987–988 (V_{U,1}); V is the modular-frame unitary
  (prelim l.444 "𝔉V𝔇^(1)"), as in Paper I. My S4 was partly wrong: the antiunitary is Θ, not V (editor's note
  correct). Remaining, minor: sec_optimality.tex:443–506 uses V′, V_ψ, V(τ) for variances, local to one proof; no
  conflict in the same formula. STANDS.
- S5 APPLIED. ℓ_a, ℓ_b: 17 lines in sec_networks, 2 in intro, 1 in outlook; b now denotes only the operator
  P_−CP_+ (Ne:630, 671) and b_tot (Ne:815ff), plus b_cut (prelim l.118), all one family. STANDS.
- S11 APPLIED, true as stated. sec_prelim.tex:230–233: "The vacuum representation is a representation π of the CAR
  algebra on the antisymmetric Fock space H with vacuum vector Ω such that ⟨Ω,π(x)Ω⟩ = ω_{P_+}(x)". Paper I
  (paper_I/sec_prelim.tex:643–657, def:fermion) constructs π(a(f)) = b(P_−f)+b^*(P_+f) on Fock(Z) and proves
  ⟨Ω,π(·)Ω⟩ = ω_{P_+}: Paper I's π has exactly the stated properties, and the definition carries the citation
  [I-def:fermion]. The wording does not by itself fix π uniquely (no cyclicity stated), but the citation does; not
  writing "GNS" is the correct choice, since Paper I does not state cyclicity. STANDS.
- S2 APPLIED. lem:fer-D1 (prelim l.442) now precedes lem:fer-Gamma (l.455); l.460 "the operator of \cref{lem:fer-D1}"
  without "below". No other forward reference introduced (the moved block has no use in between). STANDS.
- S1 APPLIED (Ne:1154 "both in the half-line chart"; Ne:1163 "As 𝒰 is isometric, …"). S3 APPLIED (prelim l.417–418,
  "it exists by I-prop:fermion-stress(b)"). S6 APPLIED (abstract.tex:11–14). S7 kept by the orchestrator's decision;
  true after the commit. S8 APPLIED (sec_intro.tex:10–12, the pair ρ_ABC, ρ_A⊗ρ_BC; the sufficiency of the AB
  subalgebra for this pair is the equality case of monotonicity, since ρ_A⊗ρ_BC restricts to ρ_A⊗ρ_B on AB). S9
  answered (R6). S12 APPLIED (sec_outlook.tex:12 "c/(12π²)ζ² + o(ζ²)"). All STAND.
### R3. Seam, final
- Aux: `cmp paper_II/PartI.aux paper_I/build/main.aux` identical (R1, M1).
- Restatements: `RII/seam_diff.py` rerun against the final Paper I (`RII/seam_diff.out`; round-1 output kept as
  `RII/seam_diff_round1.out`; `diff` of the two read in full). Rows of the §5a table that changed:
| Paper II env | change since round 1 | verdict |
|---|---|---|
| thm:implementation | (H3) omitted (S10) | OK, unused |
| def:fermion | vacuum-representation wording (S11); Paper I's construction (Fock(Z), π(a(f))=b(P_−f)+b^*(P_+f)) omitted | OK, R2 |
| thm:index-zero | Fredholm-index and singular-value clauses omitted (S10) | OK, unused |
| lem:fermion-first-order | existence pointer now present, as a citation of I-prop:fermion-stress(b) | OK (S3 closed) |
| lem:fer-Gamma | "below" dropped (S2) | OK |
| lem:fer-D1 | 𝔉 (M7) | identical to Paper I |
| thm:overlap | V → V_U (S4) | OK, notation only |
| prop:ff-infimum | (2) now g_B(TΩ) = 4 dist(…)² = 2r/(3π²) "with g_B the Bures form of (F_r(I),Ω)", as Paper I; Paper I's justification pointer omitted | OK |
  Every other row: unchanged in both papers (line numbers shift by −3). No clause strengthened, no used hypothesis
  dropped.
- External references: 53 distinct `I-` labels in paper_II/*.tex; every one exists in paper_I/*.tex and none lies
  inside a proof environment (script loop over begin/end{proof} counts, run 2026-12-08). The five equation labels
  (I-eq:fer-fc, fer-kernel, fer-mu, fer-What, zeta) are display equations outside proofs and give what is used.
  I-lem:moebius-ff is still cited at sec_outlook.tex:45 and restated at sec_prelim.tex:337 for its own content (the
  Möbius invariance of Φ), which its statement gives; µ_ch is now taken from I-lem:moebius-chart only (R1, M2).
  eq:fer-voc is not used by Paper II (grep 0), so its extension to all real s does not affect Paper II. STANDS.
### R4. Disclosure (M6, S7)
`diff` of the sections "Provenance and AI use" (paper_I/main.tex vs paper_II/main.tex) and of the `\thanks` blocks:
the footnotes are identical. The provenance texts differ only in (i) \cref{ss:out-numerics} → \cref{rem:theta-numerics,
rem:numerics} (both are Paper II labels, correct); (ii) "companion" → "companion \cite{PartI}"; (iii) the Ahlfors/Kato
clause omitted (Paper II cites neither: bibitems AU, BJL, FHSW, FR, JP, JRSWW, LX, PartI, Sion, Teschl, VWZ);
(iv) the last sentence extended: "each is a measurement by a single stated method, given with its uncertainty where one
was estimated and with its caveats, not a proof, and none of them enters a statement".
Sentence by sentence against the record:
- "Authors and referees were separate instances of Claude Opus, and no referee examined a text it had written": the
  paper's authors (W1–W7, E1, F1, F2, EI, EII) and referees (R1–R7, RI, RII) are Opus per STATUS.md and SPLIT_BRIEF.md
  l.9; identical to Paper I. OK.
- "the repairs were re-examined by a further referee instance, separate from the authors and from the referees of the
  first round": DELIVERY_REPORT.md l.14–16 and STATUS.md (R6 "re-review of repaired mathematics", two passes) support
  it. DELIVERY_REPORT.md l.63 lists round-1-only items (thm:km, thm:UH, Steps 3–4 of thm:two-corner-uniform); the
  sentence speaks of repairs, so it remains true only if these were not repaired after round 1 (not verified by me; it
  is the same sentence in Paper I, RI's remit). The old Paper II sentence ("often re-checked by the referee instance that
  had raised the objection") is gone: the two papers now agree.
- "The division … also by agents; the new statements and the edits of this division were examined by a further referee
  instance": true (RI, RII). For this repair round it becomes true with this re-review; note that the re-review is by
  the same instance (RII) that raised the items, which the sentence does not deny.
- "page images … not redistributed" removed: agrees with Paper I.
- Numerical sentence (iv): true. 0.0143 has no uncertainty (sec_optimality.tex:858–859 says so), 0.384 has ±0.003
  with its fit-law caveat, 0.300 is labelled taper-dependent; "none enters a statement" matches sec_optimality.tex:851
  and rem:numerics. "single stated method": rem:theta-numerics says "a single method" for 0.384 and "a single
  computation" for 0.0143. OK.
- S7 "kept in the project repository": still true only after the orchestrator commits (`paper_II/`,
  `rigor/council/paper_2026-12-07/` untracked at session start). NEEDS ORCHESTRATOR, not a manuscript defect.
No contradiction between the two papers. M6 closed. STANDS.
### R5. Shared notation
- Macros: `diff paper_I/macros.tex paper_II/macros.tex`: Paper I defines 52, Paper II 56; the 45 shared definitions
  are textually identical (diff shows only additions/removals). Paper I only: \Klein, \Sone, \relent, \CMI, \gKM,
  \dtwo, \ind; Paper II only: \betaI, \Schw, \gnet, \gQ, \Phinet, \Phiopt, \Ker(=Λ), \Cqf, \Nvis, \Ext, \thfr. None of
  the Paper II-only symbols is used in Paper I with another meaning (grep of paper_I/*.tex: g_Q, β_I, γ_net, N_vis,
  Ext, θ_fr, ℓ_a, V_U: 0 occurrences).
- 𝔉: one meaning (the Fourier transform in the modular frame) in both papers (paper_I/sec_fermion.tex:688,
  paper_II/sec_prelim.tex:438); `\mathsf F` 0 in both; NOTATION.md l.140 records the rename. 𝔐 (Paper II only) is
  related by 𝔐V_ℓBC = 𝔉V (sec_networks.tex:426; NOTATION.md l.128). OK.
- b_cut: the same cutoff in both (paper_I/sec_fermion.tex:304–306 = paper_II/sec_prelim.tex:118–120). OK.
- Remaining, minor (SHOULD, not MUST):
  - V: Paper I's thm:overlap writes V := P_−UP_+, Paper II's restatement writes V_U. Paper I also uses V for the
    modular-frame unitary, so the clash is inside Paper I (not this seat's remit). Paper II is consistent inside
    itself. A reader comparing the restatement with Paper I sees a rename in a quoted statement: acceptable, since the
    restatement is marked as a citation.
  - Λ: Paper I uses Λ_K for a lift in PSL(2,R)~ (paper_I/sec_prelim.tex:1282–1284, inside a proof, subscripted); Paper
    II uses Λ for the corner kernel. Distinct by subscript and context. Acceptable.
  - b: Paper I uses b, b^* for the Fock operators on Fock(Z) (def:fermion, paper_I/sec_prelim.tex:644–646) and b for
    P_−𝔊P_+ (paper_I/sec_fermion.tex:975). Paper II uses only the latter and omits the Fock construction. No clash
    is introduced by Paper II.
No symbol takes two meanings across the papers in a way that changes a statement. STANDS.
### R6. Build
`cd paper_II/build_RII/final && TEXINPUTS=.:../..: pdflatex -interaction=nonstopmode -recorder ../../main.tex` ×3,
fresh directory (no aux), using the shipped `paper_II/PartI.aux` (main.fls: `INPUT ../../PartI.aux`; identical to
paper_I/build/main.aux, R1):
- `^!` lines: 0; `(Reference|Citation).*undefined`: 0; multiply defined: 0; 55 pages (678788 bytes, the same size as
  the editor's build/main.pdf; `cmp paper_II/build/main.pdf paper_II/main.pdf`: identical, so the shipped PDF is the
  current build).
- Overfull hboxes: 4.73pt (paragraph at lines 915–924), 3.20pt (707–724), 1.06pt (598–601); all below the 5pt limit of
  SPLIT_BRIEF.md l.58. The editor's log entry (EII_notes Q5: "largest overfull hbox 3.20pt; the 4.73pt box of RII's
  build does not occur in this build") is wrong: `paper_II/build/main.log` itself contains the same 4.73pt box. A
  log error, not a manuscript defect; S9 remains open as a correction of EII_notes only (SHOULD).
- LaTeX comments: grep for unescaped `%` in paper_II/*.tex: 0. `\emergencystretch` (main.tex, 1 occurrence): layout
  only, harmless.
STANDS.

### R7. Summary of the re-review
MUST FIX remaining: 0 (M1–M9 applied and checked; M2's derivation verified against I-lem:moebius-chart and my numerical
check). SHOULD (open, none blocking): S7 (repository sentence true after the commit: orchestrator), S9 (EII_notes Q5
overfull figure wrong: 4.73pt, not 3.20pt), NOTATION.md is consistent already (l.140). Minor notes in R5 (V vs V_U in
the restated thm:overlap; Λ_K vs Λ; b in Paper I) need no change.
Not checked in this round: Paper I's proof of lem:moebius-chart (re-reviewed by RI); whether the round-1-only items of
DELIVERY_REPORT.md l.63 were repaired (bears on the shared provenance sentence; RI/orchestrator); numerical jobs.
