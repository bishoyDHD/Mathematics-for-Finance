"""Helpers that compare recomputed values with the numbers printed in the book.

check(value, "83.11", "what it is") passes if value, rounded to the printed
number of decimals, equals the printed number AND the printed number occurs in
the chapter's LaTeX file (thousands separators and percent signs are handled).
"""
import os, re, sys
HERE = os.path.dirname(os.path.abspath(__file__))

class Checker:
    def __init__(self, tex):
        self.name = tex
        p = os.path.join(os.path.dirname(HERE), tex)
        self.tex = self.read(p)
        self.n = 0; self.bad = []
    @staticmethod
    def read(path):
        raw = open(path, encoding="utf-8").read()
        return raw.replace("{,}", ",").replace("\\,", "").replace("{-}", "-")
    def check(self, value, printed, what="", scale=1.0, intext=True, text=None):
        """scale=100 for numbers printed in per cent; text: look in another file."""
        self.n += 1
        printed = printed.replace("{,}", ",")
        tex = self.tex if text is None else self.read(os.path.join(os.path.dirname(HERE), text))
        num = float(printed.replace(",", ""))
        m = re.search(r"\.(\d+)$", printed.replace(",", ""))
        dec = len(m.group(1)) if m else 0
        ok = abs(value * scale - num) <= 0.5 * 10 ** (-dec) * (1 + 1e-9) + 1e-12
        found = True
        if intext:
            pat = r"(?<![\d.,])" + re.escape(printed.lstrip("-")) + r"(?!\d)(?![.,]\d)"
            found = re.search(pat, tex) is not None
        if not ok or not found:
            self.bad.append((what, value * scale, printed, "VALUE" if not ok else "", "" if found else "NOT IN TEXT"))
        return ok and found
    def true(self, cond, what=""):
        self.n += 1
        if not cond: self.bad.append((what, "condition false"))
    def report(self):
        print(f"{self.name}: {self.n} checks, {len(self.bad)} problems")
        for b in self.bad: print("   PROBLEM", b)
        return len(self.bad)
