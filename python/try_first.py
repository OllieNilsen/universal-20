"""Finding 78. An infinitive below a finite verb that comes first: Jeg prøvde ikke å lese den (I tried not to read it, with not on try).

V1       the finite verb, which asks for a phrase that lacks it
X1, X2   adverbs of the upper clause, X1 is the lowest. They come before what they take
to V2    the infinitive, of size k. V2 lacks its object
Two atoms stand for the missing verb, as in verb_first.py: s, a verb that lacks its infinitive, and r, one that has found it.

The infinitive has the types of a full object. If it is complete, it is a phrase of level 0 that lacks the verb, s -o a0.
If it lacks its object, it takes a phrase of its own level k that lacks r, and gives one of level k that lacks the object and s (finding 73, assumption (a)).
asks: it can ask for this phrase itself. If not, the adverb that completes the phrase takes the infinitive.
The object is as in verb_first.py: weak, full, or a number m, the level that it can scramble to.

python3 try_first.py"""
from itertools import permutations, product

from reciprocals import W, lk
from strict_waiting import strict
from verb_first import A, F, O, an_object


def infinitive(k, asks):
    """What an infinitive of size k is when it lacks its object. If it does not ask, the adverb that completes level k takes it, as a verb takes a weak pronoun"""
    out = W(O, W('s', A[k]))
    return out if k == 0 else W(W('r', A[k]), out) if asks else lk(f'i{k}')


def adverb(j, k, asks):
    out = [W(W(x, A[j - 1]), W(x, A[j])) for x in ('s', 'r')] + [W(W(O, W('s', A[j - 1])), W(O, W('s', A[j])))]
    out += [W('r', A[1])] if j == 1 else []
    if j == k:                                                # the infinitive comes after the phrase that it asks for, which then asks for it
        whole = W(infinitive(k, asks), W(O, W('s', A[k])))
        out += [whole if j == 1 else W(W('r', A[j - 1]), whole)]
    return out


def to(k, asks):
    return [W(A[k], W('s', A[0])), W(W(O, A[k]), infinitive(k, asks))]


def an_infinitival_object(kind, n):
    return an_object(kind, n) + ([] if isinstance(kind, str) else [W(W(O, W('s', A[kind])), W('s', A[kind]))])


def clause(kind, k, n, asks=False):
    """The orders that begin with V1. Nothing else gives the goal, F"""
    words = {f'X{j}': adverb(j, k, asks) for j in range(1, n + 1)} | {'O': an_infinitival_object(kind, n), 'to': to(k, asks), 'V2': [W(O, A[j]) for j in range(k + 1)]}
    first = W(W('s', A[n]), F)
    return {' '.join(('V1',) + o) for o in permutations(words) if any(strict((first,) + ws, F) for ws in product(*[words[w] for w in o]))}


def expected(kind, k, n, asks=False):
    xs = [f'X{j}' for j in range(n, 0, -1)]
    out = [['V1'] + xs + ['to', 'V2', 'O']]
    if kind == k:
        out.append(['V1'] + xs + ['to', 'O', 'V2'])
    if not isinstance(kind, str) and k <= kind <= n:                                # the object leaves
        out.append(['V1'] + xs[:n - kind] + ['O'] + xs[n - kind:] + ['to', 'V2'])
    if asks and k:                                                                  # the infinitive also precedes the adverbs up to level k
        high, low = xs[:n - k], xs[n - k:]
        out.append(['V1'] + high + ['to', 'V2'] + low + ['O'])
        if not isinstance(kind, str) and k <= kind <= n:
            out.append(['V1'] + high[:n - kind] + ['O'] + high[n - kind:] + ['to', 'V2'] + low)
    return {' '.join(o) for o in out}


CASES = [(kind, k, n) for n in (1, 2) for kind in ('weak', 'full', 0, 1, 2)[:n + 3] for k in range(n + 1)]


def failures():
    return [c + (asks,) for c in CASES for asks in (False, True) if clause(*c, asks) != expected(*c, asks)]


if __name__ == '__main__':
    for kind, k, n in CASES:
        print(f'{n} adverbs, object {kind!s:5} infinitive {k}', *sorted(clause(kind, k, n)), sep='   ')
    print('wrong:', failures())
