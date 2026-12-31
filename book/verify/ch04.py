"""Recompute every number of Chapter 4 and compare it with the printed text."""
from common import Checker
from math import exp, log, sqrt
c = Checker("chapters/ch04.tex"); k = c.check
k(log(.85), "-0.1625"); k(-log(.85)/3, "0.0542"); k(-log(.85)/3, "5.42", scale=100)
k(.05*.96, "0.048"); k(.05*.92, "0.046"); k(1.05*.88, "0.924"); k(.05*.96+.05*.92+1.05*.88, "1.018")
c.true((1-.88)/(.96+.92+.88) < .05, "par coupon is below 5%")
q = (1.10*100-80)/(120-80); k(q, "0.75"); k(q*20, "15"); k(q*20/1.1, "13.64")
P1, P2, F = .95, .91, .94
k(P2/P1, "0.9579"); k(F*P1, "0.893"); k(P2-F*P1, "0.017"); k(100*(P2-F*P1), "1.7"); k(1/F-1, "6.38", scale=100); k(P1/P2-1, "4.40", scale=100)
d = [.95, .90, .85]
k(sum(d), "2.70"); k(.04*sum(d)+.85, "0.958")
for i, (a, b) in enumerate((("0.0513", "5.13"), ("0.0527", "5.27"), ("0.0542", "5.42"))):
    r = -log(d[i])/(i+1); k(r, a); k(r, b, scale=100)
f = log(.95)-log(.90); k(f, "0.0541"); k(f, "5.41", scale=100)
k(.04*.95, "0.038"); k(.04*.90, "0.036"); k(1.04*.85, "0.884"); k(.038+.036+.884, "0.958"); k(.958-.95, "0.008")
v = (-.06+sqrt(.06**2+4*1.06*.92))/(2*1.06); y = 1/v-1
k(y, "10.65", scale=100); c.true(abs(.06/(1+y)+1.06/(1+y)**2-.92) < 1e-12, "yield solves the equation")
c.true(abs(.06/1.0923+1.06/1.0923**2-.943) < .0005, "price at 9.23% (list of changes)")
k(.05*.96, "0.048"); k(1.05*.90, "0.945"); k(.05*.96+1.05*.90, "0.993")
# duration: derivative of the price under a parallel shift equals -D B
C = [.04, .04, 1.04]; B = sum(x*p for x, p in zip(C, d)); D = sum((i+1)*x*p for i, (x, p) in enumerate(zip(C, d)))/B
g = lambda e: sum(x*p*exp(-e*(i+1)) for i, (x, p) in enumerate(zip(C, d)))
c.true(abs((g(1e-6)-g(-1e-6))/2e-6/B+D) < 1e-6, "duration formula")
raise SystemExit(c.report())
