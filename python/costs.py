"""Three costs against Dryer's adjusted frequencies: fitted weights, rank correlation, and each cost left out."""
import numpy as np

from derivations import for_web

NAMES = ['mixing', 'lifted A', 'detour']


def rank(x):
    x = np.round(np.asarray(x, float), 9)
    return np.array([(x < v).sum() + ((x == v).sum() + 1) / 2 for v in x])


def fit(used):
    """Poisson regression by Newton steps. Returns weights, rank correlation and misfit (deviance)."""
    rows = [r for r in for_web() if 'costs' in r]
    f = np.array([r['frequency'] for r in rows])
    a = np.array([[1] + [c in r['costs'] for c in used] for r in rows], float)
    b = np.zeros(a.shape[1])
    b[0] = np.log(f.mean())
    for _ in range(50):
        m = np.exp(a @ b)
        b = b + np.linalg.solve(a.T @ (a * m[:, None]), a.T @ (f - m))
    m = np.exp(a @ b)
    return b[1:], np.corrcoef(rank(m), rank(f))[0, 1], 2 * np.sum(f * np.log(f / m) - (f - m))


if __name__ == '__main__':
    for used in (NAMES, *([n for n in NAMES if n != out] for out in NAMES)):
        w, rho, dev = fit(used)
        print(', '.join(f'{n} {x:.2f}' for n, x in zip(used, w)), f'| correlation {rho:.2f} | misfit {dev:.1f}')
