"""Corsican clitics: is l- a lifter? The accusative is u, or lu with the definite base l- of the article (Savoia and Manzini 2015).

  u    a plain e, only an argument
  lu   lifted in the lexicon, as a determiner makes a noun phrase: it wants a verb that wants an e. As a clitic it stands before what it takes
Within a variety a verb wants its two pronouns in one order, in every context. It waits in imperatives and infinitives, and lands first.
If the accusative is wanted last, as in Corsican, u is always first (u mi), but lu can also be added before the dative is (mi lu).
If it is wanted first, as in the south of Italy, lu changes nothing (m u, m lu).

Two other accounts of lu are compared:
  weak   lu is lifted over the verb by an inference, like Norwegian 'n (clitic_orders.py)
  mood   lu is a plain e, but imperatives, infinitives and negated verbs want their pronouns in the opposite order (in Corsican only)
Sartè and Macà have unn u after negation. Savoia and Manzini (p. 391) derive the second n in Sartè from l-, and Macà is coded in the same way here.
Quenza has the reversed order in un ɖi l ani, with l before a vowel. It is coded as lu, but u is elided to l as well (l ani), so the form does not show which it is.

The analysis was made with these data known. It does not say why lu is only found in these contexts, why it is no stressed word although its type is that
of a noun phrase, or which of its two orders a variety uses.

python3 corsican.py"""
from itertools import product

import objects
from simple import tails, wants

# variety, wanted last, context, accusative (u, lu, or nn for unn u), order, example in Savoia and Manzini
DATA = [(v, last, *r.split(' ', 2), where) for v, last, rows in (
    ('S. Niculau', 'A', {'decl u A D V': '1c', 'imp lu V D A': '3b', 'neg lu A D V': '4b', 'neg lu D A V': '4b'}),
    ('Zonza', 'A', {'decl u A D V': '1c', 'imp lu V D A': '3b', 'inf lu V D A': '3d', 'neg lu D A V': '4b'}),
    ('Quenza', 'A', {'decl u A D V': '1c', 'imp lu V D A': '3b', 'inf lu V D A': '3d', 'neg lu A D V': '3c, 4b', 'neg lu D A V': '4b'}),
    ('Macà', 'A', {'decl u A D V': '1c', 'imp lu V D A': '3b', 'inf lu V D A': '3d', 'neg nn A D V': '3c, 4b'}),
    ('Sartè', 'A', {'decl u A D V': '1c', 'imp lu V D A': '3b', 'inf lu V D A': '3d', 'neg nn A D V': '4b, 4c', 'neg nn D A V': '4b, 4c'}),
    ("Munacia d'Auddè", 'A', {'decl u A D V': '1c', 'imp lu V D A': '3b', 'imp lu V A D': '3b', 'imp u V A D': '3b', 'inf lu V D A': '3d', 'inf lu V A D': '3d',
                              'neg lu A D V': '4b'}),
    ('Olivetta S. Michele', 'A', {'decl u A D V': "1'c", 'imp u V A D': '3b', 'imp lu V D A': '3b', 'inf u A D V': '3d'}),
    ('Terranova Pollino', 'D', {'decl u D A V': '13d', 'imp lu V D A': '13d'}),
    ('Oriolo', 'D', {'decl u D A V': '13d', 'imp lu V D A': '13d'}),
    ('Modica', 'D', {'decl u D A V': '13d', 'imp lu V D A': '13d'})) for r, where in rows.items()]
FINITE = ('decl', 'neg')


def orders(last, lifted, waits):
    """The orders of a dative that is a plain e and an accusative that is lifted in the lexicon or not."""
    first = 'D' if last == 'A' else 'A'
    todo, out = [((first, (last, 'o')), () if waits else ('V',))], set()
    while todo:
        t, main = todo.pop()
        if t == 'o':
            out.add(' '.join(('V',) * waits + main))
            continue
        if t[0] == 'D' or t[0] == 'A' and not lifted:                                          # an argument: before what wants it
            todo.append((t[1], (t[0],) + main))
        if lifted:                                                                             # one word, before what it wants
            todo += [(wants(s, x[1]), ('A',) + main) for s, x in tails(t) if isinstance(x, tuple) and x[0] == 'A']
    return out


def weak(last, lifted, waits):
    kinds = {'A': 'inference' if lifted else 'never', 'D': 'never'}
    name = {'V': 'V', 'O1': 'D' if last == 'A' else 'A', 'O2': last}
    both = [(kinds[name['O1']], kinds[last])] + [('inference', 'inference')] * lifted          # with lu, the dative may be weak too
    return {' '.join(name[w] for w in o) for k in both for o in objects.orders(k, 0, waits)}


def mood(last, context):
    return orders(last if context == 'decl' else 'D', False, context not in FINITE)


def predicted(account, last, context, form, order):
    lifted, landed = form != 'u', context not in FINITE and order[0] == 'V'
    return order in (orders(last, lifted, landed) if account == 'lexicon' else weak(last, lifted, landed) if account == 'weak' else mood(last, context))


def failures(account):
    return [r for r in DATA if not predicted(account, *r[1:5])]


if __name__ == '__main__':
    for last, waits in product('AD', (False, True)):
        print(f"{'Corsican' if last == 'A' else 'southern'}, verb {'waits' if waits else 'does not wait'}: u {sorted(orders(last, False, waits))}, lu {sorted(orders(last, True, waits))}")
    base = {'A': ('A D V', 'V A D'), 'D': ('D A V', 'V D A')}
    turned = [r for r in DATA if r[4] not in base[r[1]]]
    print(f'\n{len(DATA)} patterns. The order is reversed in {len(turned)}. Accusative form there:', {f: sum(r[3] == f for r in turned) for f in ('u', 'lu', 'nn')})
    for account in ('lexicon', 'weak', 'mood'):
        bad = failures(account)
        print(f'\nlu by {account}: {len(DATA) - len(bad)} of {len(DATA)}')
        for v, _, context, form, order, where in bad:
            print(f'  not derived: {v:20} {context:4} {form:2} {order} ({where})')
    print('\nDerived with lu, but not reported:')
    for v in dict.fromkeys(r[0] for r in DATA):
        rows = [r for r in DATA if r[0] == v]
        for context in ('imp', 'inf', 'neg'):
            here = {r[4] for r in rows if r[2] == context and r[3] != 'u'}
            extra = orders(rows[0][1], True, context not in FINITE) - here if here else set()
            if extra:
                print(f'  {v:20} {context} {sorted(extra)}')
