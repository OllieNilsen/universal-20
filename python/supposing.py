"""Research on A-bar dependencies: AK with one more rule, Suppose, and domains with a size. See ABAR.md.

Types:  'a'               an atom
        (A, C)            A -o C, a functor. Only used, never proved by supposing: there is no right rule for it
        ('~', x, h, C)    x ~> C, a C with a gap x of height h. Only proved, never used as a functor: there is no left rule for it
        ('#', k, A)       a finished domain of size k that gives an A
A gap is the triple ('gap', x, h) in the store. It is supplied to what asks for the atom x. In the lexicons below, such atoms are written with a star (o*), and no word gives them.

Suppose:  D ; W |- x ~> C        if  D, gap x ; W |- C, where x is an atom
Domain:   D, G ; W, W' |- B      if  G ; W |- #k A  and  D ; [A] W' |- B, where G has only gaps, all of a height greater than k

python3 supposing.py [seconds] [silent | cut | data]"""
import random
import sys
import time
from functools import lru_cache
from itertools import combinations, permutations

DOMAIN = '#'
GAP = '~'


def kind(t):
    return 'atom' if isinstance(t, str) else 'gap' if t[0] == 'gap' else 'gapped' if t[0] == GAP else 'domain' if t[0] == DOMAIN else 'functor'


def splits(store):
    for r in range(len(store) + 1):
        for c in combinations(range(len(store)), r):
            yield tuple(store[i] for i in c), tuple(store[i] for i in range(len(store)) if i not in c)


def order(store):
    return tuple(sorted(store, key=repr))


def prove(words, goal, everywhere=False):
    """Is the string a goal? With everywhere=True, a functor type can be proved by supposing as well (the ordinary right rule, for atoms)."""
    n = len(words)

    @lru_cache(None)
    def seq(store, i, j, B):
        """store ; words[i:j] |- B"""
        if i == j and len(store) == 1 and (store[0] == B or kind(store[0]) == 'gap' and store[0][1] == B):
            return True                                                                                              # End
        if kind(B) == 'gapped' and kind(B[1]) == 'atom' and seq(order(store + (('gap', B[1], B[2]),)), i, j, B[3]):
            return True                                                                                              # Suppose
        if everywhere and kind(B) == 'functor' and kind(B[0]) == 'atom' and seq(order(store + (B[0],)), i, j, B[1]):
            return True
        if i < j and use(store, words[i], i + 1, j, B):
            return True                                                                                              # Hear
        for d in domains:                                                                                            # Domain
            for inside, rest in splits(store):
                if all(kind(g) == 'gap' and g[2] > d[1] for g in inside):
                    for m in range(i + 1, j + 1):
                        if m == j and inside == store:                                                               # the whole string: what is left to do comes first, so that the search ends
                            if use(rest, d[2], m, j, B) and seq(inside, i, m, d):
                                return True
                        elif seq(inside, i, m, d) and use(rest, d[2], m, j, B):
                            return True
        return False

    @lru_cache(None)
    def use(store, A, i, j, B):
        """store ; [A] words[i:j] |- B"""
        if A == B and not store and i == j:
            return True                                                                                              # Fit
        if kind(A) in ('atom', 'domain') and seq(order(store + (A,)), i, j, B):
            return True                                                                                              # Keep
        if kind(A) == 'functor':                                                                                     # Ask
            return any(seq(first, i, m, A[0]) and use(rest, A[1], m, j, B) for first, rest in splits(store) for m in range(i, j + 1))
        return False

    domains, todo = set(), list(words) + [goal]
    while todo:
        t = todo.pop()
        if kind(t) == 'domain':
            domains.add(t)
            todo.append(t[2])
        elif kind(t) == 'gapped':
            todo.append(t[3])
        elif kind(t) == 'functor':
            todo += t
    return seq((), 0, n, goal)


def derives(sentence, lexicon, goal, **how):
    def pick(ws, done):
        return prove(done, goal, **how) if not ws else any(pick(ws[1:], done + (t,)) for t in lexicon[ws[0]])
    return pick(sentence.split(), ())


# --- 1. general results ---------------------------------------------------------------------------------------------

def random_type(depth, atoms='abc'):
    return random.choice(atoms) if depth == 0 or random.random() < .4 else (random_type(depth - 1, atoms), random_type(depth - 1, atoms))


