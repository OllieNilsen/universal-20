"""Finding 75. The level of an object: its place among the verbs and adverbs of its clause, and which infinitives it can leave.

V        the verb, which lacks an object. It gives level 0
X1, X2   words above it, auxiliaries or adverbs. Xj takes level j - 1 and gives level j. All of them can pass on that the object is lacking
O        the object, (o -o Am) -o Am. It asks for a phrase of level m that lacks it. This is also what a filler is in embedding.py
A phrase of any level lacks something, so it is not kept (finding 54). A phrase can ask for the word that takes it, so each X can come before or after what it takes.
right    a phrase that lacks the object can also ask for what asks for it, and then the object comes last

python3 object_levels.py"""
from functools import lru_cache
from itertools import permutations, product

from embedding import SIZES, leaves
from reciprocals import W, lk
from strict_waiting import strict

A = [W('x', lk(f'a{j}')) for j in range(4)]
LACKS = [W('o', a) for a in A]


def grammar(m, n, right=False):
    """The entries of each word, for an object of level m and n words above the verb"""
    @lru_cache(None)
    def forms(j, lacking):
        """The types that a phrase of level j can have: itself, or asking for what takes it"""
        t = LACKS[j] if lacking else A[j]
        out = [t]
        if j < n:
            out += [W(W(t, LACKS[j + 1] if lacking else A[j + 1]), f) for f in forms(j + 1, lacking)]
        if right and lacking and j == m:
            out += [W(W(t, A[j]), f) for f in forms(j, False)]
        return out

    words = {'V': forms(0, True), 'O': [W(LACKS[m], f) for f in forms(m, False)]}
    for j in range(1, n + 1):
        words[f'X{j}'] = [W(A[j - 1], f) for f in forms(j, False)] + [W(LACKS[j - 1], f) for f in forms(j, True)]
    return words


def orders(m, n, right=False):
    g = grammar(m, n, right)
    return {o for o in permutations(g) if any(strict(ws, A[n]) for ws in product(*[g[w] for w in o]))}


def expected(m, n, right=False):
    """V and the words up to Xm are together, with the object at the edge: on the left, or on the right as well. Each X is next to the phrase that it takes"""
    out = {('V',)}
    for j in range(n + 1):
        if j:
            out = {s for o in out for s in ((f'X{j}',) + o, o + (f'X{j}',))}
        if j == m:
            out = {s for o in out for s in ([('O',) + o] + ([o + ('O',)] if right else []))}
    return out


def out_of(m):
    """The infinitives and clauses that an object of level m can leave"""
    return [s for s, k in SIZES.items() if leaves(k, m, 'clause')]


def failures():
    wrong = [(m, n, r) for n in (1, 2) for m in range(n + 1) for r in (False, True) if orders(m, n, r) != expected(m, n, r)]
    holmberg = [m for m in (0, 1) if ('O', 'X1', 'V') not in orders(m, 1, True)]        # the levels that obey the generalization
    wrong += [] if holmberg == [m for m in (0, 1) if not out_of(m)] == [0] else [('Holmberg', holmberg)]
    return wrong


if __name__ == '__main__':
    for n in (1, 2):
        for m in range(n + 1):
            for r in (False, True):
                print(f'{n} above the verb, object of level {m}, {"left or right" if r else "left":14}', *sorted(' '.join(o) for o in orders(m, n, r)), sep='   ')
    for m in range(4):
        print(f'an object of level {m} can leave:', ', '.join(out_of(m)) or 'nothing')
    print('wrong:', failures())
