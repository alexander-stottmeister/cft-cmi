"""R2 (REF-PM-2) independent checks of the closed forms of Section 3 (sec_fermion.tex).
Run: $PYTHON r2_closed_forms.py > r2_closed_forms.out   (PYTHON defaults to python3; needs mpmath)
Tolerances fixed before the run: TOL30 = 1e-25 for closed forms evaluated at 30 digits,
TOLQ = 1e-12 for quadratures of oscillatory/improper integrals at 30 digits."""
import mpmath as mp
mp.mp.dps = 30
TOL30 = mp.mpf('1e-25'); TOLQ = mp.mpf('1e-12')
pi = mp.pi
res = []
def rep(name, a, b, tol):
    d = abs(a - b); ok = d < tol
    res.append(ok)
    print(f"{name}: lhs={mp.nstr(a,25)} rhs={mp.nstr(b,25)} |diff|={mp.nstr(d,3)} tol={mp.nstr(tol,2)} {'PASS' if ok else 'FAIL'}")

# 1. tanh partial fractions (lem:fer-sinh, cited to Ahlfors): tanh z = sum_{n>=0} 2z/(z^2+(n+1/2)^2 pi^2)
for z in [mp.mpf('0.3'), mp.mpf('1.7'), mp.mpf('5'), mp.mpc('0.4','0.9')]:
    s = mp.nsum(lambda n: 2*z/(z**2 + (n+mp.mpf(1)/2)**2*pi**2), [0, mp.inf])
    rep(f"tanh partial fraction z={z}", s, mp.tanh(z), TOLQ)

# 2. lem:fer-sinh: int_0^inf sin(w t)/sinh t dt = (pi/2) tanh(pi w/2)
for w in [mp.mpf('0.5'), mp.mpf('2'), mp.mpf('-3.5')]:
    f = lambda t: mp.sin(w*t)/mp.sinh(t)
    I = mp.quadosc(f, [0, mp.inf], omega=abs(w))
    rep(f"lem:fer-sinh w={w}", I, pi/2*mp.tanh(pi*w/2), TOLQ)

# 3. prop:gB-fermion (i): int_0^inf y/(1+e^y) dy = pi^2/12
rep("(i) int y/(1+e^y)", mp.quad(lambda y: y/(1+mp.exp(y)), [0, mp.inf]), pi**2/12, TOLQ)

# 4. (ii): int_R v^2/(cosh(v/2)+cosh(u/2)) dv = 2u(u^2+4pi^2)/(3 sinh(u/2))
for u in [mp.mpf('0.2'), mp.mpf('1.3'), mp.mpf('7')]:
    I = mp.quad(lambda v: v**2/(mp.cosh(v/2)+mp.cosh(u/2)), [-mp.inf, 0, mp.inf])
    rep(f"(ii) u={u}", I, 2*u*(u**2+4*pi**2)/(3*mp.sinh(u/2)), TOLQ)

# 5. (iii): int_R tanh(u/2)/(u(u^2+4pi^2)) du = 1/pi^2
g = lambda u: (mp.tanh(u/2)/u if u != 0 else mp.mpf(1)/2)/(u**2+4*pi**2)
rep("(iii) int tanh(u/2)/(u(u^2+4pi^2))", 2*mp.quad(g, [0, 1, 10, mp.inf]), 1/pi**2, TOLQ)
# auxiliary: int dk/((k^2+a^2)(k^2+1)) = pi/(a(a+1)), a=2.5
a = mp.mpf('2.5')
rep("(iii) aux integral a=2.5", mp.quad(lambda k: 1/((k**2+a**2)*(k**2+1)), [-mp.inf, mp.inf]), pi/(a*(a+1)), TOLQ)
rep("(iii) telescoping sum", mp.nsum(lambda n: 8/((2*n+1)*(2*n+3)), [0, mp.inf]), mp.mpf(4), TOLQ)

# 6. final reduction: (1/2) int sinh^2(u/2)/(cosh(u/2) u^2 (u^2+4pi^2)^2) * [(ii)] du = 1/(3pi^2), evaluated
#    with the (ii)-integral computed numerically inside (independent of the closed form of (ii))
def inner(u):
    return mp.quad(lambda v: v**2/(mp.cosh(v/2)+mp.cosh(u/2)), [-mp.inf, -u-5, -u, 0, u, u+5, mp.inf])
def outer(u):
    return mp.sinh(u/2)**2/(mp.cosh(u/2)*u**2*(u**2+4*pi**2)**2)*inner(u)
mp.mp.dps = 20
val = 2*mp.mpf(1)/2*mp.quad(outer, [mp.mpf('1e-12'), 1, 5, 20, 60, mp.inf])
mp.mp.dps = 30
rep("iint |D1|^2/nu (1D reduction, nested quad)", val, 1/(3*pi**2), mp.mpf('1e-9'))

# 7. constants
Phi2 = 1/(12*pi**2)
rep("gB/8 with gB=2/(3pi^2), r=1", (2/(3*pi**2))/8, Phi2, TOL30)
rep("(2 Phi2)^(-1/2) = pi sqrt 6", (2*Phi2)**(-mp.mpf(1)/2), pi*mp.sqrt(6), TOL30)
print("values: 1/(12 pi^2) =", mp.nstr(Phi2, 30), "; pi sqrt 6 =", mp.nstr(pi*mp.sqrt(6), 30),
      "; 2/(3 pi^2) =", mp.nstr(2/(3*pi**2), 30))
print("ALL PASS" if all(res) else "SOME FAIL", f"({sum(res)}/{len(res)})")
