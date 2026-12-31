"""Recompute every number of Chapter 9 and compare it with the printed text."""
from common import Checker
import numpy as np, sys, os
from math import log, exp, sqrt
c = Checker("chapters/ch09.tex"); k = c.check
sys.path.insert(0, os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "figsrc"))
src = open(os.path.join(sys.path[0], "ch09.py")).read(); ns = {}; exec(src[src.index("LOT ="):src.index("def lotteries")], ns)
for t, p, n in ns["LOT"]:
    p, n = np.array(p), np.array(n); m = p@n/100; c.true(n.sum() == 100, t+" has 100 tickets"); c.true(abs(m-100) < .7, f"{t}: mean about 100 ({m})")
    if t[:3] in ("(a)", "(b)"): k(sqrt(((p-m)**2)@n/100), "32")
k(.5*200, "100"); k(.6*80+.4*150, "108"); k(.10*1e6, "100{,}000")
k(.12-.05, "0.07"); k(.01*100*.04, "0.04"); k(.07/(.01*.04*100), "1.75"); k(1.75, "175", scale=100); k(.75, "75", scale=100)
q = lambda w: w-.005*w*w; k(q(50), "37.5"); k(q(100), "50"); k(q(150), "37.5"); k(.005*2500, "12.5"); k(.005*22500, "112.5"); k(q(150)-q(100), "-12.5")
k(-exp(-5), "-0.00674"); k(-exp(-10), "-0.0000454"); c.true(exp(-100) < 1e-40, "exp(-100)"); k(1e-4*exp(-5)*1e7, "6.74"); k(1e-4*exp(-10)*1e9, "4.54")
k(-1/50, "-0.02"); k(-1/100, "-0.01"); k(-1/200, "-0.005"); k(-1/1000, "-0.001"); k(1/50-1/100, "0.01"); k(1/100-1/200, "0.005")
k(log(50), "3.912"); k(log(100), "4.605"); k(log(200), "5.298"); k(log(2), "0.693"); k(log(25), "3.219")
k(sqrt(50*150), "86.60"); k(100-sqrt(7500), "13.40"); k(.5*100+.5*25, "62.5"); k(.5*log(100)+.5*log(25), "3.912"); k(exp(.5*log(100)+.5*log(25)), "50"); k(62.5-50, "12.5")
A = lambda W: .004/(1-.004*W); k(A(100), "0.0067"); k(100*A(100), "0.67"); k(A(200), "0.020"); k(200*A(200), "4")
# certainty equivalents of the three distributions at gamma = 3
from scipy.stats import norm, skewnorm
from scipy.integrate import quad
a = 5; d = a/sqrt(1+a*a); sc = .2/sqrt(1-2*d*d/np.pi); lo = .1-sc*d*sqrt(2/np.pi)
for h, s in ((norm(.1, .2), "3.9"), (skewnorm(a, lo, sc), "5.2"), (skewnorm(-a, .2-lo, sc), "1.3")):
    c.true(abs(h.mean()-.1) < 1e-12 and abs(h.std()-.2) < 1e-12, "mean and standard deviation"); v = quad(lambda t: (1+t)**-2*h.pdf(t), -.9, 3, points=[-.5, 0, .1, .5, 1], limit=400)[0]/h.sf(-.9); k(v**-.5-1, s, scale=100)
x = skewnorm(5, .02, .15); k(x.mean(), "13.7", scale=100, text="back/changes/ch09.tex"); k(x.std(), "9.3", scale=100, text="back/changes/ch09.tex")
for g, s in ((.5, "6.70"), (2, "25.00"), (3, "32.92")): k(100-(.5*50**(1-g)+.5*150**(1-g))**(1/(1-g)), s, text="back/changes/ch09.tex")
k(log(120), "4.787"); k(log(80), "4.382"); k(.5*log(120)+.5*log(80), "4.585"); k(.6*100+.4*25, "70"); k(8**2, "64"); k(.6*log(100)+.4*log(25), "4.051"); k(exp(.6*log(100)+.4*log(25)), "57.4"); k(70-exp(.6*log(100)+.4*log(25)), "12.6")
k(.12-.5*.04, "0.10"); r = np.random.default_rng(1).normal(.12, .2, 2000000); c.true(abs((100*(1+r)-.005*(100*(1+r))**2).mean()-(50-50*(.12**2+.04))) < .03, "quadratic utility at W0=100")
k(.5*log(90)+.5*log(130), "4.684"); k(.8*log(100)+.2*log(150), "4.686"); k(.10/.18, "0.556"); k(.10/.18, "55.6", scale=100); k(1-.10/.18, "44.4", scale=100)
raise SystemExit(c.report())
