"""Research for the second paper: what if what is shared comes last? See ARROWS.md, finding 112. This tests it.

In shared_parts.py, what is shared was heard before everything that takes it. Then there is no Right Node Raising, as in Peter likes, and Susan hates, this book. But a listener has two
things to keep track of: what has been heard, and what is still lacking. Here, the latter can be shared as well:

LAST       what is shared was heard before everything that takes it, or is heard after everything that takes it
MEANWHILE  while something is lacking, whatever is heard is part of it, or of something begun in the meantime that lacks it, too
ONCE       what is lacking already is not lacking anew when something else lacks it

MEANWHILE is about what a functor lacks, and about the rest of a domain that has been begun. If nothing is shared, it says the same as axioms 7 and 8 of finding 108. Closed domains
need a neighbour only for what was heard before them, so islands do not matter for what comes last. What comes last need not be complete. What comes first has to be, but this follows
from axiom 7: if it lacked something that it does not get, it would have to be taken at once.

python3 shared_last.py [seconds] [seed]"""
import random
import sys
import time
from functools import lru_cache

import equivalence
import parts_and_time as p
import shared_parts as q
from at_once import functor
from boxes import is_box
from shared_parts import A, C, G, N, P, RC, SAY, T, TO, V, W, WHO, b, closed, complete, e, fin, m, n, next_word, top, v1, v2, v3, within, x

ALL = ('last', 'meanwhile', 'once')
after = lambda i: -1 << i + 1                                                           # all the words after word i
first = lambda s: (s & -s).bit_length() - 1


def good(y, on=ALL):
    """The conditions, for a whole structure from shared_parts.py."""
    parts, domains = [w for w in y if w[0] != '[]'], [w[1] for w in y if w[0] == '[]']
    if len({(f, t) for f, _, t in parts}) < len(parts):                                  # a functor is used once
        return False
    takers = {}
    for f, a, _ in parts:
        takers.setdefault(a, set()).add(f)
    shared = {z: sorted(fs, key=lambda f: (max(top(f), top(z)), f)) for z, fs in takers.items() if len(fs) > 1}
    last = {z: min(map(top, fs)) for z, fs in shared.items() if all(top(f) < top(z) for f in fs)} if 'last' in on else {}      # z is lacking from this word on
    for z, fs in shared.items():                                                         # FIRST and OPEN from shared_parts.py
        if z not in last and (any(top(z) > top(f) for f in fs) or not all(
                any(within(z, g) and within(f | z, a) and top(g) < max(top(f), top(z)) for g, a, _ in parts) for f in fs[1:])):
            return False
    things = {s for f, a, _ in parts for s in (f, a, f | a)}

    def known(z, i):
        """Has z been heard before word i, or has it been lacking since before?"""
        return top(z) < i or 'once' in on and z in last and last[z] < i

    def abroad(s):
        """What s shares with something outside of it."""
        return [z for z, fs in shared.items() if within(z, s) and z != s and any(not within(f | z, s) for f in fs)]

    def own(s):
        """s without what it shares with something outside of it, if that was known when the rest of s was begun."""
        rest = s
        while old := next((z for z in abroad(s) if rest & z and rest & ~z and known(z, first(rest & ~z))), 0):
            rest &= ~old
        return rest

    def foreign(a, new, i):
        """a is lacking from word i on, until everything new in it has been heard. Is there a word in between that should not be there?"""
        between = after(i) & ~after(top(new)) & ~a if new and top(new) > i and not (last and 'meanwhile' not in on) else 0
        for d in things if between else ():
            start = first(own(d))
            if start > i and within(a & after(start - 1), d):
                between &= ~d
        return bool(between)

    for f, a, t in parts:
        if functor(t[0]) and t[0][0] != 'has' and top(a) < top(f):                       # a is taken as it is. Then f must have been heard
            return False
        new = a
        for z in last:
            if within(z, a) and known(z, top(f)):
                new &= ~z
        if foreign(a, new, top(f)):
            return False
    for d in domains:
        if foreign(d, own(d), first(own(d))):
            return False
        need = [z for z in abroad(d) if not any(within(z, w) for w in abroad(d) if w in last)]       # ISLAND from shared_parts.py, for what does not come last
        around = [f | a for f, a, t in parts if within(d, f | a) and d != f | a and complete(t[1])]
        if need and around:
            least = min(around, key=int.bit_count)
            if not all(any(within(f | z, least) and not within(f | z, d) for f in shared[z]) for z in need):
                return False
    return True


