"""Search a PDF for a regex; print PDF page, printed page label guess (last/first short number line) and context.
Usage: python pdfgrep.py PDF REGEX [maxhits]"""
import sys, re, fitz
doc = fitz.open(sys.argv[1]); pat = re.compile(sys.argv[2]); mx = int(sys.argv[3]) if len(sys.argv) > 3 else 8
n = 0
for i, p in enumerate(doc):
    t = p.get_text()
    nums = [l.strip() for l in t.splitlines() if re.fullmatch(r'\s*\d{1,3}\s*', l)]
    for m in pat.finditer(t):
        s = t[max(0, m.start()-150):m.end()+250].replace('\n', ' ')
        print(f'[pdf p.{i+1} | numeric lines {nums[:1]}..{nums[-1:]}] ...{s}...\n'); n += 1
        if n >= mx: sys.exit()
