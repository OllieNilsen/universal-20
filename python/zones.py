"""Research for the second paper: displacement derived from hearing words one at a time. See ARROWS.md, finding 38.

SEQUENTS   D ; O |- B     D: what has been heard and kept. No order.   O: the words to come, in their order.   B: what is to be made of all this
RULES      from the conclusion to the premises
  End      A ; . |- A
  Hear     D ; w O |- B                 from  D, w ; O |- B
  Use      D, D', A -o C ; O O' |- B    from  D ; O |- A   and   D', C ; O' |- B
  Domain   D ; O O' |- B                from  . ; O |- []A   and   D, A ; O' |- B           a domain is made with nothing that has been kept
CONDITION  what still lacks a level is not kept: it is used at once
There is no rule for displacement, no list of goals, no polarity and no side in the types.

python3 zones.py"""
from functools import lru_cache
from itertools import combinations, permutations

import base_orders
import boxes
import brackets
import heads
import taken
from boxes import functor, is_box, same
from taken import lacks_level

def put(d, t, stack):
    return (*d, t) if stack else tuple(sorted((*d, t), key=repr))


def boxes_in(t):
    return {t} if is_box(t) else boxes_in(t[1]) if functor(t) else set()


@lru_cache(None)
def proves(d, o, goal, keep_all=False, open_domains=False, stack=False):
    """stack: what was kept last is used first. Otherwise what has been kept has no order."""
    k = (keep_all, open_domains, stack)
    if len(d) == 1 and not o and (d[0] == goal or isinstance(d[0], str) and isinstance(goal, str) and same(d[0], goal)):
        return True
    for b in set().union(*map(boxes_in, o)):
        for i in range(1, len(o) + 1):
            if not (is_box(goal) and i == len(o) and not d):                                    # otherwise two domains could ask for each other
                for inside, rest in splits(d, stack) if open_domains else [((), d)]:
                    if (goal != b or i < len(o) or rest) and proves(inside, o[:i], b, *k) and proves(put(rest, b[1], stack), o[i:], goal, *k):
                        return True
    if any(functor(f) and use(f, d[:i] + d[i + 1:], o, goal, k) for i, f in enumerate(d) if not stack or i == len(d) - 1):
        return True
    return bool(o) and add(o[0], d, o[1:], goal, k)


def splits(d, stack):
    if stack:
        for i in range(len(d) + 1):
            yield d[i:], d[:i]
        return
    for n in range(len(d) + 1):
        for c in combinations(range(len(d)), n):
            yield tuple(d[i] for i in c), tuple(x for i, x in enumerate(d) if i not in c)


def use(f, d, o, goal, k):
    for one, two in splits(d, k[2]):
        for i in range(len(o) + 1):
            if (one or i) and proves(one, o[:i], f[0], *k) and add(f[1], two, o[i:], goal, k):
                return True
    return False


def add(t, d, o, goal, k):
    """t is there now: it is kept, unless it lacks a level. Then it is used at once."""
    return use(t, d, o, goal, k) if lacks_level(t) and not k[0] else proves(put(d, t, k[2]), o, goal, *k)


def orders(lexicon, goal, **k):
    return {o for o in permutations(lexicon) if proves((), tuple(lexicon[w] for w in o), goal, **k)}


if __name__ == '__main__':
    for n in (3, 4, 5, 6):
        got = orders(*base_orders.projection(n))
        print(n, 'words:', len(got), 'exactly those without 2-1-3:', got == {p for p in permutations(range(1, n + 1)) if base_orders.avoids_213(p)})
    for name, (lexicon, goal, _) in {**heads.CASES, 'adverb, let, object, verb': (heads.LET, 'l2', set())}.items():
        if not name.endswith(' words'):
            got, before = orders(lexicon, goal), taken.orders(lexicon, goal)
            print(f'{name}:', len(got), 'taken.py:', len(before), got == before, *(('more', [' '.join(o) for o in sorted(got - before)][:6], 'fewer', [' '.join(o) for o in sorted(before - got)][:6]) if got != before else ()))
    print('With a stack for what has been kept, the same as base_orders.py:')
    for name, case in (*((f'{n} words', base_orders.projection(n)) for n in (3, 4, 5)), ('adverb, verb, object', base_orders.ARGUMENT), ('two verbs with a name each', base_orders.CLUSTER)):
        got = orders(*case, stack=True)
        print(f'  {name}:', len(got), got == base_orders.orders(*case))
    print('If everything can be kept:', [len(orders(*base_orders.projection(n), keep_all=True)) for n in (3, 4, 5)])
    lexicon, goal, _ = heads.CASES['adverb, verb, [Dem Num A N]']
    print('If a domain can use what has been kept:', len(orders(lexicon, goal, open_domains=True)), 'instead of', len(orders(lexicon, goal)))
