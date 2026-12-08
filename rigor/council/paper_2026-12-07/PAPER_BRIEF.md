# Paper council of 2026-12-07 — common brief

Goal: one self-contained, publication-ready manuscript on the main results of project `cft_cmi`, merged from
paper 1 (`paper1/`), paper 2 (`paper2/`), the rigor documents (`rigor/*.tex`) and the knowledge base.
Workspace root `/Users/alex/Documents/claude-team`; project root `/Users/alex/Documents/claude-team/cft_cmi` (PR below).
`kb` = `/Users/alex/Documents/claude-team/kb/bin/kb`, always with `-p cft_cmi`. Use absolute paths everywhere.
`AGENTS.md` at the workspace root binds you. The user's manuscript guideline is `PR/rigor/council/paper_2026-12-07/USER_GUIDELINE.md`:
read it in full; it has precedence over AGENTS.md and over this brief. All agents of this council run on Opus.

## 1. Seats
| Seat | Role | KB_ACTOR | Phase | Output (the only paths you may create or edit) |
|---|---|---|---|---|
| P0 | track agent, architect | P0 | 0 | `paper_main/PLAN.md`, `paper_main/macros.tex`, `paper_main/main.tex`, `paper_main/refs.tex`, `paper_main/drv_W1.tex` … `drv_W6.tex`, stub `paper_main/sec_*.tex` |
| W1 | track agent, author | W1 | 1 | `paper_main/sec_prelim.tex` |
| W2 | track agent, author | W2 | 1 | `paper_main/sec_fermion.tex` (Petz map as compression; Theorem A; bounds on Phi) |
| W3 | track agent, author | W3 | 1 | `paper_main/sec_universality.tex` (Theorem B, implementers, Moebius reduction) |
| W4 | track agent, author | W4 | 1 | `paper_main/sec_networks.tex` (corner calculus, kernel, network law) |
| W5 | track agent, author | W5 | 1 | `paper_main/sec_optimality.tex`, `paper_main/sec_outlook.tex` (optimality; Kubo-Mori; conjectures; numerical evidence) |
| W6 | track agent, author | W6 | 2 | `paper_main/sec_intro.tex`, the abstract block of `paper_main/main.tex` |
| R1–R4 | referees | REF-PM-1 … REF-PM-4 | 3 | `rigor/council/paper_2026-12-07/R<k>_report.md`, scripts and outputs in `rigor/council/paper_2026-12-07/R<k>/` |
Every seat also owns `rigor/council/paper_2026-12-07/<seat>_notes.md` (gaps, editorial decisions, verification limits:
everything that must NOT enter the manuscript) and a private build directory `paper_main/build_<seat>/`.
Status file (orchestrator only): `rigor/council/paper_2026-12-07/STATUS.md`. P0's `PLAN.md` is binding for W1–W6 once written.

## 2. Scope fixed by the orchestrator (the main results)
Include as theorems only results whose card is `proved` or `refereed` and whose proof you have re-verified:
(a) zero-collar Petz map of the free fermion as a geometric compression (`petz-zero-collar-channel`);
(b) Theorem A (`thm-a-quadratic-law`) with the bounds on Phi (`rrr-bound-small-zeta`, `rate-of-remainder`,
    `phi-unconditional-linear-bound`, `phi-monotone-in-zeta`, `group-index-zero-large-s`);
(c) Theorem B (`thm-b-universality`, `implementer-hypotheses`), `moebius-reduction-general-nets`, `const-gb-general-nets`;
(d) networks: `corner-calculus`, `corner-kernel-closed-form`, `network-law-free-fermion`, `network-law-c-linear`,
    `network-upper-uniform-two-corners`, `vacuum-rigidity-exact-recovery`;
(e) optimality: `petz-not-optimal`, `two-chirality-law`, `uhlmann-upper-half-proved`, `all-channel-equals-quasi-free`,
    `all-channels-symbol-feasible`, and the proved upper bound of `compression-not-optimal-exact-fidelity`
    (its strictness theta_fr > 0 is numerical: state it as such);
(f) `km-exact-identity`; s2 = c/12 (`conj-s2`) only as a conjecture.
Conjectures and numerical evidence appear only in clearly marked form (Conjecture environments, a short numerical
section), each with its range. P0 may drop an item for coherence or length (target 40–55 pages) and records why in
`P0_notes.md`; nobody adds a result that has no card. Overview of statuses: `rigor/council/status_2026-12-07/OVERVIEW.md`
and `A1_audit.md` (note the out-of-date cross-references it lists).

