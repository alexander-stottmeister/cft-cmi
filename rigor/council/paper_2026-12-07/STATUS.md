# Paper council of 2026-12-07 — status file

Brief: `rigor/council/paper_2026-12-07/PAPER_BRIEF.md`; user guideline: `USER_GUIDELINE.md`. Manuscript: `paper_main/`.
Start state: public `75eecc3`, private `beb15c8`, kb `c8157f2`.

| Seat | Agent id | Model | Phase | State | Output |
|---|---|---|---|---|---|
| P0 | a6bdbfe96ace5fb06 | opus | 0 | done | PLAN.md, macros.tex, main.tex, refs.tex, drivers |
| W1 | adc4d054d05cf19ed | opus | 1 | done (17 pp) | sec_prelim.tex |
| W2 | a1873e792bde89c43 | opus | 1 | done (20 pp) | sec_fermion.tex |
| W3 | abda39cfdb0cb5006 | opus | 1 | done (13 pp) | sec_universality.tex |
| W4 | a70917341c3544f02 | opus | 1 | done (22 pp) | sec_networks.tex |
| W5 | a5280e9f40ac31106 | opus | 1 | done (20 pp) | sec_optimality.tex, sec_outlook.tex |
| W6 | af30deed08c0e4f40 | opus | 2 | done | sec_intro.tex, abstract |

Log:
| W7 | a19b01faea5b1fb8a | opus | 1b | done | sec_prelim.tex 2.5: fermion-net facts FN1-FN4 |

Log:
- Phase 1 complete: full main.tex build 89 pp. Open after phase 1: fermion-net foundation (W7), sign of s_t (e^{+2 pi t}), bibliography requests (CKLW, Teschl, Jones, NF, Ahlfors, Kato), notation (nu vs N, r clash), length.
| E1 | a43f75c8ef2ec3548 | opus | 1c | done (100 pp, 0 undefined) | integration T1-T8, E1_notes.md |
- W7 done: FN1-FN4 in sec_prelim 2.5 (sources CKL07, Teschl, Derezinski); found orientation reversal needed for positive energy of the fermion net. E1 integrates.
| R1 | a6b5c13487dee0309 | opus | 3 | done, 0 FAILS | R1_report.md (Sec. 2) |
| R2 | a3ffc63d7b2f39917 | opus | 3 | done, 0 FAILS | R2_report.md (Sec. 3) |
| R3 | af8eab88719cd9590 | opus | 3 | done, 0 FAILS | R3_report.md (Sec. 4) |
| R4 | a336f47d2564320b9 | opus | 3 | done, 0 FAILS | R4_report.md (Sec. 5) |
| R5 | a29d9fa1ceac6342b | opus | 3 | done, 0 FAILS | R5_report.md (Sec. 6-7) |
- E1 done: 100 pp, 0 undefined refs; two interface repairs need referee (R4, R5). Referee brief: REFEREE_BRIEF.md.
- Phase 3 reports: R1 23/25 stand, 2 repair; R2 31/33, 2 repair; R3 14/18, 4 repair; R4 18/21, 3 repair; R5 13/20, 7 repair; 0 FAILS anywhere.
- Repair rounds (authors resumed by SendMessage): W1, W2, W3, W5 done (109 pp, clean build); W4 running.
- Pending for the final editor: sec_intro/abstract alignment (W1, W2, W4, W5 lists), def:net c>0 vs trivial net, sec_prelim l.67-69 L_n wording, leftover symbols across sections, newtheorem* to main.tex, overfull boxes.
- Card maintenance found (not done): two-chirality-law sign convention; stale group-index-zero cross-references; longo-xu-cmi scope vs LX as cited; rigor/network_corner_calculus.tex lem:moebius-inv false; rigor/check_note4.tex l.282-288 sign.
| F1 | a2f482add70d35834 | opus | 4 | done (113 pp, 0 overfull > 5pt) | final edit F-1..F-7, F1_notes.md |
- W4 repair done (110 pp, clean build). F1 launched.
| R6 | a3c374cec9b178c2d | opus | 5 | done: 24/25 stand, 1 repair | R6_report.md (re-review of repaired mathematics) |
| R7 | aa713d0ee7b0ccce7 | opus | 5 | done: 8 must-fix (M1-M8), C1-C3 | R7_report.md (whole-manuscript audit) |
| F2 | a8847b83756669f10 | opus | 6 | done (114 pp) | final fixes A-I from R6, R7; F2_notes.md |
- R7 M1: the "Longo-Xu misprint 6r" claim was an artefact of the PDF text layer (print shows r/6); to be deleted. R7 recommends a split into two papers (author decision).
| REF-KB-1208 | a2998b5f1e58826b6 | opus | 7 | done: both cards passed (paper-main-status after one fail) | KB verdicts on phi-additive-global-bound-all-r, paper-main-status |
- F2 done incl. last repairs (114 pp, clean). R6 second re-review: 0 FAIL. Cards added 2026-12-08: phi-additive-global-bound-all-r [proved], paper-main-status [active].
- 2026-12-08: final build paper_main/build_final (114 pp, clean); DELIVERY_REPORT.md written; kb sync 8f2e757. Project repositories not committed.

