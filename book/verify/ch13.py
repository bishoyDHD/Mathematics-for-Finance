"""Recompute every number of Chapter 13 and test its formulas numerically."""
from common import Checker
import os, sys
sys.path.insert(0, os.path.join(os.path.dirname(os.path.dirname(os.path.abspath(__file__))), "figsrc"))
from options import *
from scipy.stats import binom
c = Checker("chapters/ch13.tex"); k = c.check; e = np.exp; CH = "back/changes/ch13.tex"; cp = lambda K: (lambda x: np.maximum(x-K, 0)); pp = lambda K: (lambda x: np.maximum(K-x, 0))
# one step
q = (e(.1)-.8)/.4; v = e(-.1)*q*20; k(e(.1), "1.10517"); k(e(.1)-.8, "0.30517"); k(q, "0.7629"); k(1-q, "0.2371"); k(e(-.1), "0.9048"); k(q*20, "15.26"); k(v, "13.81"); k(12*e(-.1), "10.86"); k(np.log(12/v), "-14.0", scale=100); k(.6*120+.4*80, "104")
A = np.array([[120, e(.1)], [80, e(.1)]]); x, y = np.linalg.solve(A, [20, 0]); c.true(abs(x*100+y-v) < 1e-10 and abs(x-20/40) < 1e-12 and abs(y-e(-.1)*(1.2*0-.8*20)/.4) < 1e-10, "replication formulas"); xx, yy = np.linalg.solve([[120, 110], [80, 110]], [20, 0]); k(100*xx+100*yy, "13.64")
# two steps
q = (e(.025)-.9)/.2; D = e(-.025); fu = D*q*21; k(e(.025), "1.02532"); k(e(.025)-.9, "0.12532"); k(q, "0.6266"); k(1-q, "0.3734"); k(D, "0.97531"); k(21*q, "13.158"); k(fu, "12.833"); k(q*fu, "8.041"); k(D*q*fu, "7.84"); k(e(-.05), "0.9512"); k(q*q, "0.3926"); k(21*q*q, "8.245"); k(e(-.05)*21*q*q, "7.84"); k(100*1.21, "121"); k(100*.99, "99"); k(100*.81, "81")
for a, b in ((21*q, "13.158"), (fu, "12.833"), (q*fu, "8.041")): k(a, b, text=CH)
# CRR formula against backward induction, table and put
def crr(S, K, T, r, s, N):
    dt = T/N; u = e(s*np.sqrt(dt)); d = 1/u; q = (e(r*dt)-d)/(u-d); w = np.log(K/(S*d**N))/np.log(u/d); a = int(np.floor(w+1e-9))+1; Q = q*u*e(-r*dt); P1, P2 = binom.sf(a-1, N, Q), binom.sf(a-1, N, q)
    c.true(0 < Q < 1 and abs((1-q)*d*e(-r*dt)-(1-Q)) < 1e-12 and abs(e(r*dt)*(Q/u+(1-Q)/d)-1) < 1e-12, "q' is the martingale probability with the share as numeraire")
    return u, d, q, S*P1-K*e(-r*T)*P2, K*e(-r*T)*(1-P2)-S*(1-P1)
for N, *row in ((1, "1.2214", "0.8187", "0.5775", "12.16"), (2, "1.1519", "0.8681", "0.5539", "9.54"), (5, "1.0936", "0.9144", "0.5338", "10.81"), (10, "1.0653", "0.9387", "0.5238", "10.25"), (50, "1.0287", "0.9721", "0.5106", "10.41"), (100, "1.0202", "0.9802", "0.5075", "10.43")):
    z = crr(100., 100., 1., .05, .2, N); [k(a, b, f"N={N}") for a, b in zip(z, row)]; c.true(abs(z[3]-tree(100., 100., 1., .05, .2, N, cp(100.))) < 1e-9 and abs(z[4]-tree(100., 100., 1., .05, .2, N, pp(100.))) < 1e-9 and abs(z[4]-(z[3]-100+100*e(-.05))) < 1e-9, "CRR formula, tree and parity agree")
    if N == 1: k(z[2], "0.5775", text=CH); k(z[3], "12.16", text=CH)
    if N == 100: k(z[4], "5.55")
