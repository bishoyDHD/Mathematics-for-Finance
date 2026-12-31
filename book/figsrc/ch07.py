"""Chapter 7: diversification, three assets, minimum-variance frontier, tangency."""
from common import *
MU = np.array([.08, .12, .15]); V = np.array([[.04, .01, .02], [.01, .09, .03], [.02, .03, .16]]); RF = .03
IV = np.linalg.inv(V); one = np.ones(3)
a, b, c = one @ IV @ one, one @ IV @ MU, MU @ IV @ MU; d = a*c - b*b
sig = lambda m: np.sqrt(1/a + a/d*(m - b/a)**2)
z = IV @ (MU - RF); wM = z / z.sum(); mM, sM = wM @ MU, np.sqrt(wM @ V @ wM)
LX, LY = r"Standard deviation $\sigma$", r"Expected return $\mu$"

def diversification():
    f, ax = fig(0.86, 0.5); n = np.arange(1, 101); s = np.sqrt(.09/n + (n-1)/n*.0315); L = np.sqrt(.0315)
    ax.fill_between(n, L, s, color=OCHRE, alpha=.22, lw=0); ax.fill_between(n, 0, L, color=NAVY, alpha=.07, lw=0)
    ax.plot(n, s, color=NAVY); ax.axhline(L, color=BRICK, ls="--", lw=1.2)
    for k, dx, dy in ((1, 7, -2), (5, 6, 5), (10, 7, 1.5), (50, 0, 6)):
        ax.plot(k, s[k-1], "o", color=NAVY, ms=4.5, zorder=5); ax.annotate(rf"$n={k}$: {100*s[k-1]:.1f}\%", (k, s[k-1]), xytext=(dx, dy), textcoords="offset points", fontsize=8.5)
    ax.text(60, .085, "systematic risk", color=NAVY, ha="center", fontsize=9.5, style="italic")
    ax.annotate("diversifiable risk", xy=(2.6, .195), xytext=(9, .125), color="#8A5A12", fontsize=9.5, style="italic", va="center", arrowprops=dict(arrowstyle="-", color=OCHRE, lw=.7))
    ax.text(99, L - .008, r"limit 17.7\%", color=BRICK, ha="right", va="top", fontsize=8.5)
    ax.set_xlim(0, 100); ax.set_ylim(0, .33); steps(ax, 20, .05); pct(ax, "y"); ax.set_xlabel("Number of assets $n$"); ax.set_ylabel(r"Standard deviation $\sigma_P$"); save(f, "ch07-diversification")

def three():
    f, (ax, bx) = fig(1.0, 0.47, ncols=2, gridspec_kw=dict(wspace=.42, width_ratios=[1.12, 1]))
    import matplotlib.tri as tri
    cm = matplotlib.colors.LinearSegmentedColormap.from_list("n", ["#F0F4F9", "#86A6CA"])
    ax.tricontourf(tri.Triangulation([1, 0, 0], [0, 1, 0]), MU, levels=np.arange(.08, .1501, .01), cmap=cm)
    N = 160; P = np.array([(i/N, j/N) for i in range(N+1) for j in range(N+1-i)]); W = np.column_stack([P, 1 - P.sum(1)])
    cs = ax.tricontour(tri.Triangulation(P[:, 0], P[:, 1]), np.sqrt(np.einsum("ki,ij,kj->k", W, V, W)), levels=[.18, .20, .25, .30], colors=SLATE, linewidths=.8)
    ax.clabel(cs, fmt=lambda v: rf"{100*v:.0f}\%", fontsize=7.5, inline_spacing=2, manual=[(.62, .23), (.42, .36), (.20, .42), (.10, .28)])
    ax.plot([0, 1, 0, 0], [0, 0, 1, 0], color=NAVY, lw=1.2); w = IV @ one / a
    ax.plot(w[0], w[1], "o", color=BRICK, ms=4.5, zorder=5); ax.annotate("MVP", (w[0], w[1]), xytext=(7, 4), textcoords="offset points", color=BRICK, fontsize=8.5)
    for x, y, t, dx, dy, ha in ((1, 0, "Asset 1", -3, 9, "left"), (0, 1, "Asset 2", 7, 1, "left"), (0, 0, "Asset 3", 4, 4, "left")):
        ax.plot(x, y, "o", color=NAVY, ms=4.5, clip_on=False, zorder=5); ax.annotate(t, (x, y), xytext=(dx, dy), ha=ha, textcoords="offset points", fontsize=8.5)
    ax.set_xlim(0, 1.09); ax.set_ylim(0, 1.09); ax.set_aspect("equal"); ax.grid(False); ax.set_xlabel("Weight $w_1$"); ax.set_ylabel("Weight $w_2$"); ax.set_xticks(np.arange(0, 1.1, .25)); ax.set_yticks(np.arange(0, 1.1, .25))
    # attainable set without short selling: for each expected return the segment of portfolios is explicit
    ms = np.linspace(.08, .15, 400); lo, hi = [], []
    for m in ms:
        t = (m-.08)/.07; e1 = np.array([1-t, 0, t]); e2 = np.array([1-(m-.08)/.04, (m-.08)/.04, 0]) if m <= .12 else np.array([0, 1-(m-.12)/.03, (m-.12)/.03])
        u = e2 - e1; q = u @ V @ u; t = np.clip(-(e1 @ V @ u)/q, 0, 1) if q > 1e-14 else 0; w = e1 + t*u
        lo.append(np.sqrt(w @ V @ w)); hi.append(max(np.sqrt(e1 @ V @ e1), np.sqrt(e2 @ V @ e2)))
    lo, hi = np.array(lo), np.array(hi); bx.fill_betweenx(ms, lo, hi, color="#7FA0C6", alpha=.35, lw=0)
    k = ms >= b/a; bx.plot(lo[k], ms[k], color=NAVY, lw=1.9); bx.plot(lo[~k], ms[~k], color=SLATE, ls="--", lw=1.1)
    for i, (dx, dy) in enumerate(((5, -9), (6, -8), (-4, 5))):
        bx.plot(np.sqrt(V[i, i]), MU[i], "o", color=NAVY, ms=4.5, zorder=5); bx.annotate(f"Asset {i+1}", (np.sqrt(V[i, i]), MU[i]), xytext=(dx, dy), ha="left" if i < 2 else "right", textcoords="offset points", fontsize=8.5)
    bx.plot(1/np.sqrt(a), b/a, "o", color=BRICK, ms=4.5, zorder=5); bx.annotate("MVP", (1/np.sqrt(a), b/a), xytext=(-5, 0), ha="right", va="center", textcoords="offset points", color=BRICK, fontsize=8.5)
    bx.text(.170, .133, "efficient\nportfolios", color=NAVY, ha="center", fontsize=8.5, va="center")
    bx.set_xlim(.10, .42); bx.set_ylim(.07, .16); steps(bx, .1, .02); pct(bx); bx.set_xlabel(LX); bx.set_ylabel(LY); save(f, "ch07-three")