@lru_cache(None)
def structures(words, goal, on=ALL):
    return [y for y in q.chart(words, last='last' in on).get(((1 << len(words)) - 1, goal), ()) if good(y, on)]


def derives(words, on=ALL):
    return bool(structures(tuple(words), 'r' if C in words else 's', on))


# ---------------------------------------------------------------------------- the sentences
# The types are those of shared_parts.py. A clause that is a conjunct has the type c, and the conjuncts before the last one make up a list, cs. What joins two phrases takes the second one
# first, but clauses can be taken in either order. In Norwegian, I leave out how a verb phrase gets to the front, and how the finite verb gets in front of aldri. Also left out are
# sentences where a functor would have to be shared because it comes first, and those with ellipsis or where the two gaps need different forms.
# B is Belk, Neeleman and Philip (2023), K is Kimura (2020), M is Milward (1994), V is de Vries (2015), MSW is Moortgat, Sadrzadeh and Wijnholds (2020), and N is Nilsen (2003). ON is what
# Øystein Nilsen added when he asked about this: heavy NP shift, and one more fronted verb phrase. They have the same types and the same judgments as the examples from 2003.
AND, COMMA, LAST_AND, OR = fin('c', 'c', 's'), fin('c', 'cs', closed('cs')), fin('c', 'cs', 's'), lambda k, l, o='o': fin(l, k, o)
TT = lambda s, k=1, c='c': (f'v{k}', (s, closed(c)))                                     # tense in a conjunct
LIGHT, FIRST, YEAR = lambda k=1: (f'v{k}', f'v{k}'), ('g', 'g'), ('s', closed('c'))      # an adverb in the verb phrase; først, which belongs to the adjunct; an adverb of the clause
NP = lambda k: [A(closed(k)), n, RC]                                                    # a man who _
WHOLE = ('w', ('n', 'n'))                                                               # who, if the verb phrase has an adverb
HENNE, HER = ('y', 'x'), ('y', 'm')                                                      # an object that lacks something, and another one
SENTENCES = {
    'coordination': [
        ('Peter likes _, and Susan hates _, this book', [b, TT(b), V(x), AND, m, TT(m, 2), V(x, 2), x], 'V 4, 63, B 2a, 13a, 29, 38, K 1'),
        ('Sally might be _, and everyone believes Sheila definitely is _, scintillating', [b, TT(b), V('a'), AND, m, TT(m, 2), SAY(2), e, T(e, 3), V('a', 3), 'a'], 'V 60a'),
        ('Peter may perhaps _, and Susan will definitely _, buy this book', [b, TT(b), LIGHT(), AND, m, TT(m), LIGHT(), v1], 'V 60b, 64d, B 42c, K 13b'),
        ('This year Mary will _, and next year Sue may _, publish a book', [YEAR, b, T(b), AND, YEAR, m, T(m), v1], 'B fn. 3a'),
        ('*Mary will _ this year, and Sue may publish a book next year', [b, T(b), YEAR, AND, m, T(m), v1, YEAR], 'B fn. 3b'),
        ('Mary admires _ and Sue thinks she likes _ Peter', [b, TT(b), V(x), AND, m, TT(m, 2), SAY(2), e, T(e, 3), V(x, 3), x], 'M 17b'),
        ('John knows a man who likes _, and Peter knows a woman who hates _, the prime minister',
         [b, TT(b), V('k'), A(closed('k')), n, RC, AND, m, TT(m, 2), V('l', 2), A(closed('l')), n, RC, x], 'V 61, B 4b, K 2, 7'),
        ('Peter likes _, Susan admires _, Mike hates _, and John detests _, the prime minister',
         [b, TT(b, 1, 'cs'), V(x), COMMA, m, TT(m, 2), V(x, 2), COMMA, e, TT(e, 3), V(x, 3), LAST_AND, 'f', TT('f', 4), V(x, 4), x], 'V 62a'),
        ('*Peter likes _, Susan admires the president, Mike hates _, and John detests _, the prime minister',
         [b, TT(b, 1, 'cs'), V(x), COMMA, m, TT(m, 2), V('h', 2), 'h', COMMA, e, TT(e, 3), V(x, 3), LAST_AND, 'f', TT('f', 4), V(x, 4), x], 'V 62b'),
        ('Yesterday Mary found a solution to _, and next year John will write a book about _, one of the great unsolved problems of syntax',
         [YEAR, b, T(b), V('k'), A('k'), N, P(x), AND, YEAR, m, T(m, 2), V('l', 2), A('l'), N, P(x), x], 'B 3a'),
        ('*Mary found a solution to _ yesterday, and John will write a book about _ next year, one of the great unsolved problems of syntax',
         [b, T(b), V('k'), A('k'), N, P(x), YEAR, AND, m, T(m, 2), V('l', 2), A('l'), N, P(x), YEAR, x], 'B 3b'),
        ('John wonders when Bob Dylan wrote _, and Mary wants to know when he recorded _, his great song about the death of Emmett Till',
         [b, TT(b), V('k'), ('s', closed('k')), m, T(m, 3), V(x, 3), AND, e, TT(e, 2), V('l', 2), ('s', closed('l')), 'f', T('f', 4), V(x, 4), x], 'B 4a'),
        ("Josh got angry after he discovered _, and Willow quit after she found out about _, the company's policy",
         [b, TT(b), v1, q.B(), m, T(m, 3), V(x, 3), AND, e, TT(e, 2), v2, q.B(2), 'f', T('f', 4), V(x, 4), x], 'B 4c'),
        ("Jane talked about _, but Frank didn't talk about _, the achievements of the syntax students", [b, TT(b), V('p'), P(x), AND, m, TT(m, 2), V('p', 2), P(x), x], 'B 7a'),
        ('John bought _, and Bill gave _, a book about opera to Mary', [b, TT(b), V(x), AND, m, TT(m, 2), fin(x, 'q', v2), x, TO(e), e], 'B 8, 99a'),
        ('*John bought _ for Mary and Bill wrapped _, a book about opera', [b, TT(b), fin(x, 'q', v1), TO(e), e, AND, m, TT(m, 2), V(x, 2), x], 'B 99b'),
        ('Mary is proud that John _, and Sue is glad that Bill _, have traveled to Cameroon', [b, TT(b), SAY(), ('f', 's'), AND, m, TT(m, 2), SAY(2), ('f', 's'), 'f'], 'B 12a, V 65b'),
        ('Mary flattered _, and Bill disparaged _, John excessively', [b, ('w', (b, closed('c'))), V(x), AND, m, ('w', (m, closed('c'))), V(x), x, (v1, 'w')], 'B 48'),
        ("*John likes _, but opera is the bane of Mary's life", [b, TT(b), V(x), AND, x, TT(x, 2), v2], 'B p. 33'),
        ('I met a man who likes _, and a woman who dislikes _, opera', [b, T(b), V('o'), *NP('k'), OR('k', 'l'), *NP('l'), x], 'B 69a'),
        ('Some nurse gave a flu shot to _, and administered a blood test for _, every patient',
         [b, T(b), fin(e, 'q', closed(v2)), e, TO(x), OR(v2, v3, v1), fin('f', 'q', closed(v3)), 'f', TO(x), x], 'K 6'),
        ('*A man who loves _ danced, and a woman who hates _ went home, a book by Kafka', [A(closed('k')), n, RC, TT('k'), v1, AND, A(closed('l')), n, RC, TT('l', 2), v2, x], 'K 10'),
        ("*John gave _, but Bill didn't give _, a present to Mary", [b, TT(b), V(x), AND, m, TT(m, 2), fin(x, 'q', v2), x, TO(e), e], 'K 13a'),
        ('Which animal did John say that Mary knows a man who wrote _, and a woman who published _, an encyclopedia about _',
         WHO + [SAY(), m, T(m, 2), V('o', 2), A(closed('k')), n, ('i', ('n', 'n')), OR('k', 'l'), A(closed('l')), n, ('i', ('n', 'n')), A('i'), N, P(x)], 'K 19'),
        ('John gave _ _ and Peter lent _ _ Mary some books', [b, TT(b), fin('y', x, v1), AND, m, TT(m, 2), fin('y', x, v2), 'y', x], 'M 3a'),
        ('John gave Mary _ and Peter lent George _ some books', [b, TT(b), fin(e, x, v1), e, AND, m, TT(m, 2), fin('f', x, v2), 'f', x], 'M 3b'),
        ('John gave Mary some _ and Peter lent George many _ books', [b, TT(b), fin(e, 'k', v1), e, A('k'), AND, m, TT(m, 2), fin('f', 'l', v2), 'f', A('l'), n], 'M 3c'),
        ('John gave Mary some _ and lent Peter many _ books', [b, T(b), fin(e, 'k', closed(v2)), e, A('k'), OR(v2, v3, v1), fin('f', 'l', closed(v3)), 'f', A('l'), n], 'M 4a'),
        ('John gave Mary _ and lent Peter _ many books', [b, T(b), fin(e, x, closed(v2)), e, OR(v2, v3, v1), fin('f', x, closed(v3)), 'f', x], 'M 4b'),
        ('*John will _ and Mary built the _ drive', [b, TT(b), AND, m, TT(m, 2), V('k', 2), A('k'), n], 'M 7'),
        ('The man who buys _ and the woman who sells _ rattlesnakes met outside', [*NP('k'), OR('k', 'l'), *NP('l'), x, T('o'), v1], 'M 11a'),
        ('*The girl and the _ or the boy and the _ adult came',
         ['k', OR('k', 'l', closed('i')), A(closed('l')), OR('i', 'j'), 'h', OR('h', 'f', closed('j')), A(closed('f')), n, T('o'), v1], 'M 29'),
        ("I didn't know whether to expect few _ or many _ people to come", [b, T(b), V('o'), A(closed('k')), OR('k', 'l'), A(closed('l')), n], 'M fn. 1')],
    'no coordination': [
        ('A man who likes _, met a woman who dislikes _, opera', [A(closed('k')), n, RC, T('k'), V('l'), A(closed('l')), n, RC, x], 'B 69b, 106'),
        ('*A man who likes opera, married a woman who dislikes _', [A(closed('k')), n, RC, x, T('k'), V('l'), A(closed('l')), n, RC], 'B 108a'),
        ('*A man who likes _ a lot, married a woman who dislikes _, opera',
         [A(closed('k')), n, WHOLE, (x, 'w'), ('w', 'w'), T('k'), V('l'), A(closed('l')), n, WHOLE, (x, 'w'), x], 'B 108b'),
        ('A man who likes _, married a woman who dislikes _, opera immensely',
         [A(closed('k')), n, WHOLE, (x, 'w'), T('k'), V('l'), A(closed('l')), n, WHOLE, (x, 'w'), x, ('w', 'w')], 'B 108c'),
        ('Peter, although in his heart against _, actually voted in favor of _, this silly proposal', [b, (x, closed(('s', 's'))), T(b), V('p'), P(x), x], 'V 60c'),
        ('*Jane talked about _ yesterday the achievements of the syntax students', [b, T(b), V('p'), P(x), LIGHT(), x], 'B 5'),
        ('Bob rejected _ without reading _ all papers about linguistics', [b, T(b), V(x), W(), G(x), x], 'MSW p. 11')],
    'Norwegian': [                                                                       # the objects lack something that they do not get, as in section 6 of the paper
        ('*Jeg kysset henne aldri uten å danse med _ først', [b, T(b), LIGHT(), V(HENNE), HENNE, W(), ('p', 'g'), P(HENNE), FIRST], 'N 161a, 162'),
        ('Jeg kysset henne aldri uten å danse med henne først', [b, T(b), LIGHT(), V(HENNE), HENNE, W(), ('p', 'g'), P(HER), HER, FIRST], 'N 161b'),
        ('Kysset _ uten å danse med _ først har jeg henne aldri', [b, T(b), LIGHT(), V(HENNE), W(), ('p', 'g'), P(HENNE), FIRST, HENNE], 'N 163a, ON'),
        ('*Kysset _ uten å danse med henne først har jeg henne aldri', [b, T(b), LIGHT(), V(HENNE), W(), ('p', 'g'), P(HER), HER, FIRST, HENNE], 'N 163b, ON')]}
