"""Chapter 13: convergence of the binomial prices and the Greeks of a call."""
from common import *
from scipy.stats import norm
from options import call, d12, tree

def convergence():
    f, ax = fig(.80, .42); N = np.arange(1, 61); V = [tree(100., 100., 1., .05, .2, n, lambda x: np.maximum(x-100, 0)) for n in N]; b = float(call(100., 100., 1., .05, .2))
    ax.plot(N, V, color=NAVY, lw=.9, marker="o", ms=3.2); ax.axhline(b, color=OCHRE, ls="--", lw=1.3); ax.annotate("Black--Scholes price $10.45$", (60, b), xytext=(0, 26), textcoords="offset points", ha="right", color=OCHRE)
    ax.set_xlim(0, 60.8); ax.set_ylim(9.3, 12.4); steps(ax, 10, .5); ax.set_xlabel("Number of steps $N$"); ax.set_ylabel("Price of the call"); save(f, "ch13-convergence")

def greeks():
    K, r, s = 100., .05, .25; S = np.linspace(60, 140, 801); f, axs = fig(1.0, .74, nrows=2, ncols=2, sharex=True, gridspec_kw=dict(wspace=.36, hspace=.26))
    for T, col, ls in ((1., NAVY, "-"), (.5, BRICK, "--"), (.25, OCHRE, "-.")):
        a, b = d12(S, K, T, r, s); n = norm.pdf(a); lab = f"$T={T:g}$"
        for ax, y in zip(axs.flat, (norm.cdf(a), n/(S*s*np.sqrt(T)), S*np.sqrt(T)*n/100, (-S*n*s/(2*np.sqrt(T))-r*K*np.exp(-r*T)*norm.cdf(b))/365)): ax.plot(S, y, color=col, ls=ls, label=lab)
    for ax, t, y, lim, st in zip(axs.flat, ("Delta", "Gamma", "Vega", "Theta"), ("$\\Delta$", "$\\Gamma$", "$\\mathcal{V}$ per percentage point", "$\\Theta$ per day"), ((0, 1), (0, .034), (0, .42), (-.044, 0)), (.25, .01, .1, .01)):
        ax.set_title(t, pad=5); ax.set_ylabel(y); ax.set_xlim(60, 140); ax.set_ylim(*lim); steps(ax, 20, st); ax.axvline(K, color=SLATE, ls=":", lw=1)
    for ax in axs[1]: ax.set_xlabel("Share price $S_0$")
    f.legend(*axs[0, 0].get_legend_handles_labels(), loc="lower center", ncol=3, bbox_to_anchor=(.5, .93), handlelength=2.6); save(f, "ch13-greeks")

if __name__ == "__main__":
    import sys
    fs = dict(convergence=convergence, greeks=greeks)
    for n in (sys.argv[1:] or fs): fs[n]()
