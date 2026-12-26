"""Finding 73. The Level Embedding Conjecture (Williams 2003, ch. 3) from the type of a clause that something has left.

a0, a1, ... are the levels that a clause is built up in. A word in between, f1, f2, ..., takes level j - 1 and gives level j. It can pass on that something is lacking.
A verb that embeds takes a clause of level k, its size, and gives level 0 of the clause above:  ak -o a0
FILLER     (c -o am) -o am. What has left the clause. m: the level of its position in the upper clause

Two ways to let c out of the lower clause:
VERB       the verb passes it on:  (c -o ak) -o (c -o a0)
CLAUSE     the clause does what arguments do, and asks for a phrase that lacks it. That phrase has the level of the clause itself:
           ((ak -o ak) -o ak), and with c lacking  (ak -o ak) -o (c -o ak).   The verb passes nothing on, and only its clause is lacking

python3 embedding.py"""
from itertools import product

from reciprocals import W, lift, lk
from strict_waiting import strict

TOP = 4
A = [lk(f'a{j}') for j in range(TOP + 1)]
C = lk('c')
asks = lambda k, lacks=C: W(W(A[k], A[k]), W(lacks, A[k]))                              # a clause of level k that lacks something


def filler(m):
    return [W(W(C, A[m]), A[m])]


def step(j, lacks=(), out=()):
    """f_j: level j - 1 to level j, with passing on. If what it gives lacks a clause of level j, that clause can come next, and is asked for. out: clauses that lack something"""
    types = [W(A[j - 1], A[j])] + [W(W(x, A[j - 1]), W(x, A[j])) for x in lacks]
    return types + [W(W(A[j], A[j - 1]), W(W(W(A[j], A[j]), z), z)) for z in out if A[j] in lacks]


def embeds(k, way, out=()):
    """A verb that takes a clause of level k. If k is 0, the clause that asks for a phrase that lacks it can come right after the verb"""
    v = W(A[k], A[0])
    return [v] + ([W(W(C, A[k]), W(C, A[0]))] if way == 'verb' else [W(asks_for, z) for asks_for, z in ((asks(0, c), W(c, A[0])) for c in out if k == 0)])


def complement(k, way, lacks=C):
    """The words of a clause of level k, from the top, with a verb that lacks something"""
    if way == 'verb':
        return [step(j, [C]) for j in range(k, 0, -1)] + [[W(C, A[0])]]
    if k == 0:
        return [[asks(0)]]
    return [[W(W(C, A[k - 1]), asks(k))]] + [step(j, [C]) for j in range(k - 1, 0, -1)] + [[W(C, A[0])]]


def upper(m, lacks, out):
    """The upper clause, with the filler above f_m"""
    f = [step(j, lacks, out) for j in range(TOP, 0, -1)]
    return f[:TOP - m] + [filler(m)] + f[TOP - m:]


def derived(words, top=TOP):
    return any(strict(ws, A[top]) for ws in product(*words))


def leaves(k, m, way):
    """Can something leave a clause of level k for a position of level m?"""
    lacks = [C] if way == 'verb' else [C, A[k]]
    return derived(upper(m, lacks, [W(C, A[k])]) + [embeds(k, way, [C])] + complement(k, way))


def leaves_any(k, m, answer, top=3):
    """The same as CLAUSE, but every word of the upper clause can ask for what asks for it, with any result, and the clause asks for a phrase of level answer.
    top: the highest level, lower than elsewhere since there are many entries"""
    ask = W(W(A[k], A[answer]), W(C, A[answer]))
    every = lambda types: types + [W(a, lift(b, W(C, z))) for a, b in types for z in A[:top + 1]]
    f = [every(step(j, [C, A[k]])) for j in range(top, 0, -1)]
    low = [[ask]] if k == 0 else [[W(W(C, A[k - 1]), ask)]] + complement(k, 'clause')[1:]
    verb = W(A[k], A[0])
    return derived(f[:top - m] + [filler(m)] + f[top - m:] + [[verb] + [lift(verb, W(C, z)) for z in A[:top + 1]]] + low, top)


def leaves_two(small, big, m):
    """The same with try (to say (that ... )): an infinitive of level small, and in it a clause of level big, small < big. Only CLAUSE.
    The infinitive lacks the big clause, and asks as a clause that lacks something does. This is what comes out of it"""
    out = [W(A[big], A[small]), W(C, A[big])]
    lacks = [C, A[small], A[big]]
    tries = [embeds(small, 'clause', [A[big]])]
    inner = [[asks(0, A[big])]] if small == 0 else [[W(W(A[big], A[small - 1]), asks(small, A[big]))]] + [step(j, [A[big]]) for j in range(small - 1, 0, -1)] + [[W(A[big], A[0])]]
    words = upper(m, lacks, out)
    return derived(words + tries + inner + complement(big, 'clause'))


def complete(k):
    """A clause that lacks nothing can be taken by the verb directly"""
    return derived([step(j) for j in range(TOP, 0, -1)] + [[W(A[k], A[0])]] + [step(j) for j in range(k, 0, -1)] + [[A[0]]])


# ---- the positions in Wurmbrand (2015), as levels. An infinitive without tense has level 1, one with a future 2, and a clause with that 3
SIZES = {'no tense': 1, 'future': 2, 'that': 3}
TARGETS = {'type 0 (Norwegian, English)': 0, 'type 1 (Italian)': 1, 'type 2 (German, Polish)': 2, 'topics': 3}
WURMBRAND = {0: [], 1: ['no tense'], 2: ['no tense', 'future'], 3: ['no tense', 'future', 'that']}


def failures():
    levels = [(k, m) for k in range(TOP) for m in range(TOP + 1)]
    wrong = [(k, m, 'clause') for k, m in levels if leaves(k, m, 'clause') != (m >= k)]
    wrong += [(k, m, 'verb') for k, m in levels if not leaves(k, m, 'verb')]
    wrong += [(k, m, a, 'any') for k, m in ((1, 0), (1, 1), (2, 0), (2, 1), (2, 2)) for a in (k, 0) if leaves_any(k, m, a) != (m >= a)]
    wrong += [(k, big, m, 'two') for k, big in ((0, 3), (1, 2), (1, 3), (2, 3)) for m in range(TOP + 1) if leaves_two(k, big, m) != (m >= big)]
    wrong += [(k, 'complete') for k in range(TOP) if not complete(k)]
    wrong += [(m, 'Wurmbrand') for m, want in WURMBRAND.items() if [s for s, k in SIZES.items() if leaves(k, m, 'clause')] != want]
    return wrong


if __name__ == '__main__':
    for way in ('verb', 'clause'):
        print(f'{way} passes it on. Rows: level of the lower clause. Columns: level of the position')
        for k in range(TOP):
            print('  ', k, *['yes' if leaves(k, m, way) else ' * ' for m in range(TOP + 1)])
    for small, big in ((0, 3), (1, 2), (1, 3), (2, 3)):
        print(f'clause of level {big} in an infinitive of level {small}:', *['yes' if leaves_two(small, big, m) else ' * ' for m in range(TOP + 1)])
    print('wrong:', failures())
