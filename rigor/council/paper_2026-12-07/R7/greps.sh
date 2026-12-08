#!/bin/sh
# clean-manuscript sweep: count of matching LINES over all included source files (case-insensitive)
cd /Users/alex/Documents/claude-team/cft_cmi/paper_main
F="main.tex macros.tex abstract.tex sec_intro.tex sec_prelim.tex sec_fermion.tex sec_universality.tex sec_networks.tex sec_optimality.tex sec_outlook.tex refs.tex"
for p in 'TODO|FIXME|XXX' '\bcards?\b' '\bphase\b|\bseat\b|council|referee' '\brepair|\bcorrected\b|previously|earlier version' 'single method' 'numerical input' 'not established here|not proved here|we have not shown|is not known|not known to' 'we do not|not asserted|makes no statement|no statement' 'clearly|obviously|easy to see|well known|it can be shown|standard argument|\bessentially\b' 'note that' 'rigor/|\bkb\b|\.py\b|\bscript' 'exact quantity|lower bound, an upper bound' '^ *%'; do
  n=$(cat $F | grep -c -i -E "$p"); echo "$n :: $p"; done
