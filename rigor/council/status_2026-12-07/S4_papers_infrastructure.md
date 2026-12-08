# S4 status digest: areas papers, infrastructure (2026-12-07)

## Executive summary
Areas papers and infrastructure hold no research theorem; their cards are `active`, `done`, `verified` or `superseded` (kb summary: 7 papers cards, 15 infrastructure cards).
Paper 1 (`paper1-status` [active]) and paper 2 (`paper2-status` [active]) are refereed drafts with pending edits: internal bibitems to replace, optimality passages to re-referee.
Cards say 30 pp and 26 pp; the committed logs say 29 pp and 25 pp, both with 0 lines matching the two grep patterns (see Weak links).
The public/private split, CI, docs and site cards are in place (`repo-split-public-private` [active], `ci-green` [done]); no item gates publication per the card.
`kb deps --check`: 0 errors, 8 dependency warnings, 14 locator warnings (22 in all, as the brief says).

## Established
Status words here are `done`/`verified`/`active` (no proved or refereed cards in these two areas).
- `paper1-status` [active]: Paper 1 (free fermion) refereed (23 edits + 3 orchestrator edits applied), card says 30 pp; the 13 wording edits of rigor/referee_paper1.md applied since 2026-11-19; review passed 2026-11-27.
- `paper2-status` [active]: Paper 2 (universality), card says 26 pp, refereed (26 edits Sept; P1-P8, P10 of rigor/referee_paper2.md applied 2026-11-19); Theorem B stated without assuming (H1)-(H3), proof cites thm:impl; Kubo-Mori section kept as conjecture plus bracket.
- `notes-errata` [done]: about 140 errata applied to Notes 1-7 and logged (rigor/errata_log.md; findings ledger rigor/findings.pdf, 230 entries).
- `ci-green` [done]: CI passed for the first time after 24 failing runs since 2026-09-21; review passed 2026-09-23.
- `docs-pages-rendering` [done]: generated docs rendered to HTML for Pages, Markdown still the source.
- `screenshot-tooling-lessons` [verified]: no `timeout` binary on this Mac; working directory drifts between shell calls.
- `repo-split-public-private` [active]: two repositories over one work tree (.git public, .git-private via ./pgit); publication done 2026-09-22 (decision D1); review passed 2026-11-27.
- `presentation-decks` [active]: two Claude artifacts (deck 1: 17 slides; deck 2: WebGL page, 47 pictures); sources under presentation/ in the private repo; published files matched sources by sha256 on 2026-11-27; review passed 2026-11-27.
- `rigor-pipeline` [active], `numerics-stack` [active], `infrastructure` [active] (area), `generated-docs` [active], `readme-and-figures` [active], `interactive-site` [active] and `interactive-site-modules-3-4-5`, `interactive-site-modules-7-10` [active], `plan-page` [active], `public-site-plan` [active]: tooling in place, each with a passed review per its card.
- `open-problems-plan-note8` [active]: plan O1-O11; O1, O5, O6 done, O2 conjectural, O4 tail bound proved in shape only (card text).

## Numerical only
none: no numerical or heuristic card in these two areas. The numbers inside `paper1-status` [active] (theta = 0.384 +- 0.003, two independent discretisations agreeing to 3e-4; theta ~ 0.30 taper-suppressed, no proved direction; "not a bound") are quoted from the optimality cards, not S4 results.

## Refuted or corrected
- `note3-collar-removal-programme` [superseded]: Note 3 programme (remove the collar), replaced by the plan of Note 8 (`open-problems-plan-note8` [active]).
- `strategy-note-6` [superseded]: Note 6 four-step universality programme, replaced by the Note 8 plan.
- `notes-errata` [done]: substantive corrections: fidelity formula (Wigner-Yanase), 'ten times Phi' -> pi^2, log^-2 rate withdrawn, old lattice exponents withdrawn, inverted factor in Theorem B fixed.
- `paper1-status` [active]: repair round of 2026-11-19 took paper 1 from 29 to 30 pp (R4_patch.json, ORCH_patch_3.json); `paper2-status` [active]: 25 to 26 pp.
- `plan-page` [active]: published address rotated 2026-09-23 after a leak; `readme-and-figures` [active]: README.md:98-100 and the F2 legend corrected 2026-09-24 (upper bracket end is not a certified bound).

