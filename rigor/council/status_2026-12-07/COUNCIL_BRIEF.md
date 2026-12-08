# Status council of 2026-12-07 — common brief

Purpose: a high-level overview of the current status of project `cft_cmi` for the user.
This is a reporting task. Nothing is proved, computed or re-refereed here.
Workspace root: `/Users/alex/Documents/claude-team`. Project root: `/Users/alex/Documents/claude-team/cft_cmi`.
`kb` means `/Users/alex/Documents/claude-team/kb/bin/kb`. Always pass `-p cft_cmi`. Use absolute paths.
`AGENTS.md` at the workspace root binds you; the rules this task relies on are restated below.

## 1. Seats
| Seat | Role | KB_ACTOR | Model | Areas (kb `--area`) | Output file (the only file you may create) |
|---|---|---|---|---|---|
| S1 | track agent | S1 | sonnet | `foundations`, `theorem-a`, `universality`, `kubo-mori` | `rigor/council/status_2026-12-07/S1_core_theorems.md` |
| S2 | track agent | S2 | sonnet | `optimality` | `rigor/council/status_2026-12-07/S2_optimality.md` |
| S3 | track agent | S3 | sonnet | `lattice-thermal` | `rigor/council/status_2026-12-07/S3_lattice_thermal_networks.md` |
| S4 | track agent | S4 | sonnet | `papers`, `infrastructure` | `rigor/council/status_2026-12-07/S4_papers_infrastructure.md` |
| A1 | referee (adversarial audit of S1–S4) | REF-STATUS-1207 | opus | all | `rigor/council/status_2026-12-07/A1_audit.md` |

Status file (the orchestrator records agent ids there; you do not edit it): `rigor/council/status_2026-12-07/STATUS.md`.

## 2. Object (what to read)
- First KB action: `kb -p cft_cmi summary`, then `kb -p cft_cmi q --area <area>` for each of your areas,
  then `kb -p cft_cmi show <id>` for every claim card of your areas that is `open`, `conjectural`, `refuted`,
  `heuristic`, `active` or `refereed`, and for every `proved`/`numerical` card you name in your digest.
- `kb -p cft_cmi history <id>` where a card changed after 2026-11-19 (the council and repair round).
- Background, only to locate things, never as a source of a status: `rigor/PHASE6_STATUS.md`,
  `rigor/council/C1_report.md` … `C7_directions.md`, `rigor/FINAL_REPORT.md`.
- S4 additionally: `paper1/main.log`, `paper2/main.log` (page counts; lines matching `^!` or
  `(Reference|Citation).*undefined`), `README.md`, `PRIVATE.md`, `CHECKLIST.md`, and
  `kb -p cft_cmi deps --check` (the 22 dependency/locator warnings: say what kinds they are).

## 3. Deliverable (S1–S4): a status digest, at most 130 lines, with exactly these sections
1. `## Executive summary` — at most 6 lines.
2. `## Established` — results with status `proved` or `refereed`: one line each, `id [status]` plus one sentence
   giving the statement with its range (quantifiers, model, hypotheses). Group minor cards; name the headline ones.
3. `## Numerical only` — `numerical`/`heuristic` cards: `id [status]`, the number with its uncertainty and range
   as the card states it, and whether the card says "single method" or regulator-dependent.
4. `## Refuted or corrected` — `refuted` and `superseded` cards and corrections since 2026-11-19, with what replaced them.
5. `## Open and conjectural` — `id [status]`, the precise statement, and the card's `next` step verbatim or shortened.
6. `## Weak links and risks` — places where a headline result rests on a numerical input, an unproved hypothesis,
   or a `depends` on a conjectural card. Each with the card id that says so.
7. `## Suggested priorities` — at most 5 items, each a `next` step that already stands on a card (cite the card).
Success criterion: every sentence that states a research fact carries a card id and that card's current status word,
and a reader can verify it with `kb -p cft_cmi show <id>`.

