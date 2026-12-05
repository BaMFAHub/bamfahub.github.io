"""Independent numerical check for the linear teaching model; not the NUTS implementation."""
from pathlib import Path
import json
import numpy as np
from scipy.special import ndtr
from scipy.stats import truncnorm
import matplotlib
matplotlib.use("Agg")
import nbformat

assets = Path(__file__).resolve().parent / "docs/assets/tutorials"
nb = nbformat.read(assets / "first-model.ipynb", as_version=4)
# Execute only the numerical inputs and reporting definitions, not the PyMC sampling cells.
ns = {}
exec(nb.cells[1].source, ns)
exec(nb.cells[5].source, ns)
mu, sigma, X, Y, tau = (ns[key] for key in ("mu", "sigma", "X", "Y", "tau"))
rng = np.random.default_rng(2026)

def reference(X, Y, tau, n=80000):
    precision = np.diag(1/sigma**2) + X.T @ (X/tau[:,None]**2)
    cov = np.linalg.solve(precision, np.eye(4))
    loc = np.linalg.solve(precision, mu/sigma**2 + X.T @ (Y/tau**2))
    batches, total = [], 0
    for _ in range(100):
        p = rng.multivariate_normal(loc, cov, size=100000)
        p = p[(p[:,1:] >= 0).all(1)]
        a = p[rng.random(len(p)) < 1/(4*ndtr(p[:,1]/tau[0])*ndtr(p[:,2]/tau[1]))]
        batches.append(a)
        total += len(a)
        if total >= n:
            return np.concatenate(batches)[:n]
    raise RuntimeError("Insufficient accepted reference samples")

s = reference(X, Y, tau)
sm = reference(ns['X_more'], ns['Y_more'], ns['tau_more'])
assert s.shape == (80000,4) and np.isfinite(s).all() and (s[:,1:]>=0).all()
ns['report'](s)
ns['plot_marginals'](s, str(assets/'first-model-results.png'))
means = s @ X.T
rep = np.column_stack([truncnorm.rvs(-means[:,i]/tau[i], np.inf, loc=means[:,i], scale=tau[i], random_state=rng) for i in range(2)] + [rng.normal(means[:,2], tau[2])])
ns['predictive_report'](rep,Y,str(assets/'first-model-predictive.png'))
print('Mass balance mean and HDI:', (s @ X[2]).mean(), ns['hdi'](s @ X[2]))
print('Residue HDI widths:', np.diff(ns['hdi'](s[:,3]))[0], np.diff(ns['hdi'](sm[:,3]))[0])
