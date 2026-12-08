"""R6 second re-review, item 6: are the two definitions of g_Q equal?
 net (sec_networks eq:net-gQ): g_net(X) = (r/4) sum |X_ij|^2/nu_ij in the eigenbasis of Q (modular frame),
       nu_ij = q_i(1-q_j)+q_j(1-q_i);
 opt (sec_optimality after eq:opt-gap): g_opt(d) = sup_{tau herm != 0} (Tr tau d)^2 / (8 Tr(tau Q tau (1-Q))).
Finite dimensions: g_opt is computed by brute force (basis of hermitian matrices, Gram matrix of the quadratic form,
b^T M^{-1} b / 8), with no eigenbasis; plus a random-search lower bound. Q is generic (non-diagonal).
Also the r-component case Q (x) 1_r, d (x) 1_r: g_opt over ALL hermitian tau on C^{nr} vs r * g_net(one block).
Tolerance fixed before the run: TOL = 1e-10 (relative).  Run: $PYTHON R6/r6_gQ.py > R6/r6_gQ.out"""
import numpy as np
TOL = 1e-10; rng = np.random.default_rng(7)

def rand_herm(n):
    A = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); return (A+A.conj().T)/2

def rand_Q(n):
    w, U = np.linalg.eigh(rand_herm(n)); q = 0.02+0.96/(1+np.exp(-2*w)); return (U*q)@U.conj().T

def herm_basis(n):
    B = []
    for i in range(n):
        E = np.zeros((n, n), complex); E[i, i] = 1; B.append(E)
    for i in range(n):
        for j in range(i+1, n):
            E = np.zeros((n, n), complex); E[i, j] = E[j, i] = 1/np.sqrt(2); B.append(E)
            F = np.zeros((n, n), complex); F[i, j] = 1j/np.sqrt(2); F[j, i] = -1j/np.sqrt(2); B.append(F)
    return B

def g_opt(Q, d):
    n = len(Q); B = herm_basis(n); I = np.eye(n)
    M = np.array([[np.trace(Bi@Q@Bj@(I-Q)).real for Bj in B] for Bi in B]); M = (M+M.T)/2
    b = np.array([np.trace(Bi@d).real for Bi in B])
    return b@np.linalg.solve(M, b)/8, M, b

def g_net(Q, d, r=1):
    q, U = np.linalg.eigh(Q); X = U.conj().T@d@U
    nu = q[:, None]*(1-q[None, :])+q[None, :]*(1-q[:, None])
    return r/4*np.sum(np.abs(X)**2/nu)

ok = True
for n in (2, 3, 5):
    Q, d = rand_Q(n), rand_herm(n)
    go, M, b = g_opt(Q, d); gn = g_net(Q, d)
    rel = abs(go-gn)/gn; good = rel < TOL; ok &= good
    # random search: every tau gives a lower bound <= g_opt
    lb = max((b@t)**2/(8*t@M@t) for t in rng.normal(size=(20000, len(b))))
    ok &= lb <= go*(1+TOL)
    print(f"n={n}: g_opt={go:.14e} g_net(r=1)={gn:.14e} rel={rel:.1e} {'OK' if good else 'FAIL'}; random-search max {lb:.6e} <= g_opt")
    for r in (2, 3):
        if n*r <= 9:
            Qr, dr = np.kron(Q, np.eye(r)), np.kron(d, np.eye(r))
            gor, _, _ = g_opt(Qr, dr); rel = abs(gor-g_net(Q, d, r))/gor; good = rel < TOL; ok &= good
            print(f"   r={r}: g_opt(Q(x)1,d(x)1)={gor:.14e} (r/4)sum|X|^2/nu={g_net(Q, d, r):.14e} rel={rel:.1e} {'OK' if good else 'FAIL'}")
print("ALL PASS" if ok else "SOME FAIL")
