import numpy as np
from scipy.linalg import expm
from scipy.stats import poisson

for n in (12, 24, 48):
    k = np.arange(n+1)
    rate = (k+1)*(n-k)/n
    gen = np.diag(rate[:-1], -1)-np.diag(rate)
    p = expm(gen*np.log(n))[:, 0]
    assert abs(p.sum()-1) < 1e-11
    i = np.arange(n//4, 3*n//4)
    flat = (n+1)**2*len(i)*p[i].min()/(2*n+1)**2
    a = np.arange(n*n, n*n+n+1)
    u = poisson.pmf(a[:, None]-i, n*n)
    v = poisson.pmf(a[:, None]-n+i, n*n)
    laser = len(i)*np.min(u[:, None, :]*v[None, :, :]*p[i], axis=2).sum()
    assert 0 < flat <= p[i].sum() and 0 < laser <= p[i].sum()
    print(n, round(flat, 6), round(laser, 6))
