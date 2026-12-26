"""Finding 62. Reciprocals as words that ask for a relation, after Dotlačil and Nilsen (2009) and Dotlačil (2010).

*Each other* asks for a phrase that lacks it and, next, its antecedent, and gives one that lacks the antecedent only:
    (o -o (s -o t)) -o (s -o t)
This is the type of any argument that asks for a phrase that lacks it, (o -o X) -o X, with the condition that X itself lacks an argument, and that this is plural.
In meaning, it is a function from relations to properties, as in the polyadic analysis.

s1, s2: the subject of the upper and the lower clause, d: an upper object, o: the object. +: plural, -: singular. t: a finite clause, i: an infinitive. c: a finished finite clause.
A reading is the argument that is the antecedent.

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


def finite(passes, s2='s2+', s1='s1+'):
    """They think that they like each other. *That* finishes the clause, unless it passes on that o is lacking"""
    X1, X2, C, M = W(s1, T1), W(s2, T2), ('box', 'c'), lambda a: lift(a, W(s1, T1))
    e = reciprocal(('lower subject', X2), ('upper subject', X1))
    lex = {'S': [lift(s1, T1)], 'think': [W('c', X1), W(M('c'), X1)], 'that': [W(T2, C)] + [W(M(T2), M('c'))] * passes, 's': [lift(s2, T2), W(M(X2), M(T2))],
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
    ('De ba meg snakke om hverandre', lambda: infinitives(True, 's2-', 'd-'), ['upper subject']),
    ('I recommended them to ignore each other', lambda: infinitives(False, 's2+', 'd+', s1='s1-'), ['lower subject']),
    ('*I threatened them to kiss each other', lambda: infinitives(False, 's2-', 'd+', s1='s1-'), []),
    ('They promised me to help each other', lambda: infinitives(False, 's2+', 'd-'), ['lower subject'])]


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
