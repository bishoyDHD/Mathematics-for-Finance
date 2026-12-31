"""Chapter 14: simulated hedging error, profit and loss of a short gamma position, long straddle."""
from common import *
from scipy.stats import norm
from options import call, d12, simulate

def error():
    f, ax = fig(.86, .42); b = np.arange(-5000, 5001, 250)
    for N, col, lab, a in ((100, NAVY, "daily rebalancing", .32), (20, OCHRE, "weekly rebalancing", .38)):
        x = simulate(N); print(N, x.mean(), x.std()); h, _ = np.histogram(x, b); h = h/len(x); ax.stairs(h, b, color=col, fill=True, alpha=a, lw=0); ax.stairs(h, b, color=col, lw=1.3, label=lab)
    ax.axvline(0, color=SLATE, ls=":", lw=1); ax.set_xlim(-4000, 4000); pct(ax, "y"); steps(ax, 1000, .05); ax.set_xticks(range(-4000, 4001, 1000)); ax.set_xticklabels([f"${v:,}$".replace(",", "{,}") for v in range(-4000, 4001, 1000)]); ax.set_ylim(0, None); ax.legend(loc="upper left"); ax.set_xlabel("Profit or loss at maturity in dollars"); ax.set_ylabel("Share of paths"); save(f, "ch14-error")

def gamma():
    S, K, T, r, s, n = 100., 100., .25, .05, .25, 500; a, b = d12(S, K, T, r, s); G = norm.pdf(a)/(S*s*np.sqrt(T)); th = -S*norm.pdf(a)*s/(2*np.sqrt(T))-r*K*np.exp(-r*T)*norm.cdf(b); x = np.linspace(-8, 8, 401)
    y = -n*(call(S+x, K, T-1/365, r, s)-call(S, K, T, r, s)-norm.cdf(a)*x); z = -n*(th/365+.5*G*x*x); f, ax = fig(.80, .44); ax.axhline(0, color=SLATE, lw=.8)
    ax.fill_between(x, 0, y, where=y >= 0, color=NAVY, alpha=.25, lw=0, interpolate=True); ax.fill_between(x, 0, y, where=y <= 0, color=BRICK, alpha=.15, lw=0, interpolate=True); ax.plot(x, y, color=NAVY, label="exact"); ax.plot(x, z, color=OCHRE, ls="--", lw=1.3, label="gamma--theta approximation")
    print("at +-5:", np.interp([-5, 5], x, y), np.interp(5, x, z), "zero at", x[y > 0][[0, -1]]); ax.set_xlim(-8, 8); ax.set_ylim(-520, 60); steps(ax, 2, 100); ax.legend(loc="lower center"); ax.set_xlabel("Change of the share price $\\delta S$"); ax.set_ylabel("Profit or loss in dollars"); save(f, "ch14-gamma")

def straddle():
    f, ax = fig(.80, .42); S = np.linspace(70, 130, 601); y = np.abs(S-100)-8.5
    ax.axhline(0, color=SLATE, lw=.8); ax.fill_between(S, 0, y, where=y >= 0, color=NAVY, alpha=.16, lw=0, interpolate=True); ax.fill_between(S, 0, y, where=y <= 0, color=BRICK, alpha=.18, lw=0, interpolate=True); ax.plot(S, y, color=NAVY, lw=1.9)
    for v, ha, dx in ((91.5, "right", -6), (108.5, "left", 6)): ax.plot(v, 0, "o", color="black", ms=4, zorder=5); ax.annotate(f"${v}$", (v, 0), xytext=(-dx, 7), textcoords="offset points", ha="left" if v < 100 else "right")
    ax.annotate("largest loss $8.5$", (100, -8.5), xytext=(26, -3), textcoords="offset points", color=BRICK, va="center", arrowprops=dict(arrowstyle="-", color=BRICK, lw=.8)); ax.set_xlim(70, 130); ax.set_ylim(-12, 23); steps(ax, 10, 5); ax.set_xlabel("Share price at maturity $S_T$"); ax.set_ylabel("Profit"); save(f, "ch14-straddle")

if __name__ == "__main__":
    import sys
    fs = dict(error=error, gamma=gamma, straddle=straddle)
    for n in (sys.argv[1:] or fs): fs[n]()