for S, K in ((80., 100.), (130., 100.), (100., 91.3)): c.true(abs(crr(S, K, .7, .03, .35, 37)[3]-tree(S, K, .7, .03, .35, 37, cp(K))) < 1e-9, "CRR formula away from the money")
# American put and call in the two-step tree
hu = D*(1-q); w = q+19*(1-q); hd = D*w; P = D*(q*hu+(1-q)*10); p = D*(q*hu+(1-q)*hd)
for a, b in ((hu, "0.364"), (w, "7.722"), (hd, "7.531"), (q*hu+(1-q)*10, "3.962"), (P, "3.865"), (q*hu+(1-q)*hd, "3.040"), (p, "2.965"), (P-p, "0.90")): k(a, b)
for a, b in ((w, "7.7216"), (hd, "7.5310"), (P, "3.8646")): k(a, b, text=CH)
c.true(fu > 10 and hd < 10 and hu > 0 and P > 0, "exercise decisions")
# Black-Scholes
a, b = d12(100., 100., 1., .05, .2); k(a, "0.35"); k(b, "0.15"); k(norm.cdf(a), "0.6368"); k(norm.cdf(b), "0.5596"); k(100*norm.cdf(a), "63.68"); k(100*e(-.05), "95.12"); k(100*e(-.05)*norm.cdf(b), "53.23"); k(call(100., 100., 1., .05, .2), "10.45"); k(put(100., 100., 1., .05, .2), "5.57"); k(put(100., 100., 1., .05, .2), "5.57", text=CH)
z = np.linspace(-9, 9, 400001); w = norm.pdf(z); h = z[1]-z[0]; ST = 100*e(.05-.02+.2*z); I = ST > 97.
a, b = d12(100., 97., 1., .05, .2); c.true(abs((w*I).sum()*h-norm.cdf(b)) < 1e-4 and abs(e(-.05)*(w*I*ST).sum()*h-100*norm.cdf(a)) < 1e-2, "meaning of Phi(d1) and Phi(d2)")
for N in (10**4, 10**6):
    dt = 1/N; u = e(.2*np.sqrt(dt)); qq = (e(.05*dt)-1/u)/(u-1/u); Q = qq*u*e(-.05*dt); c.true(abs(N*(2*qq-1)*.2*np.sqrt(dt)-.03) < 1e-3 and abs(N*(2*Q-1)*.2*np.sqrt(dt)-.07) < 1e-3 and abs(4*N*qq*(1-qq)*.04*dt-.04) < 1e-3, "limits of mean and variance")
for s in (.05, .1, .2): c.true(abs(call(100., 100*e(.05), 1., .05, s)/(100*s)-.4) < .005, "0.4 rule")
c.true(abs(call(400., 100., 1., .05, .2)-(400-100*e(-.05))) < 1e-6 and call(20., 100., 1., .05, .2) < 1e-6, "limiting cases")
# Greeks by finite differences
S, K, T, r, s = 104., 100., .7, .05, .25; a, b = d12(S, K, T, r, s); n = norm.pdf(a); f = lambda F, g, h: (g(F, h)-g(F, -h))/(2*h); h = 1e-4
for F, dl, th, rh in ((call, norm.cdf(a), -S*n*s/2/np.sqrt(T)-r*K*e(-r*T)*norm.cdf(b), K*T*e(-r*T)*norm.cdf(b)), (put, norm.cdf(a)-1, -S*n*s/2/np.sqrt(T)+r*K*e(-r*T)*norm.cdf(-b), -K*T*e(-r*T)*norm.cdf(-b))):
    c.true(abs(f(F, lambda F, h: F(S+h, K, T, r, s), h)-dl) < 1e-6, "delta"); c.true(abs((F(S+.01, K, T, r, s)-2*F(S, K, T, r, s)+F(S-.01, K, T, r, s))/1e-4-n/(S*s*np.sqrt(T))) < 1e-5, "gamma"); c.true(abs(-f(F, lambda F, h: F(S, K, T+h, r, s), h)-th) < 1e-5, "theta"); c.true(abs(f(F, lambda F, h: F(S, K, T, r, s+h), h)-S*np.sqrt(T)*n) < 1e-4, "vega"); c.true(abs(f(F, lambda F, h: F(S, K, T, r+h, s), h)-rh) < 1e-4, "rho")
c.true(abs(S*n-K*e(-r*T)*norm.pdf(b)) < 1e-10, "identity")
for T, t in ((.25, "0.56"), (.5, "0.59"), (1., "0.63")): k(norm.cdf(d12(100., 100., T, .05, .25)[0]), t, text=CH)
# Exercise 8: continuation beats exercise at every node
q = (e(.025)-.7)/.6; up = D*(q*89+(1-q)*11); dn = D*q*11; c.true(up > 50 and dn > 0 and D*(q*up+(1-q)*dn) > 20 and 100-80*e(-.05) > 20, "Exercise 8")
c.true(.85 < e(.06) < 1.25 and (e(.02)-.8)/.4 < 1, "data of Exercises 1 and 2")
raise SystemExit(c.report())