def silent_word(seconds):
    """W |- x ~> C iff x, W |- C: a gap is a silent word directly after its filler. x is an atom that no word gives."""
    random.seed(1)
    end, n, yes = time.time() + seconds, 0, 0
    while time.time() < end:
        words = tuple(random_type(2, 'abx') for _ in range(random.randint(1, 4)))
        goal = random.choice('ab')
        got = prove(words, (GAP, 'x', 1, goal))
        assert got == prove(('x',) + words, goal), (words, goal)
        n, yes = n + 1, yes + got
    return n, yes


def cut(seconds):
    """If W |- A and G, A, G' |- B, then G, W, G' |- B, with gapped types and domains among the types."""
    random.seed(2)

    def rich(depth):
        r = random.random()
        if depth == 0 or r < .35:
            return random.choice('abx')
        if r < .5:
            return (GAP, 'x', random.randint(1, 2), random.choice('ab'))
        if r < .6:
            return (DOMAIN, random.randint(0, 2), random.choice('ab'))
        return (rich(depth - 1), rich(depth - 1))
    end, n, used, special = time.time() + seconds, 0, 0, 0
    while time.time() < end:
        a = rich(1)
        p = rich(1)
        w = random.choice([((p, a), p), (p, (p, a)), tuple(rich(2) for _ in range(random.randint(1, 3)))])
        left, right = tuple(rich(2) for _ in range(random.randint(0, 2))), tuple(rich(1) for _ in range(random.randint(0, 2)))
        b = random.choice('ab')
        if random.random() < .6:
            left = left[:1] + ((a, b),)
        n += 1
        if prove(left + (a,) + right, b) and prove(w, a):
            used += 1
            special += '~' in repr((left, a, right, w)) or '#' in repr((left, a, right, w))
            assert prove(left + w + right, b), (left, a, right, w, b)
    return n, used, special


def fronting(n):
    """1 > ... > n, complete phrases. The lowest word is in front, as a filler: the orders of the rest."""
    t = {i: (f'l{i + 1}', f'l{i}') for i in range(1, n)}
    filler = ((GAP, f'l{n}', 1, 'l1'), 'top')
    return [o for o in permutations(range(1, n)) if prove((filler,) + tuple(t[i] for i in o), 'top')]


def filler_first(n):
    """The same words with the filler anywhere: is it always first?"""
    t = {i: (f'l{i + 1}', f'l{i}') for i in range(1, n)}
    t[0] = ((GAP, f'l{n}', 1, 'l1'), 'top')
    good = [o for o in permutations(range(n)) if prove(tuple(t[i] for i in o), 'top')]
    return good and all(o[0] == 0 for o in good)


# --- 2. A and A-bar ---------------------------------------------------------------------------------------------------

IV = ('s', 't')
ENGLISH = {
    'mary': ['s', 'o'], 'john': ['s', 'o'], 'i': ['s'], 'you': ['s'], 'me': ['o'],
    'who': [((GAP, 's*', 2, 't'), 'q'), ((GAP, 'o*', 2, 't'), 'q')],
    'win': [IV, ('s*', 't')],
    'saw': [('o', IV), ('o*', IV), ('o', ('s*', 't'))],
    'please': [('o', 'inf'), ('o*', 'inf')],
    'seem': [(IV, IV), (IV, ('s*', 't')), ('cp', 't')],
    'easy': [((GAP, 'o*', 2, 'inf'), IV)],
    'think': [('cp', IV)], 'that': [('t', (DOMAIN, 1, 'cp'))],
    'because': [('t', (DOMAIN, 9, 'adj'))], 'left': [IV, ('adj', IV)],
}
ENGLISH_DATA = [                                                                           # simplified: no auxiliaries, no inversion, no endings
    ('mary seem win', 't', True), ('who seem win', 'q', True), ('who mary saw', 'q', True), ('who saw mary', 'q', True),
    ('who you think that mary saw', 'q', True), ('who you think that i think that mary saw', 'q', True),
    ('who mary saw john', 'q', False),                                                      # a filler without a gap
    ('mary you think that saw', 't', False),
    ('john seem that mary saw', 't', False),                                                # improper movement
    ('john easy please', 't', True),                                                        # one word turns a gap into a subject
    ('john seem easy please', 't', True),
    ('mary left because john saw me', 't', True), ('who mary left because john saw', 'q', False),   # a domain that lets no gap in
    ('mary saw who', 'q', False), ('you think that mary saw who', 'q', False),              # no filler after its gap
]


