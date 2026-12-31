"""Recompute every number of Chapter 14 and test its formulas numerically."""
from common import Checker
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figsrc"))
from options import *
import re
c = Checker("chapters/ch14.tex"); k = c.check; e = np.exp; CH = "back/changes/ch14.tex"
# Delta hedge of 1,000 calls
k(1000*.62, "620"); k(1000*.69, "690"); k(690-620, "70"); k(1000*.55, "550"); k(690-550, "140"); c.true(-1000*.62+620*1 == 0, "first-order neutrality")
# Black-Scholes equation: residual zero for calls and puts, by the Greeks and by finite differences; binomial formula fails
for S, K, tau, r, s in ((100., 100., .5, .05, .25), (80., 100., 1.3, .03, .4), (140., 90., .2, .01, .15)):
    a, b = d12(S, K, tau, r, s); n = norm.pdf(a); G = n/(S*s*np.sqrt(tau)); th = -S*n*s/2/np.sqrt(tau)-r*K*e(-r*tau)*norm.cdf(b)
    c.true(abs(th+.5*s*s*S*S*G+r*S*norm.cdf(a)-r*call(S, K, tau, r, s)) < 1e-10, "PDE by the Greeks")
    for F in (call, put):
        h, g = .01, 1e-4; c.true(abs(-(F(S, K, tau+g, r, s)-F(S, K, tau-g, r, s))/(2*g)+.5*s*s*S*S*(F(S+h, K, tau, r, s)-2*F(S, K, tau, r, s)+F(S-h, K, tau, r, s))/h**2+r*S*(F(S+h, K, tau, r, s)-F(S-h, K, tau, r, s))/(2*h)-r*F(S, K, tau, r, s)) < 1e-3, "PDE by differences")
# Weekly table
S = [100., 101.5, 99.2, 102., 104.5, 103.8]; pos = cum = 0; rows = re.findall(r"^\s*(\d) & ([\d.]+) & ([\d.]+) & (\d+) & \$([+-]\d+)\$ & \$?(-?[\d,]+)\$? & ([\d,]+)\\\\", c.tex, re.M); c.true(len(rows) == 6, "six rows")
for w, (P, row) in enumerate(zip(S, rows)):
    d = round(float(norm.cdf(d12(P, 100., (20-w)/52, .05, .2)[0])), 3); h = round(1000*d); tr = h-pos; cost = tr*P; cum += cost; pos = h; num = [float(x.replace(",", "")) for x in row]
    c.true(num[:5] == [w, P, d, h, tr] and abs(num[5]-cost) <= .5001 and abs(num[6]-cum) <= .5001, f"table, week {w}: {num} against {[w, P, d, h, tr, cost, cum]}")
k(1000*call(100., 100., 20/52, .05, .2), "5,909"); k(norm.cdf(d12(100., 100., 20/52, .05, .2)[0]), "0.586", text=CH)
for N, t in ((20, 940), (100, 430)):
    x = np.concatenate([simulate(N, seed=j) for j in (14, 15, 16)]); sd = simulate(N).std(); c.true(abs(sd-t) < 10 and abs(x.std()-t) < 12 and abs(x.mean()) < 12, f"hedging error {N}: {sd:.1f} {x.std():.1f} {x.mean():.1f}")
c.true(r"\$940" in c.tex and r"\$430" in c.tex, "simulated deviations in the text")
# Gamma and theta of 500 short calls
a, b = d12(100., 100., .25, .05, .25); n = norm.pdf(a); G = n/12.5; t1 = 100*n*.25/2/.5; t2 = 5*e(-.0125)*norm.cdf(b); th = -(t1+t2)
k(a, "0.1625"); k(n, "0.3937"); k(norm.cdf(b), "0.5150"); k(G, "0.0315"); k(t1, "9.84"); k(t2, "2.54"); k(-th, "12.39"); k(500*G, "15.75"); c.true(abs(-500*th-6193) < 1, "book theta"); k(-500*th/365, "17"); k(.5*500*G*25, "197"); c.true(11.5 < .5*500*G*25/(-500*th/365) < 12, "twelve quiet days"); k(n, "0.3937", text=CH)
f = .3970; c.true([round(f/12.5, 4), round(500*.0318, 1), round(.5*15.9*25)] == [.0318, 15.9, 199], "numbers of the source follow from 0.3970")
# Delta-gamma and delta-gamma-vega hedges
m = 18/.06; k(m, "300"); k(m*.25, "75"); k(520-75, "445")
M = np.array([[.06, .03, 0], [.10, .22, 0], [.25, .40, 1]]); z = np.linalg.solve(M, [18, 40, 520]); k(z[0], "270.6"); k(z[1], "58.8"); k(z[2], "428.8")
# Airline
h = .85*.08/.10; k(h, "0.68"); k(h*2100000/42000, "34"); k(2100000/42000, "50"); u = 2100000*.08; k(u, "168,000"); R = np.sqrt(1-.85**2); k(1-.85**2, "0.2775"); k(R, "0.5268"); c.true(abs(u*R-88500) < 5, "88,500"); k(1.645*u, "276,360"); c.true(abs(1.645*u*R-145600) < 25, "145,600"); k(1-R, "47", scale=100)
for N in range(0, 60): c.true((2100000*.08)**2+(N*42000*.1)**2-2*N*2100000*42000*.85*.08*.1 >= (u*R)**2-1e-3, "N* minimizes")
# Leverage, straddle
k(100*3, "300"); k(300/1000, "30", scale=100); k(.3/.03, "10"); k(4.5+4, "8.5"); k(100-8.5, "91.5"); k(100+8.5, "108.5"); k(115-100, "15"); k(100-88, "12")
k(.5*.09*2500*.04, "4.5", text=CH)
raise SystemExit(c.report())