## 4. Conventions
- Status words are the KB's: `proved`, `refereed`, `numerical`, `conjectural`, `open`, `refuted`, `heuristic`,
  `active`, `done`, `verified`, `superseded`. Use the card's word; never upgrade. If unsure, use the weaker word.
- Symbols as on the cards (cross-ratio variables: card `cross-ratio-conventions`). Do not convert between conventions.
- Every number is copied from a card with its range ("at L = 256, not extrapolated"); no rounding beyond the card's digits.

## 5. Working results
None. Nothing in the background files is to be treated as established unless a card says so. If a background
file and a card disagree, the card wins and the disagreement goes under FINDINGS in your final message.

## 6. Rules restated from AGENTS.md (binding)
- You MUST NOT run `git`, `./pgit` or `kb sync`, and MUST NOT spawn agents.
- You MUST NOT write to the knowledge base: no `kb add`, `kb note`, `kb status`, `kb set`, `kb verdict`
  (a note re-opens a card's review). Read commands only. A contradiction you find goes under NEEDS ORCHESTRATOR.
- You create exactly one file, the one in your row of §1, and delete nothing.
- File first: within your first 3 tool calls create your output file as a skeleton with every section heading
  and a `PENDING` marker under each. Then fill one section per tool call, at most 100 lines and 6,000 characters
  per call. The digest goes into the file, never into chat. Chat messages while working: at most 5 lines.
- Every response before your final message ends in a tool call. Reason only as far as the next tool call.
- No fact from memory: every research fact comes from a card you opened in this task.
- Forbidden phrases as arguments: "clearly", "obviously", "well known", "essentially" (as a hedge), "roughly".
- Do not rerun numerics, do not compile LaTeX, do not open PDFs in `refs/`.
- Before your final message run `kb -p cft_cmi lint` and report both counts (issues, awaiting review).

## 7. Environment
`PYTHON` is not needed. No job in this task runs over 2 minutes. macOS: there is no `timeout` binary.

## 8. Stop conditions and final message
Stop and report if a card you need does not exist, or if two cards contradict each other on a fact.
Final message: at most 300 words, under the six headings FILES, KB, FINDINGS, NUMBERS, NOT DONE,
NEEDS ORCHESTRATOR, with "none" where empty. NUMBERS is "none" (you report no number of your own).

## 9. Referee seat A1 (adversarial audit) — additional brief
Stance: the burden of proof is on the digests. A digest sentence stands only if the named card, as rendered by
`kb -p cft_cmi show <id>` today, says it with that status and that range.
Checklist:
1. For every `id [status]` in S1–S4: does the card exist and carry that status? List every mismatch.
2. Overclaims: a digest sentence stronger than its card (dropped hypothesis, dropped range, a `numerical`
   result worded as established, a conditional result worded as unconditional, a one-sided bound worded as a value).
3. Direction ledger: for every comparison in a digest ("optimal", "not optimal", "bound", "beats", "<=", ">="),
   name the quantity (exact or second-order), the model and the direction on the card, and say whether the
   digest's wording keeps all three.
4. Omissions: every `open`, `conjectural`, `refuted` and `heuristic` claim card of the project
   (`kb -p cft_cmi q --status open`, etc.) must appear in some digest. List the missing ones.
5. Every number in a digest: compare digit by digit with the card. (No recomputation: no number of this task
   enters a theorem statement or a card Statement.)
6. The three headline claims of the project as the digests word them (Theorem A, Theorem B, the optimality
   verdict on the zero-collar compression): quote the digest sentence and the card Statement side by side.
Scripts to rerun: none. Output directory: `rigor/council/status_2026-12-07/` (your report file only).
You never edit S1–S4; you MUST NOT run `kb verdict`, `kb note` or any other KB write in this task.
Report file: one line per finding, failures first, `[OVERCLAIM|MISMATCH|OMISSION|NUMBER|OK] file:line — card id — reason`,
then a section `## Corrected wording` with a replacement sentence for each failure.
Final message: at most 300 words, one line per failure with reason and locator, then the count of checked sentences.