# --- 3. heights -------------------------------------------------------------------------------------------------------

def heights(top):
    """An operator of height h takes a clause of size k < h with a gap, and gives a clause of size h. A clause of size k is embedded as a domain of size k.
    Local: can operator h precede operator k in one clause?  Long: can h leave a clause that has k in front?"""
    clause = lambda k: f't{k}'
    ops = {h: [((GAP, f'x{h}*', h, clause(k)), clause(h)) for k in range(h)] for h in range(1, top + 1)}
    local, long = set(), set()
    for h in ops:
        for k in ops:
            verb = (f'x{h}*', (f'x{k}*', 't0'))
            if any(prove((a, b, verb), clause(h)) for a in ops[h] for b in ops[k]):
                local.add((h, k))
            comp = (clause(k), (DOMAIN, k, 'cp'))
            if any(prove((a, ('cp', 't0'), comp, b, verb), clause(h)) for a in ops[h] for b in ops[k]):
                long.add((h, k))
    return local, long


# --- 4. Norwegian -----------------------------------------------------------------------------------------------------
# No phrase in the clause is complete, as in the empirical paper: O, Q and P lack something. A fronted object is supposed (o*). A fronted participle is a functor, so it
# cannot be supposed as such. The auxiliary passes on that a participle is lacking (part*, an atom that no word gives), and asks for the object of the participle.
# With PART instead of part*, a spoken participle could supply it, and *har jeg 'a ikke sett would be derived (NAIVE).
O, P, Q, T = ('x', 'o'), ('x', 'p'), ('x', 'q'), ('x', 't')
PART = (O, P)
w, u = 'w', 'u'
NORWEGIAN = {
    'jeg': ['s'],
    "'a": [O], 'marit': [O, (u, P), ((GAP, 'o*', 3, T), 'main')],
    'ikke': [(w, Q), ((u, P), (u, Q)), (P, Q)],
    'så': [('s', (O, ((w, Q), T))), ('s', ((u, Q), T)), ('s', ('o*', ((w, Q), T)))],
    'har': [('s', (Q, T)), ('s', (O, ((w, Q), ('part*', T))))],
    'sett': [PART, ('o*', P), (('part*', T), 'main')],
}
NAIVE = dict(NORWEGIAN, har=[('s', (Q, T)), ('s', (O, ((w, Q), (PART, T))))], sett=[PART, ('o*', P), ((PART, T), 'main')])
NORWEGIAN_DATA = [
    ("så jeg 'a ikke", T, True), ("så jeg ikke 'a", T, False), ('så jeg ikke marit', T, True), ("har jeg ikke sett 'a", T, True), ("har jeg 'a ikke sett", T, False),
    ('marit så jeg ikke', 'main', True), ('marit har jeg ikke sett', 'main', True), ("marit har jeg ikke sett 'a", 'main', False), ("'a har jeg ikke sett", 'main', False),
    ("sett har jeg 'a ikke", 'main', True), ("sett har jeg ikke 'a", 'main', False), ('sett har jeg marit ikke', 'main', None),
]


