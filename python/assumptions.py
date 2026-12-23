"""Which assumptions make a difference? Reads data/assumptions.csv; see COMPARISON.md."""
import csv
import sys
from itertools import product

import numpy as np

from ceiling import DRAWS, rho
from derivations import ROOT, for_web
from published_rankings import AN2023

FLAGS = ['habit', 'harmony', 'noun_first', 'relative', 'own']
BASE = {'L': 'L', 'N2': '24'}        # the run without an own ingredient; '14' for the others
NAMES = ['L', 'A', 'M1', 'M2', 'C1', 'C2', 'N2']


def load():
    with open(ROOT / 'data' / 'assumptions.csv') as f:
        rows = list(csv.DictReader(f))
    return {(r['account'], tuple(int(r[k]) for k in FLAGS)): r for r in rows}


def cell(data, account, flags):
    return data[(account if flags[4] else BASE.get(account, '14'), flags)]


def effects(value):
    """Mean change when each flag is switched on, over the 16 settings of the others; and how often it helps."""
    out = []
    for i in range(5):
        d = [value(f[:i] + (1,) + f[i:]) - value(f[:i] + (0,) + f[i:]) for f in product((0, 1), repeat=4)]
        out.append((np.mean(d), sum(x > 0 for x in d)))
    return out


def main():
    data = load()
    freq = {r['order']: r['frequency'] for r in for_web()}
    orders = list(AN2023)
    real = np.array([freq[o] for o in orders])
    off = lambda r: 50 * sum(abs(float(r[o]) - freq[o] / sum(freq.values())) for o in freq)
    for title, key in (('Change in rank correlation over 14 orders', lambda r: float(r['fit14'])),
                       ('Change in % of languages misplaced (lower is better)', off)):
        print(f'\n{title}\n{"":4}' + ''.join(f'{k:>16}' for k in FLAGS) + '       none    all')
        for a in NAMES:
            v = lambda f: key(cell(data, a, f))
            print(f'{a:4}' + ''.join(f'{m:+9.2f} ({n:2}/16)' for m, n in effects(v)) + f'   {v((0,) * 5):6.2f} {v((1,) * 5):6.2f}')
    print('\nBest three combinations by rank correlation, with % misplaced')
    for a in NAMES:
        best = sorted(product((0, 1), repeat=5), key=lambda f: -float(cell(data, a, f)['fit14']))[:3]
        print(f'{a:4}' + ' | '.join(f"{float(cell(data, a, f)['fit14']):.2f} {off(cell(data, a, f)):3.0f}% "
                                    + '+'.join(k for k, x in zip(FLAGS, f) if x) for f in best))
    truth = np.random.default_rng(0).dirichlet(real + 0.5, DRAWS)
    top = [max(product((0, 1), repeat=5), key=lambda f: float(cell(data, a, f)['fit14'])) for a in NAMES]
    fits = [rho(np.array([float(cell(data, a, f)[o]) for o in orders]), truth) for a, f in zip(NAMES, top)]
    print('\nHow often each account at its best fits best, over possible true shares:',
          ', '.join(f'{a} {100 * np.mean(np.argmax(fits, 0) == i):.0f}%' for i, a in enumerate(NAMES)))


if __name__ == '__main__':
    sys.exit(main())
