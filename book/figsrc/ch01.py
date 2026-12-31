"""Chapter 1: a simulated share price and the distribution of its future values."""
from common import *

def price_path():
    rng = np.random.default_rng(393)
    S0, mu, sigma, n, m = 150.0, 0.10, 0.28, 250, 125
    dt = 1 / 250
    z = rng.standard_normal(n)
    S = S0 * np.exp(np.concatenate([[0], np.cumsum((mu - sigma**2 / 2) * dt + sigma * np.sqrt(dt) * z)]))
    t = np.arange(n + 1)
    h = np.arange(m + 1)
    med = S[-1] * np.exp((mu - sigma**2 / 2) * h * dt)
    q = {0.05: -1.6448536, 0.25: -0.6744898, 0.75: 0.6744898, 0.95: 1.6448536}
    band = {k: med * np.exp(sigma * np.sqrt(h * dt) * v) for k, v in q.items()}
    f, ax = fig(0.92, 0.46)
    ax.plot(t, S, color=NAVY, lw=1.2, label="One simulated price history")
    ax.fill_between(n + h, band[0.05], band[0.95], color=SKY, alpha=0.25, lw=0, label=r"90\% of possible outcomes")
    ax.fill_between(n + h, band[0.25], band[0.75], color=SKY, alpha=0.45, lw=0, label=r"50\% of possible outcomes")
    ax.plot(n + h, med, color=BRICK, lw=1.2, ls="--", label="Median outcome")
    ax.axvline(n, color=SLATE, lw=0.8, ls=":")
    ax.text(n - 4, ax.get_ylim()[1], "today", ha="right", va="top", fontsize=8.5, color=SLATE)
    ax.set_xlim(0, n + m)
    ax.set_xlabel("Trading day"); ax.set_ylabel("Share price")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, -0.2), ncol=2, columnspacing=2.5)
    save(f, "ch01-price-path")

if __name__ == "__main__":
    price_path()