# --- 5. two ways to leave something behind ------------------------------------------------------------------------------
# which: supposes a gap (o*).  how: asks for a clause that lacks a manner (m*), and each word in between has to pass this on.  Sizes: that 1, whether 2, because 9
M = 'm*'
CINQUE = {
    'which': [((GAP, 'o*', 3, 't'), 'q')], 'how': [((M, 't'), 'q')],
    'topic': [((GAP, 'o*', 3, 't'), 'top')],                                                # clitic left dislocation: the same gap, but a clitic takes it
    'john': ['s'], 'you': ['s'], 'it': ['o'],
    'fix': [('o', IV), ('o*', IV), ('o', ('s', (M, 't')))],
    'clitic': [('o*', (('o', IV), IV))], 'fix-fin': [('o', IV)],
    'think': [('cp', IV), ((M, 'cp'), ('s', (M, 't')))], 'wonder': [('wh', IV)],
    'that': [('t', (DOMAIN, 1, 'cp')), ((M, 't'), (DOMAIN, 1, (M, 'cp')))],
    'whether': [('t', (DOMAIN, 2, 'wh'))], 'because': [('t', (DOMAIN, 9, (IV, IV)))], 'left': [IV, ((IV, IV), IV)],
}
CINQUE_DATA = [
    ('which john fix', 'q', True), ('how john fix it', 'q', True),
    ('which you think that john fix', 'q', True), ('how you think that john fix it', 'q', True),
    ('which you wonder whether john fix', 'q', True), ('how you wonder whether john fix it', 'q', False),       # weak island
    ('which you left because john fix', 'q', False), ('how you left because john fix it', 'q', False),          # strong island
    ('topic you think that john clitic fix-fin', 'top', True), ('topic you wonder whether john clitic fix-fin', 'top', True),
    ('topic you left because john clitic fix-fin', 'top', False), ('topic you think that john fix it', 'top', False),
]
# Clitic climbing, from the empirical paper: what is lacking has to be passed on by a word. The ordinary right rule lets it out of everything
F, INF = 'f', 'inf'
CLIMBING = {'lo': [(('e', F), F)], 'voglio': [(INF, F), (('e', INF), ('e', F))], 'veut': [(INF, F)], 'non': [(INF, INF)], 'vedere': [('e', INF)]}
CLIMBING_DATA = [('lo voglio vedere', F, True), ('lo voglio non vedere', F, False), ('lo veut vedere', F, False)]

# Abels (2007), schematic. (35b) [t zu geben] weiss ich nicht was Fritz abgelehnt hat: 'refused' asks for the object of the missing infinitive, as har does.
# (27b) *Oscar was asked how likely to win it was: 'how' gives a clause that lacks nothing, so 'was-asked' does not find a missing subject
V = 'inf*'
ABELS = {
    'geben': [((V, 't'), 'top'), ('o*', 'inf')], 'fritz': ['s'], 'ich': ['s'],
    'weiss': [('wh', IV), ((V, 'wh'), ('s', (V, 't')))],
    'was': [((GAP, 'o*', 2, 't'), 'wh'), ((GAP, 'o*', 2, (V, 't')), (V, 'wh'))],
    'refused': [('inf', IV), ('o*', ('s', (V, 't')))],
    'oscar': ['s'], 'it': ['s'], 'was-asked': [('wh', 't'), (('s', 'wh'), IV)], 'how': [('a', (('a*', 't'), 'wh'))], 'likely': ['a', ('inf', 'a')], 'win': ['inf'], 'aux': [('s', ('a*', 't'))],
}
ABELS_DATA = [('ich weiss was fritz refused geben', 't', True), ('geben ich weiss was fritz refused', 'top', True), ('was-asked how likely win it aux', 't', True), ('oscar was-asked how likely win it aux', 't', False)]


# --- 6. weak islands (WEAK: nothing but verbs and 'that' lets a manner out; PASSES: all words do, see ABAR.md, 12) --------------------------------------------------------
# A manner is what an adverb is, a functor from verb phrases to verb phrases. Nothing waits that can act, so it cannot be supposed, only passed on.
# 'every boy' is a quantifier: it asks for a phrase that lacks a subject and nothing else. 'a boy' is an individual (choice functions, as in the raising paper): an atom.
MANNER = (IV, IV)
WEAK = {
    'which': [((GAP, 'o*', 3, 't'), 'q')], 'how': [((MANNER, 't'), 'q')], 'long-how': [((GAP, MANNER, 9, 't'), 'q')],
    'john': ['s'], 'you': ['s'], 'a-boy': ['s'], 'it': ['o'], 'every-boy': [(IV, 't')], 'no-boy': [(IV, 't')],
    'fix': [(x, y) for x in ('o', 'o*') for y in (IV, (MANNER, IV), ('s', (MANNER, 't')))], 'badly': [MANNER], 'not': [(IV, IV)],
    'think': [('cp', IV), ((MANNER, 'cp'), ('s', (MANNER, 't')))], 'that': [('t', (DOMAIN, 1, 'cp')), ((MANNER, 't'), (DOMAIN, 1, (MANNER, 'cp')))],
    'wonder': [('wh', IV)], 'whether': [('t', (DOMAIN, 2, 'wh'))],
}
THROUGH = ('s', (MANNER, 't'))
PASSES = {**WEAK, 'every-boy': [(IV, 't'), (THROUGH, (MANNER, 't'))], 'no-boy': [(IV, 't'), (THROUGH, (MANNER, 't'))],    # quantifiers, negation and modals let a manner out
          'not': [(IV, IV), (THROUGH, THROUGH)], 'allowed': [(IV, IV), (THROUGH, THROUGH)], 'certainly': [(IV, IV), (THROUGH, THROUGH)]}
