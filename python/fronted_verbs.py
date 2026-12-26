"""Research for the revision of the first paper: Hungarian verbal complexes without words that wait. See ARROWS.md, finding 59. The data are those of hungarian.py (Koopman and Szabolcsi 2000).

The words are 1 > 2 > ..., where 1 is the finite verb and the lowest word n is a verb or a prefix. Every phrase lacks something, so nothing is ever kept.
VERB      i asks for phrase i + 1
RUN       the lowest word can also ask for the verbs above it, one by one, but not for the finite verb. A prefix has to ask for one, or be in front
FRONT     what is in front of the finite verb asks for a finite phrase that lacks it, (v -o L1) -o L1. This can be the lowest word, a run, or in a focused clause another verb
PASSING   beside its usual type, i has (v -o phrase i + 1) -o (v -o phrase i)
CLOSED    a verb like 'hate' does not pass on and is not part of a run. It is what can be in front in a neutral clause

python3 fronted_verbs.py"""
from itertools import permutations, product

import hungarian
from strict_waiting import choices, strict

L = lambda i: ('y', f'l{i}')                                                            # phrase i. It lacks something, so it cannot wait
LACK = lambda what, i: (what, L(i))                                                     # what: an atom that no word gives
FRONT = lambda what: (LACK(what, 1), L(1))


def lexicon(n, prefix, clause, closed=(), passing=True):
    t, usual = {}, lambda i: (L(i + 1), L(i))
    phrases, verbs = [f'phrase{j}' for j in range(2, n + 1)], [f'verb{j}' for j in range(2, n)]
    top = min(closed, default=n)
    gives = lambda j: [L(j)] + [LACK(f'verb{j - 1}', j - 1)] * (j > 2)                  # phrase j is also phrase j - 1 without its verb
    for i in range(1, n):
        t[i] = [usual(i)] + [(L(i + 1), g) for g in gives(i)[1:]]
        if i not in closed and passing:
            t[i] += [(LACK(p, i + 1), LACK(p, i)) for p in phrases + verbs if int(p[-1]) > i + (p[0] == 'p')]
            t[i].append((f'phrase{i + 1}', L(i)))
        if i > 1 and (clause == 'focus' or clause == 'neutral' and i == top):
            t[i].append(FRONT(f'verb{i}'))
    t[n] = []
    for stop in range(n, 1, -1):                                                        # the lowest word asks for the verbs n - 1 ... stop
        if any(j in closed for j in range(stop, n)):
            break
        results = [] if prefix and stop == n else gives(stop)
        if clause == 'focus' or clause == 'neutral' and stop == n == top:
            results = results + [FRONT(f'phrase{stop}')]
        for r in results:
            for j in range(stop, n):
                r = (usual(j), r)
            t[n].append(r)
    return t


def orders(n, prefix, clause, closed=(), **k):
    """All orders of all words. A clause with something in front does not begin with the finite verb."""
    t = lexicon(n, prefix, clause, closed, **k)
    found = {''.join(map(str, o)) for o in permutations(range(1, n + 1)) if any(strict(c, L(1)) for c in choices([t[w] for w in o], L(1)))}
    return {o for o in found if clause == 'nonneutral' or o[0] != '1'}


if __name__ == '__main__':
    for clause, prefix in product(hungarian.CLAUSES, (True, False)):
        for verbs in (2, 3, 4):
            n = verbs + prefix
            here, before = orders(n, prefix, clause), hungarian.chain(verbs, prefix, clause)
            print(clause, verbs, 'verbs', 'and a prefix:' if prefix else ':', sorted(here), 'the same as hungarian.py' if here == before else f'missing {sorted(before - here)} extra {sorted(here - before)}')
    for clause in hungarian.CLAUSES:                                                    # fogok akarni utalni be-menni
        here = orders(5, True, clause, closed=(3,))
        before = {''.join('5' if x[-1] == 'p' else x for x in o) for o in hungarian.orders(list('1234'), (4,), clause=clause, closed=(3,))}
        print("with 'hate',", clause, sorted(here), 'the same' if here == before else f'missing {sorted(before - here)} extra {sorted(here - before)}')
