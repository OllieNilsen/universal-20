"""Finding 64. Norwegian seg and seg selv, with the type that each other has (finding 62):
    (x -o (s -o t)) -o (s -o t)
Seg selv asks for a phrase that lacks o, an ordinary object. Seg asks for one that lacks w. Some verbs and prepositions lack a w themselves (vaske, rundt).
The others lack an o, and when a word passes on that its o is lacking to a higher clause, what is passed on is a w.
In Reinhart and Reuland's (1993) terms, o is what a verb lacks as an argument of its own, and w is anything else (finding 65).
One sort: the same without the difference, where both words ask for an o.

s1, s2: the subject of the upper and the lower clause. +: third person, which seg needs, -: not. A reading is the argument that is the antecedent.

python3 reflexives.py"""
from itertools import product

from reciprocals import I, T1, T2, W, lift, lk, need, sentence

SORT = {'seg selv': 'o', 'seg': 'w'}


def anaphor(word, one_sort=False, **antecedents):
    x = 'o' if one_sort else SORT[word]
    return {name: lift(x, X) for name, X in antecedents.items() if X[0].endswith('+')}


def derive(order, lex, e):
    return sentence([(w, e if w == 'each other' else lex[w]) for w in order])


def one_clause(word, lacks='o', one_sort=False):
    """Jon omtaler seg selv, Jon vasker seg. lacks: the sorts that the verb can lack"""
    X = W('s1+', T1)
    return derive(['S', 'V', 'each other'], {'S': [lift('s1+', T1)], 'V': [lift(W(x, X), X) for x in lacks]}, anaphor(word, one_sort, subject=X))


def two_clauses(word, s2, passes=True, one_sort=False):
    """Jon ba meg (s2-) / ham (s2+) snakke om seg. passes: whether the upper verb passes on"""
    X1, X2 = W('s1+', T1), W(s2, I)
    w = 'o' if one_sort else 'w'
    lex = {'S': [lift('s1+', T1)], 'D': ['d'],
           'ba': [need('d', X2, X1)] + [need('d', lift(X2, X1), X1)] * passes,
           'snakke om': [lift(W('o', X2), X2), W(lift(w, X1), lift(X2, X1))]}
    return derive(['S', 'ba', 'D', 'snakke om', 'each other'], lex, anaphor(word, one_sort, lower=X2, upper=X1))


def long_chain(word, passes):
    """Jon bad oss forsøke å få deg til å snakke pent om seg (Hellan 1988). passes: which of bad, forsøke and få pass on.
    What the lowest verb hands over is a w, and the others pass it on as it is"""
    X1, Y = W('s1+', T1), {k: W(k + '-', I) for k in ('s2', 's3', 's4')}
    p = dict(zip(('bad', 'forsøke', 'få'), passes))
    M = lambda a: lift(a, X1)
    lex = {'Jon': [lift('s1+', T1)], 'oss': ['d'], 'deg': ['d'],
           'bad': [need('d', Y['s2'], X1)] + [need('d', M(Y['s2']), X1)] * p['bad'],
           'forsøke': [W(Y['s3'], Y['s2'])] + [W(M(Y['s3']), M(Y['s2']))] * p['forsøke'],
           'få': [need('d', Y['s4'], Y['s3'])] + [need('d', M(Y['s4']), M(Y['s3']))] * p['få'],
           'snakke om': [lift(W('o', Y['s4']), Y['s4']), W(lift('w', X1), M(Y['s4']))]}
    return derive(['Jon', 'bad', 'oss', 'forsøke', 'få', 'deg', 'snakke om', 'each other'], lex, anaphor(word, upper=X1, lowest=Y['s4']))


def heard(word, clause):
    """Jon hørte seg (selv) bli omtalt. With a clause, the object is an argument of høre for case only, so høre can lack it as an o or as a w"""
    X1, Y = W('s1+', T1), W('s2', I)
    lex = {'Jon': [lift('s1+', T1)], 'hørte': [W(lift(x, X1), W(Y, X1)) for x in 'ow'] if clause else [lift(W('o', X1), X1)], 'bli omtalt': [Y]}
    return derive(['Jon', 'hørte', 'each other'] + ['bli omtalt'] * clause, lex, anaphor(word, subject=X1))