STAYS = {**PASSES, 'not': WEAK['not']}                                                         # the same, but negation does not
WHETHER_DATA = [('how you wonder whether john allowed fix it', False), ('which you wonder whether john allowed fix', True)]   # a modal does not help here
MODAL_DATA = ['how john not allowed fix it', 'how john certainly not fix it', 'how john not fix it']   # Fox and Hackl, Abrusan: good, good, and bad because of its meaning


def new_orders(bags=('john not fix it badly', 'every-boy fix it badly', 'every-boy not fix it badly', 'every-boy not allowed fix it badly', 'every-boy not fix it')):
    """Orders of plain clauses that are derived only because words let manners out."""
    before = {**PASSES, 'every-boy': WEAK['every-boy'], 'not': WEAK['not'], 'allowed': [(IV, IV)]}
    orders = [' '.join(o) for bag in bags for o in sorted(set(permutations(bag.split())))]
    return [o for o in orders if derives(o, PASSES, 't') and not derives(o, before, 't')]
WEAK_DATA = [
    ('every-boy fix it badly', 't', True), ('a-boy fix it badly', 't', True), ('you think that every-boy fix it badly', 't', True),
    ('how john fix it', 'q', True), ('how a-boy fix it', 'q', True), ('how every-boy fix it', 'q', False), ('how no-boy fix it', 'q', False), ('how john not fix it', 'q', False),
    ('which a-boy fix', 'q', True), ('which every-boy fix', 'q', True), ('which no-boy fix', 'q', True), ('which john not fix', 'q', True),
    ('how you think that a-boy fix it', 'q', True), ('how you think that every-boy fix it', 'q', False), ('how every-boy think that john fix it', 'q', False),
    ('how a-boy think that john fix it', 'q', True), ('which every-boy think that no-boy fix', 'q', True), ('how you wonder whether john fix it', 'q', False),
    ('long-how john fix it', 'q', False), ('long-how every-boy fix it', 'q', False), ('how john fix it badly', 'q', False),
]


# whether as a word that asks for a clause that lacks a polarity (ABAR.md, 13). ONE: a verb lacks one thing at a time. TWO: it can lack both.
POLARITY = ('t', 't')
_objects = ('o', 'o*')
ONE = {**PASSES, 'whether': [((POLARITY, 't'), (DOMAIN, 2, 'wh')), ((POLARITY, (MANNER, 't')), (DOMAIN, 2, (MANNER, 'wh'))), ((MANNER, (POLARITY, 't')), (DOMAIN, 2, (MANNER, 'wh')))],
       'wonder': [('wh', IV), ((MANNER, 'wh'), ('s', (MANNER, 't')))], 'which-problem': [((GAP, 'o*', 3, 't'), (DOMAIN, 2, 'wh'))],
       'fix': PASSES['fix'] + [(x, ('s', (POLARITY, 't'))) for x in _objects]}
TWO = {**ONE, 'fix': ONE['fix'] + [(x, ('s', (a, (b, 't')))) for x in _objects for a, b in ((MANNER, POLARITY), (POLARITY, MANNER))]}
WHICH = {**ONE, 'which-problem': ONE['which-problem'] + [((GAP, 'o*', 3, (MANNER, 't')), (DOMAIN, 2, (MANNER, 'wh')))]}
POLARITY_DATA = [('you wonder whether john fix it', 't', True, True), ('which you wonder whether john fix', 'q', True, True), ('how you wonder whether john fix it', 'q', False, True)]


