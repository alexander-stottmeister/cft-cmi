"""R1 checks, part A: closed forms of sec_prelim (mpmath, 30 digits).
Tolerances fixed before the run: TOL_EXACT = 1e-25 for identities, TOL_QUAD = 1e-12 for quadratures.
Run: PYTHON=${PYTHON:-python3}; $PYTHON rigor/council/paper_2026-12-07/R1/r1_checks_a.py
"""
import mpmath as mp
mp.mp.dps = 30
TOL_EXACT = mp.mpf('1e-25'); TOL_QUAD = mp.mpf('1e-12')
res = []
def chk(name, a, b, tol):
    d = abs(mp.mpc(a) - mp.mpc(b)); ok = d < tol
    res.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name}: |diff|={mp.nstr(d,3)} tol={mp.nstr(tol,2)}")

# lem:cross-ratio (a)-(c), random lengths
def cr(x1, x2, x3, x4): return (x3-x1)*(x4-x2)/((x3-x2)*(x4-x1))
for (lA, lB, lC, s, t) in [(mp.mpf('0.7'), mp.mpf('1.3'), mp.mpf('2.9'), mp.mpf('0.41'), mp.mpf('0.23')),
                           (mp.mpf(5), mp.mpf('0.2'), mp.mpf('0.05'), mp.mpf(3), mp.mpf('-1.1'))]:
    lBC = lB + lC; z = lA*lC/(lB*(lA+lB+lC)); zeta = lA*s/(lA+lBC); sst = lC/lB
    chk('cross-ratio (a)', 1+z, cr(-lA, 0, lB, lBC), TOL_EXACT)
    chk('cross-ratio (a) product form', 1+z, (lA+lB)*(lB+lC)/(lB*(lA+lB+lC)), TOL_EXACT)
    chk('cross-ratio (b)', 1+zeta, cr(-lA, 0, lBC/(1+s), lBC), TOL_EXACT)
    chk('cross-ratio (c) zeta=z s/s*', zeta, z*s/sst, TOL_EXACT)
    st = sst*(1+mp.e**(2*mp.pi*t))
    chk('cross-ratio (c) s_t', lA*st/(lA+lBC), z*(1+mp.e**(2*mp.pi*t)), TOL_EXACT)
    chk('I_s=AB at s*', lBC/(1+sst), lB, TOL_EXACT)
    # thm:LX: epsilon-difference formula, its limit, and the chord-length ratio X
    eps = mp.mpf('1e-3')
    G2 = lambda a1, b1, a2, b2: mp.log((a2-a1)*(b2-b1)/((a2-b1)*(b2-a1)))/6
    diff = G2(-lA, -eps, 0, lBC) - G2(-lA, -eps, 0, lB)
    chk('thm:LX eps-difference', diff, mp.log((lBC+eps)*(lA+lB)/((lA+lBC)*(lB+eps)))/6, TOL_EXACT)
    chk('thm:LX limit', mp.log(lBC*(lA+lB)/((lA+lBC)*lB))/6, mp.log(1+z)/6, TOL_EXACT)
    V = lambda x: (x-1j)/(x+1j)
    X = abs(V(lBC)-V(0))*abs(V(lB)-V(-lA))/(abs(V(lB)-V(0))*abs(V(lBC)-V(-lA)))
    chk('thm:LX chord ratio X=1+z', X, 1+z, TOL_EXACT)
    x, y = mp.mpf('0.37'), mp.mpf('-2.2')
    chk('V(x)-V(y) identity', V(x)-V(y), 2j*(x-y)/((x+1j)*(y+1j)), TOL_EXACT)

# lem:TT-norm (c): series identity, constants, Fourier identity
w = mp.mpc('0.31', '-0.52')
chk('sum (n^3-n) w^n = 6w^2/(1-w)^4', mp.nsum(lambda n: (n**3-n)*w**n, [2, mp.inf]), 6*w**2/(1-w)**4, TOL_EXACT)
chk('2c/(16pi^2)=c/(8pi^2)', 2/(16*mp.pi**2), 1/(8*mp.pi**2), TOL_EXACT)
chk('c/(8pi^2)/6=c/(48pi^2)', 1/(8*mp.pi**2)/6, 1/(48*mp.pi**2), TOL_EXACT)
e_, u_ = mp.mpf('0.3'), mp.mpf('-1.7')
chk('int p^3 e^{-p(eps+iu)} = 6(u-i eps)^-4', mp.quad(lambda p: p**3*mp.e**(-p*(e_+1j*u_)), [0, mp.inf]), 6*(u_-1j*e_)**(-4), TOL_QUAD)
r_ = mp.mpf('0.6'); x, y = mp.mpf('0.8'), mp.mpf('-0.45')
ex = lambda x: (1+1j*x)/(1-1j*x); wr = r_*mp.conj(ex(x))*ex(y); p_ = (1-r_)/(1+r_)
chk('w^2/(1-w)^4 = r^2(1+x^2)^2(1+y^2)^2/((1+r)^4 h^4)', wr**2/(1-wr)**4,
    r_**2*(1+x**2)**2*(1+y**2)**2/((1+r_)**4*(x-y-1j*p_*(1+x*y))**4), TOL_EXACT)
# circle sum vs line integral for f = exp(-x^2) (F smooth, flat at -1): (c/12) sum (n^3-n)|F_{-n}|^2 = (c/48pi^2) int p^3 |fhat|^2
f = lambda x: mp.e**(-x**2)
def Fm(n):  # \hat F_{-n} = (2/pi) int f e(x)^n /(1+x^2)^2 dx
    return 2/mp.pi*mp.quad(lambda x: f(x)*ex(x)**n/(1+x**2)**2, [-mp.inf, -2, 0, 2, mp.inf])
mp.mp.dps = 20
circ = sum((n**3-n)*abs(Fm(n))**2 for n in range(2, 70))/12
line = mp.quad(lambda p: p**3*mp.pi*mp.e**(-p**2/2), [0, mp.inf])/(48*mp.pi**2)
chk('lem:TT-norm (b)=(c),(d) for exp(-x^2), c=1', circ, line, mp.mpf('1e-10'))
mp.mp.dps = 30
# rem:pre-fermion-c
k = mp.mpf('2.3')
chk('int_0^k (2p-k)^2 dp = k^3/3', mp.quad(lambda p: (2*p-k)**2, [0, k]), k**3/3, TOL_QUAD)
chk('r/(4pi^2)*1/12 = r/(48pi^2)', 1/(4*mp.pi**2)/12, 1/(48*mp.pi**2), TOL_EXACT)
print('ALL PASS' if all(res) else 'SOME FAIL', len(res), 'checks')
