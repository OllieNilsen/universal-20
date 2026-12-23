"""Once lifting starts, does it carry on to the top? Costs on stopping, against the earlier three costs."""
from itertools import permutations

import numpy as np

from costs import rank
from derivations import for_web

UP = {'A': 'Num', 'Num': 'Dem'}


def features(order):
    w = order.split()
    front = lambda m: w.index(m) < w.index('N')
    after = [m for m in w if m != 'N' and not front(m)]
    k = sum(front(m) for m in ('Dem', 'Num', 'A'))
    return {'mixing': 0 < k < 3, 'noun lifted': front('A'), 'detour': after != [m for m in ('A', 'Num', 'Dem') if m in after],
            'stop': any(front(m) and not front(UP[m]) for m in UP), 'any lift': k > 0, 'lifts': k}


def poisson(a, f):
    b = np.zeros(a.shape[1]); b[0] = np.log(f.mean())
    for _ in range(100):
        m = np.exp(np.clip(a @ b, -30, 30))
        b = b + np.linalg.solve(a.T @ (a * m[:, None]) + 1e-9 * np.eye(len(b)), a.T @ (f - m))
    return b


if __name__ == '__main__':
    everything = {r['order']: r['frequency'] for r in for_web() if 'costs' in r}
    for label, orders in (('16 orders', list(everything)), ('14 orders', [o for o in everything if o not in ('N Num Dem A', 'Num N Dem A')])):
        f = np.array([everything[o] for o in orders])
        print(label)
        for used in (['mixing', 'noun lifted', 'detour'], ['stop', 'detour'], ['stop', 'noun lifted', 'detour'], ['stop', 'any lift', 'detour'], ['stop', 'mixing', 'detour'],
                     ['stop', 'mixing', 'noun lifted', 'detour']):
            a = np.array([[1] + [features(o)[c] for c in used] for o in orders], float)
            b = poisson(a, f); m = np.exp(a @ b)
            loo = np.array([np.exp(a[i] @ poisson(np.delete(a, i, 0), np.delete(f, i))) for i in range(len(f))])
            c = lambda x: np.corrcoef(rank(x), rank(f))[0, 1]
            print(f"  {', '.join(f'{n} x{np.exp(x):.2f}' for n, x in zip(used, b[1:])):62s} correlation {c(m):.2f}, each order predicted from the others {c(loo):.2f}, misfit {2 * np.sum(f * np.log(f / m) - f + m):.1f}")

    print('\nHow often shuffled frequencies fit as well with two costs (stop, detour), refitted each time')
    g = np.random.default_rng(0)
    for label, orders in (('16', list(everything)), ('14', [o for o in everything if o not in ('N Num Dem A', 'Num N Dem A')])):
        f = np.array([everything[o] for o in orders])
        a = np.array([[1] + [features(o)[c] for c in ('stop', 'detour')] for o in orders], float)
        rho = lambda f: np.corrcoef(rank(a @ poisson(a, f)), rank(f))[0, 1]
        real, tries = rho(f), 1500
        print(f'  {label} orders: {real:.2f}, matched in {sum(rho(g.permutation(f)) >= real - 1e-9 for _ in range(tries))} of {tries}')
    print('\nWhere lifting goes, with the costs')
    for o, x in everything.items():
        w, words, below = o.split(), {}, ['N', 'A', 'Num']
        for i, m in enumerate(('A', 'Num', 'Dem')):
            if w.index(m) < w.index('N'):                 # the last word that joined after the noun, or the noun, takes it
                owner = next((b for b in reversed(below[:i + 1]) if b == 'N' or w.index(b) > w.index('N')), 'N')
                words[owner] = words.get(owner, 0) + 1
        c = features(o)
        print(f"  {o:12s} {x:5.1f}  lifted: {', '.join(f'{k} x{v}' for k, v in words.items()) or 'none':14s} costs: {', '.join(k for k in ('stop', 'detour') if c[k]) or 'none'}")
