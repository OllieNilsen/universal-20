"""Finding 100. Level embedding with verbs that pass everything on: clitics, quantifiers, objects and topics.

A clause is built up by f1, f2, f3, where fj takes level j - 1 and gives level j. A verb that embeds takes a clause of size k and gives level 0, and passes on whatever is lacking.
KIND       what is lacking is of a kind, x, and each kind has one level, m[x]: the level of the phrase that is asked for by what is lacking
RULE       fj passes on x only if j <= m[x]. In a simple clause, nothing above m[x] ever sees a phrase that lacks x
leaves     can x get out of a clause of size k, and be heard at level land in the clause above? The word is (x -o a_land) -o a_land

python3 one_level.py"""
from itertools import permutations, product

from ak_raising import prove
from object_levels import A as B, LACKS, expected
from raising import W
from subjunctives import CONTEXTS, DATA

TOP = 3
A = [f'a{j}' for j in range(TOP + 1)]
SIZE = dict(zip(CONTEXTS, (0, 1, 1, 2)))                                                 # as in finding 85
LEVEL = {'clitic': 0, 'quantifier': 1, 'topic': 3}


def lacking(kinds, a):
    for x in reversed(kinds):
        a = W(x, a)
    return a


def subsets(kinds):
    return [tuple(x for x, b in zip(kinds, bs) if b) for bs in product((0, 1), repeat=len(kinds))]


def f(j, m):
    return [W(lacking(s, A[j - 1]), lacking(s, A[j])) for s in subsets(list(m)) if all(j <= m[x] for x in s)]


def embeds(k, m):
    return [W(lacking(s, A[k]), lacking(s, A[0])) for s in subsets(list(m))]


def filler(x, land, m):
    """What is lacking, heard at level land. Other kinds can still be lacking"""
    out = []
    for s in subsets(list(m)):
        if x in s:
            rest = tuple(y for y in s if y != x)
            out.append(W(lacking(s, A[land]), lacking(rest, A[land])))
    return out


def clause(m, lands, sizes):
    """lands: (kind, level) for each that has left the lowest clause. sizes: of the clauses, from the top"""
    words = []
    for j in range(TOP, -1, -1):
        words += [filler(x, l, m) for x, l in lands if l == j]
        words += [f(j, m)] if j else []
    for i, k in enumerate(sizes):
        words += [embeds(k, m)] + [f(j, m) for j in range(k, 0, -1)]
    return words + [[lacking(tuple(x for x in m if x in dict(lands)), A[0])]]


def leaves(m, lands, sizes):
    return any(prove((), ws, A[TOP]) for ws in product(*clause(m, lands, sizes)))


def reach():
    m = LEVEL
    return {x: tuple(leaves({x: m[x]}, [(x, m[x])], [SIZE[c]]) for c in CONTEXTS) for x in m}


def orders(m, n):
    """A simple clause as in object_levels.py, where Xj passes on the object only if j <= m"""
    def forms(j, lack):
        t = LACKS[j] if lack else B[j]
        out = [t]
        if j < n and (not lack or j + 1 <= m):
            out += [W(W(t, LACKS[j + 1] if lack else B[j + 1]), g) for g in forms(j + 1, lack)]
        return out
    words = {'V': forms(0, True), 'O': [W(LACKS[m], g) for g in forms(m, False)]}
    for j in range(1, n + 1):
        words[f'X{j}'] = [W(B[j - 1], g) for g in forms(j, False)] + ([W(LACKS[j - 1], g) for g in forms(j, True)] if j <= m else [])
    return {o for o in permutations(words) if any(prove((), ws, B[n]) for ws in product(*[words[w] for w in o]))}


def failures():
    R = range(TOP + 1)
    wrong = [('one', m, k) for m in R for k in R if leaves({'x': m}, [('x', m)], [k]) != (k <= m)]
    wrong += [('two clauses', m, k, l) for m in R for k in R for l in R if leaves({'x': m}, [('x', m)], [k, l]) != (max(k, l) <= m)]
    wrong += [('two things', m, n, k) for m in R for n in R for k in R if leaves({'x': m, 'y': n}, [('x', m), ('y', n)], [k]) != (k <= min(m, n))]
    wrong += [('order', m, n) for n in (1, 2) for m in range(n + 1) if orders(m, n) != expected(m, n)]
    return wrong + [(x, reach()[x]) for x in DATA if reach()[x] != DATA[x]] + ([] if all(reach()['topic']) else ['topic'])


def two_levels(high):
    """One kind that can be heard at level 0 and at level high: can the low one get out of clauses of size 0 ... 3?"""
    return [leaves({'x': high}, [('x', 0)], [k]) for k in range(TOP + 1)]


if __name__ == '__main__':
    print(' ' * 11, *[f'{c:14}' for c in CONTEXTS])
    for x, row in reach().items():
        print(f'{x:11}', *[f'{"yes" if y else "*":14}' for y in row])
    print('one kind with two levels, 0 and 3: the low one leaves sizes 0-3:', two_levels(3))
    print('two kinds: the low one leaves sizes 0-3:', [leaves({'x': 0, 'y': 3}, [('x', 0)], [k]) for k in range(TOP + 1)])
    print('wrong:', failures())
