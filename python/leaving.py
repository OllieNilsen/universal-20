"""What can leave an infinitive or a clause, when verbs can pass on what is lacking. Finding 101. Compare embedding.py (finding 73) and object_levels.py (finding 75).

a0 ... a3    levels of a clause. A phrase of any level lacks something, so it is not kept
f_j          takes level j - 1 and gives level j. It passes on a lacking object if j <= m
V            lacks an object, and gives level 0
TRY_k        takes a phrase of size k, for every k, and gives level 0. It always passes on
O            asks for a phrase that lacks it, at level p: (o -o a_p) -o a_p. If it is asked for by the verb instead, it is o ('verb')

python3 leaving.py"""
from itertools import permutations, product

from reciprocals import W, lk
from strict_waiting import strict

TOP = 3
A = [W('x', lk(f'a{j}')) for j in range(TOP + 1)]
O = lk('o')
lacks = lambda j: W(O, A[j])


def f(j, m):
    return [W(A[j - 1], A[j])] + [W(lacks(j - 1), lacks(j))] * (j <= m)


def obj(p):
    return [O] if p == 'verb' else [W(lacks(p), A[p])]


def tries(k):
    return [W(A[k], A[0]), W(lacks(k), lacks(0))]


def orders(p, m, k=None, top=TOP):
    """All orders of a clause, with an infinitive of size k if k is given. Upper words F, TRY; lower words g, V; the object O belongs to V"""
    words = {f'F{j}': f(j, m) for j in range(1, top + 1)}
    if k is not None:
        words['TRY'] = tries(k)
        words.update({f'g{j}': f(j, m) for j in range(1, k + 1)})
    words['V'], words['O'] = [lacks(0)], obj(p)
    return {o for o in permutations(words) if any(strict(ws, A[top]) for ws in product(*[words[w] for w in o]))}


def leaves(p, m, k, top=TOP):
    """Is there an order where the object precedes TRY?"""
    return any(o.index('O') < o.index('TRY') for o in orders(p, m, k, top))


def crosses(p, m, top=TOP):
    """Is there an order O X V in a simple clause?"""
    return any(o.index('O') < o.index(f'F{j}') < o.index('V') for o in orders(p, m, None, top) for j in range(1, top + 1))


def failures(top=2):
    levels = range(top + 1)
    wrong = [('verb', k) for k in levels if leaves('verb', TOP, k, top)] + [('verb', 'O X V')] * crosses('verb', TOP, top)
    wrong += [(p, m, k) for p in levels for m in range(p, top + 1) for k in levels if leaves(p, m, k, top) != (k <= m)]
    return wrong + [(p, 'O X V') for p in levels for m in range(p, top + 1) if crosses(p, m, top) != (p > 0)]


if __name__ == '__main__':
    top = 2
    print('object asked for by the verb: O X V', crosses('verb', TOP, top), ' leaves', [leaves('verb', TOP, k, top) for k in range(3)])
    for p in range(top + 1):
        for m in range(p, top + 1):
            print(f'object at level {p}, words pass on up to {m}: O X V', crosses(p, m, top), ' leaves size 0, 1, 2:', [leaves(p, m, k, top) for k in range(3)])
    print('wrong:', failures())