## Split round (2026-12-08), brief SPLIT_BRIEF.md
| Seat | Agent id | Model | State | Output |
|---|---|---|---|---|
| SP | a1e160d9cdf5b1382 | opus | done (skeletons: I 73 pp, II 42 pp) | split/SPLIT_PLAN.md, split/NOTATION.md, paper_I/, paper_II/ skeletons |
| EI | ac78d8b725409a2c2 | opus | done (73 pp, clean build) | paper_I/ (cuts, notation, intro, disclosure), split/EI_notes.md |
| EII | ac7b9082bc911c918 | opus | done (55 pp, clean build; request R1 to EI: mu_ch statement) | paper_II/ (preliminaries, seam, notation, intro, disclosure), split/EII_notes.md |
| RI | af07c9e3d91dd443e | opus | done: 0 FAILS, 5 MUST FIX (notation M1-M5), items 7, 8 with repair | split/RI_report.md (referee of Paper I, brief SPLIT_REFEREE_BRIEF.md) |
| RII | a41f2d2bc80a9b2e8 | opus | done: 0 FAILS, 9 MUST FIX (M1-M9), S1-S12 | split/RII_report.md (referee of Paper II) |
- Split repair round: EI resumed (RI M1-M5, SHOULD items, EII requests R1 -> lem:moebius-chart, R2 -> b_cut, \\mathsf F -> \\mathfrak F): done, 74 pp, clean. RI resumed for the re-review. EII to be resumed after RII reports (apply \\mathfrak F, cite lem:moebius-chart, align disclosure).
- RI re-review: items 1,2,4,5,6 stand; M6 (eq:fer-voc stated only for s>=0) applied by the orchestrator in paper_I/sec_fermion.tex: "For every s in R", "t between 0 and s", "from 0 to s", and "For f in h_I and s>=0" for the extension property (used only at zeta>=0 in thm:global-bound). Rebuild: 74 pp, clean.
- EII resumed for the repair round (RII M1-M9, S1-S12, seam re-check against final Paper I, disclosure aligned). RII to re-review afterwards.
- EII repair round done (55 pp, clean, PartI.aux current). RII resumed for the re-review. NOTATION.md updated by the orchestrator (section "Changes after the referee round").
- RII re-review: all items stand, 0 MUST FIX remain. Final orchestrator builds: paper_I 74 pp, paper_II 55 pp, clean. DELIVERY_REPORT.md section 7 written.
| REF-KB-1208B | a485749441834f512 | opus | done: both cards passed after one fail each (wording); RI M6 checked correct | KB verdicts on paper-split-status, paper-main-status (incl. RI M6) |
- 2026-12-08: cards paper-split-status [active] added, paper-main-status updated; both review passed (REF-KB-1208B). Commit: sources of paper_I, paper_II, paper_main, council reports; builds, venvs and third-party extractions ignored via .gitignore.
