"""R4 independent check of thm:kernel, lem:net-fiber (eq:net-Vint), and the elementary
identities of Section 5 (sec_networks.tex). mpmath, 30 digits. Own code: no import from the
manuscript's scripts.  Run:  $PYTHON r4_kernel_check.py > r4_kernel_check.out
Tolerances fixed before the run:
  TOL_CF  = 1e-25  closed forms vs series / exact values (30-digit arithmetic)
  TOL_INT = 1e-20  1D quadratures (spectral integral, eq:net-Vint)
  TOL_2D  = 1e-10  nested quadrature from the modular kernel (definition of Lambda)
"""
import mpmath as mp
mp.mp.dps = 30
TOL_CF, TOL_INT, TOL_2D = mp.mpf('1e-25'), mp.mpf('1e-20'), mp.mpf('1e-10')
pi = mp.pi
fails = []
def chk(name, a, b, tol):
    d = abs(a - b)
    ok = d < tol
    if not ok: fails.append(name)
    print(f"{name}: lhs={mp.nstr(a,22)} rhs={mp.nstr(b,22)} |diff|={mp.nstr(d,3)} tol={mp.nstr(tol,2)} {'OK' if ok else 'FAIL'}")

def Lhat(p):
    p = mp.mpf(p)
    if p == 0: return 1/(48*pi)
    return mp.tanh(pi*p)/(48*pi**2*p*(1+p**2))

def L_closed(y):
    y = abs(mp.mpf(y))
    if y == 0: return 1/(12*pi**2)
    # the bracket cancels to relative size e^{-|y|}: raise the working precision accordingly
    with mp.workdps(mp.mp.dps + 10 + int(y/mp.log(10)) + 1):
        v = (mp.cosh(y/2) - mp.sinh(y/2)**2*mp.log(mp.coth(y/4)))/(12*mp.pi**2)
    return +v

def L_series(y):
    y = abs(mp.mpf(y))
    return mp.nsum(lambda n: mp.exp(-(n+mp.mpf(1)/2)*y)/((n+mp.mpf(1)/2)*(1-(n+mp.mpf(1)/2)**2)), [0, mp.inf])/(24*pi**2)

def L_spectral(y):
    y = mp.mpf(y)
    f = lambda p: 2*Lhat(p)*mp.cos(p*y)
    if abs(y) < mp.mpf('0.01'):   # cos(py) non-oscillatory below p ~ 1/|y|: plain quadrature on a dyadic mesh
        return mp.quad(f, [0, 1] + [mp.mpf(2)**k for k in range(1, 45)] + [mp.inf])
    return mp.quadosc(f, [0, mp.inf], omega=abs(y))

print("== Lambda(0), Lhat(0), total weight ==")
chk("Lambda_closed(0) vs 1/(12pi^2)", L_closed(0), 1/(12*pi**2), TOL_CF)
chk("Lambda_series(0) vs 1/(12pi^2)", L_series(0), 1/(12*pi**2), TOL_CF)
chk("int Lhat dp (total weight) vs 1/(12pi^2)", L_spectral(0), 1/(12*pi**2), TOL_INT)
chk("lim_{p->0} Lhat(p) vs 1/(48pi)", Lhat(mp.mpf('1e-12')), 1/(48*pi), mp.mpf('1e-20'))

print("== closed form vs series vs spectral integral ==")
for y in ['1e-6', '1e-3', '0.1', '0.5', '1', '2', '5', '10', '20', '40', '-3']:
    lc, ls = L_closed(y), L_series(y)
    if abs(mp.mpf(y)) >= mp.mpf('0.1'):   # nsum extrapolation of the slowly convergent series is not 30-digit below 0.1
        chk(f"y={y}: closed vs series", lc, ls, TOL_CF)
    if abs(mp.mpf(y)) <= 20:
        chk(f"y={y}: closed vs spectral", lc, L_spectral(y), TOL_INT)

print("== small-y continuity and decay rate ==")
chk("closed(1e-12) vs Lambda(0)", L_closed('1e-12'), 1/(12*pi**2), mp.mpf('1e-10'))
for y in [10, 20, 40, 80]:
    print(f"y={y}: Lambda*e^(y/2)*9pi^2 = {mp.nstr(L_closed(y)*mp.exp(mp.mpf(y)/2)*9*pi**2, 20)}  (thm:kernel(c): -> 1)")

print("== bounds of thm:kernel(c), monotonicity (d) on a grid ==")
ok = True; prev = None
for i in range(0, 401):
    y = mp.mpf(i)/10
    w = mp.exp(-y/2); L = L_closed(y)
    lo, hi = w*(4-w**2)/(36*pi**2), w/(9*pi**2)
    if not (lo - TOL_CF <= L <= hi + TOL_CF and abs(L - hi) <= w**3/(36*pi**2) + TOL_CF and L > 0): ok = False
    if prev is not None and not L < prev: ok = False
    prev = L
print("bounds (c) and strict decrease on y in [0,40] step 0.1:", "OK" if ok else "FAIL")
if not ok: fails.append("bounds/monotone")

