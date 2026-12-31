"""Chapter 9: lotteries, utility functions, risk aversion, skewness, allocation."""
from common import *
LOT = [("(a) riskless", [200,187,172,157,143,129,114,99,85,70], [1,2,3,4,5,7,10,15,22,31]),
       ("(b) short shot", [130,115,101,86,71,57,43,28,13,0], [31,22,15,10,7,5,4,3,2,1]),
       ("(c) peaked", [200,186,172,159,146,132,119,106,93,80,66,53,40,26,13,0], [1,1,3,5,7,9,11,13,13,11,9,7,5,3,1,1]),
       ("(d) rectangular", [200,189,178,168,158,147,136,126,116,105,94,84,74,63,52,42,32,21,10,0], [5]*20),
       ("(e) bimodal", [200,186,172,159,146,132,119,106,93,80,66,53,40,26,13,0], [13,11,9,7,5,3,1,1,1,1,3,5,7,9,11,13]),
       ("(f) long shot", [439,390,341,292,244,195,146,98,49,0], [1,2,3,4,5,7,10,15,22,31])]

def lotteries():
    f, A = fig(1.0, 0.86, nrows=2, ncols=3, gridspec_kw=dict(height_ratios=[16, 20], wspace=.12, hspace=.20))
    for ax, (t, p, n), rows in zip(A.flat, LOT, (16, 16, 16, 20, 20, 20)):
        for i, (a, b) in enumerate(zip(p, n)):
            ax.text(-1.6, i, f"\\${a}", ha="right", va="center", fontsize=8); ax.vlines(np.arange(b), i-.33, i+.33, color=NAVY, lw=1.25)
        ax.set_title(t, fontsize=9.5, loc="left", x=0.0); ax.set_xlim(-7.5, 32); ax.set_ylim(rows-.4, -.7); ax.axis("off")
    save(f, "ch09-lotteries")

def shapes():
    f, ax = fig(0.86, 0.50); W = np.linspace(1, 250, 2000); g = 1/150
    q = lambda x: x - g/2*x**2; e = lambda x: -np.exp(-.02*x)
    for y, d, l, c, s in ((q, 1-g*100, "Quadratic", BRICK, "-"), (e, .02*np.exp(-2), "Exponential", OCHRE, "-"), (np.log, .01, r"Logarithmic ($\gamma=1$)", NAVY, "-"), (lambda x: -1/x, 1e-4, r"Power ($\gamma=2$)", FOREST, "--")):
        ax.plot(W, (y(W)-y(100.))/d, color=c, ls=s, label=l)
    ax.plot(150, (q(150)-q(100))/(1-g*100), "o", color=BRICK, ms=5, zorder=5); ax.annotate("satiation point", (150, (q(150)-q(100))/(1-g*100)), xytext=(8, -26), textcoords="offset points", fontsize=8.5, color=BRICK, arrowprops=dict(arrowstyle="-", color=BRICK, lw=.6))
    ax.plot(100, 0, "o", color="black", ms=3.5, zorder=6); ax.set_xlim(0, 250); ax.set_ylim(-250, 110); ax.set_xlabel("Wealth $W$"); ax.set_ylabel("Utility (shifted and scaled)"); ax.legend(loc="lower right"); save(f, "ch09-shapes")

