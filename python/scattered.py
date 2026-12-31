"""What would have to change for the splits in finding 116 that the axioms exclude, as in Czech 'many has Mary chairs', and what else this lets in. See ARROWS.md, finding 117.

SCATTERED  ('~', A) is a scattered domain. It gives an A, like ('[]', A), but it need not be self-connected. Its words have a time of their own:
AXIOM 7'   if something in a domain has been heard, lacks something, and has not been taken itself, the next word OF THAT DOMAIN is part of what it lacks
           (the domain is the smallest one with both in it. Without any domain, it is the whole.) If all domains are unbroken, this is axiom 7.

ORDERS     one noun phrase, Dem > A > N, with a verb and an adverb. What is unbroken, no domain, and scattered
SLAVIC     Boskovic's examples (2014, More on the edge of the edge), with types. The numbers are his
COSTS      what else is derived if noun phrases, phrases inside them, or clauses are scattered
VARIATION  27 grammars. The three ways in which a word and its phrase can go together (paper/parts.tex, section 4.2), for Dem and for A, and the three kinds of noun phrases.
           See ARROWS.md, finding 118

python3 scattered.py"""
from functools import lru_cache
from itertools import combinations, permutations, product

from at_once import functor
from parts_and_time import self_connected

KINDS = {'unbroken': lambda t: ('[]', t), 'none': lambda t: t, 'scattered': lambda t: ('~', t)}
S = KINDS['scattered']


def is_functor(t):
    return functor(t) and t[0] != '~'


def structures(words, goal):
    """As in parts_and_time.py, but with scattered domains as well. Each is a list of (f, a, stuck), and a list of the scattered domains.
    The unbroken ones need not be remembered: where they matter, the next word is in them anyway."""
    @lru_cache(None)
    def make(s):
        out = [(words[min(s)], (), ())] if len(s) == 1 else []
        for k in range(1, len(s)):
            for f in map(frozenset, combinations(sorted(s), k)):
                if functors := [x for x in make(f) if is_functor(x[0])]:
                    out += [(t[1], ((f, s - f, is_functor(u)), *x, *y), (*d, *e)) for t, x, d in functors for u, y, e in make(s - f) if u == t[0]]
        for t, x, d in out:                                                             # out grows: what a domain gives can be a domain
            if t[0] == '[]' and self_connected(s):
                out.append((t[1], x, d))
            if t[0] == '~':
                out.append((t[1], x, (*d, s)))
        return out
    return [(x, d) for t, x, d in make(frozenset(range(len(words)))) if t == goal]


def next_of_domain(structure, n, free=False):
    """Axiom 7'. free: it says nothing about what is inside a scattered domain."""
    taken, domains = structure
    for f, a, stuck in taken:
        domain = min((d for d in domains if f | a <= d), key=len, default=frozenset(range(n)))
        if free and any(f | a <= d for d in domains):
            continue
        for now in range(n - 1):
            if now + 1 in domain and (max(f) <= now < max(a) and now + 1 not in a or stuck and max(a) <= now < max(f)):
                return False
    return True


def readings(lexicon, order, goal='s', free=False):
    """In how many ways the order is derived. A word has a type, or a list of types."""
    words = order.split()
    types = [lexicon[w] if isinstance(lexicon[w], list) else [lexicon[w]] for w in words]
    return sum(next_of_domain(x, len(words), free) for t in product(*types) for x in structures(t, goal))


def orders(lexicon, goal='s', free=False):
    return {' '.join(o) for o in permutations(lexicon) if readings(lexicon, ' '.join(o), goal, free)}


def split(order, phrase):
    places = [i for i, w in enumerate(order.split()) if w in phrase]
    return max(places) - min(places) >= len(phrase)


PHRASE = ('Dem', 'A', 'N')


def clause(kind):
    return {'Adv': ('v', 's'), 'V': ('d', 'v'), 'Dem': ('a', KINDS[kind]('d')), 'A': ('n', 'a'), 'N': 'n'}


def like_verbs():
    """Another way of deriving Dem V A N: the words of the noun phrase can lack a phrase in which they are missing, as the verbs in section 5 of paper/parts.tex."""
    y = lambda t: ('missing', t)
    return {'V': [('d', 's'), (y('d'), y('s'))], 'Dem': [('a', 'd'), (y('s'), 's'), (y('a'), y('d'))], 'A': [('n', 'a'), (y('s'), 's'), ('n', y('d'))], 'N': ['n', y('a')]}


def last_word_counts():
    """The orders where the noun phrase has an order that it can have by itself, and the clause has an order that it can have with a word in the place of the last word of
    the noun phrase. Where the other words of the noun phrase are makes no difference."""
    lexicon = clause('scattered')
    alone = orders({w: lexicon[w] for w in PHRASE}, 'd')
    whole = orders({'Adv': ('v', 's'), 'V': ('d', 'v'), 'O': 'd'})
    out = set()
    for o in permutations(lexicon):
        inside = [w for w in o if w in PHRASE]
        if ' '.join(inside) in alone and ' '.join('O' if w == inside[-1] else w for w in o if w not in inside[:-1]) in whole:
            out.add(' '.join(o))
    return out


