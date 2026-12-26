"""Research for the revision of the first paper: French and Italian clitics that ask for the verb, and climb by passing on. See ARROWS.md, finding 55.

All types are full types, and derives() of taken_only.py is the listener. The strings are those of romance.py.

A clitic asks for a phrase that lacks it:  (e -o f) -o f.   A noun lacks something, and so it follows what asks for it.
GROUP       me asks for lo first, and the two of them ask for one phrase that lacks both. After a verb that waits, me takes the verb and then asks for lo. French me le in the same way
AT ONCE     a verb that waits has to be taken by the next word
HOSTS       a clitic asks for a finite phrase, or in French an infinitive. In Italian infinitives and French imperatives, it takes a verb that waits
PASSING ON  auxiliaries, voglio and vuole:  i -o f  is also  (e -o i) -o (e -o f),  and so on.   Not non, veux, je and il
ADVERBS     pas and più take a participle, with passing on, or an infinitive (pas), or a finite verb that waits. A finite verb that waits can only be taken by these

python3 climbing.py [all]     all: every order of the words of every string"""
import sys
from itertools import permutations, product

import romance
from taken_only import derives

s = lambda name: ('y', name)                                                            # every phrase lacks something, so none can wait
F, I, P, C, M = map(s, ('f', 'i', 'p', 'c', 'm'))                                       # finite, infinitive, participle, clause, imperative
E, D, MOI, LO = ('x', 'e'), ('x', 'd'), ('x', 'moi'), ('x', 'lo')                       # noun phrases, moi, and lo or le in a group
LISTS = [('e',), ('d',), ('e', 'd')]                                                    # what clitics can be lacking


def lack(args, then):
    return (args[0], lack(args[1:], then)) if args else then


must = lambda t: ('!', t)
wait = lambda t: s('waiting ' + t[1])                                                   # what a verb that waits gives. Only a clitic or an adverb can take it


def verb(result, gives, waits=False, moi=False):
    """The types of a verb with an accusative, and a dative if it is a verb of giving. A dative noun phrase is left out."""
    r = wait(result) if waits else result
    rows = [lack(('e', 'd'), r), ('e', (MOI, r)) if moi else None, (E, ('d', r)), ('d', (E, r))] if gives else [('e', r), (E, r)]
    return [must(t) if waits else t for t in rows if t and not (waits and t == (E, ('d', r)) and result != F)]


def take(wants, gives, passing):
    return [(wants, gives)] + [(lack(a, wants), lack(a, gives)) for a in LISTS if passing]


def clitic(case, before, after):
    """before: what it precedes. after: what it takes when the verb has waited. An adverb can take the result, as in non vederlo più."""
    out = [((case, r), r) for r in before]
    for r in after:
        w = wait(r)
        for rest in ((lambda t: t), (lambda t: (E, t))) + (((lambda t: (MOI, t)),) if case == 'e' else ()):
            out += [(must((case, rest(w))), rest(r))]
        out += [(must((case, w)), must(s('waited ' + r[1])))]
    return out


def group(before, after):
    both = lambda r: lack(('e', 'd'), r)
    return [(LO, (both(r), r)) for r in before] + [(must(both(wait(r))), (LO, r)) for r in after]


def adverb(nonfinite, waited):
    out = [t for r in nonfinite for t in take(r, r, True)]
    for a in [('e',), ('d',), ('e', 'd'), (E,), (E, 'd'), ('d', E)]:
        out.append((must(lack(a, wait(F))), lack(a, F)))
    return out + [(must(s('waited ' + r[1])), r) for r in waited]


NOUN = [E]
ITALIAN = {
    'vedo': verb(F, 0) + verb(F, 0, True), 'dà': verb(F, 1) + verb(F, 1, True), 'vedere': verb(I, 0) + verb(I, 0, True), 'dare': verb(I, 1) + verb(I, 1, True),
    'visto': verb(P, 0), 'dato': verb(P, 1), 'Maria': NOUN, 'libro': NOUN, 'lo': clitic('e', [F], [I]) + [LO], 'me': clitic('d', [F], [I]) + group([F], [I]), 'mi': clitic('d', [F], [I]),
    'non': [(F, s('neg')), (I, I)], 'più': adverb([P], [I]), **{w: take(I, F, True) for w in ('voglio', 'vuole')}, **{w: take(P, F, True) for w in ('ho', 'ha')}}
FRENCH = {
    'vois': verb(F, 0) + verb(F, 0, True), 'donne': verb(F, 1) + verb(F, 1, True), 'voir': verb(I, 0), 'vu': verb(P, 0), 'donne!': verb(M, 1, True, moi=True),
    'Marie': NOUN, 'moi': [MOI], 'le': clitic('e', [F, I], [M]) + [LO], 'me': clitic('d', [F, I], [M]) + group([F, I], [M]),
    'pas': adverb([P], []) + [(I, I)], 'ai': take(P, F, True), 'veux': take(I, F, False), 'je': [(F, C)], 'il': [(F, C)]}
GOALS = {'it': (F, I, s('neg')), 'fr': (C, I, M)}


def derivable(sentence, language, lexicon=None, at_once=True):
    x = lexicon or {'it': ITALIAN, 'fr': FRENCH}[language]
    return any(derives(t, g, at_once=at_once) for t in product(*(x[w] for w in sentence.split())) if plausible(t) for g in GOALS[language])


def plausible(types):
    """A quick check before the search: every atom is wanted as often as it is given."""
    count = {}

    def go(t, sign):
        if isinstance(t, str):
            count[t] = count.get(t, 0) + sign
        elif t[0] == '!':
            go(t[1], sign)
        else:
            go(t[0], -sign)
            go(t[1], sign)
    for t in types:
        go(t, 1)
    return sum(v != 0 for v in count.values()) == 2                                     # only the goal is left, and what it lacks


def report(language, lexicon=None):
    bad = romance.BAD[language] + romance.EXTRA * (language == 'fr')
    return [x for x in romance.GOOD[language] if not derivable(x, language, lexicon)], [x for x in bad if derivable(x, language, lexicon)]


def reordered(language, at_once=True):
    """All orders of the words of each string: those derived here, and in the first paper."""
    judged = romance.GOOD[language] + romance.BAD[language] + romance.EXTRA
    for bag in sorted({tuple(sorted(x.split())) for x in judged if (language == 'fr') == bool(set(x.split()) & (set(FRENCH) - set(ITALIAN)))}, key=lambda b: (len(b), b)):
        every = [' '.join(o) for o in sorted(set(permutations(bag)))]
        yield {o for o in every if derivable(o, language, at_once=at_once)}, {o for o in every if romance.derivable(o, language)}


if __name__ == '__main__':
    for language in ('it', 'fr'):
        print(language, len(romance.GOOD[language]), 'good; lost and wrong:', report(language))
    x = {**ITALIAN, 'non': ITALIAN['non'] + take(I, I, True)[1:] + take(F, F, True)[1:]}
    print('Italian if non passes on:', report('it', x)[1], '| French if veux passes on:', report('fr', {**FRENCH, 'veux': take(I, F, True)})[1])
    x = {**ITALIAN, **{w: take(I, F, False) for w in ('voglio', 'vuole')}}
    print('Italian if voglio does not:', report('it', x)[0])
    if 'all' in sys.argv:
        for language in ('it', 'fr'):
            judged = set(romance.GOOD[language])
            for here, before in reordered(language):
                new, gone = here - judged, before - here
                if new or gone:
                    print(language, 'derived, not in the list:', sorted(new), '| derived before, not now:', sorted(gone))
