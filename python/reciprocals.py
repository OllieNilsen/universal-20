"""Finding 62. Reciprocals as words that ask for a relation, after Dotlačil and Nilsen (2009) and Dotlačil (2010).

*Each other* asks for a phrase that lacks it and, next, its antecedent, and gives one that lacks the antecedent only:
    (o -o (s -o t)) -o (s -o t)
This is the type of any argument that asks for a phrase that lacks it, (o -o X) -o X, with the condition that X itself lacks an argument, and that this is plural.
In meaning, it is a function from relations to properties, as in the polyadic analysis.

s1, s2: the subject of the upper and the lower clause, d: an upper object, o: the object. +: plural, -: singular. t: a finite clause, i: an infinitive. c: a finished finite clause.
A reading is the argument that is the antecedent.

Finding 63 does the same for noun phrases. d: a noun phrase, n: one without its determiner, p: a possessor. *Of* is part of the noun, since Barker (2008) takes it to have no meaning of its own.

python3 reciprocals.py"""
from itertools import permutations, product

from strict_waiting import strict

lk = lambda p: ('x', p)
W = lambda a, b: (a, b)                                                                 # a -o b
need = lambda *xs: W(xs[0], need(*xs[1:])) if len(xs) > 1 else xs[0]
lift = lambda a, b: W(W(a, b), b)
T1, T2, I = lk('t1'), lk('t2'), lk('i')


def reciprocal(*antecedents):
    """antecedent -> type, for each phrase that lacks a plural argument"""
    return {name: lift('o', X) for name, X in antecedents if X[0].endswith('+')}


def sentence(words, goal=T1):
    """words: a list of (word, [types]), where the types for each other are a dict of readings. The readings that are derived."""
    out = set()
    names = [w for w, _ in words]
    at = names.index('each other')
    readings = words[at][1]
    for name, e in readings.items():
        for ts in product(*[[e] if k == at else t for k, (_, t) in enumerate(words)]):
            if strict(ts, goal):
                out.add(name)
    return sorted(out)


# ---- one clause. The subject asks for a phrase that lacks it
def one_clause(verb_first, number='+'):
    s = 's1' + number
    X = W(s, T1)
    verb = need('o', s, T1)
    e = reciprocal(('subject', X))
    lex = {'they': [lift(s, T1)], 'like': [lift(verb, X)] if verb_first else [verb]}
    return {' '.join(p): sentence([(w, e if w == 'each other' else lex[w]) for w in p]) for p in permutations(['they', 'like', 'each other'])}


def as_subject(scrambling):
    """*Each other like them. The antecedent would have to be the object, so the verb must lack its subject first"""
    e = {'object': lift('s1+', W('o+', T1))}
    verb = [need('o+', 's1+', T1)] + [need('s1+', 'o+', T1)] * scrambling
    them = [lift('o+', T1), W(need('o+', 's1+', T1), W('s1+', T1))]
    return {' '.join(p): sentence([(w, {'them': them, 'each other': e, 'like': verb}[w]) for w in p]) for p in permutations(['them', 'each other', 'like'])}


# ---- two clauses. A word can pass on that o is lacking in either of two ways:
#      as in Dutch, from o -o a to o -o b, or, where the verbs come first, from (a -o Z) -o Z to (b -o Z) -o Z
def infinitives(passes, s2, d=None, verb_first=True, order=None, s1='s1+'):
    """They want to kiss each other, they recommend me to ignore each other. s2: the lacking subject of the infinitive, with the number of its controller.
    d: an object of the upper verb. passes: whether the upper verb passes on that o is lacking"""
    X1, X2 = W(s1, T1), W(s2, I)
    low, up = need('o', X2), need(*[d] * bool(d), X2, X1)
    e = reciprocal(('lower subject', X2), ('upper subject', X1))
    if d == 'd+':
        e['upper object'] = lift('o', W(d, X1))
    if verb_first:
        lex = {'V': [lift(low, X2), W(lift('o', X1), lift(X2, X1))],                    # takes each other in its own clause, or hands it on
               'V1': [up] + [need(*[d] * bool(d), lift(X2, X1), X1)] * passes}
    else:
        lex = {'V': [low], 'V1': [up] + [W(low, W('o', X1))] * passes}
    lex.update({'S': [lift(s1, T1)], 'D': [d]})
    order = order or ['S', 'V1'] + ['D'] * bool(d) + ['V', 'each other']
    return sentence([(w, e if w == 'each other' else lex[w]) for w in order])


