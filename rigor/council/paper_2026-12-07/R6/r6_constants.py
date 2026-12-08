"""R6 independent recomputation of constants whose statements changed in the repair round.
Run: PYTHON=${PYTHON:-python3}; $PYTHON rigor/council/paper_2026-12-07/R6/r6_constants.py > rigor/council/paper_2026-12-07/R6/r6_constants.out
Tolerances fixed BEFORE the run:
  TOL_CF  = 1e-25  (closed form vs. series, 30-digit mpmath)
  TOL_INT = 1e-12  (mpmath quadrature vs. closed form)
  TOL_2D  = 1e-6   (scipy 2D oscillatory quadrature vs. closed form, eq:fer-kernel)
"""
import mpmath as mp
mp.mp.dps = 30
TOL_CF, TOL_INT, TOL_2D = mp.mpf('1e-25'), mp.mpf('1e-12'), 1e-6
pi = mp.pi
res = []
def rep(tag, val, ref, tol):
    d = abs(val - ref); ok = d < tol
    res.append(ok); print(f"{tag}: value={mp.nstr(val,20)} ref={mp.nstr(ref,20)} |diff|={mp.nstr(d,3)} tol={mp.nstr(tol,2)} {'OK' if ok else 'FAIL'}")

# C1: range of thm:global-bound: (2 Phi2)^(-1/2) with Phi2 = r/(12 pi^2) equals pi sqrt(6/r); boundary 2Phi2 z^2 = 1
for r in [1, 2, 3, 4, 8]:
    Phi2 = mp.mpf(r)/(12*pi**2)
    rep(f"C1 r={r} (2Phi2)^-1/2 vs pi*sqrt(6/r)", (2*Phi2)**mp.mpf(-0.5), pi*mp.sqrt(mp.mpf(6)/r), TOL_CF)
    z = pi*mp.sqrt(mp.mpf(6)/r)
    rep(f"C1 r={r} boundary 2Phi2 z^2", 2*Phi2*z**2, 1, TOL_CF)
print("C1 values pi*sqrt(6/r), r=1..4:", [mp.nstr(pi*mp.sqrt(mp.mpf(6)/r), 25) for r in range(1,5)])
# C2: g_B/4 = r/(6 pi^2) = 2 Phi2  (g_B = 2r/(3pi^2))
for r in [1, 3]:
    gB = 2*mp.mpf(r)/(3*pi**2)
    rep(f"C2 r={r} gB/4 vs 2Phi2", gB/4, 2*mp.mpf(r)/(12*pi**2), TOL_CF)
    rep(f"C2 r={r} gB/8 vs r/(12pi^2)", gB/8, mp.mpf(r)/(12*pi**2), TOL_CF)
# C3: prop:network-global at M=1 vs thm:global-bound: -(r/2)log(1-x) <= -(1/2)log(1-r x), x = z^2/(6 pi^2)
for r in [1, 2, 4]:
    for z in [0.5, 2.0, 0.9*float(pi*mp.sqrt(mp.mpf(6)/r))]:
        x = mp.mpf(z)**2/(6*pi**2)
        net = -mp.mpf(r)/2*mp.log(1-x); glob = -mp.log(1-r*x)/2
        ok = net <= glob + TOL_CF; res.append(ok)
        print(f"C3 r={r} z={z:.4f}: network-global(M=1)={mp.nstr(net,12)} <= global-bound={mp.nstr(glob,12)} {'OK' if ok else 'FAIL'}")

# K: corner kernel, thm:kernel
a = lambda n: n + mp.mpf(1)/2
d = lambda n: 1/(a(n)*(1-a(n)**2))
def Lser(y):
    return mp.nsum(lambda n: d(int(n))*mp.e**(-a(int(n))*abs(y)), [0, mp.inf])/(24*pi**2)
def Lcl(y):
    y = mp.mpf(y); return (mp.cosh(y/2) - mp.sinh(y/2)**2*mp.log(mp.coth(abs(y)/4)))/(12*pi**2)
def Khat(p):
    return mp.tanh(pi*p)/(48*pi**2*p*(1+p**2)) if p != 0 else 1/(48*pi)
def Lfour(y):
    # diagnostic (after a first run with plain mp.quad on [0,inf), which is unreliable for the oscillatory
    # tail): oscillatory quadrature for y>0; the integrand decays like p^-3 and quadosc sums over periods
    if y == 0:
        return 2*mp.quad(lambda p: Khat(p), [0, 1, 5, 20, mp.inf])
    return 2*mp.quadosc(lambda p: Khat(p)*mp.cos(p*y), [0, mp.inf], omega=y)
rep("K0 Lambda(0) series vs 1/(12pi^2)", Lser(0), 1/(12*pi**2), TOL_CF)
rep("K0 sum d_n vs 2", mp.nsum(lambda n: d(int(n)), [0, mp.inf]), 2, TOL_CF)
rep("K0 sum_{n>=1} 1/(a_n^2-1) vs 4/3", mp.nsum(lambda n: 1/(a(int(n))**2-1), [1, mp.inf]), mp.mpf(4)/3, TOL_CF)
rep("K0 Fourier Lambda(0) vs 1/(12pi^2)", Lfour(0), 1/(12*pi**2), TOL_INT)
rep("K0 decay constant (8/3)/(24pi^2) vs 1/(9pi^2)", (mp.mpf(8)/3)/(24*pi**2), 1/(9*pi**2), TOL_CF)
rep("K0 Khat(0)=lim", Khat(mp.mpf('1e-12')), 1/(48*pi), mp.mpf('1e-20'))
for y in [mp.mpf('0.1'), mp.mpf('0.5'), mp.mpf(1), mp.mpf(3), mp.mpf(10)]:
    rep(f"K1 y={y} closed form vs series", Lcl(y), Lser(y), TOL_CF)
    rep(f"K1 y={y} Fourier vs series", Lfour(y), Lser(y), TOL_INT)
    w = mp.e**(-y/2); L = Lser(y)
    ok = (w*(4-w**2)/(36*pi**2) <= L <= w/(9*pi**2)) and abs(L - w/(9*pi**2)) <= w**3/(36*pi**2); res.append(ok)
    print(f"K2 y={y} bounds of (c): {'OK' if ok else 'FAIL'}")
    dL = mp.diff(Lser, y)
    ok = -dL > (mp.mpf(4)/3)*(mp.e**(-y/2)-mp.e**(-3*y/2))/(24*pi**2) > 0; res.append(ok)
    print(f"K3 y={y} -Lambda'={mp.nstr(-dL,15)} > (4/3)(e^-y/2-e^-3y/2)/(24pi^2) > 0: {'OK' if ok else 'FAIL'}")
# lem:net-fiber, eq:net-Vint and the normalisation iint |D|^2/nu = 1/(3pi^2)
for A in [mp.mpf('0.7'), mp.mpf(2)]:
    rep(f"V1 a={A} eq:net-Vint", mp.quad(lambda w: w**2/(mp.cosh(w)+mp.cosh(A)), [-mp.inf, 0, mp.inf]),
        2*A*(A**2+pi**2)/(3*mp.sinh(A)), TOL_INT)
rep("V2 int tanh(u/2)/(u(u^2+4pi^2)) du vs 1/pi^2",
    2*mp.quad(lambda u: mp.tanh(u/2)/(u*(u**2+4*pi**2)), [0, 1, 10, mp.inf]), 1/pi**2, TOL_INT)
print("ALL PART-1 CHECKS PASS" if all(res) else f"FAILURES: {res.count(False)}")