## 3. Sources
- Cards: `kb -p cft_cmi summary`, `kb -p cft_cmi show <id>` for every card you use (Statement, evidence locators, Notes).
- Proof sources named by the cards' evidence tokens (`doc:PATH#LOC`): `rigor/*.tex`, the Notes at PR top level, `paper1/*.tex`, `paper2/*.tex`.
- Literature: only from the PDFs in `refs/` (index: `refs/REFERENCES.md`); a missing source is fetched with
  `refs/getref.sh <arxiv-id|URL> <Short>` and listed under NEEDS ORCHESTRATOR. A citation's content, theorem number and
  bibliographic data never come from memory. A source you could not open is NOT OBTAINED: the manuscript then does not use it.
- UNREFEREED working results: none. Every preliminary note, paper draft and rigor document is to be treated as possibly
  incomplete or wrong (guideline, Role); a card's status tells you what a referee accepted, not that you may skip the check.

## 4. Deliverable and success criteria
- Authors: your section file(s) as LaTeX that compiles inside your driver `paper_main/drv_<seat>.tex` with no line matching
  `^!` in the log (undefined cross-references to OTHER sections are allowed in phase 1; use the labels fixed in `PLAN.md`).
- Every theorem, lemma and proposition: explicit hypotheses, a complete proof in journal prose (guideline 2.3–2.4), or a
  precise citation (paper, theorem/equation number, page) read from the PDF with its hypotheses checked in the text.
- You re-verify each proof step yourself before writing it. A step you cannot verify is NOT written as proved: weaken the
  statement to what you verified, or leave the result out, and record the gap with locator in `<seat>_notes.md`.
- Never strengthen a statement beyond its card. Keep quantifiers, ranges, models and the direction of every bound.
- Clean manuscript (guideline 6): no draft markers, no TODO, no LaTeX comments carrying history, no reference to notes,
  phases, cards, referees, agents, "corrected", "previously". No internal documents in the bibliography.
- Notation and macros: only those of `paper_main/macros.tex` and the notation table of `PLAN.md`. A symbol you need
  and do not find there goes to `<seat>_notes.md` as a request, with a local `\providecommand` in your section until P0's table is amended by the orchestrator.

## 5. Conventions
`amsart`; theorem environments, labels (`thm:`, `lem:`, `prop:`, `cor:`, `def:`, `rem:`, `eq:`, `sec:`), `\cref`;
self-contained `thebibliography` in `refs.tex`. Signs, normalisations and cross-ratio variables: card `cross-ratio-conventions`
and `kb -p cft_cmi q --text convention`; `PLAN.md` fixes ONE convention for the manuscript and writes out each conversion used.

## 6. Rules restated from AGENTS.md (binding)
- No `git`, `./pgit`, `kb sync`; no spawning agents. No KB writes of any kind in this council (authors and referees):
  a contradiction with a `proved`/`refereed` card goes under NEEDS ORCHESTRATOR with the evidence.
- Create or edit only the paths in your row of §1. Delete only files you created. Never touch `refs/` except through
  `getref.sh`, never `rigor/shots/`, `kb/`, `.git*`, `paper1/`, `paper2/`, `rigor/*.tex`.
- File first: your output file exists as a skeleton (all headings/labels, `PENDING` markers) within your first 3 tool calls.
  Then one lemma, proof or subsection per tool call, at most 100 lines and 6,000 characters per call; compile after every
  append: `cd PR/paper_main && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_<seat> drv_<seat>.tex`.
  Remove every `PENDING` marker before you finish.
- Every response before the final message ends in a tool call; reason only as far as the next tool call. Chat while working: at most 5 lines.
- Forbidden as arguments: "clearly", "obviously", "it is easy to see", "by a standard argument", "well known",
  "it can be shown", "straightforward", "follows immediately".
- Numerics: authors run none and quote numbers only from cards, with range and uncertainty. Referees may rerun scripts
  with output redirected into their own directory. Interpreter: `python3` (rebuild a venv per AGENTS.md §5 if needed);
  a job over 2 minutes runs under `nohup … & disown`. macOS has no `timeout` binary.
- After a context compaction: re-read this brief, `PLAN.md` and your notes file before anything else.

## 7. Stop conditions and final message
Stop and report if: a proof in scope has a gap you cannot close and the result is a headline item of §2; a cited source
is not obtainable and the argument depends on it; `PLAN.md` contradicts a card. Otherwise weaken, record, continue.
Final message: at most 350 words, headings FILES (path, line count, page count of your driver PDF, log check), KB (none
expected; both counts of `kb -p cft_cmi lint`), FINDINGS (`[BREAK|GAP|MINOR] file:locator — one sentence`), NUMBERS,
NOT DONE, NEEDS ORCHESTRATOR.

## 8. Referee seats (phase 3) — additional brief
Stance: adversarial; the burden of proof is on the manuscript. Verdict per theorem: STANDS, STANDS WITH REPAIR (give the
repair), FAILS (give the step and the counter-argument). You never edit the manuscript. The checklist, the sections under
review and the scripts to rerun are given in your spawn message.
