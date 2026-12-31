"""Recompute every number of Chapter 8 and compare it with the printed text."""
from common import Checker
import numpy as np, sympy as sp
c = Checker("chapters/ch08.tex"); k = c.check
k(100e9/10e12, "0.01"); k(.8*.07, "0.056"); k(.03+.8*.07, "8.6", scale=100); k(1.5*.07, "0.105"); k(.03+1.5*.07, "13.5", scale=100); k(.03+1.2*.07, "11.4", scale=100); k(.15-.114, "3.6", scale=100)
v = 1.44*.04+.04; p = 1.44*.04+.04/50; k(1.44*.04, "0.0576"); k(v, "0.0976"); k(np.sqrt(v), "31.2", scale=100); k(.04/50, "0.0008"); k(p, "0.0584"); k(np.sqrt(p), "24.2", scale=100); k(1-np.sqrt(p/v), "23", scale=100); k(np.sqrt(.0576), "24", scale=100)
k(.005*12, "6", scale=100); k(.02+1.35*.07, "11.45", scale=100); k(.1145+.06, "17.45", scale=100)
# derivative of the variance and the CAPM equation, symbolically
a, si, sm, C, ei, em, rf = sp.symbols("a s_i s_M C e_i e_M r_f", positive=True)
var = a**2*si**2+(1-a)**2*sm**2+2*a*(1-a)*C
c.true(sp.simplify(sp.diff(var, a)-(2*a*si**2-2*(1-a)*sm**2+2*(1-2*a)*C)) == 0, "derivative of the variance")
S = (a*ei+(1-a)*em-rf)/sp.sqrt(var); s = sp.solve(sp.diff(S, a).subs(a, 0), ei)[0]
c.true(sp.simplify(s-(rf+C/sm**2*(em-rf))) == 0, "CAPM equation")
raise SystemExit(c.report())
