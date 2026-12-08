"""RI: independent check of the closed-form numbers of Paper I's abstract, introduction and theorem statements
that are new or rewritten in the split (tolerance 1e-25, mpmath 40 digits)."""
from mpmath import mp, mpf, pi, sqrt, log, taylor
mp.dps = 40; tol = mpf('1e-25'); ok = True
def chk(name, a, b):
    global ok; d = abs(a - b); ok &= d < tol; print('%-60s |diff| = %s' % (name, mp.nstr(d, 3)))
c = mpf(1); r = mpf(3)  # generic values; identities are linear in c, r
F2 = c / (12 * pi**2)
chk('intro l.182: 4*Phi2 = c/(3 pi^2)', 4 * F2, c / (3 * pi**2))
chk('thm:B: gB/8 = c/(12 pi^2) with gB = 2c/(3 pi^2)', (2 * c / (3 * pi**2)) / 8, F2)
chk('conj:s2: pi^2 Phi2 = c/12', pi**2 * F2, c / 12)
chk('thm:global-bound r=1: (2 Phi2)^(-1/2) = pi sqrt6', (2 / (12 * pi**2))**mpf(-0.5), pi * sqrt(6))
chk('thm:global-bound: 1/(6 pi^2) = 2 Phi2 (r=1)', 1 / (6 * pi**2), 2 / (12 * pi**2))
z = mpf('0.37'); x6 = z**2 / (6 * pi**2); F2r = r / (12 * pi**2)
chk('cor:cubic: r x/2 = Phi2 zeta^2', r * x6 / 2, F2r * z**2)
chk('cor:cubic: r x^2/4 = Phi2^2 zeta^4 / r', r * x6**2 / 4, F2r**2 * z**4 / r)
# z = x/(1-x) (x = z/(1+z)): Taylor coefficients of z(x)^2 at x=0 are 0, 0, 1, 2 -> z^2 = x^2 + O(x^3)
co = taylor(lambda x: (x / (1 - x))**2, 0, 3)
chk('intro l.182: z^2 = x^2 + O(x^3): coeff x^2', co[2], 1); chk('   coeff x^0 + x^1', abs(co[0]) + abs(co[1]), 0)
chk('intro l.162: (c/6)log(1+z) = (c/6) z + O(z^2): derivative at 0', mp.diff(lambda t: c / 6 * log(1 + t), 0), c / 6)
print('1/12 =', mp.nstr(mpf(1) / 12, 6), '| ALL OK' if ok else '| FAILURE')