def finite(passes, s2='s2+', s1='s1+', subject_passes=True):
    """They think that they like each other. *That* finishes the clause, unless it passes on that o is lacking.
    subject_passes: whether the subject of the lower clause does so as well (finding 63)"""
    X1, X2, C, M = W(s1, T1), W(s2, T2), ('box', 'c'), lambda a: lift(a, W(s1, T1))
    e = reciprocal(('lower subject', X2), ('upper subject', X1))
    lex = {'S': [lift(s1, T1)], 'think': [W('c', X1), W(M('c'), X1)], 'that': [W(T2, C)] + [W(M(T2), M('c'))] * passes, 's': [lift(s2, T2)] + [W(M(X2), M(T2))] * subject_passes,
           'like': [lift(need('o', X2), X2), W(lift('o', X1), M(X2))]}
    return strings(['S', 'think', 'that', 's', 'like', 'each other'], lex, e)


def strings(order, lex, e):
    """As sentence, for strings with a finished clause: that s like (each other) is heard on its own"""
    out = set()
    for name, r in e.items():
        for ts in product(*[[r] if w == 'each other' else lex[w] for w in order]):
            k = order.index('that')
            if ts[k][1] == ('box', 'c'):
                if strict((W(ts[k][0], 'c'),) + ts[k + 1:], 'c') and strict(ts[:k] + ('c',), T1):
                    out.add(name)
            elif strict(ts, T1):
                out.add(name)
    return sorted(out)


# ---- noun phrases (finding 63). A possessor asks for a phrase that lacks it, like a subject. A relational noun lacks its object first, and then its possessor.
#      Without a possessor, the noun can pass on that its object is lacking, and so can the article
def noun_phrase(order, s1='s1+', p='p+', possessor_passes=False, silent=False):
    """order: words among they saw the POSS pictures-of books each-other each-other's. silent: an unexpressed possessor, understood as a plural"""
    X1, Xp = W(s1, T1), W(p, 'd')
    out = lambda a, b: W(lift(a, X1), lift(b, X1))                                      # passes on: from (a -o Z) -o Z to (b -o Z) -o Z
    lex = {'they': [lift(s1, T1)],
           'saw': [W('d', X1), W(lift('d', X1), X1)],
           'the': [W('n', 'd'), out('n', 'd')],
           'POSS': [lift(p, 'd')] + [out(Xp, 'd')] * possessor_passes,
           'books': [Xp, 'n', 'd'],
           'pictures of': [W(lift('o', Xp), Xp), out('o', Xp), out('o', 'n'), out('o', 'd')] + [W(lift('o', W('p+', 'd')), 'd')] * silent}
    if "each other's" in order:
        e = {'subject': W(Xp, lift('d', X1))} if s1.endswith('+') else {}
        order = ['each other' if w == "each other's" else w for w in order]
    else:
        e = reciprocal(('possessor', Xp), ('subject', X1))
    return sentence([(w, e if w == 'each other' else lex[w]) for w in order])


def in_a_subject(passes):
    """They expected that pictures of each other would be on sale. passes: whether *that* passes on. If not, the clause has to be made on its own, and the antecedent is not in it"""
    X1, X2, M = W('s1+', T1), W('s2+', T2), lambda a: lift(a, W('s1+', T1))
    lex = {'they': [lift('s1+', T1)], 'expected': [W('c', X1), W(M('c'), X1)], 'that': [W(T2, 'c')] + [W(M(T2), M('c'))] * passes,
           'pictures of': [W(lift('o', X1), W(X2, M(T2)))], 'on sale': [X2]}
    e = reciprocal(('upper subject', X1))
    return sentence([(w, e if w == 'each other' else lex[w]) for w in ['they', 'expected', 'that', 'pictures of', 'each other', 'on sale']])


def np_orders(words, **k):
    """All orders of the words that are derived, with their readings"""
    return {' '.join(o): r for o in permutations(words) for r in [noun_phrase(list(o), **k)] if r}


SAW = ['they', 'saw']
OF = ['pictures of', 'each other']


