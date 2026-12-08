"""REF-KB-1208: independent checks for card phi-additive-global-bound-all-r.
Tolerances fixed before the run:
  TOL_ADD = 1e-10  (absolute, on -log F)   additivity  -logF(Q (x) 1_r) = r * -logF(Q)
  TOL_2PT = 1e-12  two-point function of the constructed Gibbs state equals the symbol
  Bernoulli check: (1-x)^r >= 1 - r x on 0 <= x < 1/r must hold with margin >= -1e-15.
Method (independent of R6/r6_second.py): rho_Q = exp(dGamma(log G))/Z built from Jordan-Wigner
annihilators and scipy expm of the quadratic generator; F = Tr|rho1^1/2 rho2^1/2| via singular values;
non-commuting random symbols; r copies realised as Q (x) 1_r on C^d (x) C^r (component index fastest
AND slowest ordering, to test that the mode ordering is irrelevant).
Run: $PYTHON rigor/council/paper_2026-12-07/REF-KB-1208/ref_additivity.py > rigor/council/paper_2026-12-07/REF-KB-1208/ref_additivity.out
"""
import numpy as np, scipy.linalg as sl, mpmath as mp
TOL_ADD, TOL_2PT = 1e-10, 1e-12
rng = np.random.default_rng(1208)

def jw(n):
    Z = np.diag([1., -1.]); I = np.eye(2); a = np.array([[0., 1.], [0., 0.]])
    ops = []
    for j in range(n):
        m = np.array([[1.]])
        for k in range(n):
            m = np.kron(m, Z if k < j else (a if k == j else I))
        ops.append(m)
    return ops

def rho_of(Q, ops):
    w, U = np.linalg.eigh(Q)
    L = U @ np.diag(np.log(w / (1 - w))) @ U.conj().T   # log G
    H = sum(L[i, j] * ops[i].conj().T @ ops[j] for i in range(len(ops)) for j in range(len(ops)))
    R = sl.expm(H); return R / np.trace(R).real

def psd_sqrt(R):
    w, U = np.linalg.eigh((R + R.conj().T) / 2); return U @ np.diag(np.sqrt(np.clip(w, 0, None))) @ U.conj().T

def mlogF_fock(Q1, Q2):
    ops = jw(Q1.shape[0]); r1, r2 = rho_of(Q1, ops), rho_of(Q2, ops)
    # two-point check: Tr(rho a_i^* a_j) = <e_j, Q e_i>  (i.e. Q_{ji})
    tp = np.array([[np.trace(r1 @ ops[i].conj().T @ ops[j]) for j in range(len(ops))] for i in range(len(ops))])
    err = np.abs(tp - Q1.T).max()
    assert err < TOL_2PT, err
    return -np.log(np.linalg.svd(psd_sqrt(r1) @ psd_sqrt(r2), compute_uv=False).sum())

def mlogF_formula(Q1, Q2):
    G1 = Q1 @ np.linalg.inv(np.eye(len(Q1)) - Q1); G2 = Q2 @ np.linalg.inv(np.eye(len(Q2)) - Q2)
    S = psd_sqrt(G1); tau = np.linalg.eigvalsh(S @ G2 @ S)
    return 0.5*np.log(np.linalg.eigvalsh(np.eye(len(Q1))+G1)).sum() + 0.5*np.log(np.linalg.eigvalsh(np.eye(len(Q2))+G2)).sum() - np.log(1+np.sqrt(np.clip(tau,0,None))).sum()

def rand_symbol(d):
    A = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d)); U, _ = np.linalg.qr(A)
    return U @ np.diag(rng.uniform(0.05, 0.95, d)) @ U.conj().T

ok = True
for d in (1, 2, 3):
    for trial in range(3):
        Q1, Q2 = rand_symbol(d), rand_symbol(d)
        one = mlogF_fock(Q1, Q2)
        for r in (2, 3):
            if d * r > 9: continue
            for order, f in (("Q(x)1", lambda Q: np.kron(Q, np.eye(r))), ("1(x)Q", lambda Q: np.kron(np.eye(r), Q))):
                Fk = mlogF_fock(f(Q1), f(Q2)); Fo = mlogF_formula(f(Q1), f(Q2))
                dev = max(abs(Fk - r*one), abs(Fo - r*one)); ok &= dev < TOL_ADD
                print(f"d={d} t={trial} r={r} {order}: one={one:.15f} Fock={Fk:.15f} formula={Fo:.15f} dev={dev:.2e} {'OK' if dev<TOL_ADD else 'FAIL'}")

# Bernoulli / comparison: B_new = -(r/2) log(1-x), B_old = -(1/2) log(1 - r x), x = zeta^2/(6 pi^2)
mp.mp.dps = 30
print("zeta, r, x, B_new=-(r/2)log(1-x), B_old=-(1/2)log(1-rx) (inf if rx>=1), B_new<=B_old")
for r in (1, 2, 3, 5):
    for zeta in (0.0, 0.5, 2.0, 4.0, mp.pi*mp.sqrt(6.0/r) - mp.mpf('1e-6'), 7.0, 7.69):
        x = mp.mpf(zeta)**2/(6*mp.pi**2)
        if x >= 1: continue
        Bn = -(r/mp.mpf(2))*mp.log(1-x); Bo = -mp.log(1-r*x)/2 if r*x < 1 else mp.inf
        good = Bn <= Bo + mp.mpf('1e-25'); ok &= bool(good)
        print(f"{float(zeta):.6f} {r} {float(x):.6f} {mp.nstr(Bn,12)} {mp.nstr(Bo,12)} {good}")
print("pi sqrt 6 =", mp.nstr(mp.pi*mp.sqrt(6), 12), " 1/(6 pi^2) =", mp.nstr(1/(6*mp.pi**2), 12), " 2*f2(r=1) =", mp.nstr(2/(12*mp.pi**2), 12))
print("ALL PASS" if ok else "SOME FAIL")