def base(ax, lab=True):
    for i, (dx, dy) in enumerate(((7, -4), (7, -4), (7, -4))):
        s = np.sqrt(V[i, i]); ax.plot(s, MU[i], "o", color=NAVY, ms=4.5, zorder=5); ax.annotate(f"Asset {i+1}", (s, MU[i]), xytext=(dx, dy), textcoords="offset points", fontsize=8.5)

def frontier():
    f, ax = fig(0.86, 0.47); m = np.linspace(.02, .20, 500); s = sig(m)
    ax.fill_betweenx(m, s, .6, color=NAVY, alpha=.07, lw=0); k = m >= b/a
    ax.plot(s[k], m[k], color=NAVY, label="Efficient frontier"); ax.plot(s[~k], m[~k], color=SLATE, ls="--", lw=1.3, label="Dominated branch")
    base(ax); ax.plot(1/np.sqrt(a), b/a, "o", color=BRICK, ms=5, zorder=6); ax.annotate("Minimum-variance\nportfolio", (1/np.sqrt(a), b/a), xytext=(-8, 0), ha="right", va="center", textcoords="offset points", color=BRICK, fontsize=8.5)
    ax.set_xlim(0, .45); ax.set_ylim(.04, .18); steps(ax, .1, .02); pct(ax); ax.set_xlabel(LX); ax.set_ylabel(LY); ax.legend(loc="upper left"); save(f, "ch07-frontier")

def cal():
    f, ax = fig(0.86, 0.47); m = np.linspace(b/a, .20, 500); s = sig(m)
    ax.plot(s, m, color=NAVY, label="Efficient frontier of the risky assets"); q = np.array([0, .45]); ax.plot(q, RF + (mM-RF)/sM*q, color=BRICK, label="Capital allocation line")
    base(ax); ax.plot(sM, mM, "o", color=BRICK, ms=5.5, zorder=6); ax.annotate("Tangency\nportfolio $M$", (sM, mM), xytext=(-9, 7), ha="right", textcoords="offset points", fontsize=9)
    ax.plot(1/np.sqrt(a), b/a, "o", color=FOREST, ms=5, zorder=6); ax.annotate("MVP", (1/np.sqrt(a), b/a), xytext=(5, -10), textcoords="offset points", fontsize=8.5, color=FOREST)
    ax.plot(0, RF, "o", color=BRICK, ms=5, clip_on=False, zorder=6); ax.annotate("$R_f$", (0, RF), xytext=(7, -5), textcoords="offset points")
    ax.set_xlim(0, .45); ax.set_ylim(.02, .18); steps(ax, .1, .02); pct(ax); ax.set_xlabel(LX); ax.set_ylabel(LY); ax.legend(loc="upper left"); save(f, "ch07-cal")

if __name__ == "__main__":
    import sys
    fs = dict(diversification=diversification, three=three, frontier=frontier, cal=cal)
    for n in (sys.argv[1:] or fs): fs[n]()
