"""Chapter 6: capital allocation line, tangency, indifference curves, optimal choice."""
from common import *
from ch05 import curve
RF, MU, SG = .03, .10, .20
LX, LY = r"Standard deviation $\sigma$", r"Expected return $\mu$"

def cal():
    f, ax = fig(0.86, 0.46); s = np.linspace(0, .42, 50); S = (MU - RF) / SG
    ax.fill_between(s, RF + S*s, .2, color=BRICK, alpha=.06, lw=0); ax.fill_between(s, -.05, RF + S*s, color=FOREST, alpha=.07, lw=0)
    ax.plot(s, RF + S*s, color=NAVY); ax.plot(s, RF - S*s, color=SLATE, ls="--", lw=1.1)
    for w, t, dx, dy in ((0, r"$R_f$ ($w=0$)", 17, -3), (.5, r"$w=0.5$ (lending)", 6, -11), (1, r"Risky asset ($w=1$)", 6, -11), (1.5, r"$w=1.5$ (borrowing)", 6, -11)):
        ax.plot(w*SG, RF + w*(MU-RF), "o", color=NAVY, ms=5, clip_on=False, zorder=5)
        ax.annotate(t, (w*SG, RF + w*(MU-RF)), xytext=(dx, dy), textcoords="offset points", fontsize=8.5)
    ax.text(.07, .125, "unattainable", color=BRICK, fontsize=9.5, style="italic"); ax.text(.235, .045, "dominated", color=FOREST, fontsize=9.5, style="italic")
    ax.text(.074, .0100, r"short positions ($w<0$)", color=SLATE, fontsize=8.5, rotation=0)
    ax.set_xlim(0, .42); ax.set_ylim(-.02, .17); steps(ax, .1, .04); pct(ax); ax.set_xlabel(LX); ax.set_ylabel(LY); save(f, "ch06-cal")

def tangency():
    m1, s1, m2, s2, r = .08, .15, .14, .25, .2
    V = np.array([[s1*s1, r*s1*s2], [r*s1*s2, s2*s2]]); e = np.array([m1, m2]) - RF
    w = np.linalg.solve(V, e); w /= w.sum(); mm = w @ [m1, m2]; sm = np.sqrt(w @ V @ w)
    print("tangency", w, mm, sm, (mm-RF)/sm)
    wm = (s2**2 - r*s1*s2) / (s1**2 + s2**2 - 2*r*s1*s2)
    f, ax = fig(0.86, 0.46)
    x, y = curve(m1, s1, m2, s2, r, np.linspace(-1.2, wm, 300)); ax.plot(x, y, color=NAVY, label="Efficient frontier of the risky assets")
    x, y = curve(m1, s1, m2, s2, r, np.linspace(wm, 2.0, 300)); ax.plot(x, y, color=SLATE, ls="--", lw=1.2)
    s = np.array([0, .4]); ax.plot(s, RF + (mm-RF)/sm*s, color=BRICK, label="Capital allocation line")
    ax.plot(sm, mm, "o", color=BRICK, ms=5.5, zorder=6); ax.annotate("Tangency\nportfolio $M$", (sm, mm), xytext=(-10, 8), textcoords="offset points", ha="right", fontsize=9)
    for a, b, t in ((s1, m1, "Asset 1"), (s2, m2, "Asset 2")):
        ax.plot(a, b, "o", color=NAVY, ms=4.5); ax.annotate(t, (a, b), xytext=(7, -9) if t[-1] == "2" else (-6, -11), ha="left" if t[-1] == "2" else "right", textcoords="offset points", fontsize=8.5)
    ax.plot(0, RF, "o", color=BRICK, ms=5, clip_on=False); ax.annotate("$R_f$", (0, RF), xytext=(7, -5), textcoords="offset points")
    ax.set_xlim(0, .4); ax.set_ylim(0, .22); steps(ax, .1, .04); pct(ax); ax.set_xlabel(LX); ax.set_ylabel(LY); ax.legend(loc="upper left"); save(f, "ch06-tangency")

def indifference():
    f, ax = fig(0.86, 0.46); s = np.linspace(0, .3, 200)
    for u, c in ((.02, SKY), (.05, "#3F689C"), (.08, NAVY)):
        ax.plot(s, u + 2*s**2, color=c); ax.text(.302, u + 2*.3**2, rf"$\bar U={100*u:.0f}\%$", va="center", fontsize=8.5, color=c)
    ax.plot(s, .05 + 5*s**2, color=BRICK, ls="--", lw=1.3); ax.text(.193, .247, r"$\gamma=10$", color=BRICK, ha="right"); ax.text(.245, .110, r"$\gamma=4$", color=NAVY, ha="left")
    ax.annotate("", xy=(.030, .185), xytext=(.075, .125), arrowprops=dict(arrowstyle="-|>", color=FOREST, lw=1.1)); ax.text(.030, .193, "higher utility", fontsize=8.5, color=FOREST, ha="center", va="bottom")
    ax.set_xlim(0, .3); ax.set_ylim(0, .28); steps(ax, .05, .05); pct(ax); ax.set_xlabel(LX); ax.set_ylabel(LY); save(f, "ch06-indifference")

def optimal():
    f, ax = fig(0.86, 0.48); s = np.linspace(0, .36, 200); S = (MU-RF)/SG
    ax.plot(s, RF + S*s, color="black", lw=1.4, label="Capital allocation line")
    for g, c in ((4, FOREST), (2, NAVY), (1.25, BRICK)):
        w = (MU-RF)/(g*SG**2); so, mo = w*SG, RF + w*(MU-RF); u = mo - g/2*so**2
        ax.plot(s, u + g/2*s**2, color=c, lw=1.3); ax.plot(so, mo, "o", color=c, ms=5.5, zorder=5)
        ax.annotate(rf"$\gamma={g:g}$", (so, mo), xytext=(4, -13), textcoords="offset points", color=c)
        print("optimal", g, w, so, mo)
    ax.set_xlim(0, .36); ax.set_ylim(0.02, .18); steps(ax, .05, .02); pct(ax); ax.set_xlabel(LX); ax.set_ylabel(LY); ax.legend(loc="upper left"); save(f, "ch06-optimal")

if __name__ == "__main__":
    import sys
    fs = dict(cal=cal, tangency=tangency, indifference=indifference, optimal=optimal)
    for n in (sys.argv[1:] or fs): fs[n]()
