"""R4: Lambda(y) from its definition (1/8) int du cos(u y/2pi) int dv |D1|^2/nu, double precision (scipy),
compared with the closed form eq:net-kernel-closed. Tolerance fixed before the run: TOL = 1e-8 (relative to Lambda(0)).
Independent of lem:net-fiber (inner integral done numerically). Run: $PYTHON r4_kernel_def_scipy.py > r4_kernel_def_scipy.out"""
import numpy as np
from scipy.integrate import quad
TOL = 1e-8
def f(u, v):
    k, kp = (u+v)/2, (v-u)/2
    lg = lambda x: np.logaddexp(0, x)            # log(1+e^x)
    nu = np.exp(-lg(k)-lg(-kp)) + np.exp(-lg(kp)-lg(-k))
    # q_k - q_k' = (e^{k'}-e^{k})/((1+e^k)(1+e^{k'})) = e^{k} expm1(-u)/(...) ; only u>0 is used
    dq = np.exp(k-lg(k)-lg(kp))*np.expm1(-u)
    D = dq*v/(u*(u**2+4*np.pi**2))
    r = D*D/nu
    return r if np.isfinite(r) else 0.0   # only at |v| -> inf, where the true integrand underflows to 0
def inner(u):
    a = abs(u)
    pts = [-np.inf, -a-40, -a, 0, a, a+40, np.inf]
    return sum(quad(lambda v: f(u, v), pts[i], pts[i+1], epsabs=1e-16, epsrel=1e-12, limit=200)[0] for i in range(6))
def L_def(y, U=4000.0):
    g = lambda u: inner(u)*np.cos(u*y/(2*np.pi))
    head = quad(g, 1e-9, U, limit=4000, epsabs=1e-15, epsrel=1e-12)[0]
    # tail: inner(u) = (2/3) tanh(u/2)/(u(u^2+4pi^2)) + O(e^{-u/2}) for u>U (fiber lemma used ONLY for this tail, |tail| < 3e-9)
    tail = quad(lambda u: (2/3)/(u*(u*u+4*np.pi**2))*np.cos(u*y/(2*np.pi)), U, np.inf, limit=4000)[0] if y == 0 else \
           quad(lambda u: (2/3)/(u*(u*u+4*np.pi**2)), U, np.inf, weight='cos', wvar=y/(2*np.pi))[0]
    return 2*(head+tail)/8
def L_cf(y):
    y = abs(y); return (np.cosh(y/2)-np.sinh(y/2)**2*np.log(1/np.tanh(y/4)))/(12*np.pi**2)
L0 = 1/(12*np.pi**2); bad = 0
for y in [0.0, 0.5, 1.0, 4.0]:
    a = L_def(y); b = L0 if y == 0 else L_cf(y); d = abs(a-b)/L0; ok = d < TOL; bad += not ok
    print(f"y={y}: definition={a:.15e} closed={b:.15e} |diff|/Lambda(0)={d:.2e} tol={TOL} {'OK' if ok else 'FAIL'}")
print("FAILURES:", bad)
