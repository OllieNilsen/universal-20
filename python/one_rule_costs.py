"""The two costs with the one lifting rule (open_lifting.py): a lift that stops before the top, and a lift past an open argument."""
import csv

import numpy as np

from ceiling import DRAWS, rho
from costs import rank
from derivations import ROOT, frequencies
from open_lifting import orders
from stops import features, poisson

WORDS = ['', 'Dem', 'Num', 'A', 'N']


def table():
    """For each order: adjusted frequency, languages, lifts as {word: (before the open argument, after it, reaches the top)}."""
    freq, out = frequencies(), []
    for o, ways in orders(4).items():
        (way,), name = ways, ' '.join(WORDS[w] for w in o)
        lifts = {WORDS[w]: (sum(how[:-1]), how[-1], (4 - w) + sum(how) == 3) for w, how in way if any(how)}
        out.append((name, float(freq[name]['adjusted_frequency']), int(freq[name]['languages']), lifts))
    return sorted(out, key=lambda r: -r[1])


def costs(lifts):
    return [any(not top for _, _, top in lifts.values()), any(n for n, _, _ in lifts.values())]


def fit(a, f):
    b = poisson(a, f)
    m = np.exp(a @ b)
    others = np.array([a[i] @ poisson(np.delete(a, i, 0), np.delete(f, i)) for i in range(len(f))])
    c = lambda x: np.corrcoef(rank(x), rank(f))[0, 1]
    return np.exp(b[1:]), c(m), c(others), 2 * np.sum(f * np.log(f / m) - f + m)


if __name__ == '__main__':
    rows = table()
    for name, x, n, lifts in rows:
        print(f"{name:12s} {n:4d} {x:5.1f}  {', '.join(f'{w} (open {a}, then {b})' for w, (a, b, _) in lifts.items()) or 'none':42s} {[c for c, on in zip(('stop', 'open'), costs(lifts)) if on]}")
    f = np.array([r[1] for r in rows])
    a = np.array([[1, *costs(r[3])] for r in rows], float)
    show = lambda r: f'weights {np.round(r[0], 2)}, correlation {r[1]:.2f}, each order predicted from the others {r[2]:.2f}, misfit {r[3]:.1f}'
    print('stop, open:', show(fit(a, f)))
    print('and a cost for lifting the noun:', show(fit(np.c_[a, [features(r[0])['noun lifted'] for r in rows]], f)))
    g, real = np.random.default_rng(0), fit(a, f)[1]
    c = lambda h: np.corrcoef(rank(a @ poisson(a, h)), rank(h))[0, 1]
    print('shuffled frequencies fit as well in', sum(c(g.permutation(f)) >= real - 1e-9 for _ in range(1500)), 'of 1500')
    with open(ROOT / 'data' / 'simulated_shares.csv') as file:
        model = {r['order']: r for r in csv.DictReader(file)}
    truth = np.random.default_rng(0).dirichlet(f + 0.5, DRAWS)
    own = rho(np.array([float(model[r[0]]['M1']) for r in rows]), truth)
    for k in ('A', 'N2'):
        print(k, 'fits better than this grammar (M1) in', f"{100 * np.mean(rho(np.array([float(model[r[0]][k]) for r in rows]), truth) > own):.0f}% of draws")
