"""How well could any model fit, given how few languages there are?

A perfect model would know the true share of every order. Dryer's counts are only a sample
from those shares, so even the perfect model would not correlate 1 with them. Here the true
shares are drawn from their posterior given the counts (Dirichlet, Jeffreys prior of 0.5 per
order), and each draw is scored against the observed adjusted frequencies, as a model would be.

The counts must be of independent units. Languages are not independent, so the main version uses
Dryer's adjusted frequencies as counts (217 units). Genera are used as a check, and "half"
halves the adjusted frequencies, in case neighbouring genera are not independent either.
"""
import csv

import numpy as np

from derivations import ROOT, for_web

DRAWS = 5000


def ranks(x):
    """Average ranks along the last axis."""
    x = np.round(np.asarray(x, float), 9)
    return (x[..., None, :] < x[..., :, None]).sum(-1) + ((x[..., None, :] == x[..., :, None]).sum(-1) + 1) / 2


def rho(a, b):
    a, b = ranks(a), ranks(b)
    a, b = a - a.mean(-1, keepdims=True), b - b.mean(-1, keepdims=True)
    return (a * b).sum(-1) / np.sqrt((a * a).sum(-1) * (b * b).sum(-1))


def text(x):
    return f'{np.median(x):.2f} [{np.quantile(x, .025):.2f}, {np.quantile(x, .975):.2f}]'


def main():
    g = np.random.default_rng(0)
    rows = [r for r in for_web() if 'costs' in r]
    with open(ROOT / 'data' / 'dryer2018.csv') as f:
        genera = {r['order']: float(r['genera']) for r in csv.DictReader(f)}
    with open(ROOT / 'data' / 'simulated_shares.csv') as f:
        model = {r['order']: r for r in csv.DictReader(f)}
    f = np.array([r['frequency'] for r in rows])
    units = {'adjusted': f, 'genera': np.array([genera[r['order']] for r in rows]), 'half': f / 2}
    allowed14 = np.array([r['order'] not in ('Num N Dem A', 'N Num Dem A') for r in rows])
    share = {k: np.array([float(model[r['order']][k]) for r in rows]) for k in ('L', 'M1', 'M2', 'M3', 'A', 'C1', 'C2', 'N1', 'N2')}

    for name, keep in (('16 orders', np.ones(16, bool)), ('14 orders', allowed14)):
        print(f'\n{name}: median and 95% range')
        for unit, count in units.items():
            truth = g.dirichlet(count[keep] + 0.5, DRAWS)
            again = np.array([g.multinomial(int(round(count[keep].sum())), t) for t in truth])
            print(f'  {unit:9s} perfect model {text(rho(truth, f[keep]))} | a second sample like Dryer\'s {text(rho(again, f[keep]))}'
                  f' | lifting against the truth {text(rho(share["L"][keep], truth))}')
        print(f'  lifting against the observed frequencies {rho(share["L"][keep], f[keep]):.2f}')
    truth = g.dirichlet(f[allowed14] + 0.5, DRAWS)
    own = rho(share['L'][allowed14], truth)
    print('\n14 orders, fit to the possible true shares, and difference from lifting and detours')
    for k, s in share.items():
        other = rho(s[allowed14], truth)
        print(f'  {k:3s} {text(other)}   difference {text(other - own)}   better than lifting in {100 * np.mean(other > own):.0f}% of draws')


if __name__ == '__main__':
    main()
