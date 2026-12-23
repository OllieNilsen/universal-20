"""Frequency rankings that Cinque (2005) and Abels and Neeleman (2023) themselves propose.

Read from the papers, not from summaries. Both were proposed with the frequencies known.
Rank correlation with Dryer's adjusted frequency, over the 14 orders both allow.
"""
import numpy as np

from ceiling import rho
from costs import NAMES, fit
from derivations import for_web

# Abels and Neeleman (2023, lingbuzz/007739), table 15: Harmony > N-before-A > No-Movement.
# 1 = the preference is violated.
AN2023 = {
    'N A Num Dem': (0, 0, 0), 'Dem Num A N': (0, 1, 0), 'Dem N A Num': (1, 0, 0), 'Dem Num N A': (1, 0, 0),
    'Num N A Dem': (1, 0, 0), 'N A Dem Num': (1, 0, 1), 'Dem N Num A': (1, 0, 1), 'N Num A Dem': (1, 0, 1),
    'N Dem A Num': (1, 0, 1), 'N Dem Num A': (1, 0, 1), 'Dem A N Num': (1, 1, 0), 'Num A N Dem': (1, 1, 0),
    'A N Num Dem': (1, 1, 0), 'A N Dem Num': (1, 1, 1),
}
# Cinque (2005), section 3: marked options (partial movement; movement without pied-piping) and
# more marked options (pied-piping of the "picture of who" type), order by order.
CINQUE = {
    'Dem Num A N': (0, 0), 'Dem Num N A': (1, 0), 'Dem N Num A': (2, 0), 'N Dem Num A': (1, 0), 'A N Dem Num': (1, 1),
    'N A Dem Num': (1, 0), 'Dem A N Num': (1, 1), 'Dem N A Num': (1, 0), 'N Dem A Num': (1, 1), 'Num A N Dem': (1, 1),
    'Num N A Dem': (1, 1), 'N Num A Dem': (1, 0), 'A N Num Dem': (0, 1), 'N A Num Dem': (0, 0),
}


def main():
    f = {r['order']: r['frequency'] for r in for_web()}
    orders = list(AN2023)
    freq = np.array([f[o] for o in orders])
    score = lambda key: float(rho(np.array([key(o) for o in orders], float), freq))
    print(f'Abels and Neeleman 2023, ranked preferences   {score(lambda o: -np.dot(AN2023[o], (4, 2, 1))):.2f}')
    print(f'the same preferences, violations just counted {score(lambda o: -sum(AN2023[o])):.2f}')
    rows = {r['order']: r for r in for_web()}
    weights = dict(zip(NAMES, fit(NAMES)[0]))
    ours = rho(np.array([sum(weights[c] for c in rows[o]['costs']) for o in orders]), freq)
    print(f'our three costs, weights fitted               {float(ours):.2f}')
    for w in (1, 1.5, 2, 3):
        print(f'Cinque 2005, "more marked" counted as {w:<8} {score(lambda o: -np.dot(CINQUE[o], (1, w))):.2f}')


if __name__ == '__main__':
    main()
