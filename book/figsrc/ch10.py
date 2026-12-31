"""Chapter 10: loss quantiles, distribution functions of the bond example, fat tails."""
from common import *
from scipy.stats import norm, t

def quantiles():
    f, ax = fig(0.92, 0.46); m, s = -.001, .01; x = np.linspace(-.035, .038, 900); d = norm(m, s)
    v95, v99 = d.ppf(.95), d.ppf(.99); print("VaR", v95, v99)
    ax.plot(x, d.pdf(x), color=NAVY); a = x >= v95; b = x >= v99
    ax.fill_between(np.r_[v95, x[a]], d.pdf(np.r_[v95, x[a]]), color=OCHRE, alpha=.35, lw=0); ax.fill_between(np.r_[v99, x[b]], d.pdf(np.r_[v99, x[b]]), color=BRICK, alpha=.65, lw=0)
    for v, c, h, l in ((v95, OCHRE, 27, r"$\mathrm{VaR}_{0.95}=1.54\%$"), (v99, BRICK, 17, r"$\mathrm{VaR}_{0.99}=2.23\%$")):
        ax.plot([v, v], [0, h], color=c, lw=1.4, ls="--"); ax.text(v+.0006, h, l, color=c, va="top", fontsize=9.5)
    ax.plot([m, m], [0, d.pdf(m)], color=SLATE, ls=":", lw=1); ax.text(m-.0008, 2.0, r"mean $-0.1\%$", color=SLATE, ha="right", fontsize=8.5)
    ax.set_xlim(-.035, .038); ax.set_ylim(0, 43); steps(ax, .01); pct(ax, "x"); ax.set_xlabel("Loss $L$"); ax.set_ylabel("Density"); save(f, "ch10-quantiles")

def bonds():
    f, A = fig(1.0, 0.40, ncols=2, gridspec_kw=dict(wspace=.22), sharey=True)
    for ax, ti, xs, F, v in ((A[0], "One bond", [0, 100], [.96, 1.], 0), (A[1], "Two bonds", [0, 100, 200], [.9216, .9984, 1.], 100)):
        e = xs[1:]+[240]
        ax.plot([-40, 0], [.9, .9], color="none")
        for x0, x1, y in zip(xs, e, F): ax.plot([x0, x1], [y, y], color=NAVY, lw=1.8, solid_capstyle="butt"); ax.plot(x0, y, "o", color=NAVY, ms=4.5)
        for x0, y0, y1 in zip(xs, [.90]+F[:-1], F): ax.plot([x0, x0], [y0, y1], color=NAVY, lw=.8, ls=":")
        ax.axhline(.95, color=BRICK, ls="--", lw=1.1); ax.plot(v, .95, "D", color=BRICK, ms=5, zorder=6)
        ax.annotate(rf"$\mathrm{{VaR}}_{{0.95}}={v}$" if v == 0 else r"$\mathrm{VaR}_{0.95}=\$100$", (v, .95), xytext=(9, -13), textcoords="offset points", color=BRICK, fontsize=9.5)
        ax.set_title(ti, fontsize=9.5); ax.set_xlim(-40, 240); ax.set_ylim(.90, 1.005); ax.set_xticks([0, 100, 200]); ax.set_xticklabels([r"\$0", r"\$100", r"\$200"]); ax.set_xlabel("Loss $x$")
        ax.set_yticks([.90, .92, .94, .96, .98, 1.0]); ax.set_yticklabels(["0.90", "0.92", "0.94", "0.96", "0.98", "1.00"])
    A[0].set_ylabel(r"$\mathbb{P}(L\le x)$"); save(f, "ch10-bonds")

def tails():
    f, (ax, bx) = fig(1.0, 0.43, ncols=2, gridspec_kw=dict(wspace=.27)); s = .02; sc = s*np.sqrt(3/5); x = np.linspace(-.08, .10, 900)
    ax.plot(x, norm.pdf(x, 0, s), color=NAVY, label=r"Normal, $\sigma=2\%$"); ax.plot(x, t.pdf(x/sc, 5)/sc, color=BRICK, ls="--", label=r"$t_5$, standard deviation 2\%")
    a = np.linspace(.90, .999, 500); bx.plot(a, s*norm.ppf(a), color=NAVY); bx.plot(a, s*t.ppf(a, 5), color=OCHRE, ls="-.", label=r"$t_5$, scale parameter 2\%"); bx.plot(a, sc*t.ppf(a, 5), color=BRICK, ls="--")
    for y, c in ((s*norm.ppf(.99), NAVY), (s*t.ppf(.99, 5), OCHRE), (sc*t.ppf(.99, 5), BRICK)): bx.plot(.99, y, "o", color=c, ms=4.5)
    ax.set_xlim(-.08, .10); ax.set_ylim(0, 26); steps(ax, .04); pct(ax, "x"); ax.set_xlabel("Loss"); ax.set_ylabel("Density")
    bx.set_xlim(.90, 1.0); bx.set_ylim(.02, .12); bx.set_xticks([.90, .92, .94, .96, .98, 1.0]); pct(bx); steps(bx, None, .02); bx.set_xlabel(r"Confidence level $\alpha$"); bx.set_ylabel(r"$\mathrm{VaR}_\alpha$")
    h, l = ax.get_legend_handles_labels(); h2, l2 = bx.get_legend_handles_labels(); f.legend(h+h2, l+l2, loc="lower center", ncol=3, bbox_to_anchor=(.5, .90), columnspacing=1.6); save(f, "ch10-tails")

if __name__ == "__main__":
    import sys
    fs = dict(quantiles=quantiles, bonds=bonds, tails=tails)
    for n in (sys.argv[1:] or fs): fs[n]()
