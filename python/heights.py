"""Research for the second paper: topics leave a finite clause, and clusters do not. See ARROWS.md, finding 31.

The system of brackets.py, where a domain now has a height, <>h A, and so does its opening bracket, [h. Two rules are new:
  Front     D, <>A                    becomes  D, ~A^h, B => C       if D is empty or ends in a bracket, and B => C is a position of height h
  Silent    D, ~A^h, E, A -o B        becomes  D, E, B               if no bracket in E is higher than h
~A is a silent A. It has to be used. All the other rules are as before, and nothing in them goes across a bracket. So only silent phrases can.
A position (B, C, h) is stipulated: a clause of type B, with a phrase in front of it, is a C.

python3 heights.py"""
from itertools import permutations

from brackets import functor, negative, same as same_atom
from open_lifting import avoids_213

CASE, CLAUSE, SPEECH, CLOSED = 1, 2, 3, 9                                                       # the heights. CLOSED: nothing leaves


def dia(a, h=CLOSED):
    return ('<>', a, h)


def same(a, b):
    return a == b or same_atom(a, b)


def arrive(t, s, positions):
    if not (functor(t) and negative(t[0])):
        yield s + (('f', t),), ()
    if s and s[-1][0] == '[' and not functor(t) and t[0] != '<>':
        for r, how in arrive(dia(t, s[-1][1]), s[:-1], positions):
            yield r, ('Close', *how)
    if t[0] == '<>' and (not s or s[-1][0] == '['):
        for b, c, h in positions:
            yield s + (('~', t, h), ('g', b, c)), ('Front',)
    if s and s[-1][0] == 'g' and same(t, s[-1][1]):
        for r, how in arrive(s[-1][2], s[:-1], positions):
            yield r, ('Meet', *how)
    if functor(t):
        highest = 0
        for i in range(len(s) - 1, -1, -1):
            if s[i][0] == '[':
                highest = max(highest, s[i][1])
            elif s[i][0] == '~' and s[i][2] >= highest and same(s[i][1], t[0]):
                for r, how in arrive(t[1], s[:i] + s[i + 1:], positions):
                    yield r, ('Silent', *how)
    i = len(s) - 1
    while i >= 0 and s[i][0] == 'g':
        i -= 1
    if i >= 0 and s[i][0] == 'f':
        found, rest = s[i][1], s[:i] + s[i + 1:]
        if functor(t) and same(found, t[0]):
            for r, how in arrive(t[1], rest, positions):
                yield r, ('Take', *how)
        if functor(found) and same(t, found[0]):
            for r, how in arrive(found[1], rest, positions):
                yield r, ('Lift', *how)
    if functor(t) and negative(t[0]):
        yield s + (('g', *t),), ('Predict',)


def heights_in(t):
    return set() if isinstance(t, str) else {t[2]} | heights_in(t[1]) if t[0] == '<>' else heights_in(t[0]) | heights_in(t[1])


def next_word(t, s, positions, most, brackets):
    """Any number of brackets can be opened before a word, up to most at the same time."""
    openings = [()]
    for _ in range(most - sum(i[0] == '[' for i in s)):
        openings += [(*o, ('[', h)) for o in openings for h in brackets if (*o, ('[', h)) not in openings]
    for o in openings:
        for r, how in arrive(t, s + o, positions):
            yield r, ('Open',) * len(o) + ('Word',) + how


def orders(lexicon, goal, most, positions=()):
    out, brackets = set(), set().union(*map(heights_in, lexicon.values()))

    def go(o, states):
        if len(o) == len(lexicon):
            if any(len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) for s in states):
                out.add(o)
            return
        for w in lexicon:
            if w not in o:
                new = {r for s in states for r, _ in next_word(lexicon[w], s, positions, most, brackets)}
                if new:
                    go((*o, w), new)
    go((), {()})
    return out


def show(t):
    return t if isinstance(t, str) else f'◇{t[2] if t[2] != CLOSED else ""}{show(t[1])}' if t[0] == '<>' else f'({show(t[0])} ⊸ {show(t[1])})'


def show_list(s):
    one = {'[': lambda i: f'[{i[1] if i[1] != CLOSED else ""}', 'f': lambda i: show(i[1]), '~': lambda i: f'~{show(i[1])}^{i[2]}', 'g': lambda i: f'{show(i[1])} ⇒ {show(i[2])}'}
    return ', '.join(one[i[0]](i) for i in s)


def proof(words, lexicon, goal, most, positions=()):
    """The first proof that is found, a line for each word, or None."""
    brackets = set().union(*map(heights_in, lexicon.values()))

    def go(k, s, lines):
        if k == len(words):
            return lines if len(s) == 1 and s[0][0] == 'f' and same(s[0][1], goal) else None
        for r, how in next_word(lexicon[words[k]], s, positions, most, brackets):
            done = go(k + 1, r, [*lines, (words[k], show_list(r), ', '.join(how))])
            if done:
                return done
    return go(0, (), [])


MAIN = ('l5', 'main', CLAUSE)                                                                   # the topic position of a main clause
OBJECTS = {'name': ({'B': 'd'}, 1), 'N Dem': ({'N': 'n0', 'Dem': ('n0', 'd')}, 2)}


