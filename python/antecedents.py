"""Finding 66. Pronouns, and why *Jon omtaler ham is bad.

What a pronoun refers to is a variable, which types do not see. So types allow every antecedent. What is added is competition:
OWN       a pronoun cannot have an antecedent that a reflexive in its place has when nothing is passed on
SIMPLE    the same without the last condition, for comparison. A pronoun can then never be used where a reflexive can

A sentence is a list of words, each with its types and its types for passing on. The place of the pronoun or reflexive is None.
antecedents: the phrase that lacks each of them. shape: what sin gives, if it is a possessor.

python3 antecedents.py"""
from itertools import product

from reciprocals import I, T1, T2, W, lift, need
from strict_waiting import strict

X1, X2, F2, XP = W('s1', T1), W('s2', I), W('s2', T2), W('p', 'd')                       # the subject of the upper clause is lacking, of an infinitive, of a finite clause; a possessor is
DP = lift('d', X1)                                                                      # a noun phrase as an object: it asks for the phrase that lacks it
M = lambda a: lift(a, X1)
WORDS = {'o': 'seg selv', 'w': 'seg'}
verb = lambda *lacks: ([lift(W(x, X1), X1) for x in lacks], [])
name = lambda s, clause: ([lift(s, clause)], [])


SENTENCES = {
    # sentence: (words, antecedents, those of the pronoun as reported). Sources in finding 66
    'Jon omtaler _': ([name('s1', T1), verb('o'), None], {'Jon': X1}, []),
    'Jon vasker _': ([name('s1', T1), verb('o', 'w'), None], {'Jon': X1}, []),
    'Per så en slange bak _': ([name('s1', T1), verb('w'), None], {'Per': X1}, []),
    'Jon ba Per snakke om _': (
        [name('s1', T1), ([need('d', X2, X1)], [need('d', M(X2), X1)]), (['d'], []), ([lift(W('o', X2), X2)], [W(lift('w', X1), M(X2))]), None],
        {'Jon': X1, 'Per': X2}, ['Jon']),
    'Jon sa at Per snakket om _': ([name('s1', T1), ([W(T2, X1)], []), name('s2', T2), ([lift(W('o', F2), F2)], []), None], {'Jon': X1, 'Per': F2}, ['Jon']),
    'Jon leste noen omtaler av _': (
        [name('s1', T1), ([W(DP, X1)], []), ([W(lift('o', DP), DP)], [W(lift('o', X1), DP), W(lift('w', X1), DP)]), None], {'Jon': X1}, ['Jon'])}


def reflexive(words, antecedents, passing=True):
    """word -> the antecedents that it has"""
    at, out = words.index(None), {w: set() for w in WORDS.values()}
    for ts in product(*[w[0] + w[1] * passing if w else [None] for w in words]):
        for x, w in WORDS.items():
            out[w] |= {a for a, X in antecedents.items() if strict(ts[:at] + (lift(x, X),) + ts[at + 1:], T1)}
    return out


def pronoun(words, antecedents, simple=False, has=WORDS.values()):
    """The antecedents that are left for a pronoun. has: the reflexives of the language"""
    r = reflexive(words, antecedents, passing=simple)
    return sorted(set(antecedents) - set().union(*[r[w] for w in has]))


def possessive():
    """Jon leser boken sin, here in the order his book. Sin gives a noun phrase itself, once it has the noun, so no other word passes on, and *hans is bad"""
    return strict((lift('s1', T1), W(DP, X1), W(XP, DP), XP), T1)


def failures():
    return [(s, pronoun(w, a), want) for s, (w, a, want) in SENTENCES.items() if pronoun(w, a) != want] + [('boken sin', False)] * (not possessive())


if __name__ == '__main__':
    show = lambda r: ', '.join(sorted(r)) or 'none'
    print(f"{'':31}{'seg selv':11}{'seg':8}{'pronoun':10}{'reported':11}simple competition")
    for s, (w, a, want) in SENTENCES.items():
        r = reflexive(w, a)
        print(f"{s:31}{show(r['seg selv']):11}{show(r['seg']):8}{show(pronoun(w, a)):10}{show(want):11}{show(pronoun(w, a, simple=True))}")
    print('Jon leser boken sin without passing on, so *hans:', possessive())
    print('In a language without a word like seg, such as English:')
    for s in ('Per så en slange bak _', 'Jon leste noen omtaler av _', 'Jon omtaler _'):
        w, a, _ = SENTENCES[s]
        print(f"  {s:29} pronoun: {show(pronoun(w, a, has=['seg selv']))}")
