"""The third possibility (b): every word says on which side it wants its argument, and lifting is not used for order.

A category is an atom (name, level) or (result, side, argument, passed). '/' wants its argument on the right, '\\\\' on the left.
'passed' is 1 if another word has passed the slot on, so that only a topic or a remnant can fill it, and 2 if it was meant for the topic from the start.
Atoms: L nonfinite or auxiliary phrase, V a finite main verb with its arguments, G the same with an adverb after it, H with a focus particle before it, F a clause with a
finite auxiliary. A remnant T \\\\ Z is a phrase that still looks left for its verb: [Ola], [jeg 'a], [ikke Ola].

Norwegian:
  verb           can leave out the argument that is the topic; it takes its objects on the right, the indirect object first; a finite main verb takes its subject on the right before them
  auxiliary, C   on the right
  high subject   on the right (only where there is an auxiliary or C)
  adverb         a nonfinite phrase or a focus phrase on the right; a bare finite verb phrase on the left; a remnant (or another
                 adverb that looks left) on the right; a bare remnant on the left
  focus          like an adverb, or a finite verb phrase on the right
  P, G, U        a verb phrase on the left; G one without its object, U a complete one
Four things are said about noun phrases: see RULES.
A topic, or a fronted verb phrase, fills the one slot that is left in the clause.

python3 words.py    the score, what each rule does, and a comparison with typed_clauses.py"""
from functools import cache
from itertools import permutations

from judgements import D, GAPS, NEW

RULES = {
    'passed': 'a slot that has been passed on is filled by a topic only',
    'weak first': 'an adverb does not take a remnant on its right that begins with a weak pronoun',
    'finite': 'a full object is lifted only over a finite verb',
    'weak topic': 'a weak pronoun is no topic',
    'waiting': 'a finite verb can wait and look left for weak pronouns; it lands above an adverb',
}
ALL = frozenset(RULES)
ENTITY = {'S': 'n', 'I': 'd', 'O': 'e'}
functor = lambda c: len(c) == 4
remnant = lambda c: functor(c) and c[1] == '\\'


def head(c):
    return head(c[0]) if functor(c) else c


def rehead(c, new, passing=False):
    """The same category with another head. passing: its open slots have been passed on."""
    return (rehead(c[0], new, passing), *c[1:3], max(passing and c[1] == '/', c[3])) if functor(c) else new


def slots(c):
    out = []
    while functor(c):
        out.append(c[1:])
        c = c[0]
    return out


def frame(top, args):
    for a in reversed(args):
        top = (top, '/', a, False)
    return top


def fits(have, want, same=False):
    if functor(have) and functor(want):
        return have[1:3] == want[1:3] and ((have[3] == 2) == (want[3] == 2) if same else have[3] < 2) and fits(have[0], want[0], same)
    return not functor(have) and not functor(want) and have[0] == want[0] and have[1] <= want[1]


FRAMES = [tuple(a for a in 'nde' if a in keep) for keep in ('', 'n', 'd', 'e', 'nd', 'ne', 'de', 'nde')]


