"""Research for the revision of the first paper: a first look at clusters, Hungarian and clitics with the condition of the main theorem (one_theorem.py). See paper/empirical_outline.md.

A phrase is a tree, and what cannot wait is listed as stuck. All orders of the words are tried.

python3 first_look.py"""
from itertools import permutations, product

import clitic_orders
from one_theorem import can_be_heard

orders = lambda words, *options: {o for o in permutations(words) if any(can_be_heard(o, t, stuck=s) for t, s in options)}
show = lambda found: sorted(''.join(map(str, o)) if isinstance(o[0], int) else ' '.join(o) for o in found)


def arguments(n, own_first):
    """V1 > ... > Vn, each with an argument A. own_first: a verb asks for its own argument before the verb phrase below it. All phrases are complete."""
    tree = (f'V{n}', [(f'A{n}', [])])
    for i in range(n - 1, 0, -1):
        tree = (f'V{i}', [(f'A{i}', []), tree][::1 if own_first else -1])
    return tree


def hungarian(n, prefix, front=None):
    """Verbs 1 > ... , and the lowest word n, a prefix or a verb. The lowest word asks for the verbs above it, one by one, as many as it likes; a prefix asks for at least one. Every other verb
    asks for what is below it. No phrase can wait, but one thing may do so: the lowest word ('low'), what the lowest word has made ('run'), or one other verb ('verb')."""
    out = set()
    for stop in range(n, 0, -1):                                                       # the lowest word has asked for the verbs n - 1 ... stop
        if prefix and stop == n and front != 'low':
            continue
        run = (n, [(i, []) for i in range(n - 1, stop - 1, -1)])
        for waits in range(1, stop) if front == 'verb' else [None]:
            tree = (n, run[1] + ([(waits, [])] if waits == stop - 1 else []))
            for i in range(stop - 1, 0, -1):
                if i != waits:
                    tree = (i, [tree] + ([(waits, [])] if waits == i - 1 else []))
            free = {n} if front == 'run' or front == 'low' and stop == n else set()
            out |= orders(range(1, n + 1), (tree, set(range(1, n + 1)) - free - {waits}))
    return out


def clitics(first, last, others, marked, weak):
    """The orders of a verb and two pronouns, and perhaps X. first is asked for or asks before last. weak: which pronouns the verb asks for; the others ask for the verb. marked: the verb can wait."""
    out, words = set(), [first, last, 'V', *others]
    asks = [p for p in (first, last) if p not in weak]
    for at in range(len(asks) + 1) if others else [None]:                               # where X belongs
        tree = ('V', [(p, []) for p in (first, last) if p in weak])
        for k, p in enumerate(asks):
            if at == k:
                tree = ('X', [tree])
            tree = (p, [tree])
        if at == len(asks):
            tree = ('X', [tree])
        out |= orders(words, (tree, set(words) - ({'V'} if marked and not weak else set())))
    return out


def variety(pronouns, data):
    """The kinds of pronouns, and the orders in which they come in, that give all the orders reported."""
    fits = []
    for first in pronouns:
        last = pronouns.replace(first, '')
        for weak in ('', first, last, pronouns):
            if all(tuple(o.split()) in clitics(first, last, ['X'] if 'X' in o else [], True, '') | clitics(first, last, ['X'] if 'X' in o else [], False, weak) for o in data):
                fits.append(f'{first} before {last}, weak: {weak or "-"}')
    return fits


if __name__ == '__main__':
    for own_first in (False, True):
        found = [orders([f'{x}{i}' for x in 'AV' for i in range(1, n + 1)], (arguments(n, own_first), ())) for n in (2, 3)]
        wanted = ('A1 A2 V1 V2', 'A1 A2 V2 V1', 'V1 A1 V2 A2', 'A2 A1 V1 V2', 'V2 V1 A2 A1', 'A2 A1 V2 V1')
        print('own argument first:' if own_first else 'own argument last:', len(found[0]), len(found[1]), {w: tuple(w.split()) in found[0] for w in wanted})
    for prefix in (True, False):
        n = 5 if prefix else 4
        print('Hungarian,', 'prefix' if prefix else 'no prefix', '| finite verb first:', show(o for o in hungarian(n, prefix) if o[0] == 1))
        for front in ('low', 'run', 'verb'):
            f = hungarian(n, prefix, front)
            print('   one thing waits:', front, '| finite verb first:', show(o for o in f if o[0] == 1), '| later:', show(o for o in f if o[0] != 1))
    print('Clitics that ask for the verb, D last:', show(clitics('A', 'D', [], False, '')), 'the verb can wait:', show(clitics('A', 'D', [], True, '')),
          '| weak, A last:', show(clitics('D', 'A', [], False, 'DA')))
    for name, pronouns, data, own in clitic_orders.DATA:
        print('  ', name, sorted(data), variety(pronouns, data) or 'NOT DERIVED')