M, TOP = ('n', 'n'), ('n', S('d'))                                                      # an adjective, and one that completes the noun phrase
FREE, V = [M, TOP], {'V': ('d', 's'), 'N': 'n'}                                         # FREE: can be higher or lower than another one
TWO = {**V, 'high': ('m', S('d')), 'low': ('n', 'm')}
SLAVIC = [  # Boskovic's number, his judgment, the order, the types
    ('20', '*', 'A V Dem N', {**V, 'Dem': TOP, 'A': M}),
    ('21', '', 'Dem V A N', {**V, 'Dem': TOP, 'A': M}),
    ('22a', '', 'A V Poss N', {**V, 'Poss': FREE, 'A': FREE}),
    ('22b', '', 'Poss V A N', {**V, 'Poss': FREE, 'A': FREE}),
    ('27a', '*', 'low V high N', TWO),
    ('27b', '?', 'high V low N', TWO),
    ('29', '*', 'Adv V high low N', {**V, 'high': TOP, 'low': M, 'Adv': (M, M)}),
    ('30', '??', 'Adv V high low N', {**V, 'high': TOP, 'low': M, 'Adv': (TOP, TOP)}),
    ('18', '*', 'PP V Dem A N', {**V, 'Dem': TOP, 'A': M, 'PP': (M, M)}),               # the PP takes the adjective
    ('19', '?', 'PP V A Poss N', {**V, 'A': TOP, 'Poss': M, 'PP': (TOP, TOP)}),
    ('33a', '', 'A V N PP', {**V, 'A': FREE, 'PP': FREE}),
    ('33b', '', 'PP V A N', {**V, 'A': FREE, 'PP': FREE}),
    ('35a', '', 'Dem V N PP', {**V, 'Dem': TOP, 'PP': M}),
    ('35b', '*', 'PP V Dem N', {**V, 'Dem': TOP, 'PP': M}),
    ('63', '', 'Dem A V N', {**V, 'Dem': TOP, 'A': M}),
    ('68b', '*', 'A Dem V N', {**V, 'Dem': TOP, 'A': M}),
    ('79', '', 'P Dem A V N', {'V': ('p', 's'), 'P': ('d', S('p')), 'Dem': ('n', 'd'), 'A': M, 'N': 'n'}),
    ('38', '*', 'dative V Dem A N', {**V, 'Dem': TOP, 'A': ('e', M), 'dative': 'e'}),   # the adjective lacks the dative
    ('64', '*', 'Dem Ivan A V N', {**V, 'V': ('d', ('e', 's')), 'Dem': TOP, 'A': M, 'Ivan': 'e'}),
]
OTHERS = [  # from Fery and Fanselow (2020: 62), and Vergil in Haug (2017). Where the verb precedes the subject and the object, it takes the subject first, as in any such order
    ('Czech, many has Mary chairs', 'Q V S N', {'Q': TOP, 'N': 'n', 'V': ('e', ('d', 's')), 'S': 'e'}),
    ('Ukrainian, in which he will.go town', 'P Q S V N', {'P': ('d', S('p')), 'Q': ('n', 'd'), 'N': 'n', 'V': ('p', ('e', 's')), 'S': 'e'}),
    ('German, how.many has Mary fascinating books read', 'Q Aux S A N V', {'Q': TOP, 'A': M, 'N': 'n', 'Aux': ('e', ('w', 's')), 'V': ('d', 'w'), 'S': 'e'}),
    ('Latin, golden purple bound clasp cloak', 'A1 A2 V N1 N2', {'A1': TOP, 'N1': 'n', 'A2': ('m', S('e')), 'N2': 'm', 'V': ('d', ('e', 's'))}),
]


def pairs(k, kind):
    """k adjectives, then k nouns, then a verb. In how many ways the adjectives and the nouns can belong together, if they all have the same types."""
    verb = 's'
    for _ in range(k):
        verb = ('d', verb)
    order = ' '.join(['A'] * k + ['N'] * k + ['V'])
    found = {frozenset((f, a) for f, a, _ in x[0] if len(f) == len(a) == 1 and max(a) < 2 * k and max(f) < k)
             for x in structures(tuple({'A': ('n', KINDS[kind]('d')), 'N': 'n', 'V': verb}[w] for w in order.split()), 's') if next_of_domain(x, 2 * k + 1)}
    return len(found)


def inside(kind):
    """A hierarchy where every phrase is a domain of this kind."""
    k = KINDS[kind]
    return orders({'Dem': ('m', k('d')), 'Num': ('a', k('m')), 'A': ('n', k('a')), 'N': 'n'}, 'd')


def embedded(kind):
    return orders({'John': 'e', 'thinks': ('c', ('e', 's')), 'that': ('t', KINDS[kind]('c')), 'Mary': 'f', 'left': ('f', 't')})


