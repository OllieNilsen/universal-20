"""Research for the second paper: does "nothing waits that can act" follow from what a listener has to remember? See ARROWS.md, finding 43.

A listener remembers what there is (haves) and what is wanted (needs). At the start, the goal is needed.
A word A -o B opens a need for A as soon as it is heard, and there is a B once this need has been met. A word of type A is there at once.

AMOUNT     loads: how many ends are open after each word
one stack  haves and needs are in one stack, and only what is on top can be linked
two        haves are kept apart. Of the needs, only the last one can be met
two stacks the same, and of the haves, only the last one can be used
free       haves are kept apart, and any need can be met

python3 memory.py"""
from functools import lru_cache
from itertools import permutations

import at_once
import base_orders
from boxes import same
from who_lacks import side_by_side


def ends(t, sign=1):
    """1 is a have, -1 a need."""
    return ((t, sign),) if isinstance(t, str) else ends(t[0], -sign) + ends(t[1], sign)


def loads(words, goal):
    """The number of open ends after each word, if everything that can be linked is linked."""
    here, out = [(goal, -1)], []
    for t in words:
        for a, s in ends(t):
            here.remove((a, -s)) if (a, -s) in here else here.append((a, s))
        out.append(len(here))
    return out


@lru_cache(None)
def after(stack, new):
    """All that one stack can become with the ends of a word, in any order."""
    if not new:
        return frozenset({stack})
    out = set()
    for i, (a, s) in enumerate(new):
        rest = new[:i] + new[i + 1:]
        if stack and stack[-1][1] == -s and (same(a, stack[-1][0]) if s > 0 else same(stack[-1][0], a)):
            out |= after(stack[:-1], rest)
        out |= after(stack + ((a, s),), rest)
    return frozenset(out)


def one_stack(words, goal):
    states, left = {((goal, -1),)}, sum(len(ends(t)) for t in words)
    for t in words:
        left -= len(ends(t))
        states = {s for old in states for s in after(old, ends(t)) if len(s) <= left}
    return () in states


def two(words, goal, free=False, stack=False):
    """A need is a pair: what is wanted, and what there is when it has been met. free: any need can be met. stack: only the last have can be used."""
    @lru_cache(None)
    def go(haves, needs, words):
        if not haves and not needs and not words:
            return True
        for i in range(len(needs)) if free else range(len(needs) - 1, len(needs)):
            want, then = needs[i]
            for j in range(len(haves) - 1 if stack and haves else 0, len(haves)):
                if same(haves[j], want):
                    h, n = haves[:j] + haves[j + 1:], needs[:i] + needs[i + 1:]
                    if hear(then, h, n, words) if then else not h and not n and not words:
                        return True
        return bool(words) and hear(words[0], haves, needs, words[1:])

    def hear(t, haves, needs, words):
        return go(haves + (t,), needs, words) if isinstance(t, str) else go(haves, needs + (t,), words)
    return go((), ((goal, None),), tuple(words))


def orders(lexicon, goal, machine, **k):
    return {o for o in permutations(lexicon) if machine([lexicon[w] for w in o], goal, **k)}


if __name__ == '__main__':
    lexicon, goal = base_orders.projection(3)
    for o in permutations(lexicon):
        print(*o, 'open ends:', loads([lexicon[w] for w in o], goal), '' if base_orders.avoids_213(o) else '2-1-3')
    for n in (3, 4, 5, 6):
        case = base_orders.projection(n)
        a, b, c = orders(*case, one_stack), orders(*case, two), orders(*case, two, free=True)
        print(n, 'words. One stack:', len(a), a == side_by_side(n), '| two:', len(b), b == {p for p in permutations(range(1, n + 1)) if base_orders.avoids_213(p)}, '| two stacks:', orders(*case, two, stack=True) == b, '| free:', len(c))
    for name, case in (('adverb, verb, object', base_orders.ARGUMENT), ('two verbs with a name each', base_orders.CLUSTER)):
        b, before = orders(*case, two), at_once.orders(*case)
        print(name, 'one stack', len(orders(*case, one_stack)), 'two', len(b), 'two stacks', len(orders(*case, two, stack=True)), 'at_once.py', len(before), 'free', len(orders(*case, two, free=True)), '| more', *(' '.join(o) + ',' for o in sorted(b - before)), '| fewer', *(' '.join(o) + ',' for o in sorted(before - b)))