print("== eq:net-Vint: int w^2/(cosh w + cosh a) dw = 2a(a^2+pi^2)/(3 sinh a) ==")
for a in ['0.01', '0.5', '1', '3', '10']:
    a = mp.mpf(a)
    lhs = 2*mp.quad(lambda w: w**2/(mp.cosh(w)+mp.cosh(a)), [0, a, a+5, a+30, mp.inf])
    chk(f"a={a}", lhs, 2*a*(a**2+pi**2)/(3*mp.sinh(a)), TOL_INT)

print("== Lambda from the definition: (1/4) Re iint |D|^2/nu e^{-i k_- y/2pi} dk dk' (eq:net-D1, eq:net-gQ) ==")
mp.mp.dps = 15   # nested quadrature: 15 digits suffice for TOL_2D
def Dsq_over_nu(u, v):   # u = kappa_-, v = kappa_+ ; |D|^2/nu, D of eq:net-D1 written via q_k - q_k'
    k, kp = (u+v)/2, (v-u)/2
    # stable forms: q(x)(1-q(x')) = 1/((1+e^x)(1+e^{-x'})),  q(k)-q(k') = -e^{k'} expm1(k-k') / ((1+e^k)(1+e^{k'}))
    nu = 1/((1+mp.exp(k))*(1+mp.exp(-kp))) + 1/((1+mp.exp(kp))*(1+mp.exp(-k)))
    dq = -mp.exp(kp)*mp.expm1(u)/((1+mp.exp(k))*(1+mp.exp(kp)))
    D = dq*v/(u*(u**2+4*pi**2))
    return D**2/nu
def inner(u):
    au = abs(u)
    return mp.quad(lambda v: Dsq_over_nu(u, v), [-mp.inf, -au-30, -au, 0, au, au+30, mp.inf])
def L_def(y):
    y = mp.mpf(y)
    g = lambda u: inner(u)*mp.cos(u*y/(2*pi))
    head = mp.quad(g, [mp.mpf('1e-8'), 1, 5, 20, 60, 200])
    tail = mp.quad(g, [200, mp.inf]) if y == 0 else mp.quadosc(g, [200, mp.inf], omega=y/(2*pi))
    return 2*(head + tail)/8   # even in u; [0,1e-8] contributes < 1e-17 (integrand bounded)
for y in ['0']:   # y != 0: see r4_kernel_def_scipy.py (oscillatory nested mpmath quadrature too slow)
    chk(f"y={y}: definition vs closed", L_def(y), L_closed(y), TOL_2D)
chk("iint |D|^2/nu = 1/(3pi^2)", 4*L_def(0), 1/(3*pi**2), TOL_2D)
mp.mp.dps = 30

print("== strict positive definiteness (thm:kernel(e)) ==")
import random
random.seed(4)
minev = mp.inf
for trial in range(200):
    M = random.randint(2, 8)
    ys = sorted(random.uniform(-6, 6) for _ in range(M))
    if trial % 4 == 0: ys = [0.0, 1e-3, 2e-3, 0.5][:M] + ys[4:]
    A = mp.matrix(M, M)
    for j in range(M):
        for k in range(M):
            A[j, k] = L_closed(ys[j]-ys[k])
    ev = min(mp.eigsy(A)[0])
    minev = min(minev, ev)
print("min eigenvalue over 200 random configurations:", mp.nstr(minev, 6), "OK" if minev > 0 else "FAIL")
if not minev > 0: fails.append("posdef")

print("== corner-calculus example, cor:vwz arithmetic ==")
k2 = lambda u: 2 + (u-2)/(1-(u-2))
chk("k^-_{2,1}(0) = 4/3", k2(mp.mpf(0)), mp.mpf(4)/3, TOL_CF)
for (a, b) in [(mp.mpf('0.3'), mp.mpf(1)), (mp.mpf('0.01'), mp.mpf('2.5'))]:
    t = a/b; L = 2*a+2*b
    bK = lambda x: x*(L-x)/L
    s1 = 2*(a+b)/(b*(a+2*b))
    chk(f"(a,b)=({a},{b}) P1 strength", s1*bK(a), t, TOL_CF)
    sg1, sg2 = 1/b, 2*a/(b*(a+b))
    chk("P2 zeta1", sg1*bK(a), t*(t+2)/(2*(t+1)), TOL_CF)
    chk("P2 zeta2", sg2*bK(a+b), t, TOL_CF)
    chk("P2 y_K(a)", mp.log(a/(L-a)), mp.log(t/(t+2)), TOL_CF)
    bK0 = (a+b-a)*(L-(a+b))/(L-a)
    chk("beta_K0(a+b)", bK0, b*(a+b)/(a+2*b), TOL_CF)
    chk("lower-bound strength", sg2*bK0, 2*t/(t+2), TOL_CF)
    z = a*(b+a)/((a+b)*(b+b+a))
    chk("VWZ x = a/(a+2b)", z, a/(a+2*b), TOL_CF)

print("== constants ==")
chk("(2 f2)^(-1/2) with f2=1/(12pi^2) = pi sqrt6", (2/(12*pi**2))**mp.mpf(-0.5), pi*mp.sqrt(6), TOL_CF)
chk("2 g_Q(D1)|r=1 = 1/(6pi^2)", 2*(mp.mpf(1)/4)*(1/(3*pi**2)), 2/(12*pi**2), TOL_CF)
print("FAILURES:", fails if fails else "none")
