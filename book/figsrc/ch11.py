"""Chapter 11: forward payoffs, forward curves and convergence, margin account, hedges."""
from common import *

def payoff():
    f, ax = fig(0.80, 0.44); S = np.array([50., 150.])
    ax.plot(S, S-100, color=NAVY); ax.plot(S, 100-S, color=BRICK, ls="--"); ax.axhline(0, color=SLATE, lw=.8); ax.plot(100, 0, "o", color="black", ms=4, zorder=5)
    ax.text(123, 29, "long forward\n$S_T-K$", color=NAVY, ha="right", va="bottom", linespacing=1.3); ax.text(123, -29, "short forward\n$K-S_T$", color=BRICK, ha="right", va="top", linespacing=1.3)
    ax.annotate("$K=100$", (100, 0), xytext=(0, -17), textcoords="offset points", ha="center")
    ax.set_xlim(50, 150); ax.set_ylim(-52, 52); ax.set_xlabel("Spot price at maturity $S_T$"); ax.set_ylabel("Payoff"); save(f, "ch11-payoff")

def curves():
    f, (ax, bx) = fig(1.0, 0.42, ncols=2, gridspec_kw=dict(wspace=.24)); T = np.linspace(0, 2, 100)
    ax.plot(T, 100*np.exp(.05*T), color=NAVY); ax.plot(T, 100*np.exp(-.08*T), color=BRICK, ls="--"); ax.axhline(100, color=SLATE, ls=":", lw=1); ax.plot(0, 100, "o", color="black", ms=4.5, zorder=5, clip_on=False)
    ax.text(1.15, 107.6, "contango", color=NAVY, ha="right"); ax.text(1.1, 89.0, "backwardation", color=BRICK, ha="right"); ax.text(1.96, 100.4, "spot price", color=SLATE, ha="right", va="bottom", fontsize=8.5)
    ax.set_xlim(0, 2); ax.set_ylim(82, 113); ax.set_xticks([0, .5, 1, 1.5, 2]); ax.set_xlabel("Maturity $T$ in years"); ax.set_ylabel("Forward price $F_0(T)$")
    g = np.random.default_rng(103); n = 252; t = np.arange(n+1)/n; S = 100*np.exp(np.r_[0, np.cumsum(.18*np.sqrt(1/n)*g.standard_normal(n)+(.03-.0162)/n)]); F = S*np.exp(.09*(1-t))
    bx.plot(12*t, S, color=NAVY, lw=1.2, label="spot price $S_t$"); bx.plot(12*t, F, color=OCHRE, lw=1.2, label="futures price $F_t$"); bx.fill_between(12*t, S, F, color=OCHRE, alpha=.18, lw=0); bx.plot(12, S[-1], "o", color="black", ms=4.5, zorder=5, clip_on=False)
    bx.set_xlim(0, 12); bx.set_xticks(range(0, 13, 3)); bx.set_xlabel("Time $t$ in months"); bx.set_ylabel("Price"); bx.legend(loc="best"); print(S.min(), F.max()); save(f, "ch11-curves")

def margin():
    f, ax = fig(0.86, 0.42); d = [0, 1, 2, 3]; b = [9000, 8100, 7200, 6600]; d2 = [3, 4, 5]; b2 = [9000, 9900, 11100]
    ax.plot(d, b, "o-", color=NAVY, ms=5); ax.plot(d2, b2, "o-", color=NAVY, ms=5); ax.annotate("", (3, 8900), xytext=(3, 6700), arrowprops=dict(arrowstyle="-|>", color=FOREST, lw=1.6)); ax.text(3.08, 7850, "deposit of \\$2,400", color=FOREST, va="center")
    ax.axhline(9000, color=SLATE, ls=":", lw=1.1); ax.axhline(6750, color=BRICK, ls="--", lw=1.1); ax.text(5.22, 9080, "initial margin", ha="right", va="bottom", color=SLATE, fontsize=8.5); ax.text(5.22, 6690, "maintenance margin", ha="right", va="top", color=BRICK, fontsize=8.5)
    for x, y, v, o in ((0, 9000, "9,000", (4, 8)), (1, 8100, "8,100", (6, 5)), (2, 7200, "7,200", (6, 5)), (3, 6600, "6,600", (0, -15)), (4, 9900, "9,900", (-8, 7)), (5, 11100, "11,100", (-10, 6))): ax.annotate(v, (x, y), xytext=o, textcoords="offset points", ha="center" if x in (3, 4, 5) else "left", fontsize=8.5)
    ax.set_xlim(-.15, 5.25); ax.set_ylim(5700, 11900); ax.set_yticks(range(6000, 12000, 1000)); ax.set_yticklabels([f"{y:,}" for y in range(6000, 12000, 1000)]); ax.set_xlabel("Day"); ax.set_ylabel("Balance in dollars"); save(f, "ch11-margin")

def hedge():
    f, (ax, bx) = fig(1.0, 0.43, ncols=2, gridspec_kw=dict(wspace=.32)); S = np.array([4.8, 7.0])
    ax.plot(S, 100*S, color=BRICK, ls="--"); ax.plot(S, 100*(5.9-S), color=OCHRE, ls="-."); ax.plot(S, 0*S+590, color=NAVY)
    for s in (5.2, 6.4): ax.plot([s]*3, [100*s, 100*(5.9-s), 590], "o", color="black", ms=3.2, zorder=5)
    ax.axhline(0, color=SLATE, lw=.8); ax.text(4.86, 606, "with hedge", color=NAVY, va="bottom"); ax.text(5.28, 512, "without hedge", color=BRICK, va="top"); ax.text(5.65, 52, "gain on the futures", color=OCHRE)
    ax.set_xlim(4.8, 7.0); ax.set_ylim(-130, 740); ax.set_xlabel("Spot price at harvest (\\$ per bushel)"); ax.set_ylabel("Revenue in thousand dollars"); steps(ax, .4)
    h = np.linspace(0, 2.04, 300); v = 1-2*h*.85*.10/.12+h**2*(.10/.12)**2; bx.plot(h, v, color=NAVY); hs = 1.02; bx.plot(hs, 1-.7225, "o", color=BRICK, ms=5.5, zorder=5); bx.plot([hs, hs], [0, 1-.7225], color=BRICK, ls=":", lw=1); print("min", v.min(), h[v.argmin()])
    bx.annotate("$h^*=1.02$", (hs, 1-.7225), xytext=(0, 12), textcoords="offset points", ha="center", color=BRICK); bx.set_xlim(0, 2.04); bx.set_ylim(0, 1.05); pct(bx, "y"); steps(bx, .5, .25); bx.set_xlabel("Hedge ratio $h$"); bx.set_ylabel("Variance relative to no hedge"); save(f, "ch11-hedge")

if __name__ == "__main__":
    import sys
    fs = dict(payoff=payoff, curves=curves, margin=margin, hedge=hedge)
    for n in (sys.argv[1:] or fs): fs[n]()
