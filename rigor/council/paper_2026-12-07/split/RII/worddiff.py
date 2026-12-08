"""Word diff of a paper_main section file and its paper_II version after masking cross-references and the renames of
NOTATION.md (so only substantive changes remain). Usage: python3 worddiff.py sec_networks.tex > worddiff_networks.out"""
import re, sys, pathlib, difflib
R = pathlib.Path(__file__).resolve().parents[5]
f = sys.argv[1]
def mask(s):
    s = re.sub(r'\\cite\[([^\[\]]|\[[^\]]*\])*\]\{PartI\}', ' REF ', s)
    s = re.sub(r'\\(c|C)ref\{[^}]*\}|\\eqref\{[^}]*\}|\\ref\{[^}]*\}', ' REF ', s)
    s = re.sub(r'\(\s*REF\s*\)', ' REF ', s)
    for a, b in [(r'\widehat W', r'\breve W'), (r'\widetilde W_{\mathsf M}', r'\breve W_{\mathsf M}'), (r'P^\perp', r'\Pm'),
                 (r'\varsigma', r'\epsilon_{\rm b}'), (r'\hat\zeta', r'\check\zeta'), (r'\widehat U', r'U^\circ'),
                 (r'\Phi^{(1)}', r'\Phinet^{[1]}'), (r'\Phi^{(2)}', r'\Phinet^{[2]}'), (r'\mathsf B', r'\phi_{\rm sd}'),
                 (r'\mathsf L_u', r'\mathsf N_u'), (r'\widehat{\mathsf K}', r'\Theta_{\mathsf K}'), (r'\hat b', r'b_X')]:
        s = s.replace(a, b)
    s = re.sub(r'(?<![A-Za-z\\])P(?![A-Za-z_{])', r'\\Pp', s)
    return re.sub(r'\s+', ' ', s).split(' ')
a = mask((R/'paper_main'/f).read_text()); b = mask((R/'paper_II'/f).read_text())
sm = difflib.SequenceMatcher(None, a, b, autojunk=False)
for op, i1, i2, j1, j2 in sm.get_opcodes():
    if op == 'equal': continue
    ctx = ' '.join(a[max(0,i1-6):i1])
    print(f'[{op}] ...{ctx[-80:]} || MAIN: {" ".join(a[i1:i2])[:300]} || II: {" ".join(b[j1:j2])[:300]}')
