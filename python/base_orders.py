"""Research for the second paper: the assumptions behind the base orders, each of them switched off. See ARROWS.md, finding 34.

A list has phrases that have been found and goals (wanted, given). There are no brackets here, so this is what goes on within one domain. Switches:
  goals      only the last goal can be met (otherwise any goal)
  found      only the phrase that was found last can be taken (otherwise any)
  meet       a goal is met only if nothing that was found after it is still unused
  past       a phrase can be taken past goals
  wait       a word that wants something that can be predicted does not wait: it takes it or predicts it
  levels     levels can be predicted
  arguments  arguments cannot be predicted

python3 base_orders.py"""
from itertools import combinations, permutations

from boxes import ARGUMENTS, same
from open_lifting import avoids_213

ALL = frozenset(('goals', 'found', 'meet', 'past', 'wait', 'levels', 'arguments'))
functor = lambda t: isinstance(t, tuple)


def predicted(t, on):
    return isinstance(t, str) and (('arguments' not in on) if t in ARGUMENTS else 'levels' in on)


def arrive(t, s, on):
    if not (functor(t) and predicted(t[0], on) and 'wait' in on):
        yield s + (('f', t),)
    after = 0                                                                                   # phrases found after the goal
    for i in range(len(s) - 1, -1, -1):
        if s[i][0] == 'f':
            after += 1
            if 'meet' in on:
                break
        else:
            if same(t, s[i][1]):
                yield from arrive(s[i][2], s[:i] + s[i + 1:], on)
            if 'goals' in on:
                break
    for i in range(len(s) - 1, -1, -1):
        if s[i][0] == 'g':
            if 'past' in on:
                continue
            break
        found, rest = s[i][1], s[:i] + s[i + 1:]
        if functor(t) and same(found, t[0]):
            yield from arrive(t[1], rest, on)
        if functor(found) and same(t, found[0]):
            yield from arrive(found[1], rest, on)
        if 'found' in on:
            break
    if functor(t) and predicted(t[0], on):
        yield s + (('g', *t),)


def orders(lexicon, goal, on=ALL):
    out = set()

    def go(o, states):
        if len(o) == len(lexicon):
            if any(len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) for s in states):
                out.add(o)
            return
        for w in lexicon:
            if w not in o:
                new = {r for s in states for r in arrive(lexicon[w], s, on)}
                if new:
                    go((*o, w), new)
    go((), {()})
    return out


def avoids(o, patterns):
    """No part of o has the order of one of the patterns."""
    return not any(tuple(sorted(c).index(x) + 1 for x in c) in patterns for c in combinations(o, 4))


NO_WAIT = {(4, 2, 1, 3), (3, 2, 1, 4)}                                                          # what is still excluded if words can wait for a level


def projection(n):
    """n words, 1 the highest."""
    return {n: 'l0', **{n - i: (f'l{i - 1}', f'l{i}') for i in range(1, n)}}, f'l{n - 1}'


ARGUMENT = ({'X': ('l0', 'l1'), 'V': ('d', 'l0'), 'D': 'd'}, 'l1')
CLUSTER = ({'A1': 'a1', 'V1': ('l1', ('a1', 'l0')), 'A2': 'a2', 'V2': ('a2', 'l1')}, 'l0')


if __name__ == '__main__':
    base = [orders(*c) for c in (projection(3), projection(4), projection(5), ARGUMENT, CLUSTER)]
    print('All on:', [len(b) for b in base], 'No 213:', all(b == {p for p in permutations(range(1, n + 1)) if avoids_213(p)} for n, b in zip((3, 4, 5), base)))
    for name in sorted(ALL):
        new = [orders(*c, ALL - {name}) for c in (projection(3), projection(4), projection(5), ARGUMENT, CLUSTER)]
        print(f'without {name:9}:', [len(b) for b in new], *(f'{t}: more {sorted(" ".join(map(str, o)) for o in n - b)}, fewer {sorted(" ".join(map(str, o)) for o in b - n)}'
              for t, b, n in (('3 words', base[0], new[0]), ('X V D', base[3], new[3]), ('cluster', base[4], new[4])) if b != n))
    print('without wait, exactly the orders with no 4213 and no 3214:', all(orders(*projection(n), ALL - {'wait'}) == {p for p in permutations(range(1, n + 1)) if avoids(p, NO_WAIT)} for n in (4, 5)))
    both = ALL - {'goals', 'meet', 'found'}
    print('without goals, found and meet:', [len(orders(*c, both)) for c in (projection(3), projection(4), projection(5), ARGUMENT, CLUSTER)])
