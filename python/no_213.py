"""Research for the second paper: tests of what is proved in ARROWS.md, finding 46. The grammars are those of who_lacks.py, with all three kinds of phrase.

python3 no_213.py"""
from itertools import permutations, product

import at_once
import holmberg_at_once as h
import who_lacks


def waiting_word(n):
    """All grammars with n words in which one word can wait. Every 2-1-3 has to have this word as its 2."""
    for kinds in product(who_lacks.KINDS, repeat=n - 1):
        for w in range(1, n):
            yield kinds, w, h.orders(who_lacks.grammar(kinds), 'c', (w,), False)


def clauses(kind, adverbs, waiting):
    """A verb, its object and some adverbs."""
    verb, thing = who_lacks.grammar((kind,), 'l0').values()
    levels = {f'X{i}': (f'l{i}', f'l{i + 1}') for i in range(adverbs)}
    return h.orders({'V': verb, 'O': thing, **levels}, f'l{adverbs}', waiting, False), levels


if __name__ == '__main__':
    for n in (3, 4):
        found = [(got <= at_once.only_first(n, w), got == at_once.only_first(n, w), set(kinds) == {'complete'}) for kinds, w, got in waiting_word(n)]
        print(n, 'words, one can wait:', len(found), 'cases. It is the 2 of every 2-1-3:', all(f[0] for f in found), '| all such orders, if everything is complete:', all(f[1] for f in found if f[2]))
    for kind, waiting in product(who_lacks.KINDS, ((), ('V',))):
        print(f'object {kind}, verb can wait {bool(waiting)}: orders with the object, an adverb and the verb:', *(f'{len(h.before_adverb(*clauses(kind, k, waiting)))} of {len(clauses(kind, k, waiting)[0])},' for k in (1, 2, 3)))
