"""Chapter 5: correlated prices, the two-asset frontier, the effect of correlation."""
from common import *

def correlated():
    C = np.array([[1, .8, -.3], [.8, 1, -.3], [-.3, -.3, 1]])
    L = np.linalg.cholesky(C); n = 250; dt = 1 / 250
    rng = np.random.default_rng(SEED)
    z = rng.standard_normal((n, 3)) @ L.T
    mu, sg = np.array([.12, .10, .06]), np.array([.22, .20, .20])
    S = 100 * np.exp(np.vstack([np.zeros(3), np.cumsum((mu - sg**2 / 2) * dt + sg * np.sqrt(dt) * z, 0)]))
    f, ax = fig(0.86, 0.38)
    for j, (c, l, s) in enumerate(((NAVY, "Asset A", "-"), (SKY, "Asset B", "-"), (BRICK, "Asset C", "-"))):
        ax.plot(S[:, j], color=c, lw=1.2, ls=s, label=l)
    ax.set_xlim(0, n); ax.set_xlabel("Trading day"); ax.set_ylabel("Price")
    ax.legend(loc="upper center", bbox_to_anchor=(0.5, 1.16), ncol=3)
    save(f, "ch05-correlated")
SEED = 21

def curve(m1, s1, m2, s2, rho, w):
    return np.sqrt(np.maximum(w**2*s1**2 + (1-w)**2*s2**2 + 2*w*(1-w)*rho*s1*s2, 0)), w*m1 + (1-w)*m2

def frontier():
    m1, s1, m2, s2, r = .08, .15, .14, .25, .2
    D = s1**2 + s2**2 - 2*r*s1*s2; wm = (s2**2 - r*s1*s2) / D
    f, ax = fig(0.86, 0.46)
    s, m = curve(m1, s1, m2, s2, r, np.linspace(-1.2, wm, 300)); ax.plot(s, m, color=NAVY, label="Efficient frontier")
    s, m = curve(m1, s1, m2, s2, r, np.linspace(wm, 2.0, 300)); ax.plot(s, m, color=SLATE, ls="--", lw=1.3, label="Dominated portfolios")
    sm, mm = curve(m1, s1, m2, s2, r, np.array([wm]))
    ax.plot(sm, mm, "o", color=BRICK, ms=5); ax.annotate("Minimum-variance\nportfolio", (sm[0], mm[0]), xytext=(-8, 0), textcoords="offset points", ha="right", va="center", fontsize=8.5, color=BRICK)
    for x, y, t, dx, dy, ha in ((s1, m1, "Asset 1", -6, -11, "right"), (s2, m2, "Asset 2", 7, -9, "left")):
        ax.plot(x, y, "o", color=NAVY, ms=5); ax.annotate(t, (x, y), xytext=(dx, dy), ha=ha, textcoords="offset points", fontsize=8.5)
    ax.annotate("low risk,\nlow expected return", (.150, .1062), xytext=(.085, .142), ha="center", fontsize=8.5, color=SLATE, arrowprops=dict(arrowstyle="->", color=SLATE, lw=.7))
    ax.annotate("high risk,\nhigh expected return", (.39, .1818), xytext=(.395, .128), ha="center", fontsize=8.5, color=SLATE, arrowprops=dict(arrowstyle="->", color=SLATE, lw=.7))
    ax.set_xlim(0, .46); ax.set_ylim(0.02, .21); pct(ax)
    ax.set_xlabel(r"Standard deviation $\sigma$"); ax.set_ylabel(r"Expected return $\mu$"); ax.legend(loc="upper left"); steps(ax, .1, .04)
    save(f, "ch05-frontier")

def rho():
    m1, s1, m2, s2 = .08, .12, .16, .24
    f, ax = fig(0.86, 0.52)
    cols = {1: NAVY, .8: SKY, .5: BRICK, -.2: OCHRE, -1: FOREST}
    lab = {1: "1", .8: "2", .5: "3", -.2: "4", -1: "5"}
    for r, c in cols.items():
        for a, b, lw in ((0, 1, 2.1), (-.55, 0, .8), (1, 2.0, .8)):
            s, m = curve(m1, s1, m2, s2, r, np.linspace(a, b, 600)); k = m >= 0
            ax.plot(s[k], m[k], color=c, lw=lw, solid_capstyle="round")
        # number near the lower end
        w = 1.55 if r == -1 else 1.72; s, m = curve(m1, s1, m2, s2, r, np.array([w]))
        ax.text(s[0], m[0], lab[r], color=c, fontsize=9, ha="center", va="center", bbox=dict(fc="white", ec="none", pad=1.3))
    for x, y, t, dx, dy, ha in ((s1, m1, r"$(\sigma_1,\mu_1)$", -22, -7, "right"), (s2, m2, r"$(\sigma_2,\mu_2)$", 8, -10, "left")):
        ax.plot(x, y, "o", color="black", ms=4.5, zorder=5); ax.annotate(t, (x, y), xytext=(dx, dy), ha=ha, textcoords="offset points")
    ax.text(.052, .128, r"$\rho=-1$", color=FOREST); ax.text(.178, .108, r"$\rho=1$", color=NAVY)
    ax.set_xlim(0, .36); ax.set_ylim(0, .21); pct(ax)
    ax.set_xlabel(r"Standard deviation $\sigma$"); ax.set_ylabel(r"Expected return $\mu$"); steps(ax, .05, .04)
    save(f, "ch05-rho")

if __name__ == "__main__":
    correlated(); frontier(); rho()
