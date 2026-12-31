"""Recompute every number of Chapter 10 and compare it with the printed text."""
from common import Checker
import numpy as np
from scipy.stats import norm, t, binom
from scipy.integrate import quad
c = Checker("chapters/ch10.tex"); k = c.check; CH = "back/changes/ch10.tex"
# two portfolios with equal mean and variance
for x, p in (((-.1, .1), (.5, .5)), ((-.2, .05), (.2, .8))):
    x, p = np.array(x), np.array(p); c.true(abs(x@p) < 1e-15, "mean 0"); k(p@x**2, "0.01")
for a, z in ((.9, "1.282"), (.95, "1.645"), (.99, "2.326"), (.995, "2.576"), (.999, "3.090")): k(norm.ppf(a), z)
def var(xs, ps, a): return xs[np.searchsorted(np.cumsum(ps)+1e-12, a)]
k(.96**2, "0.9216"); k(2*.96*.04, "0.0768"); k(.04**2, "0.0016"); k(.9216+.0768, "0.9984"); k(1-.96**2, "7.84", scale=100)
c.true(var([0, 100], [.96, .04], .95) == 0 and var([0, 100, 200], [.9216, .0768, .0016], .95) == 100, "VaR of the bonds")
v = .02*1.645-.0005; k(.02*1.645, "0.0329"); k(v, "0.0324"); k(v, "3.24", scale=100); k(1e6*v, "32,400"); k(252*.0005, "12.6", scale=100); c.true(round(21*.05) == 1, "one day per month")
a, b, d = .36*.0225, .16*.0625, 2*.6*.4*.4*.15*.25; s = np.sqrt(a+b+d); k(a, "0.0081"); k(b, "0.0100"); k(d, "0.0072"); k(a+b+d, "0.0253"); k(s, "15.91", scale=100); k(s*2.326, "0.370"); k(s*2.326-.08, "0.290"); k(s*norm.ppf(.99)-.08, "29.0", scale=100); k(5e6*.290, "1,450,000"); c.true(abs(5e6*(s*norm.ppf(.99)-.08)-1.45e6) < 500, "dollar VaR")
k(a+b+d/2, "0.0217", text=CH); k(np.sqrt(a+b+d/2), "14.73", scale=100, text=CH); c.true(abs(.1473*2.326-.08-.2627) < 1.5e-4, "value of the source"); k(5e6*.2627, "1,313,500", text=CH)
k(np.sqrt(10), "3.16")
# component VaR adds up to the total VaR (random portfolio)
g = np.random.default_rng(1); M = g.normal(size=(4, 4)); S = M@M.T; w = g.dirichlet(np.ones(4)); mu = g.normal(size=4); sp = np.sqrt(w@S@w); m = norm.ppf(.99)*(S@w)/sp-mu
c.true(abs((w*m).sum()-(norm.ppf(.99)*sp-w@mu)) < 1e-12, "component VaR"); e = 1e-6; f = lambda x: norm.ppf(.99)*np.sqrt(x@S@x)-x@mu
c.true(all(abs((f(w+e*np.eye(4)[i])-f(w-e*np.eye(4)[i]))/(2*e)-m[i]) < 1e-6 for i in range(4)), "marginal VaR")
# historical simulation
k(np.ceil(.95*250), "238"); k(250-238+1, "13"); L = [5.2, 4.8, 4.1, 3.7, 3.5, 3.2, 2.9, 2.7, 2.5, 2.3]
q = lambda al: L[100-int(np.ceil(al*100-1e-9))]; k(q(.95), "3.2"); k(q(.99), "4.8"); k(2e6*q(.95)/100, "64,000"); k(2e6*q(.99)/100, "96,000"); k(2e6*.035, "70,000", text=CH)
# Monte Carlo and fat tails
r = np.sort(-(.08/252+.2*np.sqrt(1/252)*np.random.default_rng(7).standard_normal(10000)))[9499]; p = .2*np.sqrt(1/252)*norm.ppf(.95)-.08/252; print("Monte Carlo", r, "parametric", p); c.true(abs(r-p) < .001, "Monte Carlo close to parametric")
k(2*2.326, "4.65"); k(t.ppf(.99, 5), "3.36") if round(t.ppf(.99, 5), 2) == 3.36 else c.true(abs(t.ppf(.99, 5)-3.36) < .006, "t quantile about 3.36"); k(2*3.36, "6.72"); c.true(abs(3.36/2.326-1.45) < .01, "45% higher")
k(2*np.sqrt(5/3), "2.58"); u = 2*np.sqrt(3/5)*t.ppf(.99, 5); k(u, "5.21"); k(u/(2*norm.ppf(.99))-1, "12", scale=100); k(1-np.sqrt(3/5)*t.ppf(.95, 5)/norm.ppf(.95), "5", scale=100)
for al, n in ((.95, "2,000"), (.99, "10,000"), (.999, "100,000")): k(100/(1-al), n)
for al in (.95, .99):   # Expected Shortfall: average of VaR = conditional expectation
    es = quad(norm.ppf, al, 1)[0]/(1-al); c.true(abs(es-norm.pdf(norm.ppf(al))/(1-al)) < 1e-6, "Expected Shortfall")
c.true(abs(np.log10(1/(norm.sf(25)*250))-135) < .2, "25 standard deviations: 10^135 years"); c.true(2 <= 250/100 <= 3, "2 to 3 exceedances per year")
pm = binom.pmf(np.arange(251), 250, .05); k(binom.sf(19, 250, .05), "0.027"); k(binom.sf(19, 250, .05), "0.027", text=CH); k(pm[pm <= pm[20]*(1+1e-9)].sum(), "0.040", text=CH); k(1.5*np.sqrt(5/3), "1.94", text=CH)
raise SystemExit(c.report())
