"""Finding 79. Ingenting (nothing) as ikke (not) and an object in one word.

X1, X2, X3   three levels of adverbs. Negation is X2: lenger (any longer) is below it, and tydeligvis (evidently) above it
ikke         X2, an ordinary adverb
ingenting    takes what ikke takes, but lacking an object, and gives what ikke gives:
  verb       (w -o a1) -o (u -o a2)       when the finite verb is in front. It turns a missing verb with its object into one without it, as Ola does
  object     (o -o a1) -o a2              when the verb is there. This is a scrambled object, with the level of negation
  It is not of type o, so a verb cannot ask for it. English nothing is o, and has neither of the two (finding 81)
SPLIT        speakers with the first type only, FULL those with both. ENGLISH: I've read nothing
The levels can be skipped: a clause without an adverb of level j has an empty one, which is why the types are given for all levels up to that of negation.

python3 ingenting.py"""
from itertools import permutations, product

import embedding
from reciprocals import W
from strict_waiting import strict
from verb_first import A, F, O, an_object

NEG, TOP = 2, 3
SPLIT, FULL, ENGLISH = ('verb',), ('verb', 'object'), ('o',)
NAMES = {'lenger': 1, 'ikke': 2, 'tydeligvis': 3}


def takes(j, x=None):
    """The levels below j, lacking x"""
    return [W(x, A[i]) if x else A[i] for i in range(j)]


def adverb(j):
    out = [W(a, A[j]) for a in takes(j)]
    out += [W(a, W(x, A[j])) for x in (O, 'u', 'w') for a in takes(j, x)]
    return out + [W('w', A[j])]


def ingenting(types):
    out = [O] if 'o' in types else []
    if 'verb' in types:
        out += [W('u', A[NEG])] + [W(a, W('u', A[NEG])) for a in takes(NEG, 'w')]
    if 'object' in types:
        out += [W(a, A[NEG]) for a in takes(NEG, O)]
    return out


def lexicon(word, types):
    if word in NAMES:
        return adverb(NAMES[word])
    if word == 'ingenting':
        return ingenting(types)
    return {'noenting': an_object('full', TOP), 'V': [W(O, A[0])],
            'leste': [t for a in A[:TOP + 1] for t in (W(W('u', a), F), W(O, W(W('w', a), F)))],
            'har': [W(a, F) for a in A[:TOP + 1]]}[word]


def good(string, types):
    return any(strict(ws, F) for ws in product(*[lexicon('V' if w == 'lest' else w, types) for w in string.split()]))


def leaves(k):
    """Can ingenting leave a clause of size k, below another verb (har ingenting prøvd å gjøre)? The words are those of embedding.py, with ingenting for the filler and negation"""
    C = embedding.C
    f = [embedding.step(j, [C, A[k]], [W(C, A[k])]) for j in range(embedding.TOP, 0, -1)]
    nothing = [W(W(C, a), A[NEG]) for a in A[:NEG]]
    return embedding.derived(f[:-NEG] + [nothing] + f[-NEG + 1:] + [embedding.embeds(k, 'clause', [C])] + embedding.complement(k, 'clause'))


def orders(string, types):
    first, *rest = string.split()
    return {' '.join((first,) + o) for o in permutations(rest) if good(' '.join((first,) + o), types)}


DATA = [('har lest ingenting', False, False), ('har ingenting lest', False, True), ('har ikke lest noenting', True, True), ('leste ingenting', True, True)]
MORE = ['leste tydeligvis ingenting', 'leste ingenting lenger', 'leste ikke noenting lenger', 'har tydeligvis ingenting lest', 'har ikke lest ingenting']


# Engels (2009), figure 6, and the two Swedish groups from Engels (2011), table 5: can a negative object cross a verb, and leave an infinitive below a participle (in situ) or a finite verb in front (moved)?
ENGELS = {'WJ1': (1, 1, 1), 'WJ2, Icelandic': (1, 1, 0), 'Faroese': (1, 1, 1), 'DaL1': (1, 1, 0), 'DaL2': (1, 0, 0), 'SwL1': (1, 1, 0), 'SwL2': (1, 1, 0), 'Scan1': (1, 0, 0), 'Scan2, Norwegian': (0, 0, 0)}


def failures():
    wrong = [(s, t) for s, split, full in DATA for t, want in ((SPLIT, split), (FULL, full)) if good(s, t) != want]
    wrong += [t for t in (SPLIT, FULL) if orders('leste tydeligvis ingenting lenger', t) != {'leste tydeligvis ingenting lenger'}]
    wrong += [s for s, want in (('har lest ingenting', True), ('har ingenting lest', False)) if good(s, ENGLISH) != want]
    wrong += [v for v, (verb, situ, moved) in ENGELS.items() if situ > verb or moved > situ]
    wrong += [k for k in range(4) if leaves(k) != (k < NEG)]
    return wrong + [(s, t) for s, t in (('har ingenting tydeligvis lest', FULL), ('leste ingenting ikke', FULL), ('leste ikke ingenting', FULL)) if good(s, t)]


if __name__ == '__main__':
    print(f'{"":38}split  full')
    for s in [d[0] for d in DATA] + MORE:
        print(f'{s:38}', *['yes  ' if good(s, t) else ' *   ' for t in (SPLIT, FULL)])
    for s in ('leste tydeligvis ingenting lenger', 'har tydeligvis ingenting lenger lest'):
        for t in (SPLIT, FULL):
            print(len(t), s, '->', sorted(orders(s, t)))
    print('ingenting can leave a clause of size:', [k for k in range(4) if leaves(k)])
    print('wrong:', failures())
