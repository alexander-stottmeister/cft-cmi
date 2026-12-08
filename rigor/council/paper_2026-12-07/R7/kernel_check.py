"""R7 independent check of the closed forms quoted in thm:kernel (sec_networks) and the constants of the intro.
Tolerance fixed before the run: TOL = 1e-25 for identities at mp.dps = 40; bounds checked on a grid (strict)."""
import os
from mpmath import mp, mpf, pi, nsum, inf, exp, cosh, sinh, log, coth, tanh, quad, cos, quadosc
mp.dps = 40; TOL = mpf('1e-25')
a = lambda n: n + mpf(1) / 2
def Lser(y):  # thm:kernel (b)
    return nsum(lambda n: exp(-a(n) * abs(y)) / (a(n) * (1 - a(n) ** 2)), [0, inf]) / (24 * pi ** 2)
def Lcf(y):   # eq (5.11)
    if y == 0: return 1 / (12 * pi ** 2)
    return (cosh(y / 2) - sinh(y / 2) ** 2 * log(coth(abs(y) / 4))) / (12 * pi ** 2)
def Lhat(p): return tanh(pi * p) / (48 * pi ** 2 * p * (1 + p ** 2)) if p != 0 else 1 / (48 * pi)
def Lfour(y): return 2 * (quad(lambda p: Lhat(p), [0, 1, 5, 20, inf]) if y == 0 else quadosc(lambda p: Lhat(p) * cos(p * y), [0, inf], omega=y))
ok = True
v0 = Lser(0); print('Lambda(0) series', v0, ' 1/(12pi^2)', 1 / (12 * pi ** 2)); ok &= abs(v0 - 1 / (12 * pi ** 2)) < TOL
for y in [mpf('0.1'), mpf('0.5'), 1, 2, 5]:
    s, c = Lser(y), Lcf(y); d = abs(s - c); print(f'y={y}: series-closed |diff|={mp.nstr(d,3)}'); ok &= d < TOL
for y in [0, mpf('0.7'), 3]:
    f = Lfour(y); d = abs(f - Lser(y)); print(f'y={y}: Fourier-series |diff|={mp.nstr(d,3)}'); ok &= d < mpf('1e-15')
bad = 0
for k in range(1, 400):
    y = mpf(k) / 40; w = exp(-y / 2); L = Lcf(y)
    if not (w * (4 - w ** 2) / (36 * pi ** 2) <= L <= w / (9 * pi ** 2)): bad += 1
    if abs(L - w / (9 * pi ** 2)) > w ** 3 / (36 * pi ** 2): bad += 1
print('kernel bounds (c) violations on grid y in (0,10):', bad); ok &= bad == 0
print('2/(3pi^2) =', mp.nstr(2 / (3 * pi ** 2), 10), ' 1/(12pi^2) =', mp.nstr(1 / (12 * pi ** 2), 10), ' pi*sqrt6 =', mp.nstr(pi * mp.sqrt(6), 10))
print('ALL PASS' if ok else 'FAIL')
