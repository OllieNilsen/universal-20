"""The Norwegian clauses with movement, in the spirit of Abels and Neeleman (2012). This is an extension made for the comparison, not their own analysis.

As in the noun phrase, what moves to the left within the clause contains the verb. No remnant of the verb phrase moves.
The verb phrase is the verb with its objects (the indirect one first) and a particle phrase at any height. The rest is merged above it, by the hierarchy; the subject at any height
among the adverbs. Verb-second is as in the other versions: the finite verb moves to the second position, and a topic or a part of the verb phrase with the verb to the first.

python3 movement.py    the score, what each rule does, and a comparison with typed_clauses.py"""
from itertools import permutations

from judgements import D, NEW

RULES = {
    'right': 'objects are merged on the right',
    'left': 'auxiliaries, subjects and adverbs are merged on the left',
    'in order': 'the indirect object is merged above the direct one',
    'low subject': 'the subject is merged at any height among the adverbs',
    'only VP': 'what moves is the verb with (some of) its objects, and no adverb or auxiliary',
    'emptied': 'a verb phrase can only move past an adverb if the verb then leaves it',
    'subject': 'the verb phrase does not move past the subject',
    'leaning': 'a weak pronoun directly follows a verb or a noun phrase',
    'particle': 'an object does not directly follow a particle phrase',
    'stranded': 'a fronted verb does not leave a full object behind',
    'reversed': 'two weak pronouns can be reversed in front of an adverb if the verb has left them',
    'focus': 'a finite verb can stop below a focus particle, instead of moving to the second position',
}
ALL = frozenset(RULES)


def leans(words):
    """No weak pronoun is first, or after an adverb or a particle phrase."""
    return not any(w[-1] == 'w' and (i == 0 or words[i - 1][0] in 'afxCPGU') for i, w in enumerate(words))


def after_particle(words):
    """Does an object directly follow a particle phrase? (*Ola la på bordet boka ikke)"""
    return any(a[0] in 'PGU' and b[0] in 'IO' for a, b in zip(words, words[1:]))


def orders(bag, on=ALL):
    """All orders of these words that are derived."""
    bag = list(bag)
    has = lambda b: [w for w in bag if w[0] == b]
    objects, subject, particle = has('I') + has('O'), has('S'), has('P')
    aux = sorted(w for w in has('v') if w != 'v9')
    adverbs = sorted((w for w in bag if w[0] in 'af'), key=lambda w: int(w[1:]))                # outermost first
    embedded, x, out = 'C' in bag, 'x' in bag, set()
    moved_verb = 'v9' if not aux else aux[0]
    leaves = lambda top: not embedded and (not aux or top == 'verb')                           # does the main verb leave the verb phrase?

    vps = set()
    for objects, k in [(os, k) for os in ([objects] if 'in order' in on else [objects, objects[::-1]]) for k in (range(len(objects) + 1) if particle else [0])]:
        body = objects[:k] + particle + objects[k:]
        vps.add(('v9', *body))
        if 'right' not in on:                                                                   # each object on either side
            for side in range(1, 2 ** len(objects)):
                left = [o for i, o in enumerate(objects) if side >> i & 1]
                vps.add((*left[::-1], 'v9', *[w for w in body if w not in left]))

    def edges(phrase, piece, top):
        """Leave the phrase, or move the verb with part of its phrase to the edge. piece: (start, end) of the words that can move with the verb."""
        yield phrase, piece
        a, b = piece
        if a == 0 or ('emptied' in on and not leaves(top)):
            return
        if 'subject' in on and any(w[0] == 'S' for w in phrase[:a]):
            return
        v = phrase.index('v9')
        for e in range(v + 1, b + 1):
            yield phrase[a:e] + phrase[:a] + phrase[e:], (0, e - a)
        if 'only VP' not in on:
            for s in range(1, a):
                yield phrase[s:] + phrase[:s], (0, len(phrase) - s)

    for top in ['x'] if x else ['C'] if embedded else ['noun'] + ['verb'] * bool(aux):
        for vp in vps:
            for height in range(len(adverbs) + 1) if subject and 'low subject' in on else [0]:
                spine = adverbs[:height] + subject + adverbs[height:] + aux                       # outermost first
                states = {(vp, (0, len(vp)))}
                for w in reversed(spine):
                    new = set()
                    for phrase, (a, b) in states:
                        new |= set(edges((w,) + phrase, (a + 1, b + 1), top)) if w[0] != 'v' else {((w,) + phrase, (a + 1, b + 1))}
                        if 'left' not in on:
                            new |= {(phrase + (w,), (a, b))}
                    states = new
                for phrase, _ in states:
                    if embedded:
                        out.add(('C', *phrase))
                        continue
                    variants = {phrase}
                    if 'reversed' in on and not aux:
                        for i in range(len(phrase) - 2):
                            if phrase[i][0] == 'I' and phrase[i + 1][0] == 'O' and phrase[i][-1] == phrase[i + 1][-1] == 'w' and phrase[i + 2][0] in 'af':
                                variants.add(phrase[:i] + (phrase[i + 1], phrase[i]) + phrase[i + 2:])
                    for p in variants:
                        fronts = []
                        if top == 'verb':                                                        # the verb, with any of what follows it in its phrase
                            v = p.index('v9')
                            for e in range(v + 1, len(p) + 1):
                                if all(w[0] in 'IOP' for w in p[v + 1:e]):
                                    fronts.append((p[v:e], p[:v] + p[e:]))
                        elif top == 'x':
                            fronts.append((('x',), p))
                        else:
                            fronts += [((w,), tuple(u for u in p if u != w)) for w in p if w[0] in 'SIO']
                        for front, rest in fronts:
                            if top == 'verb' and 'stranded' in on and any(w in ('I', 'O') for w in rest):
                                continue
                            r = tuple(u for u in rest if u != moved_verb)
                            out.add(front + (moved_verb,) + r)
                            if 'focus' in on and not aux:                                         # below a focus particle, with only adverbs above it
                                for i, w in enumerate(r):
                                    if w[0] == 'f' and all(u[0] in 'af' for u in r[:i]):
                                        out.add(front + r[:i + 1] + (moved_verb,) + r[i + 1:])
    return {o for o in out if ('leaning' not in on or leans(o)) and ('particle' not in on or not after_particle(o))}


