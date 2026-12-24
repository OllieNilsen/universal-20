"""me se and se me: dative pronouns with inherent se in Spanish, Catalan, Judeo-Spanish and Italian (data in Ordóñez 2002, with the sources cited there).

Before the verb, some varieties have both me se and se me. After it, they only have se me. Three accounts of se:
  argument   se is a pronoun that the verb wants. Neither it nor the dative is lifted, or they are weak (clitic_orders.py)
  lifter     as an argument, but the outer pronoun can want the inner one, like Corsican lu (corsican.py)
  modifier   inherent se is no argument. It takes a verb phrase and gives one, o -o o, and stands before it. o is a level, so the verb phrase can be lifted to take se
A modifier can pass on the open argument of the verb, as adverbs do. Languages differ in whether se does (never, may, must), and for which persons.
Two conditions are used that are already in the grammar:
  landing    a waiting verb lands as soon as a modifier is added (typed_clauses.py, for adverbs)
  host       a clitic does not precede an infinitive that has landed, *lo vedere (romance.py)

No setting gives V me se. Heap (2008) does not test this: his paper has no examples after the verb, and he leaves out the points with enclitics.
He does show that person is not enough to say which datives se passes on in Spanish. See HEAP: te goes before se more easily than me, and nos and os rarely or
never do. So passing on is stated for each clitic, on the scale te > me > the others, and the scale is not derived.
If the speakers with only me se and te se are like Italian (must), they should have no enclitic combination at all, not even caerseme. Not tested.
The analysis was made with the data known, and three things are only stated: that a dative of the third person is not passed on in
Spanish, that it is in Italian and Valencian, and that Italian se must pass the dative on. Valencian is predicted to have se me before the verb too, which Ordóñez does not mention.

python3 me_se.py"""
from itertools import product

import corsican
import objects

# D dative, S se, V verb: (variety, person of the dative): (good, bad, examples in Ordóñez)
DATA = {
    ('Standard Spanish', '1/2'): ({'S D V', 'V S D'}, {'D S V', 'V D S'}, '18a, 19, table 2'),
    ('Standard Spanish', '3'): ({'S D V'}, {'D S V'}, '34'),
    ('Murcian Spanish', '1/2'): ({'S D V', 'D S V', 'V S D'}, {'V D S'}, '18, 19'),
    ('Murcian Spanish', '3'): ({'S D V'}, {'D S V'}, '34, table 2'),
    ('Judeo-Spanish', '1/2'): ({'S D V', 'D S V', 'V S D'}, {'V D S'}, '20, 21'),
    ('Ebro Catalan', '1/2'): ({'S D V', 'D S V', 'V S D'}, {'V D S'}, '22, 23'),
    ('Valencian', '1/2'): ({'D S V', 'V S D'}, set(), '41'),
    ('Valencian', '3'): ({'D S V', 'V S D'}, set(), '39, 40'),
    ('Italian', '1/2'): ({'D S V'}, {'S D V', 'V D S'}, '24, table 2'),
}


# Heap (2008), Morphosyntactic theory needs Iberian linguistic geography, Dialectologia 1, map 1: 234 points of the ALPI atlas, by the orders given with me and te
HEAP = {('se me', 'se te'): 7, ('se me', 'te se'): 47, ('me se', 'te se'): 175, ('both', 'both'): 5, ('me se', 'se te'): 0}
# Figure 2, the COSER interviews: (me se, all with me, te se, all with te) in four groups of provinces
COSER = [(1, 29, 1, 18), (7, 52, 7, 18), (9, 90, 11, 51), (3, 9, 4, 7)]


def modifier(passes, landing=True, host=True):
    """All orders if se never, may or must pass on the dative that the verb still wants."""
    out = set()
    for waits in (False, True):
        todo = [(True, False, () if waits else ('V',), waits)]                                 # dative wanted, se added, main part, verb still waiting
        while todo:
            wanted, se, main, waiting = todo.pop()
            if not wanted and se:
                out.add(' '.join(('V',) * waiting + main))
            if wanted and not (host and waits and not waiting):
                todo.append((False, se, ('D',) + main, waiting))
            if not se and passes != ('never' if wanted else 'must'):
                todo.append((wanted, True, ('V',) * (waiting and landing) + ('S',) + main, waiting and not landing))
    return out


def argument():
    """{description: orders}: both pronouns are arguments. After the verb, the verb waits or the pronouns are weak."""
    out = {}
    for first, last in ('DS', 'SD'):
        name = {'V': 'V', 'O1': first, 'O2': last}
        for after in ('waits', 'weak'):
            got = objects.orders(('never',) * 2, 0) | (objects.orders(('never',) * 2, 0, True) if after == 'waits' else objects.orders(('lexicon',) * 2, 0))
            words = {' '.join(name[w] for w in o) for o in got}
            out[f'{last} outside, {after}'] = {o for o in words if o[2] != 'V'}                # not split by the verb
    return out


def lifter():
    out = {}
    for outer, inner in ('DS', 'SD'):
        swap = str.maketrans({'A': outer, 'D': inner})
        out[f'{outer} lifted'] = {o.translate(swap) for waits in (False, True) for o in corsican.orders('A', True, waits)}
    return out


ACCOUNTS = dict(argument=argument(), lifter=lifter(), modifier={p: modifier(p) for p in ('never', 'may', 'must')})


def settings(account, key):
    """The settings that derive every good order and no bad one."""
    good, bad, _ = DATA[key]
    return [s for s, orders in ACCOUNTS[account].items() if good <= orders and not bad & orders]


if __name__ == '__main__':
    for account, versions in ACCOUNTS.items():
        for s, orders in versions.items():
            print(f'{account:9} {s:18} {sorted(orders)}')
    print('\nWithout landing, may:', sorted(modifier('may', landing=False)), '| without host, may:', sorted(modifier('may', host=False)))
    print('\nHeap, map 1:', HEAP, '| COSER, share of me se and te se:', [(round(a / b, 2), round(c / d, 2)) for a, b, c, d in COSER])
    for account in ACCOUNTS:
        print(f'\nse as {account}: {sum(bool(settings(account, k)) for k in DATA)} of {len(DATA)}')
        for key, (good, bad, where) in DATA.items():
            fit = settings(account, key)
            more = sorted(ACCOUNTS[account][fit[0]] - good) if len(fit) == 1 else []
            print(f"  {key[0]:17} {key[1]:3} {', '.join(sorted(good)):22} not {', '.join(sorted(bad)):12} ({where}):", ' or '.join(fit) or 'FAILS', f'(also derives {more})' if more else '')