def concavity():
    f, ax = fig(0.86, 0.50); W = np.linspace(30, 172, 400); a, b = 50., 150.; eu = (np.log(a)+np.log(b))/2; ce = np.exp(eu)
    ax.plot(W, np.log(W), color=NAVY); ax.text(158, 4.98, r"$u(W)=\ln W$", color=NAVY, ha="left", va="top"); ax.plot([a, b], np.log([a, b]), color=SLATE, lw=1.2)
    ax.plot([a, b], np.log([a, b]), "o", color=NAVY, ms=5); ax.plot([ce, 100], [eu, eu], color=BRICK, lw=2.2); ax.plot([100, 100], [3.3, np.log(100)], color=SLATE, ls=":", lw=1); ax.plot([ce, ce], [3.3, eu], color=SLATE, ls=":", lw=1)
    ax.plot(100, np.log(100), "s", color=FOREST, ms=5.5, zorder=5); ax.plot(100, eu, "o", color=BRICK, ms=5.5, zorder=5); ax.plot(ce, eu, "^", color=OCHRE, ms=6, zorder=5)
    ax.annotate(r"$u(\mathbb{E}[W])$", (100, np.log(100)), xytext=(-8, 7), textcoords="offset points", ha="right", color=FOREST); ax.annotate(r"$\mathbb{E}[u(W)]$", (100, eu), xytext=(8, -9), textcoords="offset points", color=BRICK)
    ax.annotate(r"risk premium", ((ce+100)/2, eu), xytext=(58, -46), textcoords="offset points", ha="center", color=BRICK, fontsize=9, arrowprops=dict(arrowstyle="-", color=BRICK, lw=.6, shrinkB=2))
    ax.set_xlim(30, 185); ax.set_ylim(3.3, 5.3); ax.set_xticks([50, ce, 100, 150]); ax.set_xticklabels(["50", r"$\mathrm{CE}$", r"$\mathbb{E}[W]$", "150"]); ax.set_xlabel("Wealth $W$"); ax.set_ylabel("Utility $u(W)$"); save(f, "ch09-concavity")

def marginal():
    f, (ax, bx) = fig(1.0, 0.42, ncols=2, gridspec_kw=dict(wspace=.28)); W = np.linspace(5, 210, 600); ax.plot(W, np.log(W), color=NAVY)
    for k in range(4):
        a, b = 40*(k+1), 40*(k+2); ax.plot([a, b], [np.log(a)]*2, color=SLATE, lw=.8); ax.plot([b, b], np.log([a, b]), color=BRICK, lw=2); ax.text(b+4, np.log(a*b)/2 - .03, rf"$+{np.log(b/a):.2f}$", fontsize=8.5, color=BRICK, va="center")
    ax.set_xlim(0, 225); ax.set_ylim(2.8, 5.6); ax.set_xticks([0, 40, 80, 120, 160, 200]); ax.set_xlabel("Wealth $W$"); ax.set_ylabel(r"$u(W)=\ln W$"); g = 1/150
    for y, l, c, s in ((lambda x: (1-g*x)/(1-g*100), "Quadratic", BRICK, "-"), (lambda x: np.exp(-.02*(x-100)), "Exponential", OCHRE, "-"), (lambda x: 100/x, "Logarithmic", NAVY, "-"), (lambda x: (100/x)**2, r"Power ($\gamma=2$)", FOREST, "--")): bx.plot(W, y(W), color=c, ls=s, label=l)
    bx.axhline(0, color=SLATE, lw=.7); bx.set_xlim(0, 210); bx.set_ylim(-.8, 5); bx.set_xlabel("Wealth $W$"); bx.set_ylabel(r"$u'(W)/u'(100)$"); bx.legend(loc="upper right"); save(f, "ch09-marginal")

def measures():
    f, (ax, bx) = fig(1.0, 0.42, ncols=2, gridspec_kw=dict(wspace=.26)); W = np.linspace(2, 240, 800); g = .004; A = {("Quadratic", BRICK, "-"): g/(1-g*W), ("Exponential", OCHRE, "-"): .01+0*W, ("Logarithmic", NAVY, "-"): 1/W, (r"Power ($\gamma=2$)", FOREST, "--"): 2/W}
    for (l, c, s), y in A.items(): ax.plot(W, y, color=c, ls=s, label=l); bx.plot(W, W*y, color=c, ls=s)
    ax.set_ylim(0, .05); bx.set_ylim(0, 5); ax.set_ylabel("Absolute risk aversion $A(W)$"); bx.set_ylabel("Relative risk aversion $R(W)$"); f.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=4, bbox_to_anchor=(.5, .90), columnspacing=1.6)
    for x in (ax, bx): x.set_xlim(0, 240); x.set_xlabel("Wealth $W$"); x.set_xticks(range(0, 250, 50))
    save(f, "ch09-measures")

