"""Finding 120. Raising in terms of parts and time (paper/raising_parts.tex).

The types are those of ak_raising.py, and the axioms are those of Parts and Time, as in parts_and_time.py. Nothing is added to either of them.

TAKEN      a raising verb takes a verb phrase as it is, and the subject is taken once, by what the two make up
SHARED     the alternative: the lower verb takes the subject, and the raising verb takes it as well, as C does with a filler (shared_parts.py)

python3 raising_parts.py"""
from itertools import permutations

import ak_raising
import parts_and_time
import shared_parts
import raising_levels
from ak_raising import BAD, GOOD, M, OBJ, P, Q, S
from raising import W


def structures(names, goal='t'):
    """All the structures that satisfy axioms 1 to 8. Things are sets of places."""
    words = tuple(S[w] for w in names)
    return [x for x in parts_and_time.structures(words, goal) if parts_and_time.next_word(x, len(words))]


def orders(names):
    return [o for o in permutations(names) if structures(o)]


def things(structure):
    return {x for f, a, _ in structure for x in (f, a, f | a)}


def never_below(names, subject, verbs):
    """Is every thing that has the subject in it, and more, one that has all the raising verbs in it, too?"""
    z, above = names.index(subject), {names.index(v) for v in verbs}
    return all(above <= x for s in structures(names) for x in things(s) if z in x and len(x) > 1)


def scope(names, q, v):
    """Is v in the scope of q, that is, in what q takes? One answer for each structure."""
    q, v = names.index(q), names.index(v)
    return [any(f == {q} and v in a for f, a, _ in s) for s in structures(names)]


S['seem (takes a clause)'] = W('t', 't')                                                # it seems that; with a quantifier below it, this would give low scope
LOW = ('every coin', 'seem (takes a clause)', 'win')


def not_low(seconds=5, seed=0):
    """A quantifier that comes first has in its scope every word up to the last word of what it takes. Random strings with a quantifier in the first place. Returns how many structures."""
    import random
    import time
    random.seed(seed)
    end, n = time.time() + seconds, 0
    kinds = ['s', P, M, Q, W('t', 't'), W(P, 't'), W('s', P), OBJ, W(OBJ, P), W(W('t', 't'), P)]
    while time.time() < end:
        words = (Q, *(random.choice(kinds) for _ in range(random.randint(1, 4))))
        for x in parts_and_time.structures(words, 't'):
            if parts_and_time.next_word(x, len(words)):
                for f, a, _ in x:
                    if f == {0}:
                        assert set(range(1, max(a) + 1)) <= a and all(one_place(x, y) for y in things(x)), words
                        n += 1
    return n


def one_place(structure, z):
    """Everything that has a word of z in it, and is not a part of z, has in it both z and what takes z. This holds of every thing in a tree"""
    above = next((f | a for f, a, _ in structure if z in (f, a)), None)
    return above is None or all(above <= x for x in things(structure) if x & z and not x <= z)


def sizes():
    """Which sizes of complements a subject can leave, if the words up to level 1, 2 or 3 pass it on: with the axioms, and in raising_levels.py"""
    def table():
        return [[raising_levels.raises(k, m) for k in range(raising_levels.TOP + 1)] for m in range(1, raising_levels.TOP + 1)]
    before, prove = table(), raising_levels.prove
    raising_levels.prove = lambda kept, words, goal: parts_and_time.derivable(tuple(words), goal)
    try:
        return table(), before
    finally:
        raising_levels.prove = prove


# ---------------------------------------------------------------------------- if the subject were a shared part

x, c = 's', 't'
SX = ('has', None, c)                                                                   # a clause with the subject in it
AGAIN = (x, (SX, c))                                                                    # seem, were: takes the subject, and then a clause that has it as a part
WITHOUT = lambda v: ('g', ('[]', (v, v)))                                               # without: takes reading and what it takes, and gives an adjunct, which is a closed domain
TWICE = {  # name -> the words if the subject is shared, and if it is taken once
    'she seem win': ((x, AGAIN, (x, c)), (x, M, P)),
    'papers were rejected': ((x, AGAIN, (x, c)), (x, M, P)),
    'papers were rejected without reading': ((x, AGAIN, (x, c), WITHOUT(c), (x, 'g')), (x, M, P, WITHOUT(P), (x, 'g'))),
}


def derived(words):
    return bool(shared_parts.structures(tuple(words), c))


if __name__ == '__main__':
    for names in GOOD:
        n = len(structures(names))
        print(f"{' '.join(names):75} {n}   orders: {' | '.join(' '.join(o) for o in orders(names))}")
        assert n and orders(names) == ak_raising.orders(names)
    for names in BAD:
        print(f"* {' '.join(names):73} {len(structures(names))}")
        assert not structures(names) and orders(names) == ak_raising.orders(names)
    print('never below:', never_below(('she', 'seem', 'win'), 'she', ['seem']), never_below(('someone', 'seem', 'likely', 'win'), 'someone', ['seem', 'likely']))
    print('every coin, likely:', scope(('every coin', 'likely', 'win'), 'every coin', 'likely'), ' low:', structures(LOW), orders(LOW), ' checked on', not_low(), 'structures')
    print('sizes of the complement:', *sizes())
    for name, (shared, once) in TWICE.items():
        print(f'{name:40} shared: {derived(shared)}   taken once: {derived(once)}')
