"""R2 (REF-PM-2): independent finite-dimensional check of Phi(zeta)/zeta^2 -> 1/(12 pi^2) (thm:A, one component),
and of the global bounds (thm:linear-bound, thm:global-bound) against finite-dimensional LOWER bounds of Phi.
Method (own, not the paper's modular frame): half-line chart, lBC = 1, I = (-inf,1). Orthonormal indicator functions
of x-boxes [x_k, x_{k+1}] with x_k = 1 - exp(-tau_k), tau_k uniform in [-T, T] (step h). Matrices:
  Q_I : 1/2 delta_ij + (2 pi i)^-1 PV iint e_i(x) e_j(y)/(x-y)  (closed form via F(z) = z log|z| - z),
  Qtilde_s = W^* Q_{I_s} W : equal to Q_I on the A x A and BC x BC blocks (lem:fer-J), and on A x BC computed from the
  DEFINITION <e_i, P_+ W_{mu_s} e_j> = (2 pi i)^-1 iint e_i(x) mu_s'(v)^{1/2} e_j(v) / (x - mu_s(v)) dx dv  (no use of eq:fer-Rs).
Fidelity of the restricted quasi-free states by the product formula of thm:qf-fidelity(1), validated first against
explicit 2^n density matrices (Jordan-Wigner, Gibbs form). By lem:pre-fid-props(a) every finite-dimensional value is a
LOWER bound of Phi(zeta) (resolves only the modes in span of the boxes; cut off: tau outside [-T,T] and structure below h).
Tolerances fixed before the run: TOL_VAL = 1e-10 (validation), bounds checked as strict inequalities.
Run: $PYTHON r2_phi_small_zeta.py > r2_phi_small_zeta.out"""
import numpy as np
from scipy import integrate
from scipy.linalg import sqrtm, expm, logm
PI = np.pi
rng = np.random.default_rng(1)

def neglogF_formula(Q1, Q2):
    G1 = Q1 @ np.linalg.inv(np.eye(len(Q1)) - Q1); G2 = Q2 @ np.linalg.inv(np.eye(len(Q2)) - Q2)
    G1 = (G1 + G1.conj().T)/2; G2 = (G2 + G2.conj().T)/2
    w1, V1 = np.linalg.eigh(G1); R1 = (V1*np.sqrt(np.clip(w1, 0, None))) @ V1.conj().T
    t = w1; s = np.linalg.eigvalsh(G2); tau = np.linalg.eigvalsh(R1 @ G2 @ R1)
    return 0.5*np.sum(np.log1p(t)) + 0.5*np.sum(np.log1p(s)) - np.sum(np.log1p(np.sqrt(np.clip(tau, 0, None))))

# ---------- validation against explicit density matrices (n = 3 modes)
def jw(n):
    sm = np.array([[0, 1], [0, 0]], dtype=complex); Z = np.diag([1, -1]).astype(complex); I2 = np.eye(2)
    ops = []
    for k in range(n):
        M = np.array([[1]], dtype=complex)
        for j in range(n): M = np.kron(M, Z if j < k else (sm if j == k else I2))
        ops.append(M)
    return ops
def rand_Q(n):
    A = rng.normal(size=(n, n)) + 1j*rng.normal(size=(n, n)); H = (A + A.conj().T)/2
    w, V = np.linalg.eigh(H); return (V*(1/(1+np.exp(w)))) @ V.conj().T
n = 3; a = jw(n)
def rho_of(Q):
    H = logm((np.eye(n) - Q) @ np.linalg.inv(Q)); H = (H + H.conj().T)/2
    K = sum(H[i, j]*a[i].conj().T @ a[j] for i in range(n) for j in range(n))
    R = expm(-K); return R/np.trace(R)
