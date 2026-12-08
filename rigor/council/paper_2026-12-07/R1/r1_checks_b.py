"""R1 checks, part B: one-particle and finite-dimensional checks of sec_prelim (numpy/mpmath).
Tolerances fixed before the run: TOL = 1e-10 (linear algebra, pointwise), TOL_SV = 5e-3 (relative, second variation at s=1e-3).
Run: PYTHON=${PYTHON:-python3}; $PYTHON rigor/council/paper_2026-12-07/R1/r1_checks_b.py
"""
import numpy as np, mpmath as mp, scipy.linalg as sl
rng = np.random.default_rng(7); TOL = 1e-10; TOL_SV = 5e-3; res = []
def chk(name, d, tol):
    ok = bool(d < tol); res.append(ok); print(f"{'PASS' if ok else 'FAIL'} {name}: dev={d:.3e} tol={tol:.1e}")
# lem:moebius-vacuum: W_S g_w = w^{-1} g_{-1/w}; rotation eigenvectors e_n^pm
WS = lambda f: (lambda y: -f(-1/y)/y)
for w in [0.3+1.1j, -2+0.4j, 0.7-0.9j]:
    g = lambda y, w=w: 1/(y-w); ys = np.array([-3.1, -0.2, 0.5, 4.0])
    chk(f'W_S g_w = g_(-1/w)/w, w={w}', np.max(abs(WS(g)(ys) - (1/w)/(ys+1/w))), TOL)
def Wt(M, f):
    a, b, c, d = M.ravel(); return lambda y: f((d*y-b)/(a-c*y))/(a-c*y)
th = 0.83; Mth = np.array([[np.cos(th/2), np.sin(th/2)], [-np.sin(th/2), np.cos(th/2)]]); ys = np.linspace(-5, 5, 7)
for n in range(3):
    ep = lambda y, n=n: (y+1j)**n/(y-1j)**(n+1)/np.sqrt(np.pi); em = lambda y, n=n: (y-1j)**n/(y+1j)**(n+1)/np.sqrt(np.pi)
    chk(f'W_Mtheta e_{n}^+ = e^(+i(n+1/2)th) e_{n}^+', np.max(abs(Wt(Mth, ep)(ys) - np.exp(1j*(n+.5)*th)*ep(ys))), TOL)
    chk(f'W_Mtheta e_{n}^- = e^(-i(n+1/2)th) e_{n}^-', np.max(abs(Wt(Mth, em)(ys) - np.exp(-1j*(n+.5)*th)*em(ys))), TOL)
# product rule W_M W_N = W_MN
M1 = np.array([[2., 1.], [3., 2.]]); M2 = np.array([[1., -2.], [1., -1.]]); f0 = lambda y: np.exp(-y**2)*(1+1j*y)
chk('W_M W_N = W_MN', np.max(abs(Wt(M1, Wt(M2, f0))(ys+0.01) - Wt(M1@M2, f0)(ys+0.01))), TOL)
# counterexample mu=-1/x, f=1/(x-i): positive-root push-forward h=-sgn(y)/(1+iy) has a P_- (p>0) component;
# signed W_S f = 1/(1+iy) has none. hat h(p) = 2i int_0^oo (sin py + y cos py)/(1+y^2) dy for p>0 (derived in report).
mp.mp.dps = 20
hh = lambda p: 2j*mp.quadosc(lambda y: (mp.sin(p*y)+y*mp.cos(p*y))/(1+y**2), [0, mp.inf], omega=p)
vals = [abs(hh(mp.mpf(p))) for p in (0.5, 1, 2)]
print('  |hat h(p)| at p=0.5,1,2 (p>0 part of W_mu f):', [mp.nstr(v, 6) for v in vals])
chk('counterexample: P_- W_mu f != 0 (1/|hat h(1)| small)', float(1/vals[1]), 1e3)
hs = lambda p: mp.quadosc(lambda y: mp.cos(p*y)/(1+y**2) - mp.sin(p*y)*y/(1+y**2), [0, mp.inf], omega=p)  # Re of int e^{-ipy}/(1+iy) over R /2
chk('signed W_S f = 1/(1+iy) has hat=0 at p=1 (real part check)', float(abs(hs(1))), 1e-8)
# prop:fermion-BW Step 3: W_t T_{-a} W_t^* = T_{-e^{-2 pi t} a}
t, a = 0.17, 0.9; Wt_ = lambda f: (lambda y: np.exp(np.pi*t)*f(np.exp(2*np.pi*t)*y)); Wts = lambda f: (lambda y: np.exp(-np.pi*t)*f(np.exp(-2*np.pi*t)*y))
Tm = lambda b, f: (lambda y: f(y+b))
chk('Borchers conjugation', np.max(abs(Wt_(Tm(a, Wts(f0)))(ys) - Tm(np.exp(-2*np.pi*t)*a, f0)(ys))), TOL)
# Finite-dim standard form: H = M_n (HS), M = left mult., M' = right mult., Omega = rho^{1/2}, J X = X^*, Delta X = rho X rho^{-1}
n = 3
def rdm():
    A = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); r = A@A.conj().T + 0.3*np.eye(n); return r/np.trace(r).real
