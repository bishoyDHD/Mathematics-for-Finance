"""Recompute every number of Chapter 7 and compare it with the printed text."""
from common import Checker
import numpy as np
c = Checker("chapters/ch07.tex"); k = c.check
mu = np.array([.08, .12, .15]); w = np.array([.3, .5, .2]); one = np.ones(3)
V = np.array([[.04, .01, .02], [.01, .09, .03], [.02, .03, .16]])
k(w@mu, "0.114"); k(w@mu, "11.4", scale=100); k(.3*.08, "0.024"); k(.5*.12, "0.060"); k(.2*.15, "0.030")
dg = (w**2)@np.diag(V); k(dg, "0.0325"); k(w@V@w-dg, "0.0114"); k(w@V@w, "0.0439"); k(np.sqrt(w@V@w), "20.95", scale=100); k(w@np.sqrt(np.diag(V)), "29", scale=100)
k(.35*.09, "0.0315")
for n, v, s, r in ((1, "0.0900", "30.00", "0"), (5, "0.0432", "20.78", "31"), (10, "0.0374", "19.33", "36"), (50, "0.0327", "18.07", "40"), (1e12, "0.0315", "17.75", "41")):
    x = .09/n+(n-1)/n*.0315; k(x, v); k(np.sqrt(x), s, scale=100); k(1-np.sqrt(x)/.3, r, scale=100)
I = np.linalg.inv(V); c.true(np.allclose(I, [[27, -2, -3], [-2, 12, -2], [-3, -2, 7]]), "inverse matrix")
z = I@one; c.true(np.allclose(z, [22, 8, 2]), "row sums"); wm = z/z.sum(); k(wm[0], "0.6875"); k(wm[1], "0.2500"); k(wm[2], "0.0625"); k(wm@V@wm, "0.03125"); k(np.sqrt(wm@V@wm), "17.68", scale=100)
rf = .03; y = I@(mu-rf); k(y[0], "0.81"); k(y[1], "0.74"); k(y[2], "0.51"); k(y.sum(), "2.06"); m = y/y.sum()
k(m[0], "0.393"); k(m[1], "0.359"); k(m[2], "0.248"); k(m@mu, "11.17", scale=100); k(m@V@m, "0.0397"); k(np.sqrt(m@V@m), "19.91", scale=100); S = (m@mu-rf)/np.sqrt(m@V@m); k(S, "0.410"); k((mu-rf)@y, "0.1683"); k(np.sqrt(.1683), "0.410")
# theorems: frontier formula and maximum of the Sharpe ratio against a numerical optimizer
from scipy.optimize import minimize
a, b, cc = one@I@one, one@I@mu, mu@I@mu; d = a*cc-b*b
for t in (.06, .10, .13, .18):
    r = minimize(lambda x: x@V@x, one/3, constraints=[dict(type="eq", fun=lambda x: x.sum()-1), dict(type="eq", fun=lambda x, t=t: x@mu-t)], tol=1e-14)
    ws = wm+a/d*(t-b/a)*(I@(mu-b/a*one)); c.true(np.allclose(r.x, ws, atol=1e-5), f"frontier weights {t}"); c.true(abs(ws@V@ws-(1/a+a/d*(t-b/a)**2)) < 1e-12, f"frontier variance {t}")
r = minimize(lambda x: -(x@mu-rf)/np.sqrt(x@V@x), one/3, constraints=[dict(type="eq", fun=lambda x: x.sum()-1)], tol=1e-14); c.true(np.allclose(r.x, m, atol=1e-4) and abs(-r.fun-S) < 1e-9, "maximum Sharpe ratio")
c.true(abs((I@(mu-b/a*one)).sum()) < 1e-12 and abs(wm@V@(I@(mu-b/a*one))) < 1e-14, "zero-sum, uncorrelated direction")
raise SystemExit(c.report())
