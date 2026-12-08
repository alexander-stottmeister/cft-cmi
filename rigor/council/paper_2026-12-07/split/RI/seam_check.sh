#!/bin/sh
# RI: every Paper I label of the seam table (SPLIT_PLAN.md d1) and every I-label used in paper_II must be \newlabel'ed in paper_I/build_RI/main.aux
R=$(cd "$(dirname "$0")/../../../../.." && pwd)
AUX=$R/paper_I/build_RI/main.aux
for l in $(sed -n '/^| Paper I label/,/^$/p' $R/rigor/council/paper_2026-12-07/split/SPLIT_PLAN.md | grep -o '^| `[^`]*`' | tr -d '|` ') prop:pre-implementability lem:uni-intertwiner; do
  grep -q "newlabel{$l}" $AUX && echo "OK   $l" || echo "MISS $l"; done | sort | uniq -c | awk '{print $2}' | sort | uniq -c
echo "I-labels used in paper_II:"
grep -oh 'I-[a-zA-Z]*:[A-Za-z0-9:-]*' $R/paper_II/*.tex | sort -u | sed 's/^I-//' | while read l; do grep -q "newlabel{$l}" $AUX || echo "MISS-in-PaperI $l"; done
echo "distinct I-labels: $(grep -oh 'I-[a-zA-Z]*:[A-Za-z0-9:-]*' $R/paper_II/*.tex | sort -u | wc -l)"
