"""What the web page shows about each of the 24 orders, from the one lifting rule (open_lifting.py)."""
from itertools import combinations

from derivations import frequencies
from one_rule_costs import WORDS, costs, table
from open_lifting import avoids_213, cancel, derive

SUB, N = '₀₁₂₃', 4


def show(t):
    return ' '.join(f'n{SUB[a]}{"ʳ" * i}' for a, i in t)


def name(o):
    return ' '.join(WORDS[w] for w in o)


def build(o, form):
    """The proof in ONE_RULE.md, step by step: (phrase, what happens, its type). Fills form: how each modifier is placed."""
    _, need, level = derive(o, N)
    here = show(need + ((level, 0),))
    outer = min(o)
    p = o.index(outer)
    if len(o) == 1:
        if outer < N:
            form[outer] = 'follows'
        return []
    if p == 0:
        rest = o[1:]
        open_need = derive(rest, N)[1]
        form[outer] = 'open' if open_need else 'first'
        how = 'is lifted past its open need, and takes' if open_need else 'is lifted, and takes'
        return build(rest, form) + [(name(o), f'{name(rest)} {how} {WORDS[outer]}', here)]
    left, right = o[:p], o[p:]
    return build(left, form) + build(right, form) + [(name(o), f'{name(right)} takes {name(left)}, which it needs on its left', here)]


def links(types):
    """Which simple types cancel which, reading from the left; and the one left over."""
    waiting, out = [], []
    for i, (a, k) in enumerate(types):
        if waiting and types[waiting[-1]] == (a, k - 1):
            out.append((waiting.pop(), i))
        else:
            waiting.append(i)
    assert len(waiting) == 1 and cancel(types) == ((N - 1, 0),)
    return out, waiting[0]


def web_rows():
    lifted, number = {r[0]: r[3] for r in table()}, {w: i for i, w in enumerate(WORDS)}
    rows = []
    for order, r in frequencies().items():
        o = tuple(number[w] for w in order.split())
        row = {'order': order, 'languages': int(r['languages']), 'frequency': float(r['adjusted_frequency'])}
        if avoids_213(o):
            words, form = derive(o, N)[0], {}
            row['steps'] = build(o, form)
            row['form'] = [form[w] for w in (1, 2, 3)]
            row['types'] = [show(t) for _, t in sorted(words, reverse=True)]          # N, A, Num, Dem
            row['words'] = [[WORDS[w], show(t).split(), len(t) > (1 if w == N else 2)] for w, t in words]
            row['links'], row['left'] = links(sum((t for _, t in words), ()))
            row['costs'] = [c for c, on in zip(('stopping', 'lifting past an open need'), costs(lifted[order])) if on]
        else:
            row['banned'] = next([WORDS[w] for w in t] for t in combinations(o, 3) if t[1] < t[0] < t[2])
        rows.append(row)
    return rows


if __name__ == '__main__':
    for r in web_rows():
        print(f"\n{r['order']} ({r['languages']})", 'banned: ' + ' … '.join(r['banned']) if 'banned' in r else f"{r['form']} costs: {', '.join(r['costs']) or 'none'}")
        for s in r.get('steps', ()):
            print('  ', *s, sep=' | ')
        print('  ', ' · '.join(f"{w}: {' '.join(t)}" for w, t, _ in r.get('words', ())))
