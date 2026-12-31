"""Recompute every number of Chapter 2 and compare it with the printed text."""
from common import Checker
from math import sqrt
c = Checker("chapters/ch02.tex"); k = c.check
def stats(p, up, dn):
    m = p*up + (1-p)*dn
    v = p*(up-m)**2 + (1-p)*(dn-m)**2
    return m, v, sqrt(v)
# returns and assumptions
k(100*1.05, "105"); k((50-40)*100, "1,000"); k(60300-60000, "300")
# example with 25%/5%
k((10-5)/20, "0.25"); k(0.6*25+0.4*5, "17"); k(17-10, "7"); k(.6*25,"15"); k(.4*5,"2")
# risk and return
k((100-80)/80, "25", scale=100); k((60-80)/80, "-25", scale=100)
k(50*80, "4,000"); k(60*100, "6,000"); k(50*80+60*100, "10,000"); k(60*110, "6,600")
u, d = 50*100+6600, 50*60+6600
k(u, "11,600"); k(d, "9,600"); k((u-1e4)/1e4, "16", scale=100); k((d-1e4)/1e4, "-4", scale=100)
m, v, s = stats(.8, .16, -.04)
k(m, "12", scale=100); k(v, "0.0064"); k(s, "8", scale=100); k(.04**2, "0.0016"); k(.16**2, "0.0256")
k(.8*.0016, "0.00128"); k(.2*.0256, "0.00512"); k(.8*16, "12.8"); k(.2*4, "0.8")
m, v, s = stats(.8, .25, -.25); k(m, "15", scale=100); k(v, "0.04"); k(s, "20", scale=100)
k(.4*.2, "8", scale=100)
# exercise 50:50
k(5000/80, "62.5"); k(5000/100, "50"); k(50*110, "5,500"); k(62.5*100, "6,250"); k(62.5*60, "3,750")
u, d = 62.5*100+5500, 62.5*60+5500; k(u, "11,750"); k(d, "9,250")
k((u-1e4)/1e4, "17.5", scale=100); k((d-1e4)/1e4, "-7.5", scale=100)
m, v, s = stats(.8, 17.5, -7.5); k(m, "12.5"); k(v, "100"); k(s, "10"); k(.8*17.5, "14"); k(.2*7.5, "1.5")
# call: profit example
k(120-100-10, "10")
# replication
import numpy as np
x, y = np.linalg.solve([[120, 110], [80, 110]], [20, 0]); c.true(abs(x-.5) < 1e-12 and abs(y+4/11) < 1e-12, "x,y")
C0 = x*100+y*100; k(C0, "13.64"); k(400/11, "36.36"); k(4/11*110, "40")
# FX
k(1.07/1.03, "1.0388"); k(80*1.07/1.03, "83.11")
# strategy B
n = round(1000/13.64, 1); k(1000/13.64, "73.3"); k(n*20, "1,466"); k(.5*n*20, "733")
k(stats(.5, n*20, 0)[2], "733"); k(stats(.5, 1200, 800)[0], "1,000"); k(stats(.5, 1200, 800)[2], "200")
# covered call
x, y = np.linalg.solve([[160, 110], [40, 110]], [60, 0]); c.true(abs(x-.5) < 1e-12 and abs(y+2/11) < 1e-12, "x,y covered")
P = x*100+y*100; k(P, "31.82"); k(P*1.1, "35"); c.true(abs(P-350/11) < 1e-12, "350/11")
k(160-60+35, "135"); k(40+35, "75"); k(160-40, "120"); k(135-75, "60"); k(.5*135+.5*75, "105"); k(.5*160+.5*40, "100")
# expected returns under p = 1/2
c.true(abs(stats(.5, 160, 40)[0]/100-1) < 1e-12, "share: zero expected return")
raise SystemExit(c.report())
