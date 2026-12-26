"""Finding 77. The level of an object (object_levels.py) together with a finite verb that comes first.

Two clauses, with adverbs X1, X2, ... (X1 is the lowest):
  har    an auxiliary that asks for the clause, and V, the participle, which lacks its object
  V1     a finite verb that asks for a phrase that lacks it (finding 58)
Two atoms that no word gives stand for the missing verb: u, a verb that lacks its object, and w, a verb that has found it.
All adverbs pass on o, u and w. They come before what they take, as in Norwegian.

Objects:
  weak   o, and nothing else. It can only be taken
  full   o. When the verb is missing, it also takes a phrase of any level that lacks w, and gives one that lacks u
  m      it also asks for a phrase of level m that lacks o, as in finding 75

python3 verb_first.py"""
from itertools import permutations, product

from reciprocals import W, lk
from strict_waiting import strict

O, F = lk('o'), lk('f')
A = [lk(f'a{j}') for j in range(5)]


def adverb(j):
    return [W(A[j - 1], A[j])] + [W(W(x, A[j - 1]), W(x, A[j])) for x in (O, 'u', 'w')] + ([W('w', A[1])] if j == 1 else [])


def an_object(kind, n, limit=None):
    """limit: the highest level at which a full object takes a phrase that lacks the verb. None: there is no limit"""
    if kind == 'weak':
        return [O]
    top = n if limit is None else min(n, limit)
    out = [O, W('u', A[0])] + [W(W('w', A[j]), W('u', A[j])) for j in range(1, top + 1)]
    return out + ([] if kind == 'full' else [W(W(O, A[kind]), A[kind])])


def finite(n):
    return [W(W('u', A[n]), F), W(O, W(W('w', A[n]), F))]


def clause(first, kind, n, limit=None):
    """All orders of a clause with n adverbs. first: 'V1' or 'har'"""
    words = {f'X{j}': adverb(j) for j in range(1, n + 1)} | {'O': an_object(kind, n, limit)}
    words |= {'V1': finite(n)} if first == 'V1' else {'har': [W(A[n], F)], 'V': [W(O, A[0])]}
    return {' '.join(o) for o in permutations(words) if any(strict(ws, F) for ws in product(*[words[w] for w in o]))}


def expected(first, kind, n):
    xs = [f'X{j}' for j in range(n, 0, -1)]
    if first == 'V1':
        return {' '.join(['V1'] + xs[:i] + ['O'] + xs[i:]) for i in ((0,) if kind == 'weak' else range(n + 1))}
    out = {' '.join(['har'] + xs + ['V', 'O'])}
    return out if kind in ('weak', 'full') or kind > n else out | {' '.join(['har'] + xs[:n - kind] + ['O'] + xs[n - kind:] + ['V'])}


def failures():
    wrong = [(f, k, n) for n in (1, 2, 3) for f in ('V1', 'har') for k in ('weak', 'full', 0, 1, 2) if clause(f, k, n) != expected(f, k, n)]
    if clause('V1', 'full', 2, limit=0) != {'V1 O X2 X1', 'V1 X2 X1 O'}:
        wrong.append('limit')
    return wrong


if __name__ == '__main__':
    for n in (1, 2):
        for k in ('weak', 'full', 0, 1):
            for f in ('V1', 'har'):
                print(f'{n}  {k!s:5} {f:4}', *sorted(clause(f, k, n)), sep='   ')
    print('full, with a limit of level 0:', *sorted(clause('V1', 'full', 2, limit=0)), sep='   ')
    print('wrong:', failures())
