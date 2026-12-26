"""Research for the second paper: can the polarity of pronouns replace the mark on weak pronouns, and the verbs that wait in Romance? See ARROWS.md, finding 10.

Norwegian: a weak pronoun is an entity that the verb predicts, so nothing can come between them. Run with the judgements and incremental_norwegian.py.
Romance: a verb form can predict its accusative, its dative, both or neither. Within a variety, a verb wants its two pronouns in one order. Clitics are plain
entities. Compared with the varieties in clitic_orders.py.

python3 pronouns.py"""
from itertools import product

import clitic_orders
import incremental_norwegian as norwegian
import polarity

DATA = norwegian.D + norwegian.NEW + norwegian.PREDICTED


def predicted(words, on=norwegian.ALL):
    """The judgements with weak pronouns that are predicted. The verb looks for its next argument as soon as it comes, or as soon as it has got the one before,
    and the goal has to be met at once. So the word before a weak pronoun is the main verb, or another argument of it that comes after it."""
    words = list(words)
    auxiliary = any(w[0] == 'v' and w != 'v9' for w in words)                                 # then the subject is no argument of the main verb
    for i, w in enumerate(words):
        if w in ('Ow', 'Iw'):
            before = words[i - 1] if i else ''
            if before != 'v9' and not ('v9' in words[:i] and before[:1] in ('I', 'O', '' if auxiliary else 'S') and before):
                return False
    return norwegian.derives(words, on)


def clitics(first, last, x):
    """{order: which pronouns are predicted} for a verb that takes first, then last. x: with an adverb."""
    name = {'A': 'a', 'D': 'd', 'S': 's'}
    lexicon = {'V': (name[first], (name[last], 'l0')), first: name[first], last: name[last], **({'X': ('l0', 'l1')} if x else {})}
    out = {}
    for n in ('', name[first], name[last], name[first] + name[last]):
        for o in polarity.orders(lexicon, 'l1' if x else 'l0', negative='l' + n):
            out.setdefault(' '.join(o), n or 'none')
    return out


def missing(pronouns, orders):
    return min(([o for o in orders if o not in clitics(*f, 'X' in o)] for f in (pronouns, pronouns[::-1])), key=len)


if __name__ == '__main__':
    old = [n for n, g, w in DATA if norwegian.derives(w) != bool(g)]
    new = [(n, '*' * (not g) + ' '.join(w)) for n, g, w in DATA if predicted(w) != bool(g)]
    print(f'Norwegian, {len(DATA)} judgements. Wrong with the mark: {old}\n  with predicted pronouns: {len(new)}', new)
    print('  without the mark or prediction:', [n for n, g, w in DATA if norwegian.derives(w, norwegian.ALL - {"weak"}) != bool(g)])
    for f in ('AD', 'DA'):
        print(f'\nThe verb takes {f[0]}, then {f[1]}:', clitics(*f, False))
    paper, count = clitic_orders.results(), dict(both=0, paper=0, polarity=0, neither=0)
    for name, pronouns, orders, _ in clitic_orders.DATA:
        if len(orders) > 1:
            m, p = missing(pronouns, orders), not isinstance(paper[name], list)
            count['both' if p and not m else 'paper' if p else 'polarity' if not m else 'neither'] += 1
            print(f'  {name:22} {", ".join(orders):32}', 'derived' if not m else f'not derived: {m}', '' if p else '| nor in the first paper')
    print(count)
    print('One clitic, an adverb:', {o: next((n for n in ('', 'e') if tuple(o.split()) in polarity.orders({'V': ('e', 'l0'), 'O': 'e', 'X': ('l0', 'l1')}, 'l1', negative='l' + n)), None) for o in ('O V X', 'O X V', 'X O V', 'V O X', 'X V O', 'V X O')})
