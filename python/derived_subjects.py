"""Finding 91. Arguments that a subject has moved: idioms, floated quantifiers, and dative si.

ext   an argument that the verb itself has as its external argument
s     a subject, wherever it comes from. This is what noun phrases ask for
An active verb gives s for its ext. A passive verb, a raising verb and be only have s. So they are not different in what they do to the subject, but there is no ext.
si        asks for a phrase that lacks a dative and an ext, and gives one that lacks s. So it is a voice, like the passive
isi       (Romanian) asks for one that lacks a dative and s
himself   the same as isi, and also a verb that lacks its complement as well

In terms of Reinhart and Reuland (1993): the syntactic predicate is what the type says is lacking, with s, and the semantic predicate is what the meaning applies to.
Condition B is about the second, and is a condition on the meaning of the verb (Jacobson, finding 67). Their Chain Condition is about the first, and is a condition in the pronoun.

python3 derived_subjects.py"""
from itertools import permutations, product

from meanings import differ, meanings
from reciprocals import W, lift

P, E = W('s', 't'), W('ext', 't')
D = lambda X: W('d', X)
name = lambda a: [(lift('s', 't'), lambda V: V(a))]

# ---- verbs
entrust = lambda o: lambda d: lambda x: ('entrust', x, o, d)
entrust_active = [(D(X), entrust('the child')) for X in (E, P)]                          # with its object
entrust_passive = [(D(P), lambda d: lambda x: ('entrust', 'someone', x, d))]
seem = [(D(W(P, P)), lambda d: lambda p: lambda x: ('seem', d, p(x)))]
affectionate = [(D(P), lambda d: lambda x: ('affectionate', x, d))]
win = [(P, lambda x: ('win', x))]

# ---- reflexives
own = lambda r: lambda y: r(y)(y)
si = [(W(D(E), P), own)]
isi = [(W(D(P), P), own)]
himself = isi + [(W(D(W(P, P)), W(P, P)), lambda r: lambda p: lambda y: r(y)(p)(y))]


def pronoun(z, chain):
    """her, for z. chain: it cannot be the subject of what it takes"""
    def ok(y):
        if chain:
            differ(y, z)
    return [(W(D(P), P), lambda r: lambda y: ok(y) or r(z)(y)), (W(D(W(P, P)), W(P, P)), lambda r: lambda p: lambda y: ok(y) or r(z)(p)(y))]


def condition_b(verb):
    """A verb that takes a pronoun: not defined if two arguments in its meaning are the same"""
    def m(d):
        def at(x):
            v = verb[0][1](d)(x)
            if callable(v):
                return lambda y: check(v(y))
            return check(v)
        return at
    def check(v):
        args = [a for a in v[1:] if isinstance(a, str)]
        if len(set(args)) < len(args):
            differ(0, 0)
        return v
    return [(verb[-1][0], m)]


def pronouns():
    """Can 'her' be the subject? With condition B only, with the condition in the pronoun only, and with both"""
    out = {}
    for c, (v, *rest) in CONTEXTS.items():
        out[c] = [bool(read([name('Lucie'), pronoun('Lucie', chain), condition_b(v) if b else [(v[-1][0], v[-1][1])]] + rest)) for b, chain in ((True, False), (False, True), (True, True))]
    return out


def read(words, goal='t'):
    return {m for ws in product(*words) for m in meanings(list(ws), goal)}


CONTEXTS = {'active': [entrust_active], 'passive': [entrust_passive], 'adjective': [affectionate], 'raising': [seem, win]}
REFLEXIVES = {'si': si, 'isi': isi, 'himself': himself}
# as reported by Dobrovie-Sorin (2006). Active isi: (21). isi with an adjective: (33b)
REPORTED = {'si': 'active', 'isi': 'active passive adjective', 'himself': 'active passive adjective raising'}


def table():
    """The contexts where each reflexive is derived. It is heard before the verb, so that no phrase has to ask for it"""
    return {r: ' '.join(c for c, verbs in CONTEXTS.items() if read([name('Gianni'), refl] + verbs)) for r, refl in REFLEXIVES.items()}


# ---- idioms: the cat, as a part of an idiom, is a type of its own, with no meaning
CAT = W('cat', 't')
the_cat = [(lift('cat', 't'), lambda F: F(None))]
out_of_the_bag = [(CAT, lambda _: ('the secret is known',))]
likely = [(W(c, c), lambda p: lambda x: ('likely', p(x))) for c in (P, CAT)]
try_ = [(W(P, P), lambda p: lambda x: ('try', x, p(x)))]

# ---- floated quantifiers. All takes a phrase that lacks a subject. The meaning says that it holds of each of them
all_ = [(W(P, P), lambda p: lambda x: ('each of', x, p('y')))]
aux = lambda n: [(W(P, P), lambda p: lambda x: (n, p(x)))]
seem_plain = [(W(P, P), lambda p: lambda x: ('seem', p(x)))]
verb = lambda n: [(P, lambda x: (n, x))]
FLOAT = {'the kids': name('the kids'), 'have': aux('have'), 'all': all_, 'seen this film': verb('see')}


def failures():
    out = [r for r, cs in table().items() if cs != REPORTED[r]]
    if not read([the_cat, likely, out_of_the_bag]) or read([the_cat, try_, out_of_the_bag]):
        out.append('idioms')
    return out


if __name__ == '__main__':
    for r, cs in table().items():
        print(f'{r:8} derived: {cs:38} reported: {REPORTED[r]}')
    print('her = the subject. Condition B, the condition in the pronoun, both:', *pronouns().items(), sep='\n    ')
    print('the cat is likely to be out of the bag:', read([the_cat, likely, out_of_the_bag]))
    print('the cat tried to be out of the bag, as an idiom:', read([the_cat, try_, out_of_the_bag]) or 'no')
    print('the girls seem all to like chocolate:', read([name('the girls'), seem_plain, all_, verb('like')]))
    print('the kids were praised all:', read([name('the kids'), aux('were'), verb('praised'), all_]) or 'no')
    print('subject first:', *[' '.join(o) for o in permutations(FLOAT) if o[0] == 'the kids' and read([FLOAT[w] for w in o])], sep='\n    ')
    print('wrong:', failures())
