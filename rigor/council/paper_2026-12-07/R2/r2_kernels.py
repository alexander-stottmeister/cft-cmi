"""R2 (REF-PM-2): independent checks of thm:trace-norm (trace norm of R_s), eq:fer-kernel (lem:fer-D1(2))
and the 2D integral of prop:gB-fermion.  Run: $PYTHON r2_kernels.py > r2_kernels.out  (numpy, scipy)
Tolerances fixed before the run: TOL_TN = 1e-4 (Nystrom trace norm, graded Gauss-Legendre),
TOL_K = 1e-7 (2D Fourier integral of the x-space kernel, domain truncated at 40 -> tail < 1e-8),
TOL_2D = 1e-6 (2D integral of |D1|^2/nu, adaptive cubature on a truncated square)."""
import numpy as np
from scipy import integrate
PI = np.pi
ok_all = []
def rep(name, a, b, tol):
    d = abs(a - b); ok = d < tol; ok_all.append(ok)
    print(f"{name}: computed={a!r} claimed={b!r} |diff|={d:.3e} tol={tol:.0e} {'PASS' if ok else 'FAIL'}")

# ---- (D) thm:trace-norm: ||R_s||_1 = (1/2) log(1+zeta), zeta = lA s/(lA+lBC), kernel eq:fer-Rs
def graded_nodes(L, npan=40, q=0.6, ng=16):
    x, w = np.polynomial.legendre.leggauss(ng)
    edges = [L * q**k for k in range(npan)][::-1]; edges = [0.0] + edges
    X, W = [], []
    for a, b in zip(edges[:-1], edges[1:]):
        X.append((b-a)/2*x + (a+b)/2); W.append((b-a)/2*w)
    return np.concatenate(X), np.concatenate(W)
for (lA, lBC, s) in [(2.0, 1.0, 1.5), (0.7, 1.3, 0.4), (5.0, 2.0, 6.0)]:
    zeta = lA*s/(lA+lBC)
    u, wu = graded_nodes(lA); v, wv = graded_nodes(lBC)
    U, V = np.meshgrid(u, v, indexing='ij')
    R = s*U*V/((U+V)*(lBC*(U+V)+s*U*V))
    M = np.sqrt(wu)[:, None]*R*np.sqrt(wv)[None, :]
    sv = np.linalg.svd(M, compute_uv=False)
    rep(f"thm:trace-norm ||R_s||_1, (lA,lBC,s)=({lA},{lBC},{s}), zeta={zeta:.4f}", sv.sum(), 0.5*np.log1p(zeta), 1e-4)

# ---- (B) eq:fer-kernel from the x-space kernel of lem:fer-D1(1): -xy/(y-x)^2 with Jacobian, x=1-e^a, y=1-e^-b
def kx(a, b):
    x = 1-np.exp(a); y = 1-np.exp(-b)
    return (-x*y/(y-x)**2)*np.exp((a-b)/2)
def D_numeric(k, kp, T=40.0):
    # block tau=-a<0<tau'=b: K=(i/2pi) kx(a,b), phase e^{-i k tau/2pi} e^{i k' tau'/2pi} = e^{i(k a + k' b)/2pi}
    # block tau=b>0>tau'=-a: K=-(i/2pi) kx(a,b), phase e^{-i k b/2pi} e^{-i k' a/2pi}
    def f(b, a):
        c1 = (1j/(2*PI))*kx(a, b)*np.exp(1j*(k*a+kp*b)/(2*PI))
        c2 = (-1j/(2*PI))*kx(a, b)*np.exp(-1j*(k*b+kp*a)/(2*PI))
        return (c1+c2)/(2*PI)**2
    re = integrate.dblquad(lambda b, a: f(b, a).real, 0, T, 0, T, epsabs=1e-11, epsrel=1e-10)[0]
    im = integrate.dblquad(lambda b, a: f(b, a).imag, 0, T, 0, T, epsabs=1e-11, epsrel=1e-10)[0]
    return re, im
def D_closed(k, kp):
    q = lambda t: 1/(1+np.exp(t)); u = k-kp; v = k+kp
    return (q(k)-q(kp))*v/(u*(u**2+4*PI**2))
for (k, kp) in [(1.0, -0.5), (3.0, 0.7), (-2.0, 4.0), (0.3, 0.2)]:
    re, im = D_numeric(k, kp)
    rep(f"eq:fer-kernel Re D1({k},{kp})", re, D_closed(k, kp), 1e-7)
    rep(f"eq:fer-kernel Im D1({k},{kp}) (claimed real)", im, 0.0, 1e-7)

# ---- (C) 2D integral of |D1|^2/nu over R^2 = 1/(3 pi^2)   (prop:gB-fermion)
from scipy.special import expit, log_expit
def integrand(kp, k):
    # numerically stable |D1|^2/nu from the kappa-form (q_k = expit(-k), 1-q_k = expit(k)); no (u,v) reduction used
    if k == kp: return 0.0
    u = k-kp; v = k+kp
    dq = (expit(-k)-expit(-kp)) if v > 0 else (expit(kp)-expit(k))
    if dq == 0.0: return 0.0
    lognu = np.logaddexp(log_expit(-k)+log_expit(kp), log_expit(-kp)+log_expit(k))
    return np.exp(2*np.log(abs(dq)) - lognu)*v**2/(u**2*(u**2+4*PI**2)**2)
L = 120.0
val = integrate.dblquad(integrand, -L, L, -L, L, epsabs=1e-12, epsrel=1e-11)[0]
# tail outside the square: |D1|^2/nu ~ 1/(u^2 (u^2+4pi^2)^2) * v^2 ... estimated by enlarging L
val2 = integrate.dblquad(integrand, -2*L, 2*L, -2*L, 2*L, epsabs=1e-12, epsrel=1e-11)[0]
val3 = integrate.dblquad(integrand, -4*L, 4*L, -4*L, 4*L, epsabs=1e-12, epsrel=1e-11)[0]
print(f"2D integral on [-L,L]^2, L=120,240,480: {val!r}, {val2!r}, {val3!r}")
d1, d2 = val2-val, val3-val2
print(f"increments {d1:.4e}, {d2:.4e}, ratio {d1/d2:.4f} (1/L^2 tail predicts 4)")
rep("prop:gB-fermion iint |D1|^2/nu (2D, raw, L=480)", val3, 1/(3*PI**2), 1e-6)
ext = val3 + d2/3   # Richardson in the measured variable 1/L^2
rep("prop:gB-fermion iint |D1|^2/nu (2D, 1/L^2-extrapolated)", ext, 1/(3*PI**2), 1e-6)
print("ALL PASS" if all(ok_all) else "SOME FAIL", f"({sum(ok_all)}/{len(ok_all)})")
