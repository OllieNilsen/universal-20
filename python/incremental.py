"""Research for the second paper: a proof in linear logic, built one word at a time. See ARROWS.md.

What has been heard so far leaves a list of two kinds of things, the last one at the end: types that have been found, and goals, for functors that came
before their argument. A word x -o y can
  follow   take the x that was found last, and give y. It can be reached past a goal
  predict  if its x has not come: x becomes a goal. When x is found, it gives y. A goal can only be met when it is the last thing in the list,
           so everything found after it has been used, and later goals have been met
  stay     be found as it is, for a word that wants a word of this type
There are no structural rules, no two ways of combining, and no limit on lifting. There is one arrow: a type (x, y) can predict if x is a level of the hierarchy.
(x, y, 'w') is weak: its argument must be the last thing in the list.

order='any': what has been found can be taken in any order (linear logic without a stack).
everything: any functor can predict, whatever it wants.
strict: a word only predicts if nothing has been found, and it gives exactly what the last goal wants.

python3 incremental.py"""
from itertools import permutations

from open_lifting import avoids_213

GOAL = 'goal'
is_goal = lambda x: x[0] == GOAL


def fits(a, b):
    return a == b or isinstance(a, str) and isinstance(b, str) and a[0] == b[0] == 'l' and int(a[1:]) <= int(b[1:])


level = lambda x: isinstance(x, str) and x[0] == 'l'


def arrive(t, state, order='last', strict=False, everything=False):
    """All states after something of type t has come. Items are (type,) or (goal, wanted, given)."""
    yield state + ((t,),)
    if state and is_goal(state[-1]) and fits(t, state[-1][1]) and state[-1][2] is not None:
        yield from arrive(state[-1][2], state[:-1], order, strict, everything)
    elif order == 'any':                                                                          # found things after the goal may still be unused
        g = next((i for i in range(len(state) - 1, -1, -1) if is_goal(state[i])), None)
        if g is not None and fits(t, state[g][1]) and state[g][2] is not None:
            yield from arrive(state[g][2], state[:g] + state[g + 1:], order, strict, everything)
    if isinstance(t, tuple):
        found = [i for i in range(len(state) - 1, -1, -1) if not is_goal(state[i])]
        for i in found if order == 'any' else found[:1]:
            if fits(state[i][0], t[0]) and not (t[2:] == ('w',) and i < len(state) - 1):
                yield from arrive(t[1], state[:i] + state[i + 1:], order, strict, everything)
        if (level(t[0]) or everything) and not (strict and (found or t[1] != state[-1][1])):
            yield state + ((GOAL, t[0], t[1]),)


def derives(types, goal, **k):
    states = {((GOAL, goal, None),)}
    for t in types:
        states = {s for state in states for s in arrive(t, state, **k)}
    return any(len(s) == 2 and not is_goal(s[1]) and fits(s[1][0], goal) for s in states)


def orders(lexicon, goal, **k):
    return {o for o in permutations(lexicon) if derives([lexicon[w] for w in o], goal, **k)}


step = lambda i: (f'l{i - 1}', f'l{i}')
VERB = ('e', 'l0')
OBJECTS = {'plain': 'e', 'lifted': (VERB, 'l0'), 'marked': (VERB, 'l0', 'w')}


def noun(n, **k):
    return orders({n: 'l0', **{n - i: step(i) for i in range(1, n)}}, f'l{n - 1}', **k)


def objects(kind, adverbs, **k):
    return {' '.join(o) for o in orders({**{f'X{i}': step(i) for i in range(1, adverbs + 1)}, 'V': VERB, 'O': OBJECTS[kind]}, f'l{adverbs}', **k)}


def clusters(n, **k):
    """n verbs with an argument each: verb i wants the verb phrase below it, which it can predict, and then its argument, which it cannot."""
    verbs = {f'V{n}': (f'a{n}', 'l0'), **{f'V{i}': (f'l{n - i - 1}', (f'a{i}', f'l{n - i}')) for i in range(1, n)}}
    return orders({**{f'A{i}': f'a{i}' for i in range(1, n + 1)}, **verbs}, f'l{n - 1}', **k)


def hungarian(n, prefix, **k):
    """n verbs, and a prefix of the lowest one. Orders that begin with the finite verb."""
    low = {n: ('p', 'l0'), n + 1: 'p'} if prefix else {n: 'l0'}
    return {''.join(map(str, o)) for o in orders({**low, **{n - i: step(i) for i in range(1, n)}}, f'l{n - 1}', **k) if o[0] == 1}


if __name__ == '__main__':
    import arrows_clusters
    import hungarian as book
    import systems
    same = lambda a, b: 'the same' if a == b else f'only here {sorted(a - b)[:8]} missing {sorted(b - a)[:8]}'
    for order in ('any', 'last'):
        print('\nWhat has been found is taken', 'in any order' if order == 'any' else 'last in, first out')
        print('  noun phrases:', [(n, len(noun(n, order=order)), same(noun(n, order=order), {p for p in permutations(range(1, n + 1)) if avoids_213(p)})) for n in (2, 3, 4, 5, 6)])
        for k in OBJECTS:
            print(f'  {k} object, as in the first paper:', *(same(objects(k, x, order=order), systems.orders((*(f'X{i}' for i in range(x, 0, -1)), 'V', 'O'), 'follow', ('level',), (k,))) for x in (1, 2)))
        for n in (2, 3):
            print(f'  {n} verbs with arguments:', len(clusters(n, order=order)), 'orders. Compared with two structural rules:', same(clusters(n, order=order), arrows_clusters.clusters(n)))
    print('\nIf every functor can predict:', {k: sorted(objects(k, 1, everything=True) - objects(k, 1)) for k in OBJECTS}, len(clusters(2, everything=True)))
    print('\nHungarian after negation or focus, strict:')
    for n in (2, 3, 4, 5):
        for prefix in (True, False):
            print('  ', n, 'prefix' if prefix else '      ', sorted(hungarian(n, prefix, strict=True)), same(hungarian(n, prefix, strict=True), book.chain(n, prefix, 'nonneutral')))
    print('Strict noun phrases:', sorted(noun(4, strict=True)))
