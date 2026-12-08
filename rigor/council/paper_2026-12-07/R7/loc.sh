#!/bin/sh
# usage: loc.sh FILE PATTERN : print the PDF page(s) on which PATTERN occurs, with the line
awk -v pat="$2" '/^=====PAGE/{p=$2} $0 ~ pat {print "pdfp" p ": " substr($0,1,110)}' "/Users/alex/Documents/claude-team/cft_cmi/rigor/council/paper_2026-12-07/R7/txt/$1.txt" | head -${3:-6}
