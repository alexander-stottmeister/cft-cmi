"""R5 referee checks for sec_optimality.tex / sec_outlook.tex (independent of the authors' code).
Run: $PYTHON R5/r5_checks.py > R5/r5_checks.out   (from the council directory)
Tolerances fixed before the run: closed forms compared at 30 digits with tol 1e-25;
identities in random finite-dimensional tests tol 1e-9; inequalities counted as violated if off by > 1e-10.
"""
import numpy as np, mpmath as mp
mp.mp.dps = 40
TOL_CF, TOL_ID, TOL_INEQ = mp.mpf('1e-25'), 1e-9, 1e-10
print("== (A) closed forms (30 digits)")
f2 = 1/(12*mp.pi**2)
print("f2 = 1/(12 pi^2)          =", mp.nstr(f2, 30), " quoted 0.0084434 ->", mp.nstr(f2, 5))
print("(2 f2)^(-1/2)             =", mp.nstr((2*f2)**-0.5, 30))
print("pi sqrt 6                 =", mp.nstr(mp.pi*mp.sqrt(6), 30), " equal:", abs((2*f2)**-0.5-mp.pi*mp.sqrt(6)) < TOL_CF)
print("g_B = 8 f2 = 2/(3 pi^2)   =", mp.nstr(8*f2, 30), " equal:", abs(8*f2-2/(3*mp.pi**2)) < TOL_CF)
print("g_B/4 = 2 f2 = 1/(6pi^2)  :", abs(8*f2/4-1/(6*mp.pi**2)) < TOL_CF)
print("pi^2 f2 = 1/12            =", mp.nstr(mp.pi**2*f2, 30), " quoted 0.08333")
print("ratio Phi(2z)/Phi(z) -> 4 : (2z)^2/z^2 =", 4)
for lam in [0, 0.5, 1, 1.5]:
    t = mp.mpf(lam)/2
    print(f"lambda={lam}: limit -logF/z^2 = f2*((1+e^(2pi t))^2+(1+e^(-2pi t))^2) =",
          mp.nstr(f2*((1+mp.e**(2*mp.pi*t))**2+(1+mp.e**(-2*mp.pi*t))**2), 12),
          " 1+e^(2pi|t|) =", mp.nstr(1+mp.e**(2*mp.pi*abs(t)), 8))
print("rem:numerics(3): x<=0.1 means z<=1/9; largest recovery variable at lambda=1.5: z(1+e^{2pi*0.75}) =",
      mp.nstr(mp.mpf(1)/9*(1+mp.e**(2*mp.pi*0.75)), 8))

rng = np.random.default_rng(20261207)
def rand_rho(n, rank=None):
    G = rng.normal(size=(n, rank or n)) + 1j*rng.normal(size=(n, rank or n))
    r = G @ G.conj().T; return r/np.trace(r).real
def sqrtm_h(A):
    w, U = np.linalg.eigh(A); return (U*np.sqrt(np.clip(w, 0, None))) @ U.conj().T
def fid(r, s):
    return np.sum(np.linalg.svd(sqrtm_h(r) @ sqrtm_h(s), compute_uv=False))

print("== (B) lem:single-observable (1),(2) on random M_n states, d'=d")
viol1 = viol2 = tested1 = 0
for trial in range(4000):
    n = rng.integers(2, 6)
    phi = rand_rho(n);
    # psi close to phi
    eps = 10**rng.uniform(-3, 0)
    psi = (1-eps)*phi + eps*rand_rho(n); psi /= np.trace(psi).real
    H = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); O = (H+H.conj().T)/2
    m = np.trace(phi@O).real; d = m-np.trace(psi@O).real
    if d < 0: O = -O; m = -m; d = -d
    Om = O-m*np.eye(n); R = np.linalg.norm(Om, 2); Vp = np.trace(psi@Om@Om).real
    F = fid(phi, psi)
    if d > 0 and d*R < 2*Vp:
        tested1 += 1
        rhs = d**2/(8*Vp)*(1-d*R/Vp)
        if 1-F < rhs-TOL_INEQ: viol1 += 1
    if np.trace(psi@Om@Om).real > np.trace(phi@Om@Om).real+2*R**2*np.sqrt(max(0, 1-F**2))+TOL_INEQ: viol2 += 1
print(f"(1): tested {tested1}, violations {viol1};  (2): tested 4000, violations {viol2}")

print("== (C) thm:all-channel Step 1: Var_omega(T(tau)) = Tr(tau Q tau (1-Q)), spec(T) in interval of length ||tau||_1")
def jw(n):
    Z = np.diag([1, -1]).astype(complex); s = np.array([[0, 1], [0, 0]], dtype=complex); I2 = np.eye(2)
    cs = []
    for j in range(n):
        M = np.array([[1]], dtype=complex)
        for k in range(n): M = np.kron(M, Z if k < j else (s if k == j else I2))
        cs.append(M)
    return cs