def finite(word, s2, passes):
    """Per hørte at noen snakka om seg. passes: whether the upper verb, at and the lower subject all pass on. The clause is not marked as a finished domain here"""
    X1, X2, M = W('s1+', T1), W(s2, T2), lambda a: lift(a, W('s1+', T1))
    lex = {'S': [lift('s1+', T1)], 'hørte': [W('c', X1)] + [W(M('c'), X1)] * passes, 'at': [W(T2, 'c')] + [W(M(T2), M('c'))] * passes,
           's': [lift(s2, T2)] + [W(M(X2), M(T2))] * passes, 'snakka om': [lift(W('o', X2), X2), W(lift('w', X1), M(X2))]}
    return derive(['S', 'hørte', 'at', 's', 'snakka om', 'each other'], lex, anaphor(word, lower=X2, upper=X1))


def noun_phrase(word, p=None, passes=False):
    """Jon leste (Pers) omtaler av seg (selv). p: a possessor. passes: whether it passes on. A noun can pass on an o as it is, or as a w"""
    X1, Xp = W('s1+', T1), W(p or 'p+', 'd')
    lex = {'S': [lift('s1+', T1)], 'leste': [W('d', X1), W(lift('d', X1), X1)], 'P': [lift(p, 'd')] + [W(lift(Xp, X1), lift('d', X1))] * passes,
           'omtaler av': [W(lift('o', Xp), Xp)] + [W(lift(x, X1), lift(a, X1)) for x in 'ow' for a in ('d', Xp)]}
    return derive(['S', 'leste'] + ['P'] * bool(p) + ['omtaler av', 'each other'], lex, anaphor(word, possessor=Xp, subject=X1) if p else anaphor(word, subject=X1))


CASES = [
    # (what, the readings that are derived, the readings reported. Sources in findings 64 and 65)
    ('Jon omtaler seg selv', lambda: one_clause('seg selv'), ['subject']),
    ('*Jon omtaler seg', lambda: one_clause('seg'), []),
    ('Jon vasker seg', lambda: one_clause('seg', 'ow'), ['subject']),
    ('Jon ba meg snakke om seg', lambda: two_clauses('seg', 's2-'), ['upper']),
    ('*Jon ba meg snakke om seg selv', lambda: two_clauses('seg selv', 's2-'), []),
    ('Per hørte at noen snakka om seg (Askim)', lambda: finite('seg', 's2+', True), ['upper']),
    ('Per hørte at noen snakka om seg sjøl (Askim)', lambda: finite('seg selv', 's2+', True), ['lower']),
    ('*Per sa at noen snakka om seg (Askim)', lambda: finite('seg', 's2+', False), []),
    ('Jon leste noen omtaler av seg selv', lambda: noun_phrase('seg selv'), ['subject']),
    ('Jon leste noen omtaler av seg', lambda: noun_phrase('seg'), ['subject']),
    ('NN svarte på MMs beskyldninger mot seg selv', lambda: noun_phrase('seg selv', 'p+', True), ['possessor', 'subject']),
    ('Jon bad oss forsøke å få deg til å snakke pent om seg', lambda: long_chain('seg', (1, 1, 1)), ['upper']),
    ('*Jon hørte seg', lambda: heard('seg', False), []),
    ('Jon hørte seg selv', lambda: heard('seg selv', False), ['subject']),
    ('Jon hørte seg bli omtalt', lambda: heard('seg', True), ['subject']),
    ('Jon hørte seg selv bli omtalt', lambda: heard('seg selv', True), ['subject'])]


def failures():
    return [(name, run(), want) for name, run, want in CASES if run() != want]


if __name__ == '__main__':
    for name, run, want in CASES:
        print(f"{name:55} {', '.join(run()) or 'none':20} {'as reported' if run() == want else 'WRONG'}")
    print('\nWith one sort:')
    print('  Jon omtaler seg:', one_clause('seg', one_sort=True))
    print('  Jon ba meg snakke om seg selv:', two_clauses('seg selv', 's2-', one_sort=True))
    print('Predicted, not from a source:')
    print('  Jon ba ham snakke om seg:', two_clauses('seg', 's2+'), ' seg selv:', two_clauses('seg selv', 's2+'))
    print('  Jon anbefalte ham å snakke om seg, if anbefale does not pass on:', two_clauses('seg', 's2+', passes=False))
    print('If possessors do not pass on:')
    print('  NN svarte på MMs beskyldninger mot seg selv:', noun_phrase('seg selv', 'p+'))
    print('Jon bad oss forsøke å få deg til å snakke pent om seg. Which of bad, forsøke and få pass on, and what is derived:')
    for passes in product((1, 0), repeat=3):
        print('  ', *passes, long_chain('seg', passes))
    print('  the same with seg selv, if all pass on:', long_chain('seg selv', (1, 1, 1)))
