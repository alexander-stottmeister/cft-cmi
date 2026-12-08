"""RI: search a PDF (pymupdf) for patterns; print page number (1-based PDF page) and context."""
import sys, re, pymupdf
doc = pymupdf.open(sys.argv[1])
for pat in sys.argv[2:]:
    for i, p in enumerate(doc):
        t = p.get_text()
        for m in re.finditer(pat, t):
            print('p%d [%s]: %s' % (i + 1, pat, ' '.join(t[max(0, m.start() - 150):m.end() + 250].split())))