maxdev = 0
for trial in range(3):
    Q1, Q2 = rand_Q(n), rand_Q(n); r1, r2 = rho_of(Q1), rho_of(Q2)
    tp = np.array([[np.trace(r1 @ a[i].conj().T @ a[j]) for j in range(n)] for i in range(n)])
    maxdev = max(maxdev, np.abs(tp - Q1.T).max())          # omega(a_i^* a_j) = <e_j, Q e_i> = Q_ji
    s1 = sqrtm(r1); F = np.trace(sqrtm(s1 @ r2 @ s1)).real
    maxdev = max(maxdev, abs(-np.log(F) - neglogF_formula(Q1, Q2)))
print(f"VALIDATION (3 modes, explicit 8x8 density matrices): max deviation {maxdev:.2e} tol 1e-10 "
      f"{'PASS' if maxdev < 1e-10 else 'FAIL'}")

# ---------- discretisation
Fz = lambda z: z*np.log(np.abs(z)) - z if z != 0 else 0.0
def box_PV(a, b, c, d):            # iint_[a,b]x[c,d] dx dy /(x-y), PV if overlapping only on the diagonal box
    return Fz(b-c) - Fz(a-c) - Fz(b-d) + Fz(a-d)
def build(T, h, s):
    tau = np.arange(-T, T + 1e-12, h); x = 1 - np.exp(-tau)
    lo, hi = x[:-1], x[1:]; w = hi - lo; N = len(w)
    Q = np.zeros((N, N), dtype=complex)
    for i in range(N):
        Q[i, i] = 0.5
        for j in range(N):
            if i != j: Q[i, j] = box_PV(lo[i], hi[i], lo[j], hi[j])/(2j*PI*np.sqrt(w[i]*w[j]))
    Qt = Q.copy()
    iA = [i for i in range(N) if hi[i] <= 0]; iB = [j for j in range(N) if lo[j] >= 0]
    mu = lambda v: v/(1 + s*v); dmu = lambda v: 1/(1 + s*v)**2
    for i in iA:
        for j in iB:
            f = lambda v: np.sqrt(dmu(v))*(np.log(abs(hi[i] - mu(v))) - np.log(abs(lo[i] - mu(v))))
            val = integrate.quad(f, lo[j], hi[j], epsabs=1e-14, epsrel=1e-12, limit=200)[0]
            Qt[i, j] = val/(2j*PI*np.sqrt(w[i]*w[j])); Qt[j, i] = np.conj(Qt[i, j])
    return Q, Qt, N
Phi2 = 1/(12*PI**2)
print(f"claimed Phi_2 = 1/(12 pi^2) = {Phi2:.12f}")
for (T, h) in [(6.0, 0.5), (8.0, 0.25), (10.0, 0.125)]:
    for zeta in [0.05, 0.1, 0.2]:
        Q, Qt, N = build(T, h, zeta)
        e1, e2 = np.linalg.eigvalsh(Q), np.linalg.eigvalsh(Qt)
        val = neglogF_formula(Q, Qt)
        print(f"T={T} h={h} N={N} zeta={zeta}: spec Q in [{e1.min():.2e},{e1.max():.6f}], spec Qt in "
              f"[{e2.min():.2e},{e2.max():.6f}]; Phi_n/zeta^2 = {val/zeta**2:.8f} (ratio to Phi_2: {val/zeta**2/Phi2:.5f})")
# ---------- bounds (lower bounds Phi_n must not exceed the proved upper bounds), one component
T, h = 8.0, 0.25
for zeta in [1.0, 3.0, 7.0]:
    Q, Qt, N = build(T, h, zeta); val = neglogF_formula(Q, Qt)
    rho = np.log1p(zeta)/(2*PI); lin = rho/(1 - rho) if rho < 1 else np.inf
    glob = -0.5*np.log(1 - 2*Phi2*zeta**2)
    print(f"zeta={zeta}: Phi_n={val:.6e} <= global bound {glob:.6e}: {val < glob}; <= linear bound {lin:.6e}: {val < lin}")