## Open and conjectural
No `open`/`conjectural` claim card in these areas. Pending edits and decisions as the cards record them (field `next`, verbatim or shortened):
- `paper1-status` [active]: replace internal bibitems marked '[internal document]' (Note1..7, RigorQL/UB/KI/SV/CN5/CN5N, RigorS8/All/S10/E1/E2) by citable references before submission; re-referee the rewritten optimality passages.
- `paper2-status` [active]: keep s2 = c/12 as a conjecture with the bracket; replace internal citations before submission; sec_intro.tex:21 standing-hypotheses wording.
- `notes-errata` [done]: Note 5 Cor. 5.1 and S8 Q3 still need the wording 'optimal within the rotated family' (Statement text; no `next` field).
- `public-site-plan` [active]: repair the plan's module-9 bracket wording as P4b asked; close D6 (the --line contrast) in the shared layer.
- `interactive-site` [active]: THIRD-PARTY.md should record the vendored KaTeX (MIT, docs/lib/katex/LICENSE).
- `ci-green` [done]: bump the five actions affected by the Node 20 deprecation warning (checkout@v4, setup-python@v5, configure-pages@v5, upload-pages-artifact@v3, deploy-pages@v4).
- `repo-split-public-private` [active]: before the knowledge-base repository is ever made public, re-measure the discarded cft-cmi hashes it carries (five files strict rule, ten counting every invalidated hash).
- User decisions pending on a card: none found as such; the title of paper 2 was kept by the user 2026-11-19 (`paper2-status`).

## Weak links and risks
- Page counts: `paper1-status` [active] says 30 pp and `paper2-status` [active] says 26 pp (both 'paper*/main.log, 2026-11-19'); the files paper1/main.log and paper2/main.log (mtime 24 Sep) read 29 and 25 pages. The card wins per the brief; the logs predate the repair round, so the cards' counts are not reproducible from the committed logs. No compile was run here.
- Log patterns: `^!` and `(Reference|Citation).*undefined`: 0 matches in each log (of the stale logs).
- Paper 1 states the tail constants 0.173, 0.88 rest on uncertified numerical inputs and theta_fr ~ 0.384 +- 0.003 is 'not a bound' (`paper1-status` [active]); `open-problems-plan-note8` [active]: D-hat quadrature and box cutoff uncertified.
- Both papers cite internal documents as bibitems (`paper1-status`, `paper2-status`): not submittable as they stand.
- `kb deps --check`, 8 dependency warnings: 3 on `kkt-noise-criterion-numerics`, 5 on `tangent-sdp-noise-directions`: each uses `kkt-noise-sign-criterion` or `tangent-problem-exact-parametrisation`, which assume `tangent-h1-gq-differentiability`, `tangent-h2-minimiser-localisation` or `tangent-h3-cone-hypothesis` [all conjectural], without the citing card assuming or depending on them (one more: `sequential-recovery-angle-form-under-u` assumes `hypothesis-u-natural-cone-fidelity` [refuted], 'vacuous as stated'; counted among the 8). Not in S4's areas.
- 14 locator warnings: all of kind 'doc: token points at the whole file, name a label', on `compression-not-optimal-exact-fidelity`, `conj-s2`, `cross-ratio-conventions` (2), `fidelity-formula-correction`, `km-gauge-lemma-refuted`, `note3-collar-removal-programme` (2), `notes-errata`, `open-problems-plan-note8`, `paper1-status`, `paper2-status`, `rigor-pipeline`, `strategy-note-6`. Eight of them (paper1-status, paper2-status, notes-errata, open-problems-plan-note8, note3-collar-removal-programme x2, strategy-note-6, rigor-pipeline) lie in S4 areas. Cosmetic: locators, no status impact.
- Exposure: public-history residue of an old plan-page address closed by rotation (`plan-page`); `repo-split-public-private`: KB repo hash re-measure outstanding.

## Suggested priorities
1. `paper1-status`: replace the '[internal document]' bibitems by citable references; then re-referee the rewritten optimality passages.
2. `paper2-status`: replace internal citations; fix sec_intro.tex:21 wording.
3. `notes-errata`: add 'optimal within the rotated family' wording to Note 5 Cor. 5.1 and S8 Q3.
4. `ci-green`: bump the five GitHub actions before the Node 20 warning becomes an error.
5. `public-site-plan`: repair module-9 bracket wording; close D6.
