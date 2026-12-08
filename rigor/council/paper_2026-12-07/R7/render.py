import sys, fitz
# usage: render.py PDF OUTPREFIX DPI page[,page...] (1-based); optional clip y0:y1 as fraction
pdf, pre, dpi, pages = sys.argv[1], sys.argv[2], int(sys.argv[3]), sys.argv[4]
clip = sys.argv[5] if len(sys.argv) > 5 else None
d = fitz.open(pdf)
for p in pages.split(','):
    pg = d[int(p) - 1]; r = pg.rect
    c = None
    if clip:
        a, b = map(float, clip.split(':')); c = fitz.Rect(r.x0, r.y0 + a * r.height, r.x1, r.y0 + b * r.height)
    pg.get_pixmap(dpi=dpi, clip=c).save(f'{pre}-{p}.png'); print(f'{pre}-{p}.png')
