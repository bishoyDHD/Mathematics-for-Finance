"""Recompute every number of Chapters 5 and 6 and compare it with the printed text."""
from common import Checker
import numpy as np
c5 = Checker("chapters/ch05.tex")
s1, s2, m1, m2, r = .12, .24, .08, .16, .5
c5.check(s1/s2, "0.5"); f = lambda w2, r: (1-w2)**2*s1**2+w2**2*s2**2+2*w2*(1-w2)*r*s1*s2
g = np.linspace(-2, 2, 40001)
for rho, lo, hi in ((-1, True, True), (-.2, True, True), (.5, False, False), (.8, False, True), (1, False, True)):
    v = f(g, rho); ns = (g >= 0) & (g <= 1)
    c5.true((v[ns].min() < s1**2-1e-12) == lo, f"without short selling rho={rho}"); c5.true((v.min() < s1**2-1e-12) == hi, f"any portfolio rho={rho}")
c = Checker("chapters/ch06.tex"); k = c.check
k((.10-.03)/.20, "0.35")
w = .07/(2*.04); k(w, "0.875"); k(w, "87.5", scale=100); k(1-w, "12.5", scale=100); k(.03+w*.07, "0.09125"); k(.03+w*.07, "9.125", scale=100); k(w*.2, "0.175"); k(w*.2, "17.5", scale=100)
V = np.array([[.15**2, .2*.15*.25], [.2*.15*.25, .25**2]]); m = np.array([.08, .14])
t = np.linalg.solve(V, m-.03); t /= t.sum()
k(t[0], "52", scale=100); k(t[1], "48", scale=100); k(t@m, "10.9", scale=100); k(np.sqrt(t@V@t), "15.5", scale=100)
k(.07/(4*.04), "0.4375"); k(.07/(1.25*.04), "1.4")
raise SystemExit(c5.report()+c.report())
