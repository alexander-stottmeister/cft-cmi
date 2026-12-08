# Referee brief, phase 3 (binding for R1–R5; read after PAPER_BRIEF.md, USER_GUIDELINE.md, ORCH_DECISIONS.md)

Object: the manuscript `/Users/alex/Documents/claude-team/cft_cmi/paper_main/` (main.tex; build with
`cd …/paper_main && mkdir -p build_R<k> && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build_R<k> main.tex`, twice).
You referee the section named in your spawn message; you read the other sections as far as your section cites them.
Stance: adversarial. The burden of proof is on the manuscript. The knowledge-base cards and the rigor documents are NOT
evidence that a proof in the manuscript is right: the authors rewrote the proofs, repaired source errors, and an integrator
changed interfaces afterwards (log: `E1_notes.md`). Authors' own doubts: `W*_notes.md` in the council directory.

Checklist (number your findings by these items):
1. Every labelled definition, lemma, proposition, theorem, corollary, conjecture and remark of your section, in order:
   verdict STANDS / STANDS WITH REPAIR (give the repair as replacement text) / FAILS (give the step and the counter-argument
   or counterexample). For each proof check: every hypothesis of every cited result (internal label or literature) one by
   one; quantifiers and their order; uniformity of constants; every interchange of limit, sum, integral, derivative, trace
   (which theorem licenses it, which object satisfies its hypotheses); operator domains, cores, closability, self-adjointness;
   topologies of convergence; trace-class / Hilbert–Schmidt claims; Fredholm index claims; signs and orientation conventions.
2. Direction ledger: for every inequality and every comparison ("optimal", "bound", "at most", "at least", "worse", "better")
   name the quantity (exact, or second-order functional), the model, and the direction; check that the proof gives that
   direction for that quantity. A ratio of one-sided bounds is not a bound on the ratio.
3. Strength: is any statement stronger than its proof (dropped hypothesis, wider range, unconditional wording of a
   conditional result, numerical input inside a theorem)? Is any hypothesis unused (say so; do not treat as an error)?
4. Circularity: list for each theorem of your section the labels it depends on, transitively across sections; report any cycle.
5. Literature: for every citation with a locator in your section, open the PDF in `refs/` and check that the cited theorem
   exists at that locator, says what the text claims, and that its hypotheses are verified in the text. Report every mismatch.
   A citation to a source not in `refs/` must carry no theorem number.
6. Numbers: recompute independently (your own script, mpmath or python-flint, in `rigor/council/paper_2026-12-07/R<k>/`,
   saved output next to it) every explicit constant, closed form and numerical value that appears in a theorem, proposition,
   lemma or corollary of your section (for example 1/(12 pi^2), 2c/(3 pi^2), pi sqrt 3, pi sqrt 6, kernel identities, integral
   evaluations), at 30 digits where it is a closed form; fix the tolerance in the script before the run. Numbers quoted in
   remarks as numerical evidence: check them digit by digit against the card they come from (`kb -p cft_cmi show <id>`), with
   range and uncertainty; do not rerun long jobs.
7. Guideline conformity for your section: notation collisions (guideline 3), revision leakage or defensive phrasing
   (guideline 6), filler in place of argument (guideline 2.3), undefined symbols, results stated before what they use.
8. Economy: list results or proofs that reprove an established theorem which could be cited instead, redundant intermediate
   lemmas, and passages that could be cut without loss (with an estimate of pages saved). Do not count this against the
   verdicts.

Rules: you never edit the manuscript, the notes of others, or any script you review. You write only
`rigor/council/paper_2026-12-07/R<k>_report.md` and files in `rigor/council/paper_2026-12-07/R<k>/` and `paper_main/build_R<k>/`.
No KB writes in this council (no `kb verdict`, no `kb note`): a contradiction with a `proved`/`refereed` card is reported in
your final message under its card id. No git, no spawning agents. File first: create your report as a skeleton (one heading
per checklist item, a table row per labelled statement with verdict PENDING) within your first 3 tool calls after the reading;
then at most 100 lines / 6,000 characters per tool call; every response before the final message ends in a tool call; reason
only as far as the next tool call (one statement per step). Python: `python3`; if mpmath/flint are missing build a venv in the
scratchpad per AGENTS.md §5; no job over 2 minutes in the foreground; macOS has no `timeout` binary; absolute paths.
Report format: (A) verdict table: label | verdict | one-line reason with line number; (B) findings, failures first:
`[FAILS|REPAIR|GAP|MINOR] file:line — label — the objected sentence quoted — the counter-argument — the repair`;
(C) checklist items 2–8; (D) what you did not check and why.
Final message: at most 450 words; one line per statement that does not simply STAND, failures first, each with reason and
locator; then counts (statements checked / STANDS / REPAIR / FAILS), numbers recomputed, citations checked.
