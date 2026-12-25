"""Research for the second paper: Holmberg's Generalization when nothing waits that can act. See ARROWS.md, finding 40.

The rules are those of at_once.py, and two for goals that are functors, which are needed for lifted objects:
           Fit      . ; [F] |- F                                 what is being used can be what is wanted
           Suppose  D ; O |- A -o C   from   D, A ; O |- C       a supposed functor can wait

python3 holmberg_at_once.py"""
from functools import lru_cache
from itertools import permutations

import zones
from at_once import functor, marked, put
from boxes import same


@lru_cache(None)
def proves(d, o, goal, suppose=True):
    if len(d) == 1 and not o and (d[0] == goal or isinstance(d[0], str) and isinstance(goal, str) and same(d[0], goal)):
        return True
    if suppose and functor(goal) and proves(put(d, ('!', goal[0]) if functor(goal[0]) else goal[0]), o, goal[1], suppose):
        return True
    if any(marked(f) and use(f[1], d[:i] + d[i + 1:], o, goal, suppose) for i, f in enumerate(d)):
        return True
    return bool(o) and use(o[0], d, o[1:], goal, suppose)


@lru_cache(None)
def use(f, d, o, goal, suppose):
    if marked(f):
        return proves(put(d, f), o, goal, suppose) or use(f[1], d, o, goal, suppose)
    if not functor(f):
        return proves(put(d, f), o, goal, suppose)
    if f == goal and not d and not o:
        return True
    return any((one or i) and proves(one, o[:i], f[0], suppose) and use(f[1], two, o[i:], goal, suppose) for one, two in zones.splits(d, False) for i in range(len(o) + 1))


def orders(lexicon, goal, waiting=(), suppose=True):
    words = {w: ('!', t) if w in waiting else t for w, t in lexicon.items()}
    return {o for o in permutations(words) if proves((), tuple(words[w] for w in o), goal, suppose)}


V = ('d', 'l0')
LIFTED = (V, 'l0')
X, Y = ('l0', 'l1'), ('l1', 'l2')
TYPES = {'plain object': ('d', V), 'lifted object, the verb wants a plain one': (LIFTED, V), 'the verb wants a lifted object': (LIFTED, (LIFTED, 'l0'))}


Z = ('l2', 'l3')
W = ('i', ('d', 'l0'))                      # a verb with two objects. The indirect one is a functor on it, and leaves what the other one wants
TWO = {'V': W, 'I': (W, V), 'O': LIFTED, 'X': X, 'Y': Y}


def before_adverb(found, adverbs, objects='O'):
    """Orders in which the object precedes an adverb that the verb follows."""
    return {o for o in found if any(o.index(b) < o.index(x) < o.index('V') for x in adverbs for b in objects)}


if __name__ == '__main__':
    for waiting in ((), ('V',), ('O',)):
        three = orders({'O': LIFTED, 'V': V, 'X': X, 'Y': Y, 'Z': Z}, 'l3', waiting)
        two = orders(TWO, 'l2', waiting)
        print('can wait:', *waiting, '| three adverbs:', len(three), 'violations:', len(before_adverb(three, 'XYZ')), '| two objects:', len(two), 'violations:', len(before_adverb(two, 'XY', 'IO')))
    for name, (o, v) in TYPES.items():
        for waiting in ((), ('V',), ('O',)):
            for suppose in (False, True):
                one = orders({'O': o, 'V': v, 'X': X}, 'l1', waiting, suppose)
                two = orders({'O': o, 'V': v, 'X': X, 'Y': Y}, 'l2', waiting, suppose)
                print(f'{name}; can wait: {"".join(waiting) or "none"}; suppose: {suppose}:', *(' '.join(p) for p in sorted(one)), '|', len(two), 'violations:', len(before_adverb(one, 'X')), len(before_adverb(two, 'XY')))
