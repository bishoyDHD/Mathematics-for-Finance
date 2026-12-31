"""Chapter 2: payoffs of forwards and options at maturity."""
from common import *

def payoffs():
    K = 100
    s = np.linspace(0, 200, 401)
    f, axs = plt.subplots(1, 3, figsize=(TEXTWIDTH, TEXTWIDTH * 0.36), sharey=True)
    a = axs[0]
    a.plot(s, s - K, color=NAVY); a.plot(s, K - s, color=BRICK, ls="--")
    a.set_title("Forward contract")
    a.text(150, 78, "long", color=NAVY, ha="right", fontsize=8.5)
    a.text(150, -88, "short", color=BRICK, ha="right", fontsize=8.5)
    a.set_xticks([K]); a.set_xticklabels(["$F$"])
    a = axs[1]
    a.plot(s, np.maximum(s - K, 0), color=NAVY); a.set_title("Call option (holder)")
    a.set_xticks([K]); a.set_xticklabels(["$K$"])
    a = axs[2]
    a.plot(s, np.maximum(K - s, 0), color=NAVY); a.set_title("Put option (holder)")
    a.set_xticks([K]); a.set_xticklabels(["$K$"])
    a.set_yticks([0, K]); a.set_yticklabels(["0", "$K$"])
    axs[0].set_yticks([-K, 0, K]); axs[0].set_yticklabels(["$-$", "0", "$+$"])
    for a in axs:
        a.axhline(0, color=SLATE, lw=0.7); a.set_xlim(0, 200); a.set_ylim(-110, 110)
        a.set_xlabel("$S_T$"); a.grid(False)
    axs[0].set_ylabel("Payoff at time $T$")
    f.tight_layout(w_pad=1.5)
    save(f, "ch02-payoffs")

if __name__ == "__main__":
    payoffs()