maxdev_two = maxdev_var = 0.0; spec_viol = 0
for trial in range(60):
    n = int(rng.integers(2, 5)); c = jw(n); D = 2**n
    W, _ = np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))
    q = rng.uniform(0.05, 0.95, size=n); Q = (W*q) @ W.conj().T
    a = lambda f: sum(np.conj(f[j])*c[j] for j in range(n))   # antilinear in f
    rho = np.eye(D, dtype=complex)
    for k in range(n):
        b = a(W[:, k]); nk = b.conj().T @ b
        rho = rho @ (q[k]*nk + (1-q[k])*(np.eye(D)-nk))
    om = lambda X: np.trace(rho @ X)
    for j in range(n):
        for k in range(n):
            e_j = np.eye(n)[:, j]; e_k = np.eye(n)[:, k]
            maxdev_two = max(maxdev_two, abs(om(a(e_j).conj().T @ a(e_k)) - e_k.conj() @ Q @ e_j))
    Fr, _ = np.linalg.qr(rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)))
    tr = rng.normal(size=n); tau = (Fr*tr) @ Fr.conj().T
    T = sum(tr[r]*a(Fr[:, r]).conj().T @ a(Fr[:, r]) for r in range(n))
    var = (om(T@T) - om(T)**2).real
    maxdev_var = max(maxdev_var, abs(var - np.trace(tau@Q@tau@(np.eye(n)-Q)).real))
    ev = np.linalg.eigvalsh((T+T.conj().T)/2)
    lo, hi = np.sum(np.minimum(tr, 0)), np.sum(np.maximum(tr, 0))
    if ev.min() < lo-TOL_ID or ev.max() > hi+TOL_ID: spec_viol += 1
print(f"two-point convention max dev {maxdev_two:.2e}; variance identity max dev {maxdev_var:.2e} (tol {TOL_ID}); spectrum violations {spec_viol}/60")

print("== (D) prop:qf-channels (2),(3): (X,Z) in C_qf(R) => 0 <= Q_rec <= 1; convexity of C_qf")
def rand_contr(p, r, s=1.0):
    X = rng.normal(size=(p, r))+1j*rng.normal(size=(p, r)); return s*X/np.linalg.norm(X, 2)
def rand_01(p):
    U, _ = np.linalg.qr(rng.normal(size=(p, p))+1j*rng.normal(size=(p, p))); return (U*rng.uniform(0, 1, p)) @ U.conj().T
def feasible(na, nb, nbc):
    Qab = rand_01(na+nb); R = Qab[na:, na:]
    X = rand_contr(nbc, nb, rng.uniform(0, 1)); P = np.eye(nbc)-X@X.conj().T
    Ph = sqrtm_h(P); Y = Ph @ rand_01(nbc) @ Ph; Z = X@R@X.conj().T + Y
    return Qab, R, X, Z
def in_C(R, X, Z):
    lo = np.linalg.eigvalsh(Z - X@R@X.conj().T).min(); hi = np.linalg.eigvalsh(np.eye(len(Z))-Z-X@(np.eye(len(R))-R)@X.conj().T).min()
    return min(lo, hi)
viol = 0; worst = 0
for trial in range(3000):
    na, nb, nbc = (int(v) for v in rng.integers(1, 5, size=3))
    Qab, R, X, Z = feasible(na, nb, nbc)
    Qrec = np.block([[Qab[:na, :na], Qab[:na, na:]@X.conj().T], [X@Qab[na:, :na], Z]])
    e = np.linalg.eigvalsh(Qrec); worst = min(worst, e.min(), 1-e.max())
    if e.min() < -TOL_INEQ or e.max() > 1+TOL_INEQ: viol += 1
print(f"Q_rec bounds: violations {viol}/3000, worst margin {worst:.2e}")
cviol = 0
for trial in range(2000):
    nb, nbc = (int(v) for v in rng.integers(1, 5, size=2)); R = rand_01(nb)
    X0 = rand_contr(nbc, nb, rng.uniform(0, 1)); P0 = sqrtm_h(np.eye(nbc)-X0@X0.conj().T); Z0 = X0@R@X0.conj().T + P0@rand_01(nbc)@P0
    X1 = rand_contr(nbc, nb, rng.uniform(0, 1)); P1 = sqrtm_h(np.eye(nbc)-X1@X1.conj().T); Z1 = X1@R@X1.conj().T + P1@rand_01(nbc)@P1
    t = rng.uniform(); 
    if in_C(R, (1-t)*X0+t*X1, (1-t)*Z0+t*Z1) < -TOL_INEQ: cviol += 1
print(f"convexity of C_qf(R): violations {cviol}/2000")
