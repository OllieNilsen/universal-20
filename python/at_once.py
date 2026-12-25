"""Research for the second paper: every word is used when it is heard. See ARROWS.md, finding 39.

SEQUENTS   D ; O |- B, as in zones.py. D has only complete phrases, and functors that are marked with a !, written ('!', functor)
           D ; [F] O |- B    the same, with a functor F that is being used
RULES      End      A ; . |- A
           Hear     D ; w O |- B                 from  D ; [w] O |- B
           Ask      D, D' ; [A -o C] O O' |- B   from  D ; O |- A   and   D' ; [C] O' |- B
           Keep     D ; [A] O |- B               from  D, A ; O |- B             A is no functor, or it is marked
           Resume   D, !F ; O |- B               from  D ; [F] O |- B
           Domain   D ; O O' |- B                from  . ; O |- []A   and   D ; [A] O' |- B
A functor has something to do as soon as it is there: it asks for what it wants. A complete phrase has not, so it waits until something asks for it.
There is no condition on levels. A mark on a word, ! F, says that it can wait although it could ask.

python3 at_once.py"""
from functools import lru_cache
from itertools import combinations, permutations

import base_orders
import boxes
import brackets
import zones
from boxes import is_box, same

marked = lambda t: isinstance(t, tuple) and t[0] == '!'
functor = lambda t: isinstance(t, tuple) and t[0] not in ('[]', '!')
put = lambda d, t: tuple(sorted((*d, t), key=repr))


def boxes_in(t):
    return {t} | boxes_in(t[1]) if is_box(t) else boxes_in(t[1]) if isinstance(t, tuple) else set()


@lru_cache(None)
def proves(d, o, goal):
    if len(d) == 1 and not o and (d[0] == goal or isinstance(d[0], str) and isinstance(goal, str) and same(d[0], goal)):
        return True
    for b in set().union(*map(boxes_in, o)):
        for i in range(1, len(o) + 1):
            if not (is_box(goal) and i == len(o) and not d) and proves((), o[:i], b) and use(b[1], d, o[i:], goal):
                return True
    if any(marked(f) and use(f[1], d[:i] + d[i + 1:], o, goal) for i, f in enumerate(d)):
        return True
    return bool(o) and use(o[0], d, o[1:], goal)


@lru_cache(None)
def use(f, d, o, goal):
    if marked(f):
        return proves(put(d, f), o, goal) or use(f[1], d, o, goal)
    if not functor(f):
        return proves(put(d, f), o, goal)
    return any((one or i) and proves(one, o[:i], f[0]) and use(f[1], two, o[i:], goal) for one, two in zones.splits(d, False) for i in range(len(o) + 1))


def orders(lexicon, goal, waiting=()):
    """waiting: the words with a mark."""
    words = {w: ('!', t) if w in waiting else t for w, t in lexicon.items()}
    return {o for o in permutations(words) if proves((), tuple(words[w] for w in o), goal)}


def only_first(n, w):
    """The orders in which every 2-1-3 has w as its 2."""
    return {o for o in permutations(range(1, n + 1)) if all(b == w for b, a, c in combinations(o, 3) if a < b < c)}


# Norwegian, in the order of the hierarchy: ikke > har > kysset. har and kysset take their subject and object
CLAUSE = {'ikke': ('l1', 'l2'), 'har': ('l0', 'l1'), 'kysset': ('d', 'l0'), 'Marit': 'd'}
PLAIN = {'ikke': ('l0', 'l1'), 'kysset': ('d', 'l0'), 'Marit': 'd'}


if __name__ == '__main__':
    for n in (3, 4, 5, 6):
        got = orders(*base_orders.projection(n))
        print(n, 'words:', len(got), 'exactly those without 2-1-3:', got == {p for p in permutations(range(1, n + 1)) if base_orders.avoids_213(p)})
    domain = boxes.translate(brackets.CASES['adverb, verb, [Dem Num A N]'][0])
    cases = {'adverb, verb, object': (*base_orders.ARGUMENT, 'V'), 'two verbs with a name each': (*base_orders.CLUSTER, 'V1 V2'), 'adverb, verb, [Dem Num A N]': (domain, 'l1', 'V'),
             'adverb, think, [tense, verb, [Dem Num N]]': (boxes.translate(brackets.NESTED[0]), 'l1', 'think v')}
    for name, (lexicon, goal, verbs) in cases.items():
        got, before, wait = orders(lexicon, goal), zones.orders(lexicon, goal), orders(lexicon, goal, verbs.split())
        print(f'{name}: {len(got)}; zones.py {len(before)}; verbs can wait {len(wait)}, the same as zones.py: {wait == before}. Lost if not:', [' '.join(o) for o in sorted(before - got)][:8])
        if wait != before:
            print('    more', [' '.join(o) for o in sorted(wait - before)][:9], 'fewer', [' '.join(o) for o in sorted(before - wait)][:9])
    print('One word of a projection can wait:')
    for n in (3, 4, 5):
        lexicon, goal = base_orders.projection(n)
        print(f'  {n} words:', *(f'{w}: {len(got := orders(lexicon, goal, (w,)))} {got == only_first(n, w)}' for w in range(1, n)), '(exactly the orders where every 2-1-3 has that word as its 2)')
    for name, lexicon, wait in (('har', CLAUSE, 'har'), ('kysset', PLAIN, 'kysset')):
        top = 'l2' if name == 'har' else 'l1'
        a, b = orders(lexicon, top), orders(lexicon, top, (wait,))
        print(f'{" ".join(lexicon)}, if {wait} can wait, more:', [' '.join(o) for o in sorted(b - a)])
