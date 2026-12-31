"""Chapter 12: payoffs, profits, time value, bounds, early exercise, volatility and time decay."""
from common import *
from options import call, put, tree, boundary
K, T, r, s = 100., 1., .05, .25

def four(name, c, p, lim, prem):
    f, axs = fig(1.0, .66, nrows=2, ncols=2, sharex=True, sharey=True, gridspec_kw=dict(wspace=.10, hspace=.30)); S = np.linspace(50, 160, 1101)
    pay = {"Long call": np.maximum(S-K, 0)-c, "Short call": c-np.maximum(S-K, 0), "Long put": np.maximum(K-S, 0)-p, "Short put": p-np.maximum(K-S, 0)}
    lab = {"Long call": "$(S_T-K)^+", "Short call": "$-(S_T-K)^+", "Long put": "$(K-S_T)^+", "Short put": "$-(K-S_T)^+"}
    ext = {"Long call": "-c$", "Short call": "+c$", "Long put": "-p$", "Short put": "+p$"} if prem else dict.fromkeys(pay, "$")
    for a, (n, y) in zip(axs.flat, pay.items()):
        col = NAVY if n.startswith("Long") else BRICK
        a.axhline(0, color=SLATE, lw=.8)
        if prem:
            a.fill_between(S, 0, y, where=y >= 0, color=NAVY, alpha=.16, lw=0, interpolate=True); a.fill_between(S, 0, y, where=y <= 0, color=BRICK, alpha=.16, lw=0, interpolate=True)
            v = {"Long call": -c, "Short call": c, "Long put": -p, "Short put": p}[n]; b = K+c if "call" in n else K-p
            a.axhline(v, color=OCHRE, ls="--", lw=.9); a.axvline(b, color=SLATE, ls=":", lw=1); 
            a.text(b, lim*.93, f"${b:.0f}$", ha="center", va="top", fontsize=8.5, bbox=dict(fc="white", ec="none", pad=1.2))
        a.plot(S, y, color=col, lw=1.8); a.set_title(n+":\u2002"+lab[n]+ext[n], color=col, pad=5)
        a.set_xlim(50, 160); a.set_ylim(-lim, lim); steps(a, 25, 25)
    for a in axs[1]: a.set_xlabel("Share price at maturity $S_T$")
    for a in axs[:, 0]: a.set_ylabel("Profit" if prem else "Payoff")
    save(f, name)

def payoffs(): four("ch12-payoffs", 0, 0, 65, False)
def profits(): four("ch12-profits", 7, 5, 65, True)

def timevalue():
    f, (a, b) = fig(1.0, .45, ncols=2, sharey=True, gridspec_kw=dict(wspace=.10)); S = np.linspace(60, 140, 801)
    for ax, V, I, n in ((a, call(S, K, T, r, s), np.maximum(S-K, 0), "European call"), (b, put(S, K, T, r, s), np.maximum(K-S, 0), "European put")):
        ax.fill_between(S, 0, np.minimum(V, I), color=OCHRE, alpha=.20, lw=0); ax.fill_between(S, I, V, where=V >= I, color=NAVY, alpha=.22, lw=0, interpolate=True); ax.fill_between(S, I, V, where=V <= I, color=BRICK, alpha=.55, lw=0, interpolate=True)
        ax.plot(S, V, color=NAVY, label="option price"); ax.plot(S, I, color=OCHRE, ls="--", lw=1.3, label="intrinsic value"); ax.set_xlim(60, 140); ax.set_ylim(0, 47); steps(ax, 20, 10); ax.set_xlabel("Share price $S_0$"); ax.set_title(n, pad=5)
    a.set_ylabel("Value"); a.annotate("time value", (97, 6), xytext=(75, 19), color=NAVY, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=NAVY, lw=.8)); a.text(127, 9, "intrinsic\nvalue", color=OCHRE, ha="center", linespacing=1.2)
    b.annotate("time value", (103, 3.5), xytext=(119, 19), color=NAVY, ha="center", va="center", arrowprops=dict(arrowstyle="-", color=NAVY, lw=.8)); b.text(74, 9, "intrinsic\nvalue", color=OCHRE, ha="center", linespacing=1.2); b.annotate("negative\ntime value", (70, 27.9), xytext=(87, 37), color=BRICK, ha="left", va="center", linespacing=1.2, arrowprops=dict(arrowstyle="-", color=BRICK, lw=.8))
    f.legend(*a.get_legend_handles_labels(), loc="lower center", ncol=2, bbox_to_anchor=(.5, .97)); save(f, "ch12-timevalue")

