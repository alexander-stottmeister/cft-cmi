"""For each label defined in paper_II/sec_prelim.tex count references (local X and external I-X) in the other
Paper II files and inside sec_prelim. Usage: python3 prelim_use.py > prelim_use.out"""
import re, pathlib
R = pathlib.Path(__file__).resolve().parents[5]/'paper_II'
pre = (R/'sec_prelim.tex').read_text()
others = {f: (R/f).read_text() for f in ['sec_intro.tex','sec_networks.tex','sec_optimality.tex','sec_outlook.tex','abstract.tex','main.tex']}
refpat = lambda lab: re.compile(r'\\(?:c|C)?(?:ref|eqref)\{[^}]*?(?<![\w:-])(I-)?%s(?=[,}])' % re.escape(lab))
for lab in re.findall(r'\\label\{([^}]*)\}', pre):
    loc = ext = 0; where = []
    for f, t in others.items():
        for m in refpat(lab).finditer(t):
            if m.group(1): ext += 1
            else: loc += 1
            where.append(f.replace('sec_','').replace('.tex','') + ':' + str(t[:m.start()].count('\n')+1) + ('I' if m.group(1) else ''))
    inpre = len(refpat(lab).findall(pre))
    print(f'{lab:28s} local={loc:2d} viaI={ext:2d} inprelim={inpre:2d}  ' + ' '.join(where[:12]))
