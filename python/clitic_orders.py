"""The order of two clitics in Romance, Greek and Albanian varieties, against what objects.py derives.

A accusative, D dative, S reflexive se, V verb, X something between or around them: a negation, an adverb, an auxiliary, or the Albanian plural ending -ni.
Every order is taken from the literature. The coding has not been checked by anyone else. coding.py lists it with the examples.
  MP    Manzini and Pescarini (2022), The clitic string as a Pair Merge sequence (accepted manuscript)
  SM    Savoia and Manzini (2015), L'ordre des clitiques objets dans les variétés corses
  BS    Baldi and Savoia (2020), Clitics in imperatives
  SB    Savoia and Baldi (2024), QuLASIt 24
  O     Ordóñez (2002), Some clitic combinations in the syntax of Romance, with the sources cited there

Assumptions: within a variety, a verb wants its two pronouns in one order. The verb may wait, as in romance.py. A pronoun is
  clitic    never lifted            or   weak    lifted over the verb by an inference.
Then the grammar derives one order before the verb, and both after it: V waits for clitics, which keep their order, and weak pronouns are reversed.
The four Corsican varieties that this does not derive are derived in corsican.py, where lu is lifted in the lexicon.
The three with me se are derived in me_se.py, where se is no argument.
It allows, but does not explain, which adverbs a Borgomanero clitic follows (mija, già, piö) and which it precedes, and that the verb there must land last.

python3 clitic_orders.py"""
from functools import cache
from itertools import product

import objects

DATA = [                                                       # variety, pronouns, {order: where}, own form in the reversed order (None: not reported)
    ('Italian', 'DA', {'D A V': 'MP 37a', 'V D A': 'MP 37b'}, None),
    ('French, first person', 'DA', {'D A V': 'MP 40a', 'V A D': 'MP 40b', 'V D A': 'MP 40c'}, 'moi, not me'),
    ('Greek', 'DA', {'D A V': 'O 16', 'V D A': 'O 17a', 'V A D': 'O 17b'}, 'none: no difference in register, phonology or accent'),
    ('Occitan (Teulat)', 'DA', {'A D V': 'O 44', 'V D A': 'O 45a', 'V A D': 'O 45b'}, None),
    ('Lo Cheso', 'DA', {'A D V': 'O 48', 'V A D': 'O 49'}, None),
    ('Mallorcan', 'DA', {'A D V': 'O 51a', 'V A D': 'O 50'}, None),
    ('Auvergne (Ambert)', 'DA', {'A D V': 'SM p. 372', 'V D A': 'SM p. 372'}, None),
    ('Trecate', 'DA', {'V D A': 'SB 3b', 'V X D A': 'SB 5a', 'V D A X': "SB 5a'"}, None),
    ('Galliate', 'DA', {'V D A': 'SB 4b'}, None),
    ('Gjirokastër', 'DA', {'D A V': "BS 3g'", 'V D A': 'BS 3c', 'V D A X': 'BS 3d'}, None),
    ('Firmo', 'DA', {'D A V': "BS 4g'", 'V D A': 'BS 4c', 'V D X A': "BS 4d'", 'V X D A': 'BS 4d'}, None),
    ('San Costantino', 'DA', {'D A V': 'BS 8', 'V D A': 'BS 5c', 'V D X A': "BS 5c'", 'V X D A': "BS 5d'"}, None),
    ('Greci', 'DA', {'V D X A': 'BS 6c'}, None),
    ('Shkodër', 'DA', {'D A V': "BS 7c'", 'V D A': 'BS 7c', 'V X D A': 'BS 7d', 'V D A X': 'BS 7d'}, None),
    ('Franco-Provençal', 'DA', {'D X V A': 'O 28'}, None),
    ('Cairese', 'DA', {'D X A V': 'O 35'}, None),
    ('Macà', 'DA', {'A D V': 'SM 1c, 4b', 'V D A': 'SM 3b'}, 'lu, not u'),
    ("Munacia d'Auddè", 'DA', {'A D V': 'SM 1c, 4b', 'V D A': 'SM 3b', 'V A D': 'SM 3b'}, 'lu, not u'),
    ('Olivetta S. Michele', 'DA', {'A D V': "SM 1'c", 'V A D': 'SM 3b', 'V D A': 'SM 3b'}, 'ɾu, not u'),
    ('S. Niculau', 'DA', {'A D V': 'SM 1c', 'V D A': 'SM 3b', 'D A V': 'SM 4b, under negation'}, 'lu, not u'),
    ('Zonza', 'DA', {'A D V': 'SM 1c', 'V D A': 'SM 3b', 'D A V': 'SM 4b, under negation'}, 'lu, not u'),
    ('Quenza', 'DA', {'A D V': 'SM 1c', 'V D A': 'SM 3b', 'D A V': 'SM 4b, under negation'}, 'lu, not u'),
    ('Sartè', 'DA', {'A D V': 'SM 1c', 'V D A': 'SM 3b', 'D X A V': 'SM 4b, under negation'}, 'lu, not u'),
    ('Valencian', 'DS', {'D S V': 'O 39', 'V S D': 'O 40'}, None),
    ('Murcian Spanish', 'DS', {'S D V': 'O 18a', 'D S V': 'O 18b', 'V S D': 'O 19a'}, None),
    ('Judeo-Spanish', 'DS', {'S D V': 'O 20a', 'D S V': 'O 20b', 'V S D': 'O 21a'}, None),
    ('Ebro Catalan', 'DS', {'S D V': 'O 22a', 'D S V': 'O 22a', 'V S D': 'O 23a'}, None),
]
# One clitic (O) and an adverb (X) in Borgomanero: Tortora (2002), examples 3-14. The first set is good, the second bad.
BORGOMANERO = ({'V O': '3b', 'V X O': '5b, 6b, 7b: mija, già, piö', 'V O X': '11a, 12a, 14a: nsé, mal, sempri'}, {'O V': '3c'})
INTERPOLATION = {'O X V': 'MP 29: Portuguese, Cosentino, Triestino'}


