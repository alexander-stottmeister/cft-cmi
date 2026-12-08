"""Dump the text of given PDF pages (1-based) to stdout. Usage: python pdfpages.py PDF p1 [p2 ...]"""
import sys, fitz
doc = fitz.open(sys.argv[1])
for a in sys.argv[2:]:
    print(f'===== pdf page {a}'); print(doc[int(a)-1].get_text())
