# Split round (2026-12-08) — common brief

The user decided (conversation of 2026-12-08): (1) split the merged manuscript `paper_main/` into two papers and make the
cuts recommended in `R7_report.md` section 9; (2) restore the author footnote and the "Provenance and AI use" section of
`paper1/main.tex`; (3) incomplete bibliography entries: leave as they are; (4) fix the remaining notation collisions,
taking the split into account. Read first: `PAPER_BRIEF.md` (its sections 3, 5, 6, 7 and the clean-manuscript and
process rules bind every seat of this round), `USER_GUIDELINE.md` (precedence), `R7_report.md` (sections 2 and 9),
`F2_notes.md` (tasks E and OPEN), `DELIVERY_REPORT.md`. All paths below are relative to the project root
`/Users/alex/Documents/claude-team/cft_cmi`; use absolute paths in commands. All seats run on Opus.

## 1. Target
- Paper I, directory `paper_I/`: "Recovery of the vacuum across adjacent intervals in chiral conformal field theory:
  a universal quadratic law". Content: Sections 1–4 of `paper_main`, the relative-entropy part 7.1 with `conj:s2`, and the
  numerical remarks that concern these results. Main theorems: Theorem A with the global bounds, Theorem B with the
  Moebius reduction.
- Paper II, directory `paper_II/`: working title "Networks of compressions and optimality of recovery in chiral conformal
  field theory" (SP may improve it). Content: Sections 5–6 of `paper_main`, `conj:2d`, `conj:vwz`, the numerical remarks
  that concern them. Paper II quotes Paper I for every definition-independent result it uses.
- Each paper is self-contained as a manuscript: `amsart`, own `main.tex`, `macros.tex`, `refs.tex`, `abstract.tex`,
  `sec_*.tex`, compiles in its own directory, own introduction and abstract, own bibliography (only cited entries).
- Cross-paper references: Paper II cites Paper I as a bibliography entry (key `PartI`, "Part I", same author, same year,
  "preprint") and refers to its numbered statements through the `xr` package:
  `\externaldocument[I-]{PartI}` with `paper_II/PartI.aux` a copy of `paper_I/build/main.aux` (refreshed by
  `paper_II/refresh_partI.sh`), written in the text as `\cite[Theorem~\ref{I-thm:A}]{PartI}`. No hard-coded numbers.
  Paper I mentions Paper II only in the introduction and outlook, as a bibliography entry (key `PartII`), without
  referring to numbered statements of it.
- Labels are never renamed. A statement that moves keeps its label.

## 2. Constraints on content
- No new result. No statement is strengthened. A proof may be removed only where R7 section 9 recommends it AND the
  statement is replaced by a precise citation whose locator and hypotheses are read from the PDF in `refs/` (never from
  memory; page images with pymupdf at dpi 150 where the text layer is doubtful) and are checked in the text. If no obtained
  source states the fact as used, the proof stays. Everything else keeps its mathematical content.
- The cuts of R7 section 9: standard Fock/CAR/quasi-free material of 2.5; fidelity facts of 2.3; Duhamel's formula proved
  once per paper; one Moebius reduction; the introduction's proof sketches; the listed duplicates; disclaimers.
- A lemma of Sections 2–3 that only Sections 5–6 use moves to Paper II (with its proof), if the move creates no forward
  dependence; a lemma both papers use stays in Paper I and is quoted in Paper II.
- Paper II's preliminaries restate, without proof and with exact references to Paper I, every definition and result it
  uses; a reader of Paper II must not need to open Paper I to understand a statement, only to read a proof.
- Notation: ONE notation table for both papers (`rigor/council/paper_2026-12-07/split/NOTATION.md`): every symbol denotes
  the same object in both papers; within each paper one symbol per object class (guideline section 3); the remaining
  collisions of `R7_report.md` section 2 and `F2_notes.md` task E are resolved, not listed.
- Author block and disclosure: the `\thanks` footnote and the section "Provenance and AI use" as in `paper1/main.tex`
  (l. 22 and l. 83–104), adapted so that every sentence is true of THESE manuscripts (what was refereed, by whom, what
  "proved" and "numerical" mean here, where reports are kept); the wording there was itself refereed (card
  `paper1-status`, Notes): do not make it claim more. No e-mail address, no ORCID.
- Bibliography data: unchanged; no completion from memory.

## 3. Seats and paths
| Seat | KB_ACTOR | Task | May create or edit |
|---|---|---|---|
| SP | SP | split plan, notation table, the two directory skeletons that compile | `rigor/council/paper_2026-12-07/split/SPLIT_PLAN.md`, `…/split/NOTATION.md`, `…/split/SP_notes.md`, `paper_I/**`, `paper_II/**` |
| EI | EI | Paper I: cuts, notation, introduction, abstract, disclosure | `paper_I/**`, `…/split/EI_notes.md` |
| EII | EII | Paper II: preliminaries with quotations of Paper I, notation, introduction, abstract, disclosure | `paper_II/**`, `…/split/EII_notes.md` |
| RI, RII | REF-SPLIT-1, REF-SPLIT-2 | referees of Paper I and Paper II | `…/split/RI_report.md`, `…/split/RII_report.md`, `…/split/RI/`, `…/split/RII/`, `paper_I/build_RI/`, `paper_II/build_RII/` |
`paper_main/` is read-only for every seat. Builds: `cd <paper dir> && mkdir -p build && pdflatex -interaction=nonstopmode
-halt-on-error -output-directory=build main.tex` (an error line matches `^! [A-Z]`); Paper II after
`sh refresh_partI.sh`. Success: three runs, no error line, no undefined or multiply defined reference, no overfull hbox
wider than 5pt, no LaTeX comment, no leakage (guideline section 6).

## 4. Rules restated
No `git`, `./pgit`, `kb sync`, no spawning agents, no KB writes. File first: your notes file exists as a skeleton within
your first 3 tool calls after the reading. At most 100 lines and 6,000 characters of new text per tool call (copying a
file with `cp` is not counted); compile after every edit. Every response before the final message ends in a tool call;
reason only as far as the next tool call. After a context compaction re-read this brief, your notes file and the plan.
Numerics: none are run by editors. Final message: at most 350 words under FILES (with page counts and log check), KB,
FINDINGS, NUMBERS, NOT DONE, NEEDS ORCHESTRATOR. Stop and report if a cut cannot be made without a gap, if the seam
requires a result to be proved twice, or if a move creates a circular dependence.
