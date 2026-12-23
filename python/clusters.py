"""Verb clusters with their arguments, as in section 4 of the paper: a checked derivation of every order that is derived.

V_i wants the verb phrase below it, then its own argument: v2 -o (a1 -o v1). The innermost verb is a_n -o v_n. Every argument waits,
and all of them land before the finished cluster. Only the two rules, and a limit on open arguments, are used. pairs.py finds the same orders blindly.

python3 clusters.py          the orders of three and four verbs, with the smallest limit that gives each
python3 clusters.py show     with their derivations"""
import sys
from functools import cache
from itertools import combinations, permutations

import typed_clauses
from simple import tails, wants


def derive(order, bound):
    """A derivation of A1 ... An followed by the verbs in this order, or None. Levels are strings, v1 is the finished cluster."""
    n = len(order)
    verb = {i: (f'v{i + 1}', (f'a{i}', f'v{i}')) if i < n else (f'a{n}', f'v{n}') for i in order}
    opened = lambda t: sum(1 for _ in tails(t)) - 1

    @cache
    def build(i, j):
        cell, todo = {}, []

        def put(t, d):
            if t not in cell and (len(d) == 3 or opened(t) <= bound):                          # a word may want more
                cell[t] = d
                if isinstance(t, tuple) and t[0][0] == 'a':                                    # the next argument combines, and waits
                    put(t[1], (t[1], 'basic', 0, (t[0], 'A' + t[0][1:], 'waits'), d))
        if j - i == 1:
            put(verb[order[i]], (verb[order[i]], f'V{order[i]}', 'word'))
        for k in range(i + 1, j):
            for lt, l in build(i, k).items():
                for rt, r in build(k, j).items():
                    if isinstance(rt, tuple) and rt[0][0] == 'v':
                        for s, x in tails(lt):
                            if x == rt[0]:
                                put(wants(s, rt[1]), (wants(s, rt[1]), 'basic', len(s), l, r))
                    if k == i + 1 and lt == verb[order[i]] and lt[0][0] == 'v':
                        for s, x in tails(rt):
                            if x == lt[0]:
                                put(wants(s, lt[1]), (wants(s, lt[1]), 'lifted', len(s), l, r))
        return cell
    d = build(0, n).get('v1')
    return d and ('v1', 'land', d)


def least(order):
    """(smallest number of open arguments that is enough, derivation), or None."""
    return next(((b, d) for b in range(1, len(order) + 1) if (d := derive(order, b))), None)


def pattern(order):
    """The first 2-1-3 pattern: a middle word, then a higher one, then a lower one."""
    return next((p for p in combinations(order, 3) if p[1] < p[0] < p[2]), None)


def name(t):
    return (f'({name(t[0])})' if isinstance(t[0], tuple) else name(t[0])) + ' ⊸ ' + name(t[1]) if isinstance(t, tuple) else t


if __name__ == '__main__':
    for n in (3, 4):
        for order in permutations(range(1, n + 1)):
            got = least(order)
            print('-'.join(map(str, order)), f'derived, at most {got[0]} open arguments' if got else f"not derived: 2-1-3 pattern {'-'.join(map(str, pattern(order)))}")
            if got and 'show' in sys.argv:
                print('\n'.join(typed_clauses.show(typed_clauses.proof(got[1]), name=name)), '\n')
