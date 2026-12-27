"""Finding 107. One scale for what traps what: Barker's Scope Island Subset Constraint, from types.

leaving.py assumes that words pass on what is lacking up to one level m, and not above it. Here every word can pass it on or not, in any combination.
w_1 ... w_k   the words above the verb in a clause of size k. A bigger clause has all the words of a smaller one, and more
PASS          the levels whose words pass on a certain kind of lack: any set
Result: a kind of lack leaves clauses up to some size, and never a bigger one without the smaller ones, whatever PASS is. So any two kinds, and any two clauses, are nested

python3 scope_islands.py"""
from itertools import chain, combinations, permutations, product

from leaving import A, TOP, lacks, obj, tries
from reciprocals import W
from strict_waiting import strict

SIZES = range(TOP + 1)
SETS = [frozenset(s) for s in chain.from_iterable(combinations(range(1, TOP + 1), n) for n in range(TOP + 1))]


def word(j, passes):
    return [W(A[j - 1], A[j])] + [W(lacks(j - 1), lacks(j))] * (j in passes)


def good(order, p, passes, k):
    words = {f'F{j}': word(j, passes) for j in range(1, TOP + 1)} | {f'g{j}': word(j, passes) for j in range(1, k + 1)}
    words |= {'TRY': tries(k), 'V': [lacks(0)], 'O': obj(p)}
    return any(strict(ws, A[TOP]) for ws in product(*[words[w] for w in order]))


def leaves(p, passes, k):
    """O at level p of the upper clause, before TRY and a complement of size k"""
    order = [f'F{j}' for j in range(TOP, p, -1)] + ['O'] + [f'F{j}' for j in range(p, 0, -1)] + ['TRY'] + [f'g{j}' for j in range(k, 0, -1)] + ['V']
    return good(order, p, passes, k)


def any_order(p, passes, k):
    """The same, with the words in any order as long as O comes before TRY"""
    words = [f'F{j}' for j in range(1, 3)] + ['TRY', 'O', 'V'] + [f'g{j}' for j in range(1, k + 1)]
    upto = lambda o: any(strict(ws, A[2]) for ws in product(*[{'TRY': tries(k), 'V': [lacks(0)], 'O': obj(p)}.get(w) or word(int(w[1]), passes) for w in o]))
    return any(upto(o) for o in permutations(words) if o.index('O') < o.index('TRY'))


def nested(rows):
    return all(a <= b or b <= a for a, b in combinations(rows, 2))


# Barker (2021), table 1: what each embedding word traps
BARKER = {'make sure': {'no one'}, 'claimed': {'no one', 'everyone'}, 'doubt': {'no one', 'everyone', 'anyone'}, 'only': {'no one', 'everyone', 'anyone', 'someone'}}
# What each clause traps in Icelandic and French (findings 84, 85). Sig: Thrainsson and later work, second-hand here. Topics are high
ICELANDIC = {'promise + infinitive': set(), 'want + subjunctive': set(), 'say + subjunctive': {'quantifier'}, 'know + indicative': {'quantifier', 'sig'}}
FRENCH = {'vouloir + infinitive': set(), 'promettre + infinitive': {'en, y'}, 'vouloir + subjunctive': {'en, y'}, 'dire + indicative': {'en, y', 'tous, rien'}}


def failures():
    wrong = [(p, sorted(s)) for p in (0, 1) for s in SETS if (got := {k for k in SIZES if leaves(p, s, k)}) != set(range(len(got))) or p > 0 and 1 not in s and got]
    wrong += [('any order', p, sorted(s)) for p in (0, 1) for s in SETS if max(s, default=0) < 3 and (got := {k for k in range(3) if any_order(p, s, k)}) != set(range(len(got)))]
    return wrong + [t for t in (BARKER, ICELANDIC, FRENCH) if not nested(map(frozenset, t.values()))]


if __name__ == '__main__':
    print('levels whose words pass it on -> sizes of the clauses that it leaves (O at level 0, 1)')
    for s in SETS:
        print(f'{str(sorted(s)):12}', *[[k for k in SIZES if leaves(p, s, k)] for p in (0, 1)])
    print('wrong:', failures())
