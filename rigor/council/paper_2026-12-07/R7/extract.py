import sys, os, fitz
src, out = sys.argv[1], sys.argv[2]
for f in sorted(os.listdir(src)):
    if not f.endswith('.pdf'): continue
    try:
        d = fitz.open(os.path.join(src, f))
    except Exception as e:
        print('FAIL', f, e); continue
    with open(os.path.join(out, f[:-4] + '.txt'), 'w') as o:
        for i, p in enumerate(d):
            o.write(f'\n=====PAGE {i+1}=====\n' + p.get_text())
    print(f, d.page_count)