@cache
def derived(first, last, size, clitics):
    """{order} for a verb that wants its pronouns in the order first, last. clitics: neither pronoun is lifted. Otherwise each may be."""
    kinds = [('never', 'never')] if clitics else product(('never', 'inference'), repeat=2)
    name = {'V': 'V', 'O1': first, 'O2': last, 'X1': 'X'}
    return {' '.join(name[w] for w in o) for k in kinds for waits in (False, True) for o in objects.orders(k, int(size), waits)}


def missing(pronouns, orders, clitics):
    """The fewest orders that are not derived, with the best order of arguments."""
    return min(([o for o in orders if o not in derived(*frame, 'X' in o, clitics)] for frame in (pronouns, pronouns[::-1])), key=len)


def single(order):
    name = {'V': 'V', 'O1': 'O', 'X1': 'X'}
    return {w for w in (False, True) if order in {' '.join(name[x] for x in o) for o in objects.orders(('never',), int('X' in order), w)}}


def results():
    """{variety: 'clitics' (no lifting needed), 'weak' (a lifted pronoun needed), or the orders that are not derived}"""
    out = {}
    for name, pronouns, orders, _ in DATA:
        out[name] = 'clitics' if not missing(pronouns, orders, True) else missing(pronouns, orders, False) or 'weak'
    return out


if __name__ == '__main__':
    for frame in ('DA', 'AD'):
        print(f'The verb wants {frame[0]}, then {frame[1]}: clitics', sorted(derived(*frame, 0, True)), '| clitic or weak', sorted(derived(*frame, 0, False)))
    done = results()
    for title, test in (('Clitics that are never lifted are enough', lambda r: r == 'clitics'), ('One pronoun or both must be weak', lambda r: r == 'weak'),
                        ('Not derived', lambda r: isinstance(r, list))):
        print(f'\n{title}: {sum(map(test, done.values()))} of {len(DATA)}')
        for name, _, orders, form in DATA:
            if test(done[name]):
                print(f'  {name:22}', '(one order only, so no test)' if len(orders) == 1 else '', ', '.join(f'{o} ({w})' for o, w in orders.items()), f'| own form: {form}' if form else '',
                      f'| not derived with the others: {done[name]}' if isinstance(done[name], list) else '')
    tested = [name for name, _, orders, _ in DATA if len(orders) > 1]
    print(f'\nWith more than one order: {len(tested)} varieties, derived: {sum(not isinstance(done[name], list) for name in tested)}')
    print('\nOne clitic, never lifted: must the verb wait?')
    for o, w in {**BORGOMANERO[0], **BORGOMANERO[1], **INTERPOLATION}.items():
        print(f'  {o:6} {w}:', {(): 'not derived', (False,): 'it must not', (True,): 'it must', (False, True): 'either'}[tuple(sorted(single(o)))])
