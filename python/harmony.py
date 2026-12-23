"""Every account with Abels and Neeleman's harmony > N before A > own cost. See COMPARISON.md.

Rank correlation with Dryer's adjusted frequency over the 14 shared orders. Nothing is fitted.
"""
import numpy as np

from ceiling import DRAWS, rho, text
from derivations import for_web
from published_rankings import AN2023, CINQUE

RANK = {'Dem': 0, 'Num': 1, 'A': 2, 'N': 3}


def nested(o):
    """Closest-first on both sides of N: highest first before N, lowest first after it."""
    w = [RANK[x] for x in o.split()]
    n = w.index(3)
    return w[:n] == sorted(w[:n]) and w[n:] == sorted(w[n:], reverse=True)


def own_costs(rows):
    return {
        'L   detour': lambda o: 'detour' in rows[o]['costs'],
        'M1  waiting after N': lambda o: not nested(o),
        'M2  any waiting': lambda o: o != 'N A Num Dem',
        'A   movement, free base': lambda o: AN2023[o][2],
        'C1  movement, one base': lambda o: o != 'Dem Num A N',
        "C2  marked steps": lambda o: np.dot(CINQUE[o], (1, 1.5)) / 10,
        'N2  not closest-first': lambda o: not nested(o),
        '--  no own cost': lambda o: 0,
    }


def main():
    rows = {r['order']: r for r in for_web()}
    orders = list(AN2023)
    f = np.array([rows[o]['frequency'] for o in orders])
    truth = np.random.default_rng(0).dirichlet(f + 0.5, DRAWS)
    corr = lambda key: float(rho(np.array([-float(key(o)) for o in orders]), f))
    mixing = lambda o: 'mixing' in rows[o]['costs']
    forms = lambda o: {how.split(',')[0] for word, how, *_ in rows[o]['steps'] if word != 'N'}
    print('In L, harmony means one form throughout:', all((AN2023[o][0] == 0) == (len(forms(o)) == 1) for o in orders))
    print(f'\n{"":26}ranked   counted   own cost   with our mixing    ranked, against possible true shares')
    for name, own in own_costs(rows).items():
        ranked = lambda o: 4 * AN2023[o][0] + 2 * AN2023[o][1] + own(o)
        s = np.array([-float(ranked(o)) for o in orders])
        print(f'{name:26}{corr(ranked):5.2f}   {corr(lambda o: sum(AN2023[o][:2]) + own(o)):6.2f}   '
              f'{corr(own) if len({float(own(o)) for o in orders}) > 1 else 0:8.2f}   '
              f'{corr(lambda o: 4 * mixing(o) + 2 * AN2023[o][1] + own(o)):12.2f}       {text(rho(s, truth))}')
    same = lambda a, b: all(bool(a(o)) == bool(b(o)) for o in orders)
    c = own_costs(rows)
    print('\nL, M1, A and N2 penalise the same orders:', all(
        same(c['L   detour'], c[k]) for k in ('M1  waiting after N', 'A   movement, free base', 'N2  not closest-first')))


if __name__ == '__main__':
    main()
