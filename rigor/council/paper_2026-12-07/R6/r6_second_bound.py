"""R6 second re-review, item 2: new global bound -(r/2)log(1-z^2/(6pi^2)) vs old -(1/2)log(1-r z^2/(6pi^2)).
Tolerance fixed before the run: TOL = 1e-25 (mpmath, 40 digits). Checks: new <= old wherever old is defined
(Bernoulli (1-x)^r >= 1-rx), equality at r=1; cor:cubic identities rx/2 = F2 z^2, r x^2/4 = F2^2 z^4/r;
cubic bound >= new bound (cor:cubic is implied by thm:global-bound).
Run: $PYTHON R6/r6_second_bound.py > R6/r6_second_bound.out"""
from mpmath import mp, mpf, log, pi, sqrt
mp.dps = 40; TOL = mpf('1e-25'); ok = True
print(" r      z    new bound            old bound            new<=old  cubicRHS>=new-F2z^2")
for r in (1, 2, 3, 8):
    F2 = r/(12*pi**2)
    for z in (mpf('0.1'), mpf(1), mpf(3), pi*sqrt(mpf(6)/r)*mpf('0.99'), pi*sqrt(6)*mpf('0.99')):
        x = z**2/(6*pi**2)
        new = -r*log(1-x)/2
        old = -log(1-r*x)/2 if r*x < 1 else None
        c1 = abs(r*x/2 - F2*z**2) < TOL; c2 = abs(r*x**2/4 - F2**2*z**4/r) < TOL
        cub = F2**2*z**4/(r*(1-x)); c3 = cub >= new - F2*z**2 - TOL
        c0 = True if old is None else (new <= old + TOL and (r > 1 or abs(new-old) < TOL))
        ok &= c0 and c1 and c2 and c3
        print(f"{r:2d} {float(z):8.4f}  {mp.nstr(new,15):20s} {('undefined' if old is None else mp.nstr(old,15)):20s} {c0!s:9s} {c3}")
print("ALL PASS" if ok else "SOME FAIL")
