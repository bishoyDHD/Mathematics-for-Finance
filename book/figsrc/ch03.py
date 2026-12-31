"""Chapter 3: growth of an investment under three kinds of interest."""
from common import *

def growth():
    t = np.linspace(0, 30, 301); r, P = 0.08, 1000
    f, ax = fig(0.86, 0.42)
    y = np.arange(0, 31)
    ax.plot(t, P * np.exp(r * t), color=BRICK, label="Continuous compounding")
    ax.plot(y, P * (1 + r) ** y, color=NAVY, ls="--", label="Annual compounding")
    ax.plot(t, P * (1 + r * t), color=FOREST, ls="-.", label="Simple interest")
    ax.set_xlim(0, 30); ax.set_ylim(0, 11500)
    ax.yaxis.set_major_formatter(matplotlib.ticker.FuncFormatter(lambda v, _: f"{v:,.0f}".replace(",", "{,}")))
    ax.set_xlabel("Years"); ax.set_ylabel(r"Amount (\$)")
    ax.legend(loc="upper left")
    save(f, "ch03-growth")

if __name__ == "__main__":
    growth()
