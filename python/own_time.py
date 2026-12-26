"""Finding 85. Clitics are low, quantifiers are in the middle, and the size of a clause is whether it has a subject and a time of its own.

LEVELS     0  a verb, without its subject       1  with a subject, but no time of its own       2  with its own time
SIZE       restructuring infinitive 0;  infinitive under promettre, and irrealis clause, 1;  indicative clause 2
PLACE      a clitic asks for a phrase of level 0, a quantifier gives level 1, a topic is above everything
What leaves a clause of size k goes to a place of level k or higher (finding 73). No verb passes anything on by its own type.

ORDER      A French clause with an adverb (X), a quantifier (Q), a clitic (c) and a verb (V). Levels that have no word are skipped.
infinitive the verb and the clitic stay low, as in ne pas le faire. X stands for any higher adverb
finite     the clitic and the finite verb are one word, cA, in front. It asks for a phrase that lacks it (finding 58). z: what is lacking

python3 own_time.py"""
from itertools import permutations, product

from embedding import TOP, leaves
from reciprocals import W, lk
from strict_waiting import strict
from subjunctives import CONTEXTS, DATA

A = [lk(f'a{j}') for j in range(3)]
O, F = lk('o'), lk('f')
SIZE = dict(zip(CONTEXTS, (0, 1, 1, 2)))
PLACE = {'clitic': 0, 'quantifier': 1}


def reach(place=PLACE):
    return {who: tuple(leaves(SIZE[c], m, 'clause') for c in CONTEXTS) for who, m in place.items()}


def adverb(j):
    """Takes any lower level, and passes on what is lacking"""
    return [W(A[i], A[j]) for i in range(j)] + [W(W(x, A[i]), W(x, A[j])) for x in ('c', 'z', O) for i in range(j)]


def quantifier(m=1):
    """Level m. It takes a lower phrase that lacks an object, also if something else is lacking"""
    return [W(W(O, A[i]), A[m]) for i in range(m)] + [W(W(O, W(x, A[i])), W(x, A[m])) for x in 'cz' for i in range(m)]


def clitic(m=0):
    return [W(W('c', A[m]), A[m]), W(W('c', W(O, A[m])), W(O, A[m]))]


def orders(kind, clitic_level=0):
    """The orders of a clause. The verb can want its two objects in either order"""
    if kind == 'infinitive':
        words = {'X': adverb(2), 'Q': quantifier(), 'c': clitic(clitic_level), 'V': [W('c', W(O, A[0])), W(O, W('c', A[0]))]}
        goal = A[2]
    else:
        words = {'cA': [W(W('z', A[2]), F)], 'X': adverb(2), 'Q': quantifier(), 'V': [W(O, W('z', A[0]))]}
        goal = F
    return {' '.join(o) for o in permutations(words) if any(strict(ws, goal) for ws in product(*[words[w] for w in o]))}


def failures():
    wrong = [] if reach() == DATA else [('reach', reach())]
    wrong += [(k, orders(k)) for k, want in (('infinitive', {'X Q c V'}), ('finite', {'cA X Q V'})) if orders(k) != want]
    wrong += ['high clitic'] if orders('infinitive', 2) & {'X Q c V'} or reach({'clitic': 2})['clitic'] == DATA['clitic'] else []
    return wrong + ([] if all(leaves(k, TOP, 'clause') for k in SIZE.values()) else ['topics'])


if __name__ == '__main__':
    print(' ' * 11, *[f'{c:14}' for c in CONTEXTS])
    for who, row in reach().items():
        print(f'{who:11}', *[f'{"yes" if x else "*":14}' for x in row])
    for k in ('infinitive', 'finite'):
        print(k, orders(k))
    print('infinitive, if the clitic were of level 2:', orders('infinitive', 2))
    print('wrong:', failures())
