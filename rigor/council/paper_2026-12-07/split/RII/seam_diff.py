"""Compare each restated environment of paper_II/sec_prelim.tex with the Paper I environment it cites.
Usage: python3 seam_diff.py > seam_diff.out  (paths resolved from the repository root)"""
import re, pathlib, difflib
ROOT = pathlib.Path(__file__).resolve().parents[5]
P2 = (ROOT/'paper_II/sec_prelim.tex').read_text()
P1 = {f.name: f.read_text() for f in (ROOT/'paper_I').glob('sec_*.tex')}
ENVS = 'definition|lemma|theorem|proposition|corollary|remark'
def env_at(text, pos):
    # enclosing \begin{env} before pos, and its \end
    b = [m for m in re.finditer(r'\\begin\{(%s)\}' % ENVS, text[:pos])][-1]
    e = text.find('\\end{%s}' % b.group(1), pos)
    return text[b.start():e]
def norm(s):
    s = re.sub(r'\\label\{[^}]*\}', '', s)
    s = re.sub(r'\\begin\{\w+\}(\[[^\n]*?\]\s*)?', '', s, count=1)
    return re.sub(r'\s+', ' ', s).strip()
pat = re.compile(r'\\begin\{(%s)\}\[\{?(?:Theorem [AB], )?\\cite\[[^\]]*?\\ref\{I-([^}]*)\}' % ENVS)
for m in pat.finditer(P2):
    lab = m.group(2); body2 = env_at(P2, m.end())
    src = [(n, t) for n, t in P1.items() if '\\label{%s}' % lab in t]
    print('=' * 20, lab, 'Paper II line', P2[:m.start()].count('\n') + 1)
    if not src: print('NOT FOUND IN PAPER I'); continue
    n, t = src[0]; i = t.index('\\label{%s}' % lab); body1 = env_at(t, i)
    print('Paper I', n, 'line', t[:i].count('\n') + 1)
    a, b = norm(body1).split(' '), norm(body2).split(' ')
    r = difflib.SequenceMatcher(None, a, b, autojunk=False)
    print('ratio %.3f' % r.ratio())
    for op, i1, i2, j1, j2 in r.get_opcodes():
        if op != 'equal':
            print(' ', op, '| I:', ' '.join(a[i1:i2])[:400], '| II:', ' '.join(b[j1:j2])[:400])