ROWS = [(kind, *row) for kind, rows in SENTENCES.items() for row in rows]


def results(on=ALL, rows=ROWS):
    """The rows that come out wrong."""
    return [row for row in rows if derives(row[2], on) == row[1].startswith('*')]


# ---------------------------------------------------------------------------- if nothing is shared
def trees(words, goal):
    """All structures that satisfy axioms 3 to 6, in the format of chart()."""
    @lru_cache(None)
    def make(s):
        out, f = [] if s & s - 1 else [(words[top(s)], frozenset())], s - 1 & s
        while f:
            out += [(t[1], y | z | {(f, s & ~f, t)}) for t, y in make(f) if functor(t) for u, z in make(s & ~f) if u == t[0]]
            f = f - 1 & s
        for t, y in out:                                                                # out grows: what a domain gives can be a domain
            if is_box(t):
                out.append((t[1], y | {('[]', s, t)}))
        return out
    return [y for t, y in make((1 << len(words)) - 1) if t == goal]


def nothing_shared(seconds, seed=0):
    """Random strings, also with domains. If nothing is shared, a structure satisfies MEANWHILE if and only if it satisfies axioms 7 and 8. Strings, structures, and how many satisfy them."""
    random.seed(seed)
    end, strings, found, right = time.time() + seconds, 0, 0, 0
    while time.time() < end:
        words = equivalence.words_for('a', random.randint(2, 6), True, True)
        if str(words).count('[]') > 2:
            continue
        random.shuffle(words)
        for y in trees(tuple(words), 'a'):
            axioms = all(next_word(f, a, functor(t[0])) for f, a, t in y if f != '[]') and all(q.span(w[1]) == w[1] for w in y if w[0] == '[]')
            assert good(y) == axioms, (words, y)
            found, right = found + 1, right + axioms
        strings += 1
    return strings, found, right


if __name__ == '__main__':
    seconds, seed = float(sys.argv[1]) if len(sys.argv) > 1 else 5, int(sys.argv[2]) if len(sys.argv) > 2 else 0
    good_ones = sum(not name.startswith('*') for _, name, *_ in ROWS)
    print(f'{len(ROWS)} sentences where what is shared comes last, {good_ones} of them good')
    for name, on in (('all conditions', ALL), *((f'without {c}', tuple(d for d in ALL if d != c)) for c in ALL[1:]), ('nothing comes last', ())):
        wrong, old = results(on), results(on, q.ROWS)
        print(f'{name}: {len(ROWS) - len(wrong)} of {len(ROWS)} right, and {len(q.ROWS) - len(old)} of the {len(q.ROWS)} of finding 111', *(f'{r[1]} ({r[3]})' for r in wrong if on), sep='\n    ')
    print('the lexicons of finding 108: %d, all with the same orders as before: %s' % (len(p.LEXICONS), all(p.orders(*k) == p.orders(*k, derives=lambda w, g: bool(structures(w, g))) for k in p.LEXICONS.values())))
    print('the same as axioms 7 and 8 if nothing is shared: %d random strings, %d structures, %d of them right' % nothing_shared(seconds, seed))
