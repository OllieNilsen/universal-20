"""Discontinuous constituents from the literature, and what the axioms of parts_and_time.py say about them. See ARROWS.md, finding 116.

A phrase has a hole where a word that is not part of it stands between two of its words.

HOLES      in a hierarchy where every phrase is complete, an order is allowed if and only if what has been heard of a phrase when a hole begins is always a finished phrase
CASES      examples from Wells (1947) and McCawley (1982), with the types that the constituents they propose would need. A word here can stand for a phrase
SPLITS     a noun phrase, Dem > A > N, that is interrupted by the verb that takes it, if it is not a domain

python3 discontinuous.py"""
from collections import Counter
from itertools import combinations, permutations

import parts_and_time as p


def holes(order, i):
    """The holes in phrase i, the words from i to the lowest one. For each, the words of the phrase that have been heard when it begins."""
    places = [k for k, w in enumerate(order) if w >= i]
    return [{w for w in order[:a + 1] if w >= i} for a, b in zip(places, places[1:]) if b - a > 1]


def after_finished(order):
    """Whenever a hole begins, what has been heard of the phrase is itself a phrase."""
    n = len(order)
    return all(heard == set(range(min(heard), n + 1)) for i in range(1, n + 1) for heard in holes(order, i))


def most(order):
    return max(len(holes(order, i)) for i in range(1, len(order) + 1))


def without_213(n):
    """The orders that the axioms allow, by the theorem on Universal 20 in paper/parts.tex. For up to five words, the test compares them with parts_and_time.py."""
    return {o for o in permutations(range(1, n + 1)) if not any(b < a < c for a, b, c in combinations(o, 3))}


def allowed(lexicon, goal):
    return {' '.join(o) for o in permutations(lexicon) if p.derivable(tuple(lexicon[w] for w in o), goal)}


def missing(t):
    """Something in which the verb is missing, as in section 5 of paper/parts.tex."""
    return 'missing', t


MAN = {'a_man': 'e', 'entered': ('d', 's')}
CASES = [  # what it is, the order, whether it is allowed, the types, the goal
    ('relative clause, no domain', 'a_man entered who_was_wearing_a_black_suit', True, {**MAN, 'who_was_wearing_a_black_suit': ('e', 'd')}, 's'),
    ('relative clause, a domain', 'a_man entered who_was_wearing_a_black_suit', False, {**MAN, 'who_was_wearing_a_black_suit': ('e', ('[]', 'd'))}, 's'),
    ('parenthetical, the verb lacks the PP', 'talked of_course about_politics', False, {'talked': ('p', 'v'), 'of_course': ('v', 't'), 'about_politics': 'p'}, 't'),
    ('parenthetical, the PP lacks the verb', 'talked of_course about_politics', True, {'talked': 'u', 'of_course': ('v', 't'), 'about_politics': ('u', 'v')}, 't'),
    ('parenthetical between two objects', 'sold Mary of_course a_pound_of_gold', False, {'sold': ('m', ('g', 'v')), 'Mary': 'm', 'of_course': ('v', 't'), 'a_pound_of_gold': 'g'}, 't'),
    ('parenthetical after the subject', 'his_father according_to_John is_the_richest', True, {'his_father': 'd', 'according_to_John': ('s', 't'), 'is_the_richest': ('d', 's')}, 't'),
    ('particle, taken before the object', 'wake your_friend up', False, {'wake': ('p', ('d', 'v')), 'your_friend': 'd', 'up': 'p'}, 'v'),
    ('particle, the verb is missing', 'wake your_friend up', True, {'wake': (missing('w'), 'w'), 'your_friend': (missing('v'), missing('w')), 'up': missing('v')}, 'w'),
    ('comparative', 'better movie than_I_expected', False, {'better': ('q', ('n', 'a')), 'movie': 'n', 'than_I_expected': 'q'}, 'a'),
]


def splits(domain=False):
    """The orders of Dem, A, N and the verb where the verb interrupts the noun phrase, and those of them that are allowed."""
    lexicon = {'Dem': ('a', ('[]', 'd') if domain else 'd'), 'A': ('n', 'a'), 'N': 'n', 'V': ('d', 'v')}
    split = {' '.join(o) for o in permutations(lexicon) if o[0] != 'V' and o[-1] != 'V'}
    return split, split & allowed(lexicon, 'v')


if __name__ == '__main__':
    for n in range(3, 8):
        after = {o for o in permutations(range(1, n + 1)) if after_finished(o)}
        print(n, 'words. Allowed if and only if every hole begins after a finished phrase:', after == without_213(n), '| orders by the most holes in one phrase:',
              dict(sorted(Counter(map(most, after)).items())))
    for name, order, good, lexicon, goal in CASES:
        print('allowed ' if order in allowed(lexicon, goal) else 'excluded', '|', name, '|', order.replace('_', ' '))
    print('Interrupted noun phrases:', len(splits()[0]), '| allowed:', *sorted(splits()[1]), sep='  ')
    print('If the noun phrase is a domain:', len(splits(True)[1]))
