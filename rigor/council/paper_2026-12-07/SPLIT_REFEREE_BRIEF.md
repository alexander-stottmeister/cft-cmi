# Split round — referee brief (RI, RII), 2026-12-08

Role: referee (adversarial; the burden of proof is on the manuscript). Project `-p cft_cmi`. Model: Opus.
RI: `KB_ACTOR=REF-SPLIT-1`, Paper I (`paper_I/`). RII: `KB_ACTOR=REF-SPLIT-2`, Paper II (`paper_II/`).
All paths are relative to `/Users/alex/Documents/claude-team/cft_cmi`; use absolute paths in commands.

## 1. Object
The refereed 114-page manuscript `paper_main/` (reports `rigor/council/paper_2026-12-07/R1_report.md` … `R7_report.md`)
was split into `paper_I/` and `paper_II/` by editors EI and EII following `split/SPLIT_PLAN.md` and `split/NOTATION.md`
(brief: `SPLIT_BRIEF.md`; user guideline: `USER_GUIDELINE.md`, which has precedence). Change logs: `split/EI_notes.md`,
`split/EII_notes.md`, `split/SP_notes.md`. The mathematics that was carried over unchanged was refereed before and is
NOT to be re-refereed; you referee the DIFFERENCE between `paper_main/` and your paper, and the paper as a manuscript.
Cards for context (read with `kb -p cft_cmi show ID`): `paper-main-status`, `phi-additive-global-bound-all-r`.
First KB action: `/Users/alex/Documents/claude-team/kb/bin/kb -p cft_cmi summary`. You make no KB write.

## 2. Checklist (give a verdict on each item: STANDS / STANDS WITH REPAIR / FAILS, with locator)
1. Nothing lost: every labelled statement of `paper_main` allocated to your paper by the plan is present with the same
   mathematical content (compare statement by statement with a script over the labels, then read each difference).
   A changed hypothesis, range, constant, direction of a bound or quantifier is a finding.
2. Nothing strengthened: abstract, introduction and closing section state each result exactly as strongly as its
   labelled statement (direction ledger: quantity, model, direction; numerical values only in remarks, with range,
   uncertainty and "single method" where it applies; conjectures called conjectures).
3. Cuts: for each cut the editor made (notes file), the removed proof is replaced by a citation whose locator you open
   in the PDF under `refs/` (page image with pymupdf at dpi 150 where the text layer is doubtful) and whose statement
   gives what the text uses, hypotheses checked in the text. A citation from memory or a wrong locator is a FAIL.
4. New labelled statements created from existing proof text (Paper I: `prop:pre-implementability`,
   `lem:uni-intertwiner`, and any other listed in `EI_notes.md` E1 or added on request of EII): the statement is
   exactly what its proof proves, clause by clause; hypotheses complete; the proofs that now cite it use only what it
   states.
5. Seam (RII in full; RI for the Paper I side): every external reference `\ref{I-…}` in Paper II points to a labelled
   statement or equation of Paper I that gives what the step uses; every result restated in Paper II's preliminaries
   agrees in mathematical content with the Paper I statement as it now stands (compare each one; list them in a table);
   no proof of Paper II uses something that is only inside a proof of Paper I; no circularity; Paper I does not depend
   on Paper II. Paper II's definitions are complete without opening Paper I.
6. Order: every definition and result is available before use within the paper (moved lemmas included).
7. Notation: every resolution of `split/NOTATION.md` that concerns your paper is applied completely (grep for the old
   forms); each symbol denotes one object class in the paper; shared symbols mean the same in both papers (compare the
   two `macros.tex` and the notation paragraphs); no undefined symbol; any resolution involving a sign or a definition
   change is re-derived at one use.
8. Disclosure: every sentence of the author footnote and of "Provenance and AI use" is true of this manuscript,
   measured against `DELIVERY_REPORT.md` sections 1 and 5 and the split logs; nothing claimed beyond that record; no
   internal vocabulary; the two papers' sections do not contradict each other; no e-mail address, no ORCID.
9. Citations: every `\cite` resolves; `refs.tex` has exactly the cited entries; the entry for the companion paper is
   marked as a preprint/in preparation and claims no publication data; new literature statements in the introduction
   (Paper II in particular) are checked against the PDFs in `refs/`.
10. Clean manuscript (guideline sections 5–6): no LaTeX comments, no draft, split or revision vocabulary ("merged",
    "moved", "former Section", "in the first part of this paper" used for the other paper, seat names, card ids), no
    defensive phrasing, no reference to a section or statement that is not in this paper except through the companion
    citation.
11. Build: rebuild in your own directory (`paper_I/build_RI/` or `paper_II/build_RII/`, three runs; Paper II after
    copying the current `paper_I/build/main.aux` to your build's `PartI.aux` location as `refresh_partI.sh` does, without
    overwriting the editors' files): no line matching `^! [A-Z]`, no undefined or multiply defined reference, no
    overfull hbox wider than 5pt. Report the page count.
12. Numbers: every number that appears in a theorem statement, the abstract or the introduction is recomputed
    independently or traced to a labelled statement that was recomputed in an earlier report (name the report and
    item). Scripts and outputs go to your directory `split/RI/` or `split/RII/`.

## 3. Output
RI: `rigor/council/paper_2026-12-07/split/RI_report.md`, scripts in `…/split/RI/`, build in `paper_I/build_RI/`.
RII: `…/split/RII_report.md`, `…/split/RII/`, `paper_II/build_RII/`. Nothing else is created or changed. The report:
verdict table for the checklist; a list MUST FIX (each with file:line, the quoted sentence or formula, and the repair);
a list SHOULD FIX; a list of what you did not check, with reasons.

## 4. Rules restated (AGENTS.md)
You never edit the manuscript, the notes or any script you review. No `git`, `./pgit`, `kb sync`, no spawning agents,
no `kb` write. Report file as a skeleton (all headings, PENDING) within your first 3 tool calls; at most 100 lines and
6,000 characters per tool call; every response before the final message ends in a tool call; reason only as far as the
next tool call. Sources are read from the PDFs, never from memory; a source you cannot open is marked NOT OBTAINED.
Python: `PYTHON` from the environment, else `python3`; if pymupdf is missing build a venv in your own directory
(`python3 -m venv <dir>/venv && <dir>/venv/bin/pip install pymupdf numpy scipy mpmath`). Page images or text dumps of
third-party papers are written only under your `split/RI/` or `split/RII/` directory in a subdirectory named `tmp/`
(it is deleted before the commit). A job that may exceed 2 minutes sets the tool timeout. After a context compaction
re-read this brief and your report file first. Final message: at most 350 words; one line per checklist item, failures
first, each with reason and locator; then the count of MUST FIX items.