def derivable(words, on=ALL):
    return tuple(words) in orders(words, on)


import typed_clauses as typed
import words
from words import TESTS
DATA = [(n, g, tuple(w)) for n, g, w in D + NEW] + [('extra', g, tuple(s.split())) for g, s in TESTS if 'G' not in s]
# The generalization itself: no object shift if the verb stays in the verb phrase. (at jeg så 'n ikke, jeg har sett 'n ikke, jeg har sett Ola ikke)
DATA += [('holmberg', 0, tuple(s.split())) for s in ('C S v9 Ow a4', 'C S v9 O a4', 'S v1 v9 Ow a4', 'S v1 v9 O a4')]
DATA += [('particle', 0, tuple('S v9 P O a4'.split()))]                                      # Ola la på bordet boka ikke


VERSION_1 = typed.ALL - {'one lift'}
VERSION_3B = words.ALL - {'passed', 'weak first', 'weak topic'} | {'particle'}


def lifting(words, on=VERSION_1):
    """Version 1 with the statement on leaning, which takes the place of one lift."""
    return leans(words) and bool(typed.derivable(tuple(words), on))


def sides(ws, on=VERSION_3B):
    """Version 3b with the statement on leaning, which takes the place of three of its own, and the one on particle phrases."""
    return leans(ws) and not ('particle' in on and after_particle(ws)) and bool(words.derive(ws, on - {'particle'}))


def wrong(on=ALL, f=derivable):
    return [(n, '*' * (not g) + ' '.join(w)) for n, g, w in DATA if bool(f(w, on)) != bool(g)]


if __name__ == '__main__':
    print(len(DATA) - len(wrong()), 'of', len(DATA), wrong())
    for r in RULES:
        print(f'without "{r}":', [y for y in wrong(ALL - {r}) if y not in wrong()][:7])
    for name, f, on in ('version 1', lifting, VERSION_1), ('version 3b', sides, VERSION_3B):
        print(name, 'with leaning:', wrong(on, f), {r: len(wrong(on - {r}, f)) for r in sorted(on)})
    for bag in ('S v9 Ow a4', 'S v9 O a4', 'S v1 v9 Ow a4', 'S v1 v9 O a4', 'C S v9 Ow a4', 'x v9 S O a4', 'x v9 S Ow a4', 'S v1 v2 v9 Ow a4', 'x v9 S I O a4', 'S v1 v9 I O', 'O v1 S P v9 a4', 'S v9 f3 O a4', 'x v9 S Iw O a4', 'S v1 v9 I Ow a4', 'S v1 v9 P Ow a4', 'S v9 O P a4'):
        a, b = orders(bag.split()), {p for p in permutations(bag.split()) if typed.derivable(p)}
        print(bag, '| both', len(a & b), '| only here', [' '.join(p) for p in sorted(a - b)], '| only typed_clauses', [' '.join(p) for p in sorted(b - a)])
