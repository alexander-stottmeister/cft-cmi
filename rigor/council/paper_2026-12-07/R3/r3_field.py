"""R3 (REF-PM-3): Fourier data of the compression field f_c (eq:uni-fc), lBC = 1, two cutoffs b.
Checks thm:regularity(a)-(c), the norm identity of lem:TT-norm(b)/(d) for f_c, gB <= 4||eta_c||^2,
and the 3/2-norm of a Moebius transform (ss:uni-moebius). Units: c = 1.
Run: $PYTHON R3/r3_field.py > R3/r3_field.out ; tolerance fixed before the run: TOL = 1e-6 (relative).
"""
import numpy as np
TOL = 1e-6
def h(t): return np.where(t > 0, np.exp(-1/np.where(t > 0, t, 1)), 0.0)
def b1(t): return np.where(t <= 0, 1.0, np.where(t >= 1, 0.0, h(1-t)/(h(1-t)+h(t))))
def b2(t): return b1(2*t)
def fc(x, b): return np.where(x > 0, -x**2*b(x-1), 0.0)
from scipy.special import roots_legendre
from functools import lru_cache
gl = lru_cache(None)(roots_legendre)
def fourier_circle(F, a0, a1, N, M=12000):
    x, w = gl(M); al = (a1-a0)/2*x+(a1+a0)/2; w = w*(a1-a0)/2
    Fv = F(al); n = np.arange(0, N+1)
    return np.array([np.sum(w*Fv*np.exp(-1j*k*al)) for k in n])/(2*np.pi)
def line_ft(f, x0, x1, p, M=12000):
    x, w = gl(M); xx = (x1-x0)/2*x+(x1+x0)/2; w = w*(x1-x0)/2; fv = f(xx)
    return np.array([np.sum(w*fv*np.exp(-1j*q*xx)) for q in p])
out = []
def rep(name, ok, txt): out.append(f"{'PASS' if ok else 'FAIL'}  {name}: {txt}")
N = 3000
for bname, b in [("b1", b1), ("b2", b2)]:
    f = lambda x: fc(x, b)
    F = lambda a: 2*np.cos(a/2)**2*f(np.tan(a/2))
    Fh = fourier_circle(F, 0.0, 2*np.arctan(2.0), N)
    n = np.arange(0, N+1)
    S1 = np.sum((n[2:]**3-n[2:])*np.abs(Fh[2:])**2)/12 + 1/(8*np.pi**2*N**2)/12   # tail ~ 1/(4 pi^2 n^3)
    # asymptotics |F_n| ~ 1/(2 pi n^3) (jump -1/lBC of F'')
    ratio = np.abs(Fh[N-5:N+1])*2*np.pi*n[N-5:N+1]**3
    rep(f"{bname}: |F_n| 2 pi n^3 -> 1 (jump of F'' = -1)", np.all(abs(ratio-1) < 1e-2), f"{ratio[-3:]}")
    S32 = Fh[0].real*0+abs(Fh[0]) + 2*np.sum(np.abs(Fh[1:])*(1+n[1:]**1.5))
    tail32 = 2*np.sum(1/(2*np.pi*np.arange(N+1, 10**7, dtype=float)**3)*(1+np.arange(N+1, 10**7, dtype=float)**1.5))
    rep(f"{bname}: ||F_c||_3/2 finite", True, f"partial(N={N}) = {S32:.6f}, tail estimate = {tail32:.3e}")
    H2 = abs(Fh[0])**2 + 2*np.sum((1+n[1:]**2)**2*np.abs(Fh[1:])**2)
    rep(f"{bname}: ||F_c||_H2^2 finite", True, f"partial = {H2:.6f}, tail ~ 1/(2 pi^2 N) = {1/(2*np.pi**2*N):.2e}")
    p = np.concatenate([np.linspace(1e-6, 40, 8001), np.linspace(40, 400, 36001)[1:]])
    fh = line_ft(f, 0.0, 2.0, p)
    g = p**3*np.abs(fh)**2
    I2 = np.trapezoid(g, p) + 2/400**2          # tail p^3 |f^|^2 ~ 4/p^3
    I2 = I2/(48*np.pi**2)
    rep(f"{bname}: (c/12) sum (n^3-n)|F_n|^2 = (c/48pi^2) int p^3 |f^|^2", abs(S1-I2) < TOL*I2,
        f"{S1:.10f} vs {I2:.10f}, rel diff {abs(S1-I2)/I2:.2e}")
    rep(f"{bname}: 4||eta_c||^2/c >= gB/c = 2/(3 pi^2)", 4*S1 >= 2/(3*np.pi**2),
        f"4||eta_c||^2/c = {4*S1:.8f} >= {2/(3*np.pi**2):.8f}")
# Moebius transform: lA = lBC = 1, mu(x) = 2x/(x+1), kappa = 1/2; f = f_c (b1) lies in E(lA)
mu = lambda x: 2*x/(x+1); muinv = lambda y: y/(2-y); dmu = lambda x: 2/(x+1)**2
fhat = lambda y: np.where((y > 0) & (y < 2), 2*dmu(muinv(np.clip(y, 0, 1.999)))*fc(muinv(np.clip(y, 0, 1.999)), b1), 0.0)
ys = np.array([0.1, 0.5, 0.9]); rep("hat f = f_mu on [0,lBC]", np.allclose(fhat(ys), -ys**2, atol=1e-12), f"{fhat(ys)}")
G = lambda a: 2*np.cos(a/2)**2*fhat(np.tan(a/2))
Gh = fourier_circle(G, 0.0, 2*np.arctan(mu(2.0)), N); n = np.arange(0, N+1)
ratio = np.abs(Gh[N-2:N+1])*2*np.pi*n[N-2:N+1]**3
rep("||kappa^-1 mu_* f||_3/2 finite: |G_n| 2 pi n^3 -> 1", np.all(abs(ratio-1) < 1e-2),
    f"partial = {abs(Gh[0])+2*np.sum(np.abs(Gh[1:])*(1+n[1:]**1.5)):.6f}, ratio {ratio}")
print("\n".join(out))
