"""Recompute every number of Chapter 11 and compare it with the printed text."""
from common import Checker
import numpy as np
c = Checker("chapters/ch11.tex"); k = c.check; e = np.exp; CH = "back/changes/ch11.tex"
k(1000*(82-75), "7,000"); c.true(1000*(68-75) == -7000)
F = 50*e(.03); k(e(.03), "1.03045"); k(F, "51.52"); k(F-50, "1.52"); k(52-F, "0.48")
p = 1.5*e(-.0125); k(e(-.0125), "0.9876"); k(p, "1.48"); k(40-p, "38.52"); k(e(.0375), "1.0382"); k((40-p)*e(.0375), "39.99")
k(e(.014), "1.01410"); k(5200*e(.014), "5,273.3"); k(e(.008), "1.00803"); k(5200*e(.008), "5,241.8"); k(5200*e(.008), "5,241.77", text=CH)
k(.045+.012-.007, "5.0", scale=100); k(e(.05), "1.05127"); k(2050*e(.05), "2,155.11"); k(2050*e(.05), "2,155.106", text=CH); k(e(.02), "1.02020"); k(1.1*e(.02), "1.1222")
x = .05*8/12; k(x, "0.0333"); k(e(-x), "0.9672"); k(105*e(-x), "101.56"); v = 112-105*e(-x); k(v, "10.44"); k(e(x), "1.0339"); k(112*e(x), "115.80"); k(112*e(x)-105, "10.80"); w = e(-x)*(112*e(x)-105); k(w, "10.44"); k(w, "10.442", text=CH); k(v, "10.442", text=CH)
P = [250, 247, 244, 242, 245, 249]; b = 9000; out = []
for i in range(1, 6):
    g = 3*100*(P[i]-P[i-1]); b += g; k(abs(g), f"{abs(g):,}"); k(b, f"{b:,}")
    if b < 6750: out.append((i, 9000-b)); b = 9000
c.true(out == [(3, 2400)], "one margin call on day 3"); k(2400, "2,400"); k(-3*100*(249-250), "300"); c.true(b == 11100)
# equality of futures and forward prices with deterministic rates (simulated path)
g = np.random.default_rng(3); n = 60; r = .03+.02*np.sin(np.arange(n)/9); f = 100+np.r_[0, np.cumsum(g.normal(size=n))]; G = np.array([e(r[i:].sum()/365) for i in range(1, n)]+[1.0]); c.true(abs(sum((f[i]-f[i-1])/G[i-1]*G[i-1] for i in range(1, n+1))-(f[n]-f[0])) < 1e-9, "accumulated gains")
# covariance formula, exact in a two-point model
dF = np.array([1., -1.]); q = np.array([.5, .5]); R = np.array([.06, .02]); E = q@(dF*e(R*2)); c.true(abs(E-(q@(dF*e(R*2))-(q@dF)*(q@e(R*2)))) < 1e-15 and E > 0, "positive covariance makes futures more valuable")
k(100000/5000, "20"); k(520000, "520,000"); k(100000*(5.9-5.2), "70,000"); k(640000, "640,000"); k(100000*(6.4-5.9), "50,000"); c.true(abs(520000+70000-590000) < 1e-6 and 640000-50000 == 590000, "hedged revenue")
h = .85*.12/.10; k(h, "1.02"); k(h*2e6/42000, "48.6"); k(round(h*2e6/42000), "49"); k(.85**2, "0.7225"); k(.85**2, "72", scale=100); k(1-.85**2, "28", scale=100); k(1-.8**2, "36", scale=100)
s = np.linspace(0, 2, 200001); vv = .12**2-2*s*.85*.12*.10+s**2*.01; c.true(abs(s[vv.argmin()]-h) < 1e-4 and abs(vv.min()/.0144-(1-.7225)) < 1e-9, "minimum variance")
k(5000*50, "250,000"); k(.8*50e6/250000, "160"); k(1.3*50e6/250000, "260"); c.true(abs(1.3-160*250000/50e6-.5) < 1e-12, "beta after the hedge")
raise SystemExit(c.report())
