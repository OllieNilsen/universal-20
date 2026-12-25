"""Research for the second paper: orders reported for the same language in Cinque (2005), and the smallest grammar that has them. See ARROWS.md, finding 47.

python3 alternations.py"""
from itertools import product

from holmberg_at_once import orders
from who_lacks import KINDS, grammar

WORDS = {1: 'Dem', 2: 'Num', 3: 'A', 4: 'N'}
# Cinque (2005: 319-320, 323-324, notes 9-19 and 27-28), who has them from other sources
REPORTED = {
    'Kunama': '1432 4321', 'Polish, Russian': '1234 2341', 'Bangla, Syrian Arabic': '1234 1342', 'Icelandic': '1234 3412', 'Romanian': '1243 4123',
    'West Greenlandic': '4321 4312', 'Manam': '4321 4231', 'Gude': '3421 3412', 'Hualapai, Lahu': '1423 1432', 'Bai': '4123 3412',
    'Koiari': '4312 3412', 'Noni, Nkore-Kiga': '4123 4132'}


def smallest(pair, found={k: orders(grammar(k), 'c') for k in product(KINDS, repeat=3)}):
    """The orders of the smallest grammar that has these two."""
    both = {tuple(map(int, o)) for o in pair.split()}
    return min((g for g in found.values() if both <= g), key=len)


if __name__ == '__main__':
    show = lambda o: ' '.join(WORDS[int(w)] for w in o)
    for language, pair in REPORTED.items():
        print(f'{language}: {" / ".join(map(show, pair.split()))}. Smallest grammar: {len(smallest(pair))} orders')
