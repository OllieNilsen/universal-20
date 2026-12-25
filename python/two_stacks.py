"""Research for the second paper: two stacks, for haves and for needs, with domains and with phrases that lack something. See ARROWS.md, finding 44.

A need is what is wanted, what there is when it has been met, how many haves are older than it, and how many are out of reach. The goal is the first need.
Hear     a word, or what a met need gives, does one of these:
         Fit     it meets the last need, if it is just what is wanted
         Open    A -o B: a need for A, which gives B
         Keep    a complete phrase goes on the stack of haves. So does a word with a mark, !(A -o B), which opens its need later
Meet     the last have meets the last need
Domain   a need for []A can be opened before any word. It gives A. Until it is met, the haves below it are out of reach, and when it is met, nothing else that was heard in it is left

python3 two_stacks.py"""
from functools import lru_cache
from itertools import permutations, product

import at_once
import base_orders
import boxes
import brackets
import heads
import holmberg_at_once
import own_domain
import who_lacks
from at_once import boxes_in, functor, marked
from boxes import is_box, same


def times(b, t):
    """How many times a phrase of this type can complete the domain b."""
    return isinstance(t, tuple) and (t == b) + times(b, t[1])


def equal(have, want):
    return have == want or isinstance(have, str) and isinstance(want, str) and same(have, want)


def derives(words, goal, bag=False, tidy=False):
    """bag: haves are in no order. tidy: when a need is met, nothing that came after it is left among the haves."""
    @lru_cache(None)
    def go(haves, needs, i):
        if not needs:
            return not haves and i == len(words)
        want, then, base, floor = needs[-1]
        if len(haves) > floor:
            for j in range(floor, len(haves)) if bag else (len(haves) - 1,):
                h, rest = haves[j], haves[:j] + haves[j + 1:]
                older = tuple((w, t, b - (b > j), f) for w, t, b, f in needs)          # one have less that is older than these needs
                if equal(h, want) and meet(rest, older, i):
                    return True
                if marked(h) and hear(h[1], rest, older, i):
                    return True
        if i == len(words):
            return False
        for b in set().union(*(boxes_in(t) for t in words[i:])):
            if sum(n[0] == b for n in needs) < sum(times(b, t) for t in words[i:] + haves + tuple(n[1] for n in needs)):      # each of them needs a word that completes it
                if go(haves, needs + ((b, b[1], len(haves), len(haves)),), i):
                    return True
        return hear(words[i], haves, needs, i + 1)

    def meet(haves, needs, i):
        want, then, base, floor = needs[-1]
        if (is_box(want) or then is None) and len(haves) != base or tidy and len(haves) > base:
            return False
        return go(haves, needs[:-1], i) if then is None else hear(then, haves, needs[:-1], i)

    def hear(t, haves, needs, i):
        if needs and equal(t, needs[-1][0]) and functor(t) and meet(haves, needs, i):
            return True
        if marked(t):
            return go(haves + (t,), needs, i) or hear(t[1], haves, needs, i)
        if functor(t):
            return go(haves, needs + ((t[0], t[1], len(haves), needs[-1][3] if needs else 0),), i)
        return go(haves + (t,), needs, i)

    return go((), ((goal, None, 0, 0),), 0)


def orders(lexicon, goal, waiting=(), **k):
    words = {w: ('!', t) if w in waiting else t for w, t in lexicon.items()}
    return {o for o in permutations(words) if derives(tuple(words[w] for w in o), goal, **k)}


CASES = {
    'adverb, verb, object': (*base_orders.ARGUMENT, ()),
    'adverb, verb, object, the verb can wait': (*base_orders.ARGUMENT, ('V',)),
    'two verbs with a name each': (*base_orders.CLUSTER, ()),
    'adverb, verb, [Dem Num A N]': (*heads.CASES['adverb, verb, [Dem Num A N]'][:2], ()),
    'adverb, verb, [Dem Num A N], the verb can wait': (*heads.CASES['adverb, verb, [Dem Num A N]'][:2], ('V',)),
    'adverb, think, [tense, verb, [Dem Num N]]': (*heads.CASES['adverb, think, [tense, verb, [Dem Num N]]'][:2], ()),
    'twenty three': (own_domain.TWO, 'd', ()),
    'twenty three without a box': (own_domain.OPEN, 'd', ()),
}

if __name__ == '__main__':
    for name, (lexicon, goal, waiting) in CASES.items():
        before = at_once.orders(lexicon, goal, waiting)
        print(f'{name}: at_once.py {len(before)}', end='')
        for k in ({}, {'bag': True}, {'tidy': True}, {'bag': True, 'tidy': True}):
            got = orders(lexicon, goal, waiting, **k)
            print(' |', *k or ['two stacks'], len(got), got == before, f'+{len(got - before)} -{len(before - got)}', end='')
        print()
    for n in (3, 4, 5):
        same_ = [orders(who_lacks.grammar(k), 'c') == holmberg_at_once.orders(who_lacks.grammar(k), 'c') for k in product(who_lacks.KINDS, repeat=n - 1)]
        print(n, 'words, who lacks what:', sum(same_), 'of', len(same_), 'grammars have the same orders as in who_lacks.py')
    for kind, lexicon in who_lacks.CLAUSE.items():
        for waiting in ((), ('V',)):
            got = orders(lexicon, 'l1', waiting)
            print(f'object {kind}, verb can wait {bool(waiting)}:', *(''.join(o) for o in sorted(got)), got == holmberg_at_once.orders(lexicon, 'l1', waiting))
