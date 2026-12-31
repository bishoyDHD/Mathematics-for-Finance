"""Option prices used by the figures and checks of Chapters 12 to 14."""
import numpy as np
from scipy.stats import norm

def d12(S, K, T, r, s):
    a = (np.log(S/K)+(r+.5*s*s)*T)/(s*np.sqrt(T)); return a, a-s*np.sqrt(T)

def call(S, K, T, r, s):
    a, b = d12(S, K, T, r, s); return S*norm.cdf(a)-K*np.exp(-r*T)*norm.cdf(b)

def put(S, K, T, r, s):
    a, b = d12(S, K, T, r, s); return K*np.exp(-r*T)*norm.cdf(-b)-S*norm.cdf(-a)

def tree(S, K, T, r, s, N, payoff, american=False):
    """Price in the binomial model of Cox, Ross and Rubinstein."""
    dt = T/N; u = np.exp(s*np.sqrt(dt)); d = 1/u; q = (np.exp(r*dt)-d)/(u-d); D = np.exp(-r*dt)
    j = np.arange(N+1); V = payoff(S*u**(2.0*j-N))
    for n in range(N-1, -1, -1):
        V = D*(q*V[1:]+(1-q)*V[:-1])
        if american: V = np.maximum(V, payoff(S*u**(2.0*np.arange(n+1)-n)))
    return V[0]

def boundary(K, T, r, s, n=400, it=60, m=96):
    """Early exercise boundary of an American put on a share without dividends.

    The boundary B(tau), as a function of the time to expiry tau, solves the
    integral equation of Kim (1990); it is written here in the fixed-point form
    of Andersen, Lake and Offengenden (2016) and solved by iteration.
    Returns tau, B(tau) and a function S -> American price at time to expiry T."""
    x = np.linspace(0, np.sqrt(T), n+1); tau = x*x
    Bi = K*(2*r/s**2)/(1+2*r/s**2)                           # exercise price of the perpetual put
    B = Bi+(K-Bi)*np.exp(-(r*tau+2*s*x)*K/(K-Bi))             # starting values
    z, g = np.polynomial.legendre.leggauss(m); z = (z+1)/2; g = g/2
    t = tau[1:]; w = np.sqrt(t)[:, None]*z                    # u = tau - w^2 removes the singularity
    dm = lambda lz, v: (lz+(r-.5*s*s)*v)/(s*np.sqrt(v))
    for _ in range(it):
        b = B[1:]; bu = np.interp(np.sqrt(t[:, None]-w*w), x, B)
        N = norm.pdf(dm(np.log(b/K), t))/(s*np.sqrt(t))
        N = N+r*np.sqrt(t)*((2/s)*np.exp(r*(t[:, None]-w*w))*norm.pdf(dm(np.log(b[:, None]/bu), w*w))@g)
        e = dm(np.log(b/K), t)+s*np.sqrt(t)
        B = np.r_[K, K*np.exp(-r*t)*N/(norm.pdf(e)/(s*np.sqrt(t))+norm.cdf(e))]
    def price(S):
        v = np.sqrt(T)*z; bu = np.interp(np.sqrt(T-v*v), x, B)
        return put(S, K, T, r, s)+np.sqrt(T)*np.sum(g*r*K*np.exp(-r*v*v)*norm.cdf(-dm(np.log(S/bu), v*v))*2*v)
    return tau, B, price

def simulate(N, paths=20000, n=1000, S0=100., K=100., T=20/52, r=.05, s=.2, mu=.08, seed=14):
    """Final result of selling n calls at the Black-Scholes price and delta hedging them at N equally spaced dates."""
    g = np.random.default_rng(seed); dt = T/N; S = np.full(paths, S0); D = n*norm.cdf(d12(S, K, T, r, s)[0]); B = n*call(S0, K, T, r, s)-D*S
    for i in range(1, N+1):
        S = S*np.exp((mu-.5*s*s)*dt+s*np.sqrt(dt)*g.standard_normal(paths)); B = B*np.exp(r*dt)
        if i < N: d = n*norm.cdf(d12(S, K, T-i*dt, r, s)[0]); B -= (d-D)*S; D = d
    return B+D*S-n*np.maximum(S-K, 0)
