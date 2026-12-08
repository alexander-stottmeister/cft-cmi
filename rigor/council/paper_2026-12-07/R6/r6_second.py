"""R6 second re-review, item 1: lem:Phi-additive in finite dimensions.
Tolerance fixed before the run: TOL = 1e-9 (absolute, on -log F).
(a) -log F from thm:qf-fidelity(1) vs direct Fock-space Tr|rho^1/2 sigma^1/2|, d=2,3.
(b) additivity: Q -> Q (x) 1_r, r=2,3: formula and Fock value equal r * one-block value.
(c) compressions E_n Q E_n along nested subspaces h_n (x) C^r: equal r * (r=1), monotone in n.
Run: $PYTHON R6/r6_second.py > R6/r6_second.out
"""
import numpy as np, scipy.linalg as sl
TOL = 1e-9
rng = np.random.default_rng(20261207)

def rand_Q(d):
    A = rng.normal(size=(d, d)) + 1j*rng.normal(size=(d, d))
    H = (A + A.conj().T)/2
    w, U = np.linalg.eigh(H)
    q = 0.05 + 0.9/(1+np.exp(-w))          # spectrum in (0.05,0.95)
    return (U*q) @ U.conj().T

def formula(Q1, Q2):
    G1 = Q1 @ np.linalg.inv(np.eye(len(Q1))-Q1)
    G2 = Q2 @ np.linalg.inv(np.eye(len(Q2))-Q2)
    t = np.linalg.eigvalsh((G1+G1.conj().T)/2)
    s = np.linalg.eigvalsh((G2+G2.conj().T)/2)
    R = sl.sqrtm((G1+G1.conj().T)/2)
    M = R @ G2 @ R
    tau = np.linalg.eigvalsh((M+M.conj().T)/2)
    return 0.5*np.log1p(t).sum()+0.5*np.log1p(s).sum()-np.log1p(np.sqrt(np.clip(tau, 0, None))).sum()

def jw(d):
    """annihilators a_i on 2^d dim Fock space (Jordan-Wigner)."""
    sz = np.diag([1., -1.]); a = np.array([[0., 1.], [0., 0.]]); I2 = np.eye(2)
    ops = []
    for i in range(d):
        m = np.array([[1.]])
        for j in range(d):
            m = np.kron(m, sz if j < i else (a if j == i else I2))
        ops.append(m)
    return ops

def fock_state(Q, ops):
    # rho = exp(-sum_ij K_ij a_i^* a_j)/Z with  <a_i^* a_j> = Q_ji
    d = len(Q)
    K = sl.logm(np.eye(d)-Q.T) - sl.logm(Q.T)   # K = log((1-Q^T)/Q^T)
    H = sum(K[i, j]*ops[i].conj().T @ ops[j] for i in range(d) for j in range(d))
    rho = sl.expm(-H); rho /= np.trace(rho)
    return (rho+rho.conj().T)/2, ops

def fock_neglogF(Q1, Q2):
    ops = jw(len(Q1))
    r1, _ = fock_state(Q1, ops); r2, _ = fock_state(Q2, ops)
    # check two-point function
    tp = np.array([[np.trace(r1 @ ops[i].conj().T @ ops[j]) for j in range(len(Q1))] for i in range(len(Q1))])
    err2 = min(np.abs(tp - Q1.T).max(), np.abs(tp - Q1).max())  # Q or its transpose (complex conjugate): -log F is invariant under conjugating both
    s1 = sl.sqrtm(r1); s2 = sl.sqrtm(r2)
    F = np.linalg.svd(s1 @ s2, compute_uv=False).sum()
    return -np.log(F), err2

def blk(Q, r):
    return np.kron(Q, np.eye(r))   # h (x) C^r, component index fastest

ok = True
def rep(name, val, ref):
    global ok
    dev = abs(val-ref); good = dev < TOL; ok &= good
    print(f"{name:52s} {val: .15f} ref {ref: .15f} dev {dev:.2e} {'OK' if good else 'FAIL'}")

for d in (2, 3):
    Q1, Q2 = rand_Q(d), rand_Q(d)
    f1 = formula(Q1, Q2); fk, e2 = fock_neglogF(Q1, Q2)
    print(f"d={d}: two-point check of Fock state: max err {e2:.1e}")
    rep(f"(a) d={d} formula vs Fock", f1, fk)
    for r in (2, 3):
        if d*r <= 9:
            fr, _ = fock_neglogF(blk(Q1, r), blk(Q2, r))
            rep(f"(b) d={d} r={r} Fock(Q(x)1_r) vs r*one-block", fr, r*f1)
        rep(f"(b) d={d} r={r} formula(Q(x)1_r) vs r*one-block", formula(blk(Q1, r), blk(Q2, r)), r*f1)

# (c) nested subspaces: h_n = span(e_1..e_n) of a d=6 space, tensored with C^r
d = 6; Q1, Q2 = rand_Q(d), rand_Q(d)
prev = {1: -1, 2: -1, 3: -1}
for n in range(1, d+1):
    one = formula(Q1[:n, :n], Q2[:n, :n])
    for r in (2, 3):
        rep(f"(c) n={n} r={r} compression vs r*(r=1)", formula(blk(Q1, r)[:n*r, :n*r], blk(Q2, r)[:n*r, :n*r]), r*one)
    mono = one >= prev[1]-TOL; ok &= mono; prev[1] = one
    print(f"    n={n} one-block -log F = {one:.12f} monotone non-decreasing: {mono}")
print("ALL PASS" if ok else "SOME FAIL")