def bounds():
    f, (a, b) = fig(1.0, .45, ncols=2, sharey=True, gridspec_kw=dict(wspace=.10)); S = np.linspace(.01, 200, 2001); D = K*np.exp(-r*T)
    for ax, lo, hi, V, n in ((a, np.maximum(S-D, 0), S, call(S, K, T, r, s), "European call"), (b, np.maximum(D-S, 0), 0*S+D, put(S, K, T, r, s), "European put")):
        ax.fill_between(S, lo, hi, color=NAVY, alpha=.12, lw=0); ax.plot(S, hi, color=NAVY, lw=1.4); ax.plot(S, lo, color=NAVY, lw=1.4, ls="--"); ax.plot(S, V, color=OCHRE, lw=1.9); ax.set_xlim(0, 200); ax.set_ylim(0, 160); steps(ax, 50, 50); ax.set_xlabel("Share price $S_0$"); ax.set_title(n, pad=5)
    a.set_ylabel("Option price"); a.text(88, 104, "upper bound $S_0$", color=NAVY, ha="right"); a.text(197, 6, "lower bound\n$\\max(S_0-K\\mathrm{e}^{-rT},0)$", color=NAVY, ha="right", linespacing=1.3, fontsize=8.5)
    b.text(196, 100, "upper bound $K\\mathrm{e}^{-rT}$", color=NAVY, ha="right"); b.annotate("lower bound\n$\\max(K\\mathrm{e}^{-rT}-S_0,0)$", (45, K*np.exp(-r*T)-45), xytext=(104, 68), color=NAVY, ha="left", va="center", linespacing=1.3, fontsize=8.5, arrowprops=dict(arrowstyle="-", color=NAVY, lw=.8, relpos=(0, .5)))
    a.annotate("Black--Scholes\nprice", (130, call(130., K, T, r, s)), xytext=(103, 82), color=OCHRE, ha="left", va="center", linespacing=1.3, fontsize=8.5, arrowprops=dict(arrowstyle="-", color=OCHRE, lw=.8)); b.annotate("Black--Scholes price", (105, put(105., K, T, r, s)), xytext=(107, 34), color=OCHRE, ha="left", fontsize=8.5, arrowprops=dict(arrowstyle="-", color=OCHRE, lw=.8)); save(f, "ch12-bounds")

def boundary_():
    tau, B, _ = boundary(K, T, r, s); t = T-tau; f, ax = fig(.80, .46)
    ax.fill_between(t, 60, B, color=BRICK, alpha=.14, lw=0); ax.fill_between(t, B, 110, color=NAVY, alpha=.10, lw=0); ax.plot(t, B, color=BRICK, lw=2); ax.axhline(K, color=SLATE, ls=":", lw=1.1); ax.plot(1, K, "o", color="black", ms=4.5, zorder=5, clip_on=False)
    ax.text(.40, 91, "keep the option", color=NAVY, ha="center"); ax.text(.62, 69, "exercise immediately", color=BRICK, ha="center"); ax.annotate("$S^*(t)$", (.5, np.interp(.5, tau, B)), xytext=(-6, 5), textcoords="offset points", color=BRICK, ha="right", va="bottom"); ax.text(.03, 100.7, "strike $K=100$", color=SLATE, va="bottom", fontsize=8.5); ax.annotate("$S^*(T)=K$", (1, K), xytext=(-8, 6), textcoords="offset points", ha="right", va="bottom")
    ax.set_xlim(0, 1); ax.set_ylim(60, 110); steps(ax, .2, 10); ax.set_xlabel("Time $t$ in years"); ax.set_ylabel("Share price $S_t$"); print("S*(0) =", B[-1]); save(f, "ch12-boundary")

