"""Write out the 16 derivations, for noun phrases or verb clusters, and as JSON for the web page."""
import csv
import json
import sys
from itertools import product
from pathlib import Path

from grammar import LEX, R, WORDS, moves, proper, sat

ROOT = Path(__file__).resolve().parent.parent
NAMES = {'basic': 'basic', 'lifted': 'lifted', 'loose': 'detoured'}
CLUSTER = {'n0': 'v4', 'n1': 'v3', 'n2': 'v2', 'n3': 'v1', 'a': 'c', 'u': 'b',
           'Dem': '1', 'Num': '2', 'A': '3', 'N': '4'}


def frequencies():
    with open(ROOT / 'data' / 'dryer2018.csv') as f:
        return {r['order']: r for r in csv.DictReader(f)}


def show(expression, names={}):
    """n0ʳ n1 : A, with the piece that holds the noun first."""
    def typ(t):
        return ' '.join(names.get(b, b) + ('ˡ' * -n if n < 0 else 'ʳ' * n) for b, n in t)
    pieces = sorted(expression, key=lambda p: (not any(b in R for b, _ in p[0]), p[0]))
    return ' ,  '.join(f"{typ(t)} : {' '.join(names.get(w, w) for w in ws) or 'ε'}" for t, ws in pieces)


def derive(forms):
    """Combine N, A, Num, Dem in that order. Returns the steps, or None if the forms clash."""
    e, steps = forms['N'][1], []
    for word in ('A', 'Num', 'Dem'):
        name, x = forms[word]
        if not (proper(e) and proper(x) and (sat(e) or sat(x))):
            return None
        e = tuple(sorted(e + x))
        while (m := next(moves(e), None)) is not None:
            e = m
        steps.append((word, 'basic, hosts' if '+' in name else NAMES[name], x, e))
    done = len(e) == 1 and e[0][0] == (('n3', 0),)
    return steps if done else None


def costs(steps):
    form = {w: f for w, f, _, _ in steps}
    lifted = [f == 'lifted' for f in form.values()]
    return [c for c, on in (('mixing', 0 < sum(lifted) < 3), ('lifted A', form['A'] == 'lifted'),
                            ('detour', 'detoured' in form.values())) if on]


def all_derivations():
    out = {}
    for choice in product(*(LEX[w] for w in WORDS)):
        steps = derive(dict(zip(WORDS, choice)))
        if steps:
            order = ' '.join(steps[-1][3][0][1])
            assert order not in out, order
            out[order] = steps
    return out


def for_web():
    """All 24 orders, in the row order of the data file, which is also the order the simulation uses."""
    rows, found = [], all_derivations()
    for order, r in frequencies().items():
        row = {'order': order, 'languages': int(r['languages']), 'frequency': float(r['adjusted_frequency'])}
        if steps := found.get(order):
            row['costs'] = costs(steps)
            row['steps'] = [['N', '', 'n0 : N', 'n0 : N']] + [[w, f, show(x), show(e)] for w, f, x, e in steps]
        rows.append(row)
    return rows


if __name__ == '__main__':
    if '--json' in sys.argv:
        print(json.dumps(for_web(), ensure_ascii=False))
        sys.exit()
    names = CLUSTER if '--clusters' in sys.argv else {}
    for order, steps in all_derivations().items():
        print(f"\n{' '.join(names.get(w, w) for w in order.split())}   costs: {', '.join(costs(steps)) or 'none'}")
        print(f"  {'start':22s} {show(LEX['N'][0][1], names)}")
        for w, f, x, e in steps:
            print(f"  + {names.get(w, w):4s}{f:16s} {show(x, names)}\n  {'=':22s} {show(e, names)}")
