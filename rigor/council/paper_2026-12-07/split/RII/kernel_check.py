"""Independent check of the numbers in thm:kernel and the introduction of Paper II (RII, split round).
Closed form (b) vs Fourier integral (a) vs series (b); bounds (c); monotonicity (d); positive definiteness (e,
sampled); 2/(3 pi^2); cross-ratio identities. Tolerances fixed here: TOL_EQ = 1e-12 (relative), bounds must hold
with margin >= -1e-15. Usage: $PYTHON kernel_check.py > kernel_check.out   (mpmath, numpy)"""
import mpmath as mp, numpy as np
mp.mp.dps = 30; TOL_EQ = mp.mpf('1e-12')
pi = mp.pi
def lam_closed(y):
    y = mp.mpf(y)
    if y == 0: return 1/(12*pi**2)
    return (mp.cosh(y/2) - mp.sinh(y/2)**2*mp.log(mp.coth(abs(y)/4)))/(12*pi**2)
def lam_hat(p):
    p = mp.mpf(p)
    return 1/(48*pi) if p == 0 else mp.tanh(pi*p)/(48*pi**2*p*(1+p**2))
def lam_fourier(y):
    f = lambda p: lam_hat(p)*mp.cos(p*y)
    return 2*mp.quadosc(f, [0, mp.inf], omega=max(abs(mp.mpf(y)), mp.mpf('0.5'))) if y != 0 else 2*mp.quad(lam_hat, [0, 1, 10, mp.inf])
def lam_series(y):
    return mp.nsum(lambda n: mp.e**(-(n+mp.mpf(1)/2)*abs(y))/((n+mp.mpf(1)/2)*(1-(n+mp.mpf(1)/2)**2)), [0, mp.inf])/(24*pi**2)
worst = 0
for y in ['0', '0.01', '0.3', '1', '2.5', '6', '15']:
    y = mp.mpf(y); a, b, c = lam_closed(y), lam_series(y), lam_fourier(y)
    rel = max(abs(a-b), abs(a-c))/abs(a); worst = max(worst, rel)
    print(f'y={mp.nstr(y,4):>5}  closed={mp.nstr(a,15)}  series={mp.nstr(b,15)}  fourier={mp.nstr(c,15)}  maxrel={mp.nstr(rel,3)}')
print('closed=series=fourier within TOL_EQ:', worst < TOL_EQ)
print('Lambda(0)*12pi^2 =', mp.nstr(lam_closed(0)*12*pi**2, 20), ' limit y->0+ closed:', mp.nstr(lam_closed('1e-12')*12*pi**2, 15))
ys = np.concatenate([np.linspace(1e-6, 1, 400), np.linspace(1, 40, 800)])
mb = mm = mono = 1e9; prev = lam_closed(0)
for y in ys:
    L = lam_closed(y); w = mp.e**(-y/2)
    mb = min(mb, float(L - w*(4-w**2)/(36*pi**2)), float(w/(9*pi**2) - L))
    mm = min(mm, float(w**3/(36*pi**2) - abs(L - w/(9*pi**2))))
    mono = min(mono, float(prev - L)); prev = L
print('min margin of lower/upper bound (c):', mb, ' min margin of |L - w/9pi^2| <= w^3/36pi^2:', mm, ' min decrement (d):', mono)
rng = np.random.default_rng(1); mineig = 1e9
for trial in range(200):
    M = rng.integers(2, 7); y = np.sort(rng.uniform(-6, 6, M))
    G = np.array([[float(lam_closed(a-b)) for b in y] for a in y]); mineig = min(mineig, np.linalg.eigvalsh(G).min())
print('sampled min eigenvalue of [Lambda(y_j-y_k)] over 200 random configurations (M<=6):', mineig)
print('2/(3 pi^2) =', mp.nstr(2/(3*pi**2), 10), '  1/(12 pi^2) =', mp.nstr(1/(12*pi**2), 10))
lA, lB, lC = mp.mpf('0.7'), mp.mpf('1.3'), mp.mpf('0.45'); lBC = lB+lC; z = lA*lC/(lB*(lA+lB+lC))
print('z/(1+z) - lA lC/((lA+lB)(lB+lC)) =', mp.nstr(z/(1+z) - lA*lC/((lA+lB)*(lB+lC)), 5))
much = lambda x: (lA+lBC)*x/(lBC*(x+lA))
print('mu_ch(lB) - 1/(1+z) =', mp.nstr(much(lB) - 1/(1+z), 5), '  mu_ch(lBC) =', much(lBC), '  mu_ch(0) =', much(0))
