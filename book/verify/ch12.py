"""Recompute every number of Chapter 12 and test its statements numerically."""
from common import Checker
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figsrc"))
from options import *
from scipy.optimize import brentq
c = Checker("chapters/ch12.tex"); k = c.check; e = np.exp; CH = "back/changes/ch12.tex"
k(100+7, "107"); k(115-100-7, "8"); k(max(95-100, 0)-7, "-7"); k(100-5, "95")
D = 105*e(-.03); k(e(-.03), "0.9704"); k(D, "101.90"); k(8+D-100, "9.90"); k(10.5-(8+D-100), "0.60")
D = 48*e(-.0125); k(e(-.0125), "0.9876"); k(D, "47.40"); k(50-D, "2.60")
K, T, r, s = 100., 1., .05, .25; pay = lambda x: np.maximum(K-x, 0); cp = lambda x: np.maximum(x-K, 0)
tau, B, P = boundary(K, T, r, s); k(B[-1], "74.9"); c.true(np.all(np.diff(B) < 0), "boundary increases with t"); c.true(abs(P(100.)-(tree(100, K, T, r, s, 2000, pay, True)+tree(100, K, T, r, s, 2001, pay, True))/2) < 1e-3, "American put: integral equation and tree agree")
k(brentq(lambda S: put(S, K, T, r, s)-(K-S), 40, 99.9), "85.2"); c.true(abs(call(brentq(lambda S: put(S, K, T, r, s)-(K-S), 40, 99.9), K, T, r, s)-K*(1-e(-r*T))) < 1e-8, "zero time value where the call equals the interest on the strike")
k(call(100, K, 1, r, s)-call(100, K, .75, r, s), "1.91"); k(call(100, K, .25, r, s), "5.60"); k(call(100, 100, .5, .05, .25), "8.26", text=CH)
g = {v: boundary(K, T, r, v)[2](100.)-put(100., K, T, r, v) for v in (.05, .10, .25, .40, .55, .70)}; k(g[.70], "0.57", text=CH); k(g[.25], "0.52", text=CH); k(g[.05], "0.42", text=CH); c.true(all(.4 < x < .6 for x in g.values()), "premium close to 0.5"); print("   early exercise premium", {a: round(b, 3) for a, b in g.items()})
S = np.linspace(1, 400, 39901); tv = call(S, K, T, r, s)-cp(S); ta = call(S, K, T, r, s)-np.maximum(S-K*e(-r*T), 0)
c.true(abs(S[tv.argmax()]-K) < .02 and abs(S[ta.argmax()]-K*e(-r*T)) < .02, "peaks of the time value"); c.true(abs(tv[-1]-K*(1-e(-r*T))) < 1e-2 and ta[-1] < 1e-2, "limits deep in the money"); c.true(tv.min() > 0 and ta.min() > -1e-12, "time value of the call is not negative")
c.true(abs(call(80., K, 400., r, s)-80) < 1e-3 and abs(call(150., K, 400., r, s)-np.maximum(150-K, 0)-100) < 1e-3, "perpetual call")
# general statements, tested on a grid of parameters
for S0 in (60., 90., 100., 120., 150.):
    for v in (.1, .3, .6):
        for t in (.1, 1., 3.):
            for q in (0., .02, .08):
                D = K*e(-q*t); a, b = call(S0, K, t, q, v), put(S0, K, t, q, v); N = 400; am = tree(S0, K, t, q, v, N, pay, True); ac = tree(S0, K, t, q, v, N, cp, True); ec = tree(S0, K, t, q, v, N, cp); ep = tree(S0, K, t, q, v, N, pay)
                c.true(abs(a+D-b-S0) < 1e-9, "parity"); c.true(max(S0-D, 0) <= a+1e-12 and a <= S0 and max(D-S0, 0) <= b+1e-12 and b <= D, "European bounds"); c.true(abs(ac-ec) < 1e-9, "C = c"); c.true(max(K-S0, 0) <= am <= K and am >= ep-1e-12, "American put bounds"); c.true(S0-K-1e-9 <= ac-am <= S0-D+1e-9, "American put-call inequality")
h = 1e-5; f = dict(S0=lambda F, x: F(100+x, K, T, r, s), K=lambda F, x: F(100., K+x, T, r, s), T=lambda F, x: F(100., K, T+x, r, s), r=lambda F, x: F(100., K, T, r+x, s), s=lambda F, x: F(100., K, T, r, s+x)); sg = lambda F, n: np.sign(f[n](F, h)-f[n](F, -h))
c.true([sg(call, n) for n in f] == [1, -1, 1, 1, 1] and [sg(put, n) for n in f] == [-1, 1, 1, -1, 1], "signs of the effects"); c.true(put(60., K, 1.1, r, s) < put(60., K, 1., r, s), "a longer European put can be cheaper")
c.true(call(100., 95, 1, r, s)-call(100., 105, 1, r, s) <= 10*e(-r), "Exercise 8"); c.true(4 < 90-85*e(-.04) and 62-50*e(-.025) > 12 and not (8-1.5 <= 55-50*e(-.015)) and 98 > 100*e(-.06) and 2 > 5.5+40*e(-.04)-42, "data of Exercises 2 to 7")
raise SystemExit(c.report())
