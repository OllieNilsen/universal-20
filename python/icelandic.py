"""Finding 102. Quantifier movement in Icelandic, with verbs that pass everything on (finding 100).

LEVELS     a0 the verb with its objects, a1 with a moved quantifier, a2 with an adverb or negation. f: the clause without its subject, which is left out of the strings
q          what a moved quantifier leaves behind. Its level is 1: verbs and the word at the edge of a clause of size 1 pass it on, adverbs and clauses of size 2 do not
OBJECTS    neg (ekkert)       only asks: (q -o a) -o a1, or takes the place of the object of a missing verb. Not of type o
           many (margar)      the same, and also o
           zero (engin stig)  as many, with the reading 'zero points'
           def (bókina)       o, and can shift when the verb is missing: (w -o a) -o (u -o a)
           bare (bækur)       o
           o and all phrases of the clause lack something (finding 54), so they are functors, and cannot be kept until a verb wants them
MISSING    a finite verb in front asks for a phrase that lacks it. d: a missing verb that wants two objects, u: one that wants its last one, w: one that has all.
           r, p: the same for order (a person and a clause) and for promise (a clause)
ONE CLAIM  only a verb that is there can lack q. So a phrase that is missing its verb never lacks q as well

python3 icelandic.py"""
from itertools import permutations, product

from reciprocals import W, lk
from strict_waiting import strict

A = [lk('a0'), lk('a1'), lk('a2')]
F, O, IO, Qu = 'f', lk('o'), lk('io'), 'q'
CLAUSE = {1: lk('i1'), 2: lk('i2')}
MISSING = 'uwdpr'


def clause(size):
    """The word(s) at the edge of a clause: takes the verb and its objects, and gives a clause of this size, i1 or i2. It can also take the place of the clause of a missing verb"""
    whole = [W(a, CLAUSE[size]) for a in A] + [W(a, W('p', A[0])) for a in A]
    return whole + ([W(W(Qu, a), W(Qu, CLAUSE[1])) for a in A[:2]] if size == 1 else [])


def takes(size, first=None):
    out = [W(CLAUSE[size], A[0]), W(W(Qu, CLAUSE[size]), W(Qu, A[0]))]
    return [W(first, t) for t in out] if first else out


PLAIN = [O, W('u', A[0])]
MOVES = [W(W(Qu, a), A[1]) for a in A[:2]] + [W('u', A[1])] + [W(W('w', a), W('u', A[1])) for a in A[:2]]
LEXICON = {
    'hefur': [W(a, F) for a in A],
    'ekki': [W(a, A[2]) for a in A[:2]] + [W(W(x, a), W(x, A[2])) for x in MISSING for a in A[:2]] + [W('w', A[2])],
    'neg': MOVES, 'many': MOVES + PLAIN, 'zero': MOVES + PLAIN,
    'def': PLAIN + [W(W('w', a), W('u', a)) for a in A], 'bare': PLAIN,
    'Sveini': [IO] + [W(W('u', a), W('d', a)) for a in A], 'henni': [IO] + [W(W('p', a), W('r', a)) for a in A],
    'read': [W(O, A[0]), W(Qu, A[0])], 'told': [W(IO, W(O, A[0])), W(IO, W(Qu, A[0]))],
    'promised': takes(1), 'wanted': takes(1), 'known': takes(2), 'ordered': takes(1, IO),
    'READ': [W(W('u', a), F) for a in A], 'TOLD': [W(W('d', a), F) for a in A], 'PROMISED': [W(W('p', a), F) for a in A], 'ORDERED': [W(W('r', a), F) for a in A],
    'að': clause(1), 'að+subj': clause(1), 'að+ind': clause(2)}

# capitals: the finite verb. S Svenonius (2000), E Engels (2009, 2011), C Christensen (2005a, b), R Rögnvaldsson (1987) as cited by C, V Vikner. '-': not in what I have read
GOOD = [('hefur neg read', 'S'), ('hefur many read', 'S'), ('hefur read many', 'S C'), ('hefur read zero', 'C'), ('hefur zero read', 'C'), ('hefur read def', 'S'), ('hefur read bare', 'S'),
        ('READ neg', 'E'), ('READ def ekki', 'V'), ('READ ekki def', 'V'), ('hefur ekki many read', 'C'), ('hefur neg told Sveini', 'S'), ('TOLD Sveini neg', 'E'),
        ('hefur neg promised að read', 'E'), ('hefur many promised að read', 'S'), ('hefur many wanted að+subj read', 'S, some speakers'), ('hefur neg wanted að+subj read', 'E')]
BAD = [('hefur def read', 'S'), ('hefur bare read', 'S'), ('hefur read neg', 'S'), ('hefur many ekki read', 'S'), ('TOLD neg Sveini', 'S'),
       ('hefur neg known að+ind read', 'E'), ('ORDERED henni neg að read', 'S')]
PREDICTED = ['hefur def promised að read', 'hefur bare promised að read', 'hefur neg ordered henni að read', 'PROMISED neg að read', 'READ many ekki', 'TOLD many Sveini', 'hefur many told Sveini', 'hefur ekki neg read']


def good(string):
    return any(strict(ws, F) for ws in product(*[LEXICON[w] for w in string.split()]))


def orders(string):
    first, *rest = string.split()
    return sorted(' '.join((first,) + o) for o in permutations(rest) if good(' '.join((first,) + o)))


def failures():
    return [s for s, _ in GOOD if not good(s)] + ['*' + s for s, _ in BAD if good(s)]


if __name__ == '__main__':
    for title, data in (('GOOD', GOOD), ('BAD', BAD), ('PREDICTED', [(s, '-') for s in PREDICTED])):
        print(title)
        for s, source in data:
            print(f'  {"yes" if good(s) else " * "}  {s:34}{source}')
    for s in ('hefur neg told Sveini', 'hefur many told Sveini', 'TOLD Sveini neg', 'hefur neg promised að read', 'hefur def told Sveini', 'hefur neg ordered henni að read'):
        print(s, '->', orders(s))
    print('wrong:', failures())
