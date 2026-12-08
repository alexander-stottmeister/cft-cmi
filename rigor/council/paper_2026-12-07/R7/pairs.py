import sys, fitz
# render pairs of pages of PDF side by side at given dpi: pairs.py PDF OUTPREFIX DPI p1,p2 p3,p4 ...
src = fitz.open(sys.argv[1]); pre = sys.argv[2]; dpi = int(sys.argv[3])
for pair in sys.argv[4:]:
    ps = [int(x) for x in pair.split(',')]
    w, h = src[0].rect.width, src[0].rect.height
    out = fitz.open(); pg = out.new_page(width=w * len(ps), height=h)
    for i, p in enumerate(ps):
        pg.show_pdf_page(fitz.Rect(i * w, 0, (i + 1) * w, h), src, p - 1)
    pg.get_pixmap(dpi=dpi).save(f'{pre}-{pair.replace(",", "_")}.png')
print('ok', src.page_count)
