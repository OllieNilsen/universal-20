"""Finding 80. Why 'n and an infinitive without its object cannot ask, while Ola can.

Three things can come where the object of a missing verb was:
  Ola      complete, o. It turns a missing verb that has found its object, w, into one that has not, u (finding 77)
  med      a preposition that lacks its object:  o -o p.   Hvem snakket du ikke med? (who did you not talk to)
  'n       lacks something as well:              e -o o.   Only a verb that is there can take it like this. No word gives e
The adverbs treat the last two in the same way. They take the phrase for the missing verb, and pass on what it lacks, o or e.
The topic hvem asks for a clause that lacks o. Nothing asks for a clause that lacks e.

ASKS     what lacks something can also ask, and then hands on its own lack: (w -o aj) -o (o -o (u -o aj)). This is neither of our two devices

python3 lacking.py"""
from itertools import permutations, product

import embedding
from embedding import C, TOP, derived, embeds, step, upper
from reciprocals import W, lk
from strict_waiting import strict
from verb_first import A, F, O

LACK = {"'n": 'e', 'med': O}
TOKEN = {"'n": W('e', O), 'med': W(O, lk('p'))}


def adverb(j):
    out = [W(A[j - 1], A[j]), W(W(O, A[j - 1]), W(O, A[j]))] + [W(W(x, A[j - 1]), W(x, A[j])) for x in 'uw'] + ([W('w', A[1])] if j == 1 else [])
    for x, lack in LACK.items():
        missing = lambda i: W(lack, W('u', A[i]))
        out += [W(missing(j - 1), missing(j)), W(W('w', A[j - 1]), W(TOKEN[x], missing(j)))] + ([W(TOKEN[x], missing(1))] if j == 1 else [])
    return out


def lexicon(word, n, asks):
    if word[0] == 'X':
        return adverb(int(word[1]))
    if word in TOKEN:
        return [TOKEN[word]] + ([W(W('w', A[j]), W(LACK[word], W('u', A[j]))) for j in range(1, n + 1)] if asks else [])
    return {'Ola': [O, W('u', A[0])] + [W(W('w', A[j]), W('u', A[j])) for j in range(1, n + 1)],
            'V1': [W(W('u', A[n]), F), W(O, W(W('w', A[n]), F)), W(TOKEN["'n"], W(W('w', A[n]), F))] + [W(W(x, W('u', A[n])), W(x, F)) for x in LACK.values()],
            'har': [W(A[n], F)], 'V': [W(O, A[0]), W(TOKEN["'n"], A[0])], 'hvem': [W(W(O, F), F)]}[word]


def orders(words, n, asks=False):
    ws = words.split() + [f'X{j}' for j in range(1, n + 1)]
    return {' '.join(o) for o in permutations(ws) if any(strict(t, F) for t in product(*[lexicon(w, n, asks) for w in o]))}


def leaves(k, m):
    """embedding.py once more. Here the clause that lacks something is a phrase that cannot ask, and the word that completes level k takes it"""
    clause = W(C, lk(f'i{k}'))
    f = [step(j, [C, A[k]]) + ([W(W(A[k], A[k - 1]), W(clause, W(C, A[k])))] if j == k else []) for j in range(TOP, 0, -1)]
    verb = [W(clause, W(C, A[0]))] if k == 0 else [W(A[k], A[0])]
    return derived(f[:TOP - m] + [embedding.filler(m)] + f[TOP - m:] + [verb, [clause]])


WANT = {("V1 'n", 1): {"V1 'n X1"}, ("V1 'n", 2): {"V1 'n X2 X1"}, ("har V 'n", 2): {"har X2 X1 V 'n"},
        ('V1 Ola', 2): {'V1 Ola X2 X1', 'V1 X2 Ola X1', 'V1 X2 X1 Ola'}, ('hvem V1 med', 1): {'hvem V1 X1 med'}, ('hvem V1 med', 2): {'hvem V1 X2 X1 med'}}


def failures():
    wrong = [(w, n, orders(w, n)) for (w, n), want in WANT.items() if orders(w, n) != want]
    return wrong + [(k, m) for k in range(TOP) for m in range(TOP + 1) if leaves(k, m) != (m >= k)]


if __name__ == '__main__':
    for (w, n) in WANT:
        print(f'{w:14} {n} adverbs:', *sorted(orders(w, n)), sep='   ')
        extra = orders(w, n, True) - orders(w, n)
        if extra:
            print(' ' * 14, 'and if what lacks something can ask:', *sorted(extra), sep='   ')
    print('leaves a clause (rows: its level, columns: the level of the position)')
    for k in range(TOP):
        print('  ', k, *['yes' if leaves(k, m) else ' * ' for m in range(TOP + 1)])
    print('wrong:', failures())
