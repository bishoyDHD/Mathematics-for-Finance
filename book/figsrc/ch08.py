"""Chapter 8: security market line, decomposition of risk, regressions."""
from common import *
RF, RM = .03, .10

def sml():
    f, ax = fig(0.86, 0.48); b = np.array([0, 1.8]); L = lambda x: RF + x*(RM-RF)
    ax.plot(b, L(b), color=NAVY)
    for x, t, dx, dy, ha in ((0, "Risk-free asset", 8, -4, "left"), (.8, "A", 7, -9, "left"), (1.0, "Market portfolio $M$", 8, -9, "left"), (1.5, "B", 7, -9, "left")):
        ax.plot(x, L(x), "o", color=NAVY, ms=5, clip_on=False, zorder=5); ax.annotate(t, (x, L(x)), xytext=(dx, dy), ha=ha, textcoords="offset points", fontsize=9)
    for x, y, t, c, s, dy in ((1.2, .15, r"C, underpriced ($\alpha>0$)", FOREST, "^", 6), (.72, .035, r"D, overpriced ($\alpha<0$)", BRICK, "s", -14)):
        ax.plot([x, x], [y, L(x)], color=c, ls="--", lw=1); ax.plot(x, y, s, color=c, ms=6, zorder=5); ax.annotate(t, (x, y), xytext=(0, dy), ha="center", textcoords="offset points", fontsize=9, color=c)
    ax.text(1.225, .132, r"$\alpha_C$", color=FOREST); ax.text(.745, .056, r"$\alpha_D$", color=BRICK)
    ax.set_xlim(0, 1.8); ax.set_ylim(0, .18); steps(ax, .5, .03); pct(ax, "y"); ax.set_xlabel(r"Beta $\beta$"); ax.set_ylabel("Expected return"); save(f, "ch08-sml")

def decomposition():
    f, ax = fig(0.86, 0.46); lab = ["Defensive\n($\\beta=0.5$)", "Average\n($\\beta=1.0$)", "Aggressive\n($\\beta=1.5$)", "Large specific risk\n($\\beta=1.0$)"]
    s = np.array([.5, 1, 1.5, 1])**2*.04; e = np.array([.10, .10, .10, .25])**2; x = np.arange(4)
    ax.bar(x, s, .55, color=NAVY, alpha=.85, label=r"Systematic part $\beta_i^2\,\mathrm{Var}(R_M)$"); ax.bar(x, e, .55, bottom=s, color="#D9A441", label=r"Idiosyncratic part $\mathrm{Var}(\varepsilon_i)$")
    for i in range(4): ax.text(i, s[i]+e[i]+.0025, rf"$R^2={s[i]/(s[i]+e[i]):.2f}$", ha="center", fontsize=9)
    ax.set_xticks(x); ax.set_xticklabels(lab); ax.set_ylim(0, .13); ax.set_ylabel(r"Variance $\mathrm{Var}(R_i)$"); ax.grid(axis="x", visible=False); ax.legend(loc="upper left"); save(f, "ch08-decomposition")

def ols(x, y):
    n = len(x); sx = ((x-x.mean())**2).sum(); b = ((x-x.mean())*(y-y.mean())).sum()/sx; a = y.mean()-b*x.mean(); r = y-a-b*x
    s = np.sqrt((r**2).sum()/(n-2)); return dict(a=a, b=b, seb=s/np.sqrt(sx), sea=s*np.sqrt(1/n+x.mean()**2/sx), r2=1-(r**2).sum()/((y-y.mean())**2).sum())

def characteristic():
    g = np.random.RandomState(42); x = g.normal(.01, .04, 60) - .02/12; y = .005 + 1.35*x + g.normal(0, .03, 60); o = ols(x, y); print("characteristic", o, "t(alpha)", o["a"]/o["sea"])
    f, ax = fig(0.86, 0.5); ax.axhline(0, color=SLATE, lw=.7); ax.axvline(0, color=SLATE, lw=.7)
    ax.plot(x, y, "o", ms=3.8, color=SKY, mec=NAVY, mew=.4, alpha=.85); q = np.array([-.08, .085])
    ax.plot(q, o["a"]+o["b"]*q, color=BRICK, label=rf"Fitted line: $\hat\alpha={100*o['a']:.2f}\%$, $\hat\beta={o['b']:.2f}$, $R^2={o['r2']:.2f}$"); ax.plot(q, o["b"]*q, color=SLATE, ls="--", lw=1.1, label=r"Prediction of the CAPM ($\alpha=0$)")
    ax.set_xlim(-.08, .085); steps(ax, .02, .05); pct(ax); ax.set_xlabel("Excess return on the market"); ax.set_ylabel("Excess return on the asset"); ax.legend(loc="upper left", frameon=True, facecolor="white", edgecolor="none", framealpha=.9); save(f, "ch08-characteristic")

def estimation():
    g = np.random.RandomState(123); x = g.normal(.01, .05, 60) - .02/12; f, A = fig(1.0, 0.84, nrows=2, ncols=2, sharex=True, sharey=True, gridspec_kw=dict(wspace=.10, hspace=.24)); q = np.array([-.145, .14])
    for ax, (t, b, a, s) in zip(A.flat, (("Defensive share", .6, .001, .03), ("Market-like share", 1.0, 0, .02), ("Aggressive share", 1.5, .002, .04), ("Share with a low correlation", .3, .003, .06))):
        y = a + b*x + g.normal(0, s, 60); o = ols(x, y); print(t, o)
        ax.axhline(0, color=SLATE, lw=.6); ax.axvline(0, color=SLATE, lw=.6); ax.plot(x, y, "o", ms=3.0, color=SKY, mec=NAVY, mew=.35, alpha=.85)
        ax.plot(q, a+b*q, color=SLATE, ls="--", lw=1.1); ax.plot(q, o["a"]+o["b"]*q, color=BRICK, lw=1.5); ax.set_title(t, fontsize=9.5)
        ax.text(.03, .96, rf"$\hat\beta={o['b']:.2f}$, $R^2={o['r2']:.2f}$" + "\n" + rf"$\mathrm{{SE}}(\hat\beta)={o['seb']:.2f}$", transform=ax.transAxes, va="top", fontsize=8.5, linespacing=1.5, bbox=dict(fc="white", ec="none", alpha=.85, pad=1.5))
        ax.set_xlim(*q); ax.set_ylim(-.24, .24); steps(ax, .05, .1); pct(ax)
    for ax in A[1]: ax.set_xlabel("Excess return on the market")
    for ax in A[:, 0]: ax.set_ylabel("Excess return on the share")
    save(f, "ch08-estimation")

if __name__ == "__main__":
    import sys
    fs = dict(sml=sml, decomposition=decomposition, characteristic=characteristic, estimation=estimation)
    for n in (sys.argv[1:] or fs): fs[n]()