def volatility():
    v = np.r_[np.array([.01, .02, .03, .04]), np.linspace(.05, .70, 40)]; pay = lambda x: np.maximum(K-x, 0)
    P = [np.mean([tree(100., K, T, r, x, n, pay, True) for n in (1500, 1501)]) if x < .05 else boundary(K, T, r, x)[2](100.) for x in v]; v = np.r_[0, v]; P = np.r_[0, P]
    c = np.r_[K*(1-np.exp(-r*T)), call(100., K, T, r, v[1:])]; p = np.r_[0, put(100., K, T, r, v[1:])]; f, ax = fig(.72, .44)
    ax.plot(v, c, color=NAVY); ax.plot(v, P, color=BRICK); ax.plot(v, p, color=BRICK, ls="--", lw=1.4); ax.set_xlim(0, .70); ax.set_ylim(0, 31); pct(ax, "x"); steps(ax, .1, 5)
    for y, t, col in ((c[-1], "European and\nAmerican call, $c=C$", NAVY), (P[-1]+.75, "American put $P$", BRICK), (p[-1]-.75, "European put $p$", BRICK)): ax.annotate(t, (.70, y), xytext=(7, 0), textcoords="offset points", color=col, ha="left", va="center", linespacing=1.25, annotation_clip=False)
    ax.set_xlabel("Volatility $\\sigma$"); ax.set_ylabel("Option price"); print("gap", P[-1]-p[-1], P[5]-p[5], v[5]); save(f, "ch12-volatility")

def decay():
    f, (a, b) = fig(1.0, .45, ncols=2, gridspec_kw=dict(wspace=.26)); S = np.linspace(60, 140, 801)
    for t, col, ls in ((1, NAVY, "-"), (.5, BRICK, "--"), (.25, OCHRE, "-.")): a.plot(S, call(S, K, t, r, s)-np.maximum(S-K*np.exp(-r*t), 0), color=col, ls=ls, label={1: "$T=1$", .5: "$T=0.5$", .25: "$T=0.25$"}[t])
    a.set_xlim(60, 140); a.set_ylim(0, 11); steps(a, 20, 2); a.set_xlabel("Share price $S_0$"); a.set_ylabel("Adjusted time value"); a.legend(loc="upper right", handlelength=2.4)
    t = np.linspace(1e-6, 1, 2000)**2; t[0] = 1e-9
    for S0, col, y in ((120., NAVY, 20), (100., BRICK, 0), (80., OCHRE, 0)): b.plot(12*t, call(S0, K, t, r, s), color=col); b.plot(0, y, "o", color=col, ms=5, zorder=5, clip_on=False)
    b.text(6, 26.2, "$S_0=120$", color=NAVY, ha="center"); b.text(6, 11.2, "$S_0=100$", color=BRICK, ha="center"); b.text(6, 2.9, "$S_0=80$", color=OCHRE, ha="center"); b.set_xlim(12, 0); b.set_ylim(0, 30); b.set_xticks([12, 9, 6, 3, 0]); steps(b, 3, 5); b.set_xlabel("Time to expiry in months"); b.set_ylabel("Call price"); save(f, "ch12-decay")

if __name__ == "__main__":
    import sys
    fs = dict(payoffs=payoffs, profits=profits, timevalue=timevalue, bounds=bounds, boundary=boundary_, volatility=volatility, decay=decay)
    for n in (sys.argv[1:] or fs): fs[n]()
