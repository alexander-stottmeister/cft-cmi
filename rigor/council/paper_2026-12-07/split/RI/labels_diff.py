"""RI: compare labelled statements of paper_main (allocated to Paper I) with paper_I.
Extracts, for every \\label in a theorem-like environment, the environment text; normalises whitespace;
prints labels missing in paper_I, new in paper_I, and those whose statement text differs."""
import os, re, sys, difflib
ROOT = os.path.abspath(os.path.join(os.path.dirname(__file__), *['..'] * 5))
ENVS = 'theorem|lemma|proposition|corollary|definition|conjecture|remark|equation|align|gather|multline'
def envs(files):
    out = {}
    for f in files:
        t = open(f).read()
        for m in re.finditer(r'\\begin\{(%s)\*?\}' % ENVS, t):
            env = m.group(1); s = m.start()
            e = t.find('\\end{%s' % env, s)
            body = t[s:e]
            for lab in re.findall(r'\\label\{([^}]*)\}', body):
                if lab not in out: out[lab] = (os.path.basename(f), env, ' '.join(body.split()))
        for lab in re.findall(r'\\label\{([^}]*)\}', t):
            out.setdefault(lab, (os.path.basename(f), 'other', ''))
    return out
pm = os.path.join(ROOT, 'paper_main'); p1 = os.path.join(ROOT, 'paper_I')
A = envs([os.path.join(pm, x) for x in ['sec_intro.tex','sec_prelim.tex','sec_fermion.tex','sec_universality.tex','sec_outlook.tex','sec_networks.tex','sec_optimality.tex']])
B = envs([os.path.join(p1, x) for x in ['sec_intro.tex','sec_prelim.tex','sec_fermion.tex','sec_universality.tex','sec_outlook.tex']])
mainfiles = {'sec_intro.tex','sec_prelim.tex','sec_fermion.tex','sec_universality.tex','sec_outlook.tex'}
print('labels in paper_I:', len(B))
print('MISSING from paper_I (paper_main label in sec_intro/prelim/fermion/universality/outlook):')
for k,(f,e,_) in sorted(A.items()):
    if f in mainfiles and k not in B: print('  ', k, f, e)
print('NEW in paper_I:', [k for k in B if k not in A])
print('CHANGED statement text:')
for k in sorted(B):
    if k in A and A[k][2] != B[k][2]:
        r = difflib.SequenceMatcher(None, A[k][2], B[k][2]).ratio()
        print('   %-32s %-10s ratio %.3f' % (k, B[k][1], r))
if len(sys.argv) > 1:
    for k in sys.argv[1:]:
        a, b = A.get(k, ('','',''))[2], B.get(k, ('','',''))[2]
        sm = difflib.SequenceMatcher(None, a, b)
        print('=== DIFF', k)
        for op, i1, i2, j1, j2 in sm.get_opcodes():
            if op != 'equal': print('  %s | OLD: %s\n  %s   NEW: %s' % (op, a[max(0,i1-40):i2+20], ' '*len(op), b[max(0,j1-40):j2+20]))
