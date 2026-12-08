"""R6: independent numerical checks of eq:fer-kernel / eq:net-D1 (sign +), of the Moebius conjugation used in
cor:H1-finite, of the kernel bound |varkappa| <= eta_2/lambda_0 (sec_prelim l.958) for a sample gamma,
and of the first-order kernel of delta_zeta = Q_I - Q~_zeta derived from the P_+ kernel (sign chain).
Run: $PYTHON rigor/council/paper_2026-12-07/R6/r6_kernel.py > rigor/council/paper_2026-12-07/R6/r6_kernel.out
Tolerances fixed BEFORE the run: TOL_2D = 1e-6 (absolute, 2D quadrature); TOL_EX = 1e-12 (algebraic identities).
"""
import numpy as np
from scipy import integrate
TOL_2D, TOL_EX = 1e-6, 1e-12
ok_all = []
def chk(tag, a, b, tol):
    ok = abs(a - b) < tol; ok_all.append(ok)
    print(f"{tag}: {a:.12e} vs {b:.12e} |diff|={abs(a-b):.2e} tol={tol:.0e} {'OK' if ok else 'FAIL'}")
q = lambda k: 1.0/(1.0+np.exp(k))
def D_formula(k, kp):  # eq:fer-kernel = eq:net-D1 with sign +
    u, v = k-kp, k+kp
    return (q(k)-q(kp))*v/(u*(u*u+4*np.pi**2))
def varpi(a, b):
    return np.sinh(a/2)*np.sinh(b/2)/np.sinh((a+b)/2)**2
def D_direct(k, kp, L=70.0):
    # D = (2pi)^-2 iint e^{-i k tau/2pi} K(tau,tau') e^{i kp tau'/2pi}; block tau=-a<0<tau'=b has K=(i/2pi)varpi(a,b),
    # the other block (tau=b>0>tau'=-a) has K=-(i/2pi)varpi(a,b). Sum computed directly (no symmetry used).
    lam, lamp = k/(2*np.pi), kp/(2*np.pi)
    def blk1_re(b, a):  # Re[ e^{i lam a} (i/2pi) varpi e^{i lamp b} ]
        return np.real(np.exp(1j*(lam*a+lamp*b))*1j/(2*np.pi))*varpi(a, b)
    def blk2_re(b, a):  # tau=b, tau'=-a: e^{-i lam b} (-i/2pi) varpi(a,b) e^{-i lamp a}
        return np.real(np.exp(-1j*(lam*b+lamp*a))*(-1j)/(2*np.pi))*varpi(a, b)
    def blk_im(b, a):
        return (np.imag(np.exp(1j*(lam*a+lamp*b))*1j/(2*np.pi)) + np.imag(np.exp(-1j*(lam*b+lamp*a))*(-1j)/(2*np.pi)))*varpi(a, b)
    o = dict(epsabs=1e-11, epsrel=1e-10)
    r1 = integrate.dblquad(blk1_re, 0, L, 0, L, **o)[0]
    r2 = integrate.dblquad(blk2_re, 0, L, 0, L, **o)[0]
    im = integrate.dblquad(blk_im, 0, L, 0, L, **o)[0]
    return (r1+r2)/(2*np.pi)**2, im/(2*np.pi)**2
for (k, kp) in [(1.0, -0.5), (2.0, 0.3), (-1.5, 2.5), (0.4, 0.1)]:
    re, im = D_direct(k, kp)
    chk(f"D1 (k,k')=({k},{kp}) direct FT of K vs eq:fer-kernel", re, D_formula(k, kp), TOL_2D)
    chk(f"D1 (k,k')=({k},{kp}) imaginary part vs 0", im, 0.0, TOL_2D)
# sign chain: first-order kernel of Q_I - Q~_zeta for x<0<y<1 from the P_+ kernel (1/(2 pi i))/(x-y-i0)
for (x, y) in [(-0.7, 0.3), (-2.0, 0.9), (-0.1, 0.05)]:
    zeta = 1e-6
    mu = y/(1+zeta*y); smu = 1/(1+zeta*y)
    delta = (1/(2j*np.pi))*(1/(x-y) - smu/(x-mu))
    first = (1j/(2*np.pi))*(-x*y)/(y-x)**2
    chk(f"S1 (x,y)=({x},{y}) Im zeta^-1*delta vs Im (i/2pi)(-xy)/(y-x)^2", (delta/zeta).imag, first.imag, 1e-5)
# Moebius conjugation of cor:H1-finite: mu_A o mu_s o mu_A^-1 = mu_zeta, zeta = l_A s/(l_A+l_BC)
for (lA, lBC, s) in [(1.0, 1.0, 0.3), (2.5, 0.7, -0.4), (0.2, 3.0, 5.0)]:
    muA = lambda x: (lA+lBC)*x/(x+lA); muAi = lambda y: lA*y/(lA+lBC-y)
    mus = lambda x, t: lBC*x/(lBC+t*x)
    zeta = lA*s/(lA+lBC)
    for y in [0.1, 0.5*lBC, 0.9*lBC]:
        chk(f"M1 lA={lA} lBC={lBC} s={s} y={y:.3f}", muA(mus(muAi(y), s)), mus(y, zeta), TOL_EX)
# |varkappa| <= eta_2/lambda_0 for gamma = flow of f_c (l_BC=1) approximated by gamma(x)=x - t*x^2*b(x-1)
def bfun(x):
    def g(t): return np.where(t > 0, np.exp(-1/np.maximum(t, 1e-300)), 0.0)
    return g(1-x)/(g(1-x)+g(x))
t = 0.2
gam = lambda x: np.where(x <= 0, x, x - t*x*x*bfun(x-1.0+1.0) if False else x - t*x*x*bfun(x))
xs = np.linspace(-1, 3, 4001); h = xs[1]-xs[0]
G = gam(xs); Gp = np.gradient(G, h); Gpp = np.gradient(Gp, h)
eta2, lam0 = np.max(np.abs(Gpp[5:-5])), np.min(Gp)
X, Y = np.meshgrid(xs[::20], xs[::20]); m = np.abs(X-Y) > 1e-9
gx, gy = np.interp(X, xs, G), np.interp(Y, xs, G); gpx, gpy = np.interp(X, xs, Gp), np.interp(Y, xs, Gp)
kap = np.sqrt(gpx*gpy)/(gx-gy+~m) - 1/(X-Y+~m)
ok = np.max(np.abs(kap[m])) <= eta2/lam0*(1+1e-3); ok_all.append(ok)
print(f"H1 sample gamma: max|varkappa|={np.max(np.abs(kap[m])):.4e} <= eta_2/lambda_0={eta2/lam0:.4e} {'OK' if ok else 'FAIL'}")
print("ALL PART-2 CHECKS PASS" if all(ok_all) else f"FAILURES: {ok_all.count(False)}")
