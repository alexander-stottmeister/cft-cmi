"""R3 (REF-PM-3) independent checks of the constants of Section 4 (sec_universality.tex).
Run: $PYTHON R3/r3_numbers.py > R3/r3_numbers.out  (from the council directory; PYTHON = venv with mpmath/numpy/scipy)
Tolerances are fixed here, before the run.
"""
import mpmath as mp
import numpy as np
mp.mp.dps = 40
TOL30 = mp.mpf('1e-30')   # closed forms
TOLQ = 1e-7               # quadrature identities (relative)
out = []
def rep(name, val, ref, tol):
    d = abs(val - ref); ok = d <= tol * max(1, abs(ref))
    out.append(f"{'PASS' if ok else 'FAIL'}  {name}: value={mp.nstr(val, 32)} ref={mp.nstr(ref, 32)} |diff|={mp.nstr(d, 3)} tol={tol}")

pi = mp.pi
# 1. closed forms of thm:B / eq:gB-value / lem:TT-norm(c)
rep("gB/8 with gB=2c/(3pi^2), c=1, equals c/(12 pi^2)", (2/(3*pi**2))/8, 1/(12*pi**2), TOL30)
rep("c/(8pi^2) * (1/6) = c/(48pi^2)  [Laplace: int_0^inf p^3 e^{-pz} dp = 6/z^4]",
    (1/(8*pi**2))/mp.quad(lambda p: p**3*mp.e**(-p), [0, mp.inf]), 1/(48*pi**2), TOL30)
rep("Abel constant 2c r^2/(pi^2 (1+r)^4) at r=1 equals c/(8pi^2)", 2/(pi**2*16), 1/(8*pi**2), TOL30)
rep("sum_{n>=2}(n^3-n)w^n = 6w^2/(1-w)^4 at w=0.3",
    mp.nsum(lambda n: (n**3-n)*mp.mpf('0.3')**n, [2, mp.inf]), 6*mp.mpf('0.09')/mp.mpf('0.7')**4, TOL30)
rep("1/(12 pi^2) numerical value quoted 0.0084434", mp.mpf('0.0084434'), 1/(12*pi**2), mp.mpf('5e-6'))

# 2. independent derivation of gB/c via the minimal-extension (Hardy/Dirichlet) route, see report item 6
J = mp.quad(lambda k: (mp.sin(k)-k*mp.cos(k))**2/k**5, [0, 1]) + mp.quadosc(lambda k: (mp.sin(k)-k*mp.cos(k))**2/k**5, [1, mp.inf], period=mp.pi)
rep("J (quadosc, single method, tol 1e-9) = 1/4", J, mp.mpf(1)/4, mp.mpf('1e-9'))
# exact route: D(phi) = iint (phi(s)-phi(t))^2/(s-t)^2 = 128 J, phi(t) = -2(1-t^2) 1_{|t|<=1}
D_in = 4*mp.quad(lambda s, t: (s+t)**2, [-1, 1], [-1, 1])            # both points in [-1,1]
D_cross = 2*mp.quad(lambda s: 4*(1-s**2)**2*(1/(1-s)+1/(1+s)), [-1, 1])  # one point outside
rep("D(phi) = 32 (exact piecewise-polynomial double integral)", D_in+D_cross, mp.mpf(32), TOL30)
J = (D_in+D_cross)/128
minD = 64*J            # = (1/2) D(phi), phi(t) = -2(1-t^2) on |t|<=1
rep("gB/c from route  c/(24 pi^2) * min D  vs 2/(3 pi^2)", minD/(24*pi**2), 2/(3*pi**2), mp.mpf('1e-25'))

# 3. geometry of ss:uni-moebius and def:field (exact rationals at random points)
import random; random.seed(1)
for _ in range(3):
    lA, lBC, y = [mp.mpf(random.uniform(0.2, 3)) for _ in range(3)]
    y = y*lBC/3
    L = lA+lBC; kap = lA/L
    mu = lambda x: L*x/(x+lA); muinv = lambda yy: lA*yy/(L-yy)
    fmu = lambda x: -x**2/lBC
    x = muinv(y); dmu = mp.diff(mu, x)
    rep(f"mu_* f_mu = kappa f_mu at y={mp.nstr(y,5)} (lA={mp.nstr(lA,4)},lBC={mp.nstr(lBC,4)})", dmu*fmu(x), kap*fmu(y), mp.mpf('1e-30'))
    rep("mu(lBC)=lBC", mu(lBC), lBC, TOL30)
    s = mp.mpf(random.uniform(0, 2)); xs = y
    # flow of f_mu: d/ds mu_s(x) = -mu_s^2/lBC with mu_s(x) = lBC x/(lBC+s x)
    ms = lambda ss: lBC*xs/(lBC+ss*xs)
    rep("flow equation of f_mu", mp.diff(ms, s), -ms(s)**2/lBC, mp.mpf('1e-30'))
    # cross ratio lem:cross-ratio(b) and eq:zeta
    cr = lambda a, b, c, d: (c-a)*(d-b)/((c-b)*(d-a))
    rep("1+zeta = cr(-lA,0,lBC/(1+s),lBC)", cr(-lA, 0, lBC/(1+s), lBC), 1+lA*s/(lA+lBC), TOL30)
    # conjugated flow: mu^{-1} o mu_{zeta} o mu = mu_s on BC (zeta = kappa s)
    z = kap*s; mz = lambda w: lBC*w/(lBC+z*w)
    rep("mu^-1 mu_zeta mu = mu_s on BC", muinv(mz(mu(xs))), ms(s), mp.mpf('1e-30'))
# j_I for I=(-inf,lBC): mu(x)=lBC-1/x, j(x)=-x
lBC = mp.mpf('1.7'); m1 = lambda x: lBC-1/x; m1i = lambda yy: 1/(lBC-yy)
rep("j_I(y) = 2 lBC - y", m1(-m1i(mp.mpf('0.3'))), 2*lBC-mp.mpf('0.3'), TOL30)
# F'' jump at alpha=0: F = -2 sin^2(a/2)/lBC on the right
rep("F''(0+) = -1/lBC", mp.diff(lambda a: -2*mp.sin(a/2)**2/lBC, 0, 2), -1/lBC, mp.mpf('1e-30'))
print("\n".join(out))