def premium():
    ce = lambda g: np.sqrt(50*150.) if abs(g-1) < 1e-12 else (.5*50**(1-g)+.5*150**(1-g))**(1/(1-g)); g = np.linspace(0, 6, 400); f, ax = fig(0.86, 0.42); ax.plot(g, [100-ce(x) for x in g], color=NAVY)
    for x in (.5, 1, 2, 3):
        y = 100-ce(x); print("premium", x, y); ax.plot(x, y, "o", color=BRICK, ms=5, zorder=5); ax.annotate(rf"$\gamma={x:g}$: \${y:.2f}", (x, y), xytext=(8, -9), textcoords="offset points", fontsize=9)
    ax.axhline(50, color=SLATE, ls=":", lw=1); ax.text(.08, 48.6, "largest possible risk premium (\\$50)", fontsize=8.5, color=SLATE, va="top"); ax.set_xlim(0, 6); ax.set_ylim(0, 54); ax.set_xlabel(r"Relative risk aversion $\gamma$"); ax.set_ylabel(r"Risk premium in dollars"); save(f, "ch09-premium")

def skew():
    from scipy.stats import norm, skewnorm
    from scipy.integrate import quad
    a = 5; d = a/np.sqrt(1+a*a); sc = .2/np.sqrt(1-2*d*d/np.pi); lo = .1-sc*d*np.sqrt(2/np.pi); D = (("Normal", norm(.1, .2), NAVY, "-"), ("Skewed to the right", skewnorm(a, lo, sc), FOREST, "--"), ("Skewed to the left", skewnorm(-a, .2-lo, sc), BRICK, "-."))
    f, (ax, bx) = fig(1.0, 0.44, ncols=2, gridspec_kw=dict(wspace=.30)); x = np.linspace(-.7, .9, 600); G = np.linspace(0, 4, 33)
    for l, h, c, s in D:
        ax.plot(x, h.pdf(x), color=c, ls=s, label=l); r = []
        for g in G:
            u = (lambda t: np.log(1+t)) if g == 1 else (lambda t: (1+t)**(1-g)); v = quad(lambda t: u(t)*h.pdf(t), -.9, 3, points=[-.5, 0, .1, .5, 1], limit=400)[0]/h.sf(-.9); r.append((np.exp(v) if g == 1 else v**(1/(1-g)))-1)
        bx.plot(G, r, color=c, ls=s); print(l, "gamma=3:", r[24])
    ax.axvline(.1, color=SLATE, ls=":", lw=1); ax.set_xlim(-.7, .9); ax.set_ylim(0, 2.4); steps(ax, .4); pct(ax, "x"); ax.set_xlabel("Return"); ax.set_ylabel("Density"); f.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=3, bbox_to_anchor=(.5, .90), columnspacing=1.8); bx.set_xlim(0, 4); bx.set_ylim(-.06, .11); pct(bx, "y"); steps(bx, 1, .05); bx.set_xlabel(r"Relative risk aversion $\gamma$"); bx.set_ylabel("Certainty equivalent of the return"); save(f, "ch09-skew")

def allocation():
    f, (ax, bx) = fig(1.0, 0.42, ncols=2, gridspec_kw=dict(wspace=.30)); W = np.linspace(10, 200, 400); m = .10/.09
    ax.plot(W, m/(.01*W), color=BRICK, label=r"Exponential, $\gamma=0.01$"); bx.plot(W, 0*W+m/.01, color=BRICK)
    for g, c, s in ((1, NAVY, "-"), (2, "#3F689C", "--"), (3, SKY, "-.")): ax.plot(W, 0*W+m/g, color=c, ls=s, label=rf"Power, $\gamma={g}$"); bx.plot(W, W*m/g, color=c, ls=s)
    ax.set_ylim(0, 2.4); ax.set_ylabel("Fraction of wealth in the risky asset"); bx.set_ylim(0, 230); bx.set_ylabel("Dollars in the risky asset"); f.legend(*ax.get_legend_handles_labels(), loc="lower center", ncol=4, bbox_to_anchor=(.5, .90), columnspacing=1.6)
    for x in (ax, bx): x.set_xlim(0, 200); x.set_xlabel("Initial wealth $W_0$"); x.set_xticks(range(0, 210, 50))
    save(f, "ch09-allocation")

if __name__ == "__main__":
    import sys
    fs = dict(lotteries=lotteries, shapes=shapes, concavity=concavity, marginal=marginal, measures=measures, premium=premium, skew=skew, allocation=allocation)
    for n in (sys.argv[1:] or fs): fs[n]()