# Norwegian (judgements by Oystein Nilsen, ABAR.md, 13): tro, glemme, hape and at pass on a manner, om and pa do not. Embedded clauses are simplified ('fix it').
_through = [('cp', IV), ((MANNER, 'cp'), THROUGH)]
OM = {**PASSES, 'hvordan': WEAK['how'], 'hvilket': WEAK['which'], 'at': WEAK['that'], 'tro': _through, 'glemme': _through, 'hape': _through + [('pp', IV)],
      'angre': [('pp', IV)], 'pa': [('cp', 'pp')], 'vite': _through + [('wh', IV), ((MANNER, 'wh'), THROUGH)], 'om': WEAK['whether']}
OM_DATA = [('hvordan you tro at john fix it', True), ('hvordan you glemme at john fix it', True), ('hvordan you hape at john fix it', True), ('hvordan you hape pa at john fix it', False),
           ('hvordan you angre pa at john fix it', False), ('hvordan you vite om john fix it', False), ('hvilket you angre pa at john fix', True), ('hvilket you vite om john fix', True)]
OM_WRONG = ['hvilket you hape pa at john fix']     # derived, but out: 'hape pa' lets no gap through, 'angre pa' does


# --- 7. cross-serial dependencies, Abels (2007), sections 3 to 5 --------------------------------------------------------

def cross_serial():
    """Three verbs with an argument each. A verb passes on what its complement lacks, and wants its own argument after that (straight) or before it (inverse)."""
    v1, v2, v3 = (('z', f'v{i}') for i in (1, 2, 3))
    ask = lambda x, rest: ((x, rest), rest)
    v = ('c', v3)
    straight = {'V1': (('c', ('b', v2)), ('c', ('b', ('a', v1)))), 'V2': (v, ('c', ('b', v2))), 'V3': v, 'A': ask('a', v1), 'B': ask('b', ('a', v1)), 'C': ask('c', ('b', ('a', v1)))}
    second, first = (v, ('b', ('c', v2))), (('b', ('c', v2)), ('a', ('b', ('c', v1))))
    arguments = {'C': ask('c', v1), 'B': ask('b', ('c', v1)), 'A': ask('a', ('b', ('c', v1)))}
    return [[' '.join(o) for o in permutations(w) if prove(tuple(w[x] for x in o), v1)]
            for w in (straight, {'V1': first, 'V2': second, 'V3': v, **arguments}, {'V1': first, 'V2': second, 'V3': (second, (first, first[1])), **arguments})]


def main():
    seconds = float(sys.argv[1]) if len(sys.argv) > 1 else 20
    part = sys.argv[2] if len(sys.argv) > 2 else 'all'
    if part in ('all', 'silent'):
        print('Silent word:   %d random strings agree, %d of them derived' % silent_word(seconds))
    if part in ('all', 'cut'):
        print('Cut:           %d random cases, %d with both premises, %d of these with a gap or a domain' % cut(seconds))
    if part in ('all', 'data'):
        data()


def data():
    print('Filler + rest of a hierarchy, orders:', [len(fronting(n)) for n in range(2, 7)], ' the filler is always first:', [filler_first(n) for n in range(2, 6)])
    for name, sentences, lexicon in (('English', ENGLISH_DATA, ENGLISH), ('Norwegian', NORWEGIAN_DATA, NORWEGIAN), ('Norwegian, NAIVE', NORWEGIAN_DATA[4:5], NAIVE),
                                     ('Two ways to leave something behind', CINQUE_DATA, CINQUE), ('Climbing', CLIMBING_DATA, CLIMBING), ('Abels', ABELS_DATA, ABELS), ('Weak islands', WEAK_DATA, WEAK)):
        print(name)
        for s, goal, want in sentences:
            got = derives(s, lexicon, goal)
            loose = derives(s, lexicon, goal, everywhere=True)
            print('  %-45s %-5s %-9s with the ordinary right rule: %s' % (s, got, 'open' if want is None else 'ok' if got == want else 'WRONG', loose))
    print('Cross-serial, straight; inverse arguments; inverse arguments and verbs:', cross_serial())
    local, long = heights(4)
    print('Heights: local order h k:', sorted(local), '\n         h leaves a clause with k in front:', sorted(long), '\n         the same:', local == long)


if __name__ == '__main__':
    main()
