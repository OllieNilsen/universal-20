"""Finding 97. The types of the paper on raising, in the Ask-or-Keep calculus (paper/formal.tex).

prove is table 1 of the formal paper, read from the bottom to the top, without Domain: noun phrases are given as the words that they make.
    Hear, Ask, Keep (only what is not a functor), Fit, End. There is no other rule, and no hypothetical reasoning.
Every sentence of the paper is a list of types, and the other orders of the same words show what the types say about order.

python3 ak_raising.py"""
from collections import Counter
from functools import lru_cache
from itertools import permutations

from raising import W, lift

P = W('s', 't')                                                                         # lacks a subject
Q = W(P, 't')                                                                           # a quantifier as a subject
M = W(P, P)                                                                             # seem: passes on a subject
OBJ = lift('o', P)                                                                      # a reflexive, a pronoun or a quantifier as an object
EXP = lift('e', M)                                                                      # the same, as the experiencer of seem


def functor(a):
    return isinstance(a, tuple)


def parts(kept):
    """All ways of dividing what has been kept in two"""
    out = {((), ())}
    for a in kept:
        out = {(tuple(sorted(x + (a,))), y) for x, y in out} | {(x, tuple(sorted(y + (a,)))) for x, y in out}
    return out


@lru_cache(None)
def prove(kept, words, goal):
    """kept ; words |- goal"""
    if not words:
        return kept == (goal,)                                                          # End
    return use(kept, words[0], words[1:], goal)                                         # Hear


@lru_cache(None)
def use(kept, a, words, goal):
    """kept ; [a] words |- goal"""
    if not kept and not words and a == goal:                                            # Fit
        return True
    if not functor(a):
        return prove(tuple(sorted(kept + (a,))), words, goal)                           # Keep
    return any(prove(x, words[:i], a[0]) and use(y, a[1], words[i:], goal)              # Ask
               for x, y in parts(kept) for i in range(len(words) + 1))


S = {   # the word or phrase, and its type
    'she': 's', 'someone': 's', 'every coin': Q, 'nobody': Q, 'there': 'there', 'the cat (idiom)': 'cat',
    'win': P, 'seem': M, 'likely': M, 'be there': W('there', 't'), 'seem (there)': W(W('there', 't'), W('there', 't')),
    'be out of the bag': W('cat', 't'), 'likely (cat)': W(W('cat', 't'), W('cat', 't')),
    'all': M, 'praised': P, 'praise': W(OBJ, P), 'herself': OBJ, 'everyone (object)': OBJ,
    'seem to': W(EXP, M), 'herself (experiencer)': EXP, 'every professor (experiencer)': EXP,
    'how': W(P, W(Q, 't')), 'is (inverted)': W('s', Q),
    'win (asks for a quantifier)': W(Q, 't'), 'seem (passes on a quantifier)': W(W(Q, 't'), W(Q, 't')),
    'si': W(W('d', W('ext', 't')), P), 'entrust': W('d', W('ext', 't')), 'entrusted': W('d', P),
}
GOOD = [('she', 'seem', 'win'), ('someone', 'seem', 'likely', 'win'), ('every coin', 'likely', 'win'), ('there', 'seem (there)', 'be there'), ('the cat (idiom)', 'likely (cat)', 'be out of the bag'),
        ('she', 'seem', 'all', 'win'), ('she', 'praise', 'herself'), ('someone', 'praise', 'everyone (object)'), ('she', 'seem to', 'herself (experiencer)', 'win'),
        ('someone', 'seem to', 'every professor (experiencer)', 'win'), ('how', 'likely', 'win', 'is (inverted)', 'someone'), ('she', 'si', 'entrust'),
        ('seem', 'win', 'someone'), ('seem (passes on a quantifier)', 'win (asks for a quantifier)', 'every coin')]             # the subject last
BAD = [('seem', 'win', 'every coin'), ('she', 'praised', 'all'), ('she', 'si', 'entrusted'), ('someone', 'seem to', 'si', 'win'), ('there', 'seem', 'win'), ('seem', 'she', 'win'), ('win', 'she', 'seem')]


def derivable(words):
    return prove((), tuple(S[w] for w in words), 't')


def orders(words):
    return [o for o in permutations(words) if derivable(o)]


if __name__ == '__main__':
    for ws in GOOD:
        print(f"{' '.join(ws):70} {derivable(ws)}   orders: {' | '.join(' '.join(o) for o in orders(ws))}")
    print()
    for ws in BAD:
        print(f"* {' '.join(ws):70} {derivable(ws)}")