rho = rdm(); lam, U = np.linalg.eigh(rho); Om = U@np.diag(np.sqrt(lam))@U.conj().T
def fDelta(X, f):  # f(Delta) X in eigenbasis: entry (i,j) multiplied by f(lam_i/lam_j)
    Y = U.conj().T@X@U; return U@(Y*f(lam[:, None]/lam[None, :]))@U.conj().T
ip = lambda X, Y: np.trace(X.conj().T@Y)
herm = []
for i in range(n):
    for j in range(n):
        E = np.zeros((n, n), complex)
        if i == j: E[i, i] = 1
        elif i < j: E[i, j] = E[j, i] = 1
        else: E[i, j] = 1j; E[j, i] = -1j
        herm.append(E)
xi = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)); xi -= 1j*np.imag(ip(Om, xi))*Om  # Im<Omega,xi>=0
real = lambda X: np.concatenate([X.real.ravel(), X.imag.ravel()])
B = np.array([real(Om@E) for E in herm]).T          # R_{M'} = span_R {Omega b}
coef = np.linalg.lstsq(B, real(xi), rcond=None)[0]; dist2 = np.sum((B@coef - real(xi))**2)
Y0xi = fDelta(xi, lambda l: (1+l)**-0.5); rhs = 0.5*np.linalg.norm(Y0xi - Y0xi.conj().T)**2
chk('thm:three-faces dist^2 = 1/2||(1-J)(1+Delta)^-1/2 xi||^2', abs(dist2-rhs), TOL)
bv = np.array([-2*np.imag(ip(xi, E@Om)) for E in herm])
Q = np.array([[np.real(ip(Ei@Om, Ej@Om)) - np.real(ip(Om, Ei@Om))*np.real(ip(Om, Ej@Om)) for Ej in herm] for Ei in herm])
supv = 0.25*bv@np.linalg.pinv(Q)@bv
chk('thm:three-faces sup face', abs(supv-dist2), 1e-8)
# thm:second-variation: xi_s = exp(-isH)Omega on H=M_n (H acting as a random s.a. map), eta = H Omega
Hm = rng.normal(size=(n*n, n*n))+1j*rng.normal(size=(n*n, n*n)); Hm = Hm+Hm.conj().T
vec = lambda X: X.ravel(); mat = lambda v: v.reshape(n, n)
def fid(r, s_):
    q = sl.sqrtm(r); return np.real(np.trace(sl.sqrtm(q@s_@q)))
eta = mat(Hm@vec(Om)); co = np.linalg.lstsq(B, real(eta), rcond=None)[0]; gB = 4*np.sum((B@co-real(eta))**2)
vals = []
for s in (2e-3, 1e-3):
    X = mat(sl.expm(-1j*s*Hm)@vec(Om)); vals.append(-np.log(fid(rho, X@X.conj().T))/s**2)
extr = 2*vals[1]-vals[0]
chk('thm:second-variation -logF/s^2 -> gB/8 (Richardson)', abs(extr-gB/8)/(gB/8), TOL_SV)
# def:relent finite-dim: S_0 = J Delta^{1/2}, -<Psi, log Delta Psi> = Tr rho_psi(log rho_psi - log rho_phi)
rp, rf = rdm(), rdm(); Psi, Phi = sl.sqrtm(rp), sl.sqrtm(rf); x = rng.normal(size=(n, n))+1j*rng.normal(size=(n, n))
D12 = lambda X: sl.sqrtm(rf)@X@np.linalg.inv(sl.sqrtm(rp))
chk('S_{Phi,Psi} = J Delta^{1/2}', np.linalg.norm(D12(x@Psi).conj().T - x.conj().T@Phi), TOL)
lhs = -ip(Psi, sl.logm(rf)@Psi - Psi@sl.logm(rp)); rhs = np.trace(rp@(sl.logm(rp)-sl.logm(rf)))
chk('relent order (Araki 1.2)', abs(lhs-rhs), TOL)
# lem:pre-fid-props(b): alpha(x^{-1}) >= alpha(x)^{-1} for unital CP alpha
K = [rng.normal(size=(n, n))+1j*rng.normal(size=(n, n)) for _ in range(2)]; S_ = sum(k.conj().T@k for k in K); R = np.linalg.inv(sl.sqrtm(S_))
K = [k@R for k in K]; al = lambda y: sum(k.conj().T@y@k for k in K); xx = rdm()+0.1*np.eye(n)
chk('alpha(x^-1) - alpha(x)^-1 >= 0 (min eig >= -tol)', max(0, -np.min(np.linalg.eigvalsh(al(np.linalg.inv(xx)) - np.linalg.inv(al(xx))))), TOL)
print('ALL PASS' if all(res) else 'SOME FAIL', len(res), 'checks')