CASES = [
    # (what, the readings that are derived, the readings it should have: see finding 62 for sources)
    ('They like each other', lambda: one_clause(True)['they like each other'], ['subject']),
    ('*He likes each other', lambda: one_clause(True, '-')['they like each other'], []),
    ('omdat ze elkaar zien', lambda: one_clause(False)['they each other like'], ['subject']),
    ('*Each other like them', lambda: as_subject(False)['each other them like'] + as_subject(False)['them each other like'], []),
    ('They think that they like each other', lambda: finite(False), ['lower subject']),
    ('*They think that I like each other', lambda: finite(False, 's2-'), []),
    ('*He thinks ... they ...: antecedent below', lambda: finite(False, 's2+', 's1-'), ['lower subject']),
    ('They wanted to kiss each other', lambda: infinitives(True, 's2+'), ['lower subject', 'upper subject']),
    ('*They recommended me to ignore each other', lambda: infinitives(False, 's2-', 'd-'), []),
    ('I recommended them to ignore each other', lambda: infinitives(False, 's2+', 'd+', s1='s1-'), ['lower subject']),
    ('*I threatened them to kiss each other', lambda: infinitives(False, 's2-', 'd+', s1='s1-'), []),
    ('They promised me to help each other', lambda: infinitives(False, 's2+', 'd-'), ['lower subject']),
    # finding 63
    ('They saw pictures of each other', lambda: noun_phrase(SAW + OF), ['subject']),
    ('*I saw pictures of each other', lambda: noun_phrase(SAW + OF, 's1-'), []),
    ('They saw the pictures of each other', lambda: noun_phrase(SAW + ['the'] + OF), ['subject']),
    ("*They saw John's pictures of each other", lambda: noun_phrase(SAW + ['POSS'] + OF, p='p-'), []),
    ('I saw their pictures of each other', lambda: noun_phrase(SAW + ['POSS'] + OF, 's1-'), ['possessor']),
    ('They saw our pictures of each other', lambda: noun_phrase(SAW + ['POSS'] + OF), ['possessor']),
    ("They saw each other's books", lambda: noun_phrase(SAW + ["each other's", 'books']), ['subject']),
    ("*I saw each other's books", lambda: noun_phrase(SAW + ["each other's", 'books'], 's1-'), [])]


def failures():
    return [(name, run(), want) for name, run, want in CASES if run() != want]


if __name__ == '__main__':
    for name, run, want in CASES:
        print(f"{name:46} {', '.join(run()) or 'none':32} {'as it should be' if run() == want else 'WRONG'}")
    print('\nAll orders, verb first:', {k: v for k, v in one_clause(True).items() if v})
    print('All orders, verb last: ', {k: v for k, v in one_clause(False).items() if v})
    print('\nWhat depends on a choice:')
    print('  they think that I like each other, if "that" passes on:', finite(True, 's2-'))
    print('  they recommended me to ignore each other, if "recommend" passes on:', infinitives(True, 's2-', 'd-'))
    print('  they want to kiss each other, if "want" does not pass on:', infinitives(False, 's2+'))
    print('  each other as a subject, if the verb can lack its subject first:', {k: v for k, v in as_subject(True).items() if v})
    print('  Dutch, ze elkaar willen kussen:', infinitives(True, 's2+', verb_first=False, order=['S', 'each other', 'V1', 'V']))
    print('  Dutch, ze willen elkaar kussen:', infinitives(True, 's2+', verb_first=False, order=['S', 'V1', 'each other', 'V']))
    print("  they saw John's pictures of each other, if the possessor passes on:", noun_phrase(SAW + ['POSS'] + OF, p='p-', possessor_passes=True))
    print('  they think that I like each other, if "that" passes on, but not the lower subject:', finite(True, 's2-', subject_passes=False))
    print('  the same with they below:', finite(True, 's2+', subject_passes=False))
    print('  I saw pictures of each other, with a silent possessor:', noun_phrase(SAW + OF, 's1-', silent=True))
    print('  they expected that pictures of each other would be on sale, if "that" does not pass on, and if it does:', in_a_subject(False), in_a_subject(True))
    print('  all orders of they saw the pictures of each other:', np_orders(SAW + ['the'] + OF))
    print('  all orders of they saw their pictures of each other:', np_orders(SAW + ['POSS'] + OF))
