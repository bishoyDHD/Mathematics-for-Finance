"""Recompute the numbers of Chapter 1."""
from common import Checker
c = Checker("chapters/ch01.tex")
s = 6.25*3600; c.true(s == 22500 and "876,000" in c.tex and "19.71~billion" in c.tex and abs(19.71e9/s-876000) < 500, "orders per second")
raise SystemExit(c.report())