def two_clauses(finite, noun, silent=None, height=CLAUSE):
    """X is an adverb of the higher clause, V1 its verb. V2 is the lower verb, with an object and, if the object is one word, a subject.
    silent: d, s2 or k, for the phrase that the verb has already, in which case it is not spoken."""
    wants = [x for x in ('s2', 'd') if x != silent and (x == 'd' or noun == 'name')]
    seen = 'm0'
    for x in wants:
        seen = (dia(x), seen)
    words = {'X': ('l0', 'l1'), 'V1': 'l0' if silent == 'k' else (dia('k', height) if finite else 'm0', 'l0')}
    if silent == 'k':
        return words
    words['V2'] = seen
    if 's2' in wants:
        words['S2'] = 's2'
    if finite:
        words['that'] = ('m0', 'k')
    return {**words, **OBJECTS[noun][0]} if 'd' in wants else words


def topics(finite, noun, height=CLAUSE):
    """(orders with a topic, those expected). Expected: first the topic, in one of its own orders, and then an order of the rest.
    Without its topic, the rest is ordered like any clause. The topic is the object, the subject, or the whole lower clause, if that is finite."""
    out = orders(two_clauses(finite, noun, height=height), 'main', 2, (MAIN,))
    expected = set()
    if height <= MAIN[2]:
        expected |= {n + r for n in orders(OBJECTS[noun][0], 'd', 0) for r in orders(two_clauses(finite, noun, 'd'), 'l5', 2)}
        if noun == 'name':
            expected |= {('S2', *r) for r in orders(two_clauses(finite, noun, 's2'), 'l5', 2)}
    if finite:
        clause = {w: t for w, t in two_clauses(finite, noun).items() if w not in ('X', 'V1')}
        expected |= {c + r for c in orders(clause, 'k', 1) for r in orders(two_clauses(finite, noun, 'k'), 'l5', 0)}
    return out, expected


def pieces(o, inner):
    at = sorted(o.index(w) for w in inner)
    return at[-1] - at[0] + 1 != len(at)


# Williams (2003), chapter 3: judgements from the book. Fixed orders. (sentence, good?, words, lexicon, goal, positions)
def german(wide, lower):
    """wen glaubst du (dass) Maria sieht. wide: the question is a main clause. lower: the height of the lowest clause."""
    lexicon = {'wen': 'e', 'du': 'du', 'Maria': 'm', 'ich': 'i', 'glaubst': (dia('du'), (dia('k', lower), 'l0')), 'sieht': (dia('e'), (dia('m'), 'k')),
               'frage': (dia('q', CLAUSE), (dia('i'), 'main'))}
    main, sub = ('l5', 'main', SPEECH), ('l5', 'q', CLAUSE)
    low = 'Maria sieht' if lower == CLAUSE else 'sieht Maria'
    return (f'wen glaubst du {low}' if wide else f'ich frage wen du glaubst {low}').split(), lexicon, 'main', 3, (main, sub)


def english(verb, height, position):
    lexicon = {'who': 'e', 'John': 'j', 'he': 'h', verb: (dia('k', height), (dia('j'), 'l0')), 'saw': (dia('e'), (dia('h'), 'k'))}
    return f'who John {verb} he saw'.split(), lexicon, 'main', 2, (('l5', 'main', position),)


def raising(finite):
    lexicon = {'John': 'j', 'Bill': 'b', 'seems': (dia('k', CLAUSE) if finite else 'k', 'l0'), 'saw': (dia('b'), (dia('j'), 'k'))}
    return 'John seems saw Bill'.split(), lexicon, 'main', 2, (('l5', 'main', CASE),)


BOOK = (
    ('Wen glaubst du [dass Maria sieht]', True, german(True, CLAUSE)),
    ('Wen glaubst du [sieht Maria]', True, german(True, SPEECH)),
    ('Ich frage mich [wen du glaubst [dass Maria sieht]]', True, german(False, CLAUSE)),
    ('Ich frage mich [wen du glaubst [sieht Maria]]', False, german(False, SPEECH)),
    ('Who does John think [he saw]', True, english('think', CLAUSE, CLAUSE)),
    ('Who did John exclaim [he saw]', False, english('exclaim', SPEECH, CLAUSE)),
    ('John seems to have seen Bill', True, raising(False)),
    ('John seems [that saw Bill]', False, raising(True)),
)


if __name__ == '__main__':
    for finite, noun, height in ((True, 'N Dem', CLAUSE), (False, 'N Dem', CLAUSE), (False, 'name', CLAUSE), (True, 'name', CLAUSE), (True, 'name', SPEECH)):
        found, expected = topics(finite, noun, height)
        print(f'Object ({noun}), lower clause', f'finite, of height {height}:' if finite else 'infinitive:', len(found), 'orders with a topic, the expected ones:', found == expected)
    for finite in (True, False):
        rest = orders(two_clauses(finite, 'name', 'd'), 'l5', 2)
        print('Without the topic, the lower', 'finite clause' if finite else 'infinitive', 'is in pieces in', sum(pieces(o, ('S2', 'V2', 'that') if finite else ('S2', 'V2')) for o in rest), 'of', len(rest))
    for name, good, case in BOOK:
        print(f'{"" if good else "*"}{name}: derived: {proof(*case) is not None}')
    words, lexicon = 'N Dem V1 that V2 X', two_clauses(True, 'N Dem')
    print(f'\nA proof of {words}:')
    for line in proof(words.split(), lexicon, 'main', 2, (MAIN,)):
        print('  {:5} ⊢  {:75} {}'.format(*line))