def derive(words, on=ALL):
    """All categories of the sentence as a clause."""
    words = tuple(words)
    if 'C' in words[1:] or 'x' in words[1:]:
        return False
    aux = sorted(w for w in words if w[0] == 'v' and w != 'v9')
    embedded, finite = words[0] == 'C', not aux and words[0] != 'C'

    def level(w):
        return 20 - int(w[1:]) if w[0] == 'v' else 30 - int(w[1:])

    def ahead(w, c, weak):
        """The category of w with a phrase of category c on its right, w being the functor."""
        name, h = head(c)
        b = w[0]
        if b == 'v' and w != 'v9':                                                           # auxiliary
            if name == 'L' and not embedded and w == aux[0]:
                yield rehead(c, ('F', 39), True)
            elif name == 'L' and h < level(w):
                yield rehead(c, ('L', level(w)), True)
        elif b in 'af' and h < level(w):
            k = level(w)
            if remnant(c) and not (weak and 'weak first' in on):
                yield rehead(c, ('L' if name == 'L' else 'G', k), True)
            elif not remnant(c) and name in 'LH':
                yield rehead(c, (name, k), True)
            elif not remnant(c) and b == 'f' and name in 'VG':
                yield rehead(c, ('H', k), True)
        elif b == 'S' and not finite and name == 'L':                                        # high subject
            yield rehead(c, ('L', max(h, 19.5) + .5), True)

    def behind(w, c):
        """The category of w with a phrase of category c on its left, w being the functor."""
        name, h = head(c)
        b = w[0]
        if b in 'af':
            if name == 'V' and not remnant(c):
                yield rehead(c, ('G', level(w)), True)
            elif remnant(c) and h == 10:
                yield rehead(c, ('L' if name == 'L' else 'G', level(w)), True)
        elif b in 'PGU' and not remnant(c) and (name in 'VG' or h == 10):
            wants = [a for _, a, _ in slots(c)]
            if b == 'P' or b == 'U' and not wants or b == 'G' and 'e' in wants:
                yield rehead(c, (name, h), True)

    def raised(w, below):
        """A noun phrase that looks left for a verb that wants it, in front of a remnant that wants a verb `below`, or on its own."""
        name = head(below)[0]
        return name == 'V' or name == 'L' and w[0] != 'S' and (w[-1] == 'w' or 'finite' not in on)

    @cache
    def build(i, j):
        """{(category, begins with a weak pronoun)}"""
        out = set()
        if j - i == 1:
            w = words[i]
            if w == 'v9':
                for f in FRAMES:
                    if finite or 'n' not in f:
                        top = ('V' if finite else 'L', 10)
                        out.add((frame(top, f), False))
                        t = ENTITY.get(words[0][0])                                            # wanted last, by the topic
                        if t in f:
                            out.add((frame((top, '/', t, 2), [a for a in f if a != t]), False))
            elif w[0] in 'SIO':
                for top in (('V', 10), ('L', 10)):
                    for f in FRAMES:
                        if f and f[0] == ENTITY[w[0]]:
                            for t in {None, ENTITY.get(words[0][0])} - {*f} if i else ():
                                below = frame(top if t is None else (top, '/', t, 2), f[1:])
                                if raised(w, below):
                                    out.add(((below, '\\', (below, '/', f[0], False), False), w[-1] == 'w'))
            if w[0] in 'af' and finite:                                                        # wants a finite verb phrase on its left
                for f in FRAMES:
                    for t in (None, 'n', 'd', 'e'):
                        z = frame(('V', 10) if t is None else (('V', 10), '/', t, 2), f)
                        out.add(((rehead(z, ('G', level(w)), True), '\\', z, False), False))
            if w[0] in 'afvS' and w != 'v9' and not (w[0] == 'S' and finite):                  # wants a verb phrase, which may be the fronted one
                for h in range(10, 31):
                    for c in ahead(w, ('L', h), False):
                        out.add(((c, '/', ('L', h), True), False))
            return out
        w = words[i]
        for c, weak in build(i + 1, j):
            for d in ahead(w, c, weak):
                out.add((d, False))
            if w[0] in 'SIO' and remnant(c) and raised(w, c[2]):
                z = (c[2], '/', ENTITY[w[0]], False)
                if tuple(a for _, a, m in slots(z) if m < 2) in FRAMES:                                 # the arguments are wanted in order
                    out.add(((c[0], '\\', z, False), w[-1] == 'w'))
        w = words[j - 1]
        for c, weak in build(i, j - 1):
            for d in behind(w, c):
                out.add((d, weak))
            if w[0] in 'SIO' and functor(c) and c[1] == '/' and c[2] == ENTITY[w[0]] and not (c[3] and 'passed' in on):
                out.add((c[0], weak))
        for k in range(i + 1, j):                                                              # a verb phrase and the remnant that looks for it
            for r, _ in build(k, j):
                if remnant(r):
                    for c, weak in build(i, k):
                        if not remnant(c) and fits(c, r[2], True) and head(c)[0] == 'V':
                            out.add((r[0], weak))
        if 'waiting' in on and finite and words[i] == 'v9' and words[j - 1][0] in 'af':
            inner = words[i + 1:j - 1]
            if inner[:1] == ('S',):
                inner = inner[1:]
            if inner in (('Ow',), ('Iw',), ('Ow', 'Iw')):
                out.add((('G', level(words[j - 1])), False))
        return out

    n, first = len(words), words[0]
    clause = lambda c: not functor(c) and c[0] in 'VGHF' and (c[0] == 'F') == bool(aux)
    if embedded:
        return any(not functor(c) and c[0] == 'L' for c, _ in build(1, n))
    if first == 'x' or first[0] == 'S' and (first == 'S' or 'weak topic' not in on):
        if any(clause(c) and (first == 'x' or 'S' not in ''.join(words[1:])) for c, _ in build(1, n)):
            return True
    if first[0] in 'SIO' and (len(first) == 1 or 'weak topic' not in on):
        return any(functor(c) and c[1:3] == ('/', ENTITY[first[0]]) and clause(c[0]) for c, _ in build(1, n))
    if first == 'v9' and aux:
        k = words.index(aux[0])
        return any(functor(r) and clause(r[0]) and not remnant(c) and head(c)[0] == 'L' and fits(c, r[2]) for r, _ in build(k, n) for c, _ in build(0, k))
    return False


