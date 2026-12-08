# SP notes (split planner) — not for the manuscripts

## Decisions
- Skeletons made by cp of paper_main files; removals by line ranges only (no text rewritten):
  - paper_I/main.tex: \input{sec_networks}, \input{sec_optimality} removed.
  - paper_I/sec_intro.tex = paper_main l.1-145, one stub sentence, l.228-296.
  - paper_I/sec_outlook.tex = paper_main l.1-150, 201-222, 234-235.
  - paper_II/sec_outlook.tex = a new heading line, then paper_main l.136-137, 152-206, 223-235.
  - paper_II/main.tex: title, `\usepackage{xr-hyper}` before hyperref, `\externaldocument[I-]{PartI}` after \input{macros};
    inputs sec_intro (stub), sec_prelim (stub), sec_networks, sec_optimality, sec_outlook.
  - paper_II/abstract.tex: stub. PartI / PartII bibitems added before PS. paper_II/refresh_partI.sh.
- References to Paper I labels in Paper II were converted by script (scratchpad convert.py, kind read from the
  label's environment; lists split as "Lemmas~\ref{..} and~\ref{..}"; equations as "(\ref{I-..})"; item suffixes
  such as (2) or (a),(b) moved inside the optional argument). No mixed Paper I / Paper II reference lists occurred.
- Everything else: SPLIT_PLAN.md (i).

## Doubts
- R7 §9's cut estimates (13 pp.) do not survive the source check; page targets of both papers are missed (plan i.8).
- N9 assumes that $\sigma_z$ in thm:km is the analytically continued modular group (as $\varsigma_t$ in
  sec_fermion l.56); EI must check the definition at sec_outlook l.20-24 before applying it.
- N14 rests on $C_0=-\mathfrak G$ (sec_optimality l.616) and $b=\Pm\mathfrak G\Pp$ (prop:ff-infimum, via
  sec_networks l.845); EII checks the sign in prop:ff-infimum before replacing M by b.
- lem:uni-intertwiner: SP did not verify clause by clause that Steps 1-4 prove each listed property; EI does (d1).
- Paper II overfull box 21.3pt at sec_networks.tex l.887-896 (long \cite from the conversion); EII fixes it.

## Undefined references left for the editors
Paper I: def:channel, thm:two-chirality, conj:2d, cor:vwz, sec:networks, sec:optimality (all in paper_I/sec_intro.tex,
text that EI rewrites). Paper II: none.

## Builds (page counts, log checks)
Command per paper: `mkdir -p build && pdflatex -interaction=nonstopmode -halt-on-error -output-directory=build main.tex`,
three runs; Paper II after `sh refresh_partI.sh`.
| paper | pages | `^! [A-Z]` lines | undefined refs | multiply defined | overfull > 5pt |
|---|---|---|---|---|---|
| paper_I | 73 | 0 | 6 (listed above) | 0 | 0 (max 4.27pt) |
| paper_II | 42 | 0 | 0 | 0 | 1 (21.35pt, l.887-896 of sec_networks.tex) |