def half_an_object(kind):
    """Norwegian har ikke sett A N, where the object lacks something, so that the verb precedes it."""
    return orders({'har': ('w', 's'), 'ikke': ('v', 'w'), 'sett': (('x', 'o'), 'v'), 'A': ('n', KINDS[kind](('x', 'o'))), 'N': 'n'})


def two_phrases(kind):
    """A verb and two noun phrases. All orders, and those where the noun phrases cross: A1 A2 N1 N2 and the like."""
    k = KINDS[kind]
    out = orders({'V': ('e', ('d', 's')), 'A1': ('n', k('d')), 'N1': 'n', 'A2': ('m', k('e')), 'N2': 'm'})
    return out, {o for o in out if ''.join(w[1] for w in o.split() if w != 'V') in ('1212', '2121')}


def triples(kind, most=2):
    """a* b* c* e* z, where a lacks b and c, and e takes what they make. And x* y* e* z, where x and y are complete words that e takes. Which of these strings are derived."""
    first = {'a': ('b', ('c', KINDS[kind]('m'))), 'b': 'b', 'c': 'c', 'e': ('m', ('s', 's')), 'z': 's'}
    second = {'x': 'x', 'y': 'y', 'e': ('x', ('y', ('s', 's'))), 'z': 's'}
    return [{k for k in product(range(most + 1), repeat=len(lexicon) - 1) if readings(lexicon, ' '.join(w for w, i in zip(lexicon, (*k, 1)) for _ in range(i)))}
            for lexicon in (first, second)]


CHOICES = ('complete', 'word first', 'phrase first')


def grammar(choices, kind):
    """For each word but the noun, how it goes together with the phrase below it, as in the table in section 4.2 of the paper. kind: what the word at the top completes."""
    lexicon, gives = {}, KINDS[kind]('d')
    for word, choice in zip(PHRASE, choices):
        a, x = f'a_{word}', f'x_{word}'
        lexicon[word] = ((x, a) if choice == 'word first' else a, gives)
        gives = {'complete': a, 'word first': (x, a), 'phrase first': ((a, gives), gives)}[choice]
    return {**lexicon, 'N': gives}


def variation():
    """For each pair of choices, the orders of the noun phrase by itself, and for each kind, the orders with a verb that takes it."""
    return {c: (orders(grammar(c, 'none'), 'd'), {k: orders({**grammar(c, k), 'V': ('d', 's')}) for k in KINDS}) for c in product(CHOICES, repeat=2)}


def without(order, word='V'):
    return ' '.join(w for w in order.split() if w != word)


if __name__ == '__main__':
    for kind in KINDS:
        o = orders(clause(kind))
        alone = {' '.join(w for w in x.split() if w in PHRASE) for x in o}
        print(f'{kind:9} | orders of Adv V Dem A N: {len(o)} | interrupted: {sum(split(x, PHRASE) for x in o)} | orders of the noun phrase: {len(alone)}, A Dem N: {"A Dem N" in alone}')
    print('Only the last word of a scattered noun phrase counts for the clause:', last_word_counts() == orders(clause('scattered')))
    print('If axiom 7 says nothing about scattered noun phrases:', len(orders({w: clause('scattered')[w] for w in PHRASE}, 'd', True)), 'orders of Dem A N')
    print('With the types of verbs that precede their phrase:', *sorted(o for o in orders(like_verbs()) if split(o, PHRASE)), sep='  ')
    print('\nBoskovic (2014)')
    for number, judgment, order, lexicon in SLAVIC:
        good = bool(readings(lexicon, order))
        print(f"  ({number}) {judgment + order:22} {'derived' if good else 'excluded':9} {'' if good == (judgment != '*') else 'WRONG'}")
    print('Others:', *(f'{name}: {bool(readings(lexicon, order))}' for name, order, lexicon in OTHERS), sep='\n  ')
    print('\nEvery phrase of Dem Num A N a domain:', {kind: len(inside(kind)) for kind in KINDS}, 'orders')
    print('A A N N V and A A A N N N V, what belongs together:', {kind: (pairs(2, kind), pairs(3, kind)) for kind in KINDS})
    print('Two noun phrases, and those that cross:', {kind: tuple(map(len, two_phrases(kind))) for kind in KINDS})
    print('that John thinks Mary left:', {kind: 'that John thinks Mary left' in embedded(kind) for kind in KINDS})
    print('har A ikke sett N:', {kind: 'har A ikke sett N' in half_an_object(kind) for kind in KINDS if kind != 'none'})
    print('\nDem and its phrase, A and N: orders of the noun phrase | interrupted, if it is no domain | interrupted, if it is scattered')
    for choices, (alone, whole) in variation().items():
        print(f"  {', '.join(choices):27}", ', '.join(sorted(alone)), *(', '.join(sorted(o for o in x if split(o, PHRASE))) or '-' for x in (whole['none'], whole['scattered'])), sep=' | ')
    for kind in KINDS:
        print(f'{kind:9} | a* b* c* e* z:', *sorted(triples(kind)[0]), '| x* y* e* z:', *sorted(triples(kind)[1]))