TESTS = [(1, 'I v1 S v9 O'), (1, 'v9 v1 S a4 v2 Ow'), (0, 'v9 v1 S v2 Ow a4'), (0, 'v9 S v1 a4 O'), (0, 'Ow v1 S a4 v9'), (1, 'S v9 Ow Iw a4'), (0, 'S v1 a4 v9 Ow Iw'), (0, 'x v9 S O Iw a4'),
         (0, 'v9 v1 S Ow Iw a4'), (1, 'v9 O v1 S a4'), (1, 'O v1 S a4 v9 G'), (0, 'S v1 a4 v9 G Ow'), (1, 'v9 v1 a4 S Ow'), (0, 'x v9 S a4 Ow')]


def wrong(on=ALL):
    return [(n, '*' * (not g) + ' '.join(w)) for n, g, w in D + NEW + GAPS + [('extra', g, s.split()) for g, s in TESTS] if derive(w, on) != bool(g)]


if __name__ == '__main__':
    print(len(D + NEW + GAPS + TESTS) - len(wrong()), 'of', len(D + NEW + GAPS + TESTS), '; wrong:', wrong())
    for r in RULES:
        print(f'without "{r}":', [x for x in wrong(ALL - {r}) if x not in wrong()])
    import typed_clauses as typed
    for bag in ('S v9 Ow a4', 'S v9 O a4', 'S v1 v9 Ow a4', 'S v1 v9 O a4', 'C S v9 Ow a4', 'C S v9 O a4', 'x v9 S O a4', 'x v9 S Ow a4', 'S v1 v2 v9 Ow a4', 'x v9 S I O a4', 'x v9 Sw Iw Ow', 'S v1 v9 I O', 'x v1 S v9 O a4',
                'O v1 S P v9 a4', 'S v9 f3 O a4', 'S v9 Ow a2 a4', 'x v9 S Iw O a4', 'x v9 S Ow a2 a4', 'S v1 v9 I Ow a4', 'S v1 v9 Iw O a4', 'S v1 v9 P Ow a4', 'O v1 S v9 a4', 'S v1 v2 v9 O a4', 'C S v1 v9 Ow a4', 'S v9 O P a4'):
        a, b = [{p for p in permutations(bag.split()) if f(p)} for f in (derive, typed.derivable)]
        print(bag, '| both', len(a & b), '| only here', [' '.join(p) for p in sorted(a - b)], '| only typed_clauses', [' '.join(p) for p in sorted(b - a)])
