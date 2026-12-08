"""RI re-review: one instance of lem:moebius-chart(a),(b) (paper_I/sec_fermion.tex). Tolerance 1e-30 (mpmath 50 digits).
(b): mu_ch o k_s o mu_ch^{-1} = k' on (-inf,1), k'(y)=y (y<=0), y/(1+zeta y) (0<y<1), zeta = lA s/(lA+lBC).
(a): images of A=(-lA,0), BC=(0,lBC), I=(-lA,lBC), fixed point 0, monotonicity."""
from mpmath import mp, mpf, inf, linspace
mp.dps = 50; tol = mpf('1e-30'); ok = True
def run(lA, lBC, s):
    global ok
    if lA == inf:
        mu = lambda x: x / lBC; mui = lambda y: y * lBC; zeta = s
    else:
        mu = lambda x: (lA + lBC) * x / (lBC * (x + lA)); mui = lambda y: lBC * lA * y / (lA + lBC - lBC * y); zeta = lA * s / (lA + lBC)
    k = lambda x: x if x <= 0 else lBC * x / (lBC + s * x)
    kp = lambda y: y if y <= 0 else y / (1 + zeta * y)
    ys = [mpf(-50), mpf(-3), mpf('-0.4'), mpf(0)] + list(linspace(mpf('0.01'), mpf('0.99'), 25))
    d = max(abs(mu(k(mui(y))) - kp(y)) for y in ys)
    di = max(abs(mu(mui(y)) - y) for y in ys)
    print('lA=%s lBC=%s s=%s zeta=%s: max|mu k mu^-1 - k\'| = %s, inverse check %s' % (lA, lBC, s, mp.nstr(zeta, 12), mp.nstr(d, 3), mp.nstr(di, 3)))
    ok &= d < tol and di < tol
    if lA != inf:
        eps = mpf('1e-40'); a = mu(-lA + eps); top = (lA + lBC) / lBC
        print('   mu(-lA+1e-40) = %s (-> -inf); mu(0) = %s; mu(lBC) = %s; sup = %s' % (mp.nstr(a, 5), mu(0), mp.nstr(mu(lBC), 30), mp.nstr(top, 12)))
        ok &= mu(0) == 0 and abs(mu(lBC) - 1) < tol and a < -1e30
        xs = list(linspace(-lA + mpf('0.001'), mpf(50), 200)); ok &= all(mu(xs[i]) < mu(xs[i + 1]) for i in range(199))
    else:
        ok &= mu(0) == 0 and abs(mu(lBC) - 1) < tol
for args in [(mpf('0.7'), mpf('1.9'), mpf('0.8')), (mpf(3), mpf('0.5'), mpf('2.5')), (inf, mpf('2.2'), mpf('0.6'))]:
    run(*args)
print('ALL OK' if ok else 'FAILURE')
# (a) operator identity Wbreve f = -W_mu f for f supported in (-lA, inf), lA < inf, at sample points.
# D_l f(x)=l^{-1/2} f(x/l); T_a f(x)=f(x-a); (J f)(x)=x^{-1} f(-1/x); (W_g f)(y)=((g^{-1})'(y))^{1/2} f(g^{-1}(y)).
from mpmath import exp, sqrt, diff
lA, lBC = mpf('0.7'), mpf('1.9')
f = lambda x: exp(-(x - 1)**2) * (x + lA)**2 if x > -lA else mpf(0)   # supported in (-lA, inf)
D = lambda l, g: (lambda x: g(x / l) / sqrt(l)); T = lambda a, g: (lambda x: g(x - a)); J = lambda g: (lambda x: g(-1 / x) / x)
Wb = D((lA + lBC) / lBC, T(1, D(lA, J(T(lA, f)))))
mui = lambda y: lBC * lA * y / (lA + lBC - lBC * y)
Wmu = lambda y: sqrt(diff(mui, y)) * f(mui(y))
pts = list(linspace(mpf('-20'), (lA + lBC) / lBC - mpf('0.001'), 41))
d = max(abs(Wb(y) + Wmu(y)) for y in pts)
print('(a) max |Wbreve f + W_mu f| over 41 points of (-inf,(lA+lBC)/lBC) = %s' % mp.nstr(d, 3), 'OK' if d < mpf('1e-25') else 'FAILURE')
