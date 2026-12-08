# Orchestrator decisions after phase 0 (2026-12-07) — binding for W1–W6, read after PAPER_BRIEF.md and PLAN.md

1. `thm:exact-upper` may be stated as a theorem, at the strength of the part the card
   `compression-not-optimal-exact-fidelity` marks "PROVED (no numerical input)", and only after W5 has re-verified that
   proof. The strictness theta_fr > 0 and every value of theta are numerical: they appear in a remark with range,
   uncertainty and "single method", never in a theorem statement.
2. Textbook sources that are not in `refs/` (Reed–Simon I: Stone's theorem, Trotter product formula, Thm VIII.21,
   VIII.25(a), VIII.31, as the rigor documents quote them): first try to obtain an open-access source with
   `refs/getref.sh <URL> <Short>` and read the statement there (for example G. Teschl, "Mathematical Methods in Quantum
   Mechanics", author's web edition). If none is obtained: cite the book for the named theorem WITHOUT a theorem number,
   state in the text the exact form of the theorem you use together with the check of its hypotheses, and list the
   citation in `<seat>_notes.md` under "locators not verified from a PDF". Never write a theorem number you did not read.
3. Bisognano–Wichmann / twisted duality for the graded free-fermion net: look for the statement in the obtained PDFs
   (`refs/BJL_twisted_duality_math-ph-0204029.pdf`, `refs/V1_DLR_math-9810003.pdf`, `refs/CDIT_1808.02384.pdf`,
   `refs/LongoXu_1712.07283.pdf`, `refs/Wiesbrock93a_CMP157.pdf`); if none states it with a locator, try `getref.sh`;
   if still not obtained, state it as a standing hypothesis of the result that uses it and record that in the notes.
   Do not cite a source that is not obtained.
4. The notation renamings of PLAN 4.2 are approved and binding (lengths ell_A, ell_B, ell_C, ell_BC; Phi_2 for the
   second-order coefficient; mu for Moebius maps; S for relative entropy; Lambda(y) for the corner kernel; I_s for the
   image interval; alpha for recovery maps). The inventory of PLAN section 3 is written in source letters: translate.
5. The restrictions to r = 1 of `thm:global-bound` and `cor:cubic` stand. Use the proved range of
   `group-index-zero-large-s` (the cards that still call it conjectural are out of date).
6. MSC codes and incomplete journal data in `refs.tex` are the orchestrator's; do not edit `refs.tex`, `macros.tex`,
   `main.tex` or `PLAN.md`. A needed bibliography entry or macro goes to your notes file as a request (with the PDF path
   and the data read from it); use `\providecommand` locally for a missing macro and `\cite{KEY}` with the requested key.
7. FHSW eq. (167) is not to be quoted as stated (sign errors recorded in `rigor/check_note4.tex`, thm:fhsw167): prove the
   identification in the manuscript.
8. Length: stay within the page budget of PLAN section 2 by at most 25%. Completeness of proofs has priority over the
   budget; if a complete proof does not fit, say so in your notes rather than abbreviating the argument.
