#!/bin/sh
# usage count of every macro defined in macros.tex across the included section files
cd /Users/alex/Documents/claude-team/cft_cmi/paper_main
S="abstract.tex sec_intro.tex sec_prelim.tex sec_fermion.tex sec_universality.tex sec_networks.tex sec_optimality.tex sec_outlook.tex"
for m in $(sed -n 's/.*newcommand{\\\([A-Za-z]*\)}.*/\1/p' macros.tex); do
  n=$(cat $S | grep -o "\\\\$m\([^A-Za-z]\|\$\)" | wc -l | tr -d ' ')
  echo "$n $m"
done | sort -n | head -15
