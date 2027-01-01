"""Research for the second paper: what if what is shared comes last? See ARROWS.md, finding 112. This tests it.

In shared_parts.py, what is shared was heard before everything that takes it. Then there is no Right Node Raising, as in Peter likes, and Susan hates, this book. But a listener has two
things to keep track of: what has been heard, and what is still lacking. Here, the latter can be shared as well:

LAST       what is shared was heard before everything that takes it, or is heard after everything that takes it. In the latter case, this goes for all of it, except for what it shares
           with other things. Otherwise, *Peter likes the, and Susan hates, book would be allowed, since the lacks book, and so does what has been begun in the meantime
MEANWHILE  while something is lacking, whatever is heard is part of it, or of something begun in the meantime that lacks it, too, so that what is still to come of it comes last
ONCE       what is lacking already is not lacking anew when something else lacks it
WHOLE      a domain is heard without a break, except for what comes last
BEFORE     what a closed domain shares with the rest was heard before it, unless it comes last. Otherwise, *dass sie ohne Hans zu umarmen begrüßt hat would be allowed. Nor does
           anything else get out of it in what comes last, as in *Mary likes, and Bill asked who hates, pictures of, with who after of
OPEN       as in shared_parts.py. But what comes last does not count: a thing has what it has when the rest of it has been heard

If nothing is shared, MEANWHILE and WHOLE say the same as axioms 7 and 8 of finding 108, and if nothing comes last, all of this is the same as in shared_parts.py. Closed domains
need a neighbour only for what was heard before them, so islands do not matter for what comes last. What comes last need not be complete. What comes first has to be, but this follows
from axiom 7: if it lacked something that it does not get, it would have to be taken at once.

There are three sets of sentences: SENTENCES, which I had in view when I looked for the conditions, LATER, which I only read when they were in place, and LATEST, from another account with
sharing, which I read after that. One more condition can be added, to see what it does. It is not part of the proposal:

ANEW       within a closed domain that is complete, such as a conjunct, it is lacking anew

python3 shared_last.py [seconds] [seed]"""
import random
import sys
import time
from functools import lru_cache, reduce

import equivalence
import objects_and_adverbs
import parts_and_time as p
import shared_parts as q
from at_once import functor
from boxes import is_box
from shared_parts import A, C, G, N, P, RC, SAY, T, TO, V, W, WHO, b, closed, complete, e, fin, m, n, next_word, smallest, top, v1, v2, v3, within, x

ALL = ('last', 'meanwhile', 'once')
after = lambda i: -1 << i + 1                                                           # all the words after word i
first = lambda s: (s & -s).bit_length() - 1
NEVER = 10 ** 6


def good(y, on=ALL):
    """The conditions, for a whole structure from shared_parts.py."""
    parts, domains = [w for w in y if w[0] != '[]'], [w[1] for w in y if w[0] == '[]']
    if len({(f, t) for f, _, t in parts}) < len(parts):                                  # a functor is used once
        return False
    made, takers = {f | a: (f, a) for f, a, _ in parts}, {}
    for f, a, _ in parts:
        takers.setdefault(a, set()).add(f)
    shared = {z: fs for z, fs in takers.items() if len(fs) > 1}
    last = {z for z, fs in shared.items() if all(top(f) < top(z) for f in fs)} if 'last' in on else set()
    fresh = [w[1] for w in y if w[0] == '[]' and complete(w[2][1])] if 'anew' in on else []
    things = {s for f, a, _ in parts for s in (f, a, f | a)}
    meanwhile = not last or 'meanwhile' in on

    def known(z, i):
        """Has z been heard before word i, or has it been lacking since before?"""
        return top(z) < i or 'once' in on and z in last and any(top(f) < i and all(within(f, d) for d in fresh if within(z | 1 << i, d)) for f in shared[z])

    def abroad(s):
        """What s shares with something outside of it."""
        return [z for z, fs in shared.items() if within(z, s) and z != s and any(not within(f | z, s) for f in fs)]

    def own(s):
        """s without what it shares with something outside of it, if that was known when the rest of s was begun."""
        return next(rest for i in range(top(s), -1, -1) for rest in [reduce(lambda r, z: r & ~z if known(z, i) else r, abroad(s), s)] if first(rest) >= i)

    def solid(s):
        """The words of s, except for those that are only in it because they are in something in it that comes last."""
        out = 0
        while s in made:
            s, a = made[s]
            out |= solid(a) if a not in last else 0
        return out | s

    end = lambda s: top(solid(s))

    def taken(f, z, seen=()):
        """When did f take z? If z was heard as a part of something that was lacking, it is there for the rest when this has it."""
        lacking = [b for h, b, _ in parts if b not in last and b not in seen and within(z, b) and z != b and top(h) < end(z) <= end(b) and not within(f, b)]
        return max(end(f), end(z), *(has(b, z, (*seen, b)) for b in lacking))

    def has(g, z, seen=()):
        """When did g have z? What comes last does not count, unless this is where z is."""
        if g not in made:
            return NEVER
        f, a = made[g]
        here = taken(f, z, seen) if a == z else NEVER if not within(z, a) else top(g) if a in last else max(end(f), has(a, z, seen))
        return min(here, has(f, z, seen))

    for z, fs in shared.items():
        if z in last:                                                                    # all of what comes last is heard after what takes it
            if first(own(z)) < max(map(top, fs)):
                return False
        elif any(top(z) > top(f) for f in fs):                                           # FIRST from shared_parts.py
            return False
        elif sum(not any(within(z, g) and within(f | z, a) and has(g, z) < taken(f, z) for g, a, _ in parts) for f in fs) > 1:       # OPEN
            return False
    for f, a, t in parts:
        if functor(t[0]) and t[0][0] != 'has' and top(a) < top(f):                       # a is taken as it is. Then f must have been heard
            return False
        i = top(f)
        new = reduce(lambda r, z: r & ~z if within(z, a) and known(z, i) else r, last, a)
        between = after(i) & ~after(top(new)) & ~a if new and meanwhile else 0           # the words that should not be there while a is lacking
        for d in things if between else ():
            start, both = first(own(d)), reduce(int.__or__, (z for z in last if within(z, a) and within(z, d)), 0)
            if start > i and within(a & after(start - 1), both):                         # d was begun in the meantime, and lacks a, too. The words in it that came before that do not count
                between &= ~(d & after(start - 1))
        if between:
            return False
    for d in domains:
        mine, out = own(d), abroad(d)
        start, there = first(mine), reduce(int.__or__, (own(z) for z in last if within(z, d)), solid(d))
        if meanwhile and any(not there >> k & 1 for k in range(start, top(mine & solid(d)))):        # WHOLE
            return False
        need = [z for z in out if not any(within(z, w) for w in out if w in last)]       # what does not come last
        if any(z & mine for z in need) or any(z & solid(d) & after(first(mine & ~z)) for z in out if z in last):       # BEFORE
            return False
        if not all(any(within(f | z, s) and not within(f | z, d) for f in shared[z]) for z in need for s in smallest(d, parts)):       # ISLAND from shared_parts.py
            return False
    return True


@lru_cache(None)
def structures(words, goal, on=ALL):
    return [y for y in q.chart(words, last='last' in on).get(((1 << len(words)) - 1, goal), ()) if good(y, on)]


def derives(words, on=ALL):
    return bool(structures(tuple(words), 'r' if C in words else 's', on))


# ---------------------------------------------------------------------------- the sentences
# The types are those of shared_parts.py. A clause that is a conjunct has the type c, and the conjuncts before the last one make up a list, cs. What joins two phrases takes the second one
# first, but clauses can be taken in either order. In Norwegian, I leave out how a verb phrase gets to the front, and how the finite verb gets in front of aldri if there is a gap. Also left out are
# sentences where a functor would have to be shared because it comes first, and those with ellipsis or where the two gaps need different forms.
# B is Belk, Neeleman and Philip (2023), K is Kimura (2020), M is Milward (1994), V is de Vries (2015), MSW is Moortgat, Sadrzadeh and Wijnholds (2020), and N is Nilsen (2003). ON is
# Øystein Nilsen's own judgment. With heavy NP shift, and with one more fronted verb phrase, the types and the judgments are the same as in 2003. The other four have an adjunct without a gap.
# 163b is bad if the pronouns stand for the same woman. If there are two, it is good, with some context and contrast, and has the types of the sentence with Kari, so it is not counted twice. Nor is the one with
# med søsteren hennes (with her sister), which is good, too, also if hennes is the woman who was kissed.
# The one with Marit is bad because the object is not heavy. The types here do not tell the two apart. Those in objects_and_adverbs.heavy() do.
AND, COMMA, LAST_AND, OR = fin('c', 'c', 's'), fin('c', 'cs', closed('cs')), fin('c', 'cs', 's'), lambda k, l, o='o': fin(l, k, o)
BOTH = OR('k', 'l', closed('o'))                                                         # and, for noun phrases with a clause in them. Like in shared_parts.py, what it gives is closed too
TT = lambda s, k=1, c='c': (f'v{k}', (s, closed(c)))                                     # tense in a conjunct
LIGHT, FIRST, YEAR = lambda k=1: (f'v{k}', f'v{k}'), ('g', 'g'), ('s', closed('c'))      # an adverb in the verb phrase; først, which belongs to the adjunct; an adverb of the clause
NP = lambda k: [A(closed(k)), n, RC]                                                    # a man who _
WHOLE = ('w', ('n', 'n'))                                                               # who, if the verb phrase has an adverb
HENNE, HER = ('y', 'x'), ('y', 'm')                                                      # an object that lacks something, and another one
NO_VERB = ('v', 'v1')                                                                   # a verb phrase in which the verb is missing, as in section 5 of the paper
SHIFT, SHORT = (NO_VERB, 'v1'), (NO_VERB, NO_VERB)                                       # a verb whose object comes later, and an adverb in between
UTEN = ('g', closed(SHORT))                                                             # without, if the adjunct is like such an adverb. Then it does not need a gap, and cannot have one
KISSED = (NO_VERB, (b, 's'))                                                            # a finite verb in front of its adverbs, as in section 6.5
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
        ('I met a man who likes _, and a woman who dislikes _, opera', [b, T(b), V('o'), *NP('k'), BOTH, *NP('l'), x], 'B 69a'),
        ('Some nurse gave a flu shot to _, and administered a blood test for _, every patient',
         [b, T(b), fin(e, 'q', closed(v2)), e, TO(x), OR(v2, v3, v1), fin('f', 'q', closed(v3)), 'f', TO(x), x], 'K 6'),
        ('*A man who loves _ danced, and a woman who hates _ went home, a book by Kafka', [A(closed('k')), n, RC, TT('k'), v1, AND, A(closed('l')), n, RC, TT('l', 2), v2, x], 'K 10'),
        ("*John gave _, but Bill didn't give _, a present to Mary", [b, TT(b), V(x), AND, m, TT(m, 2), fin(x, 'q', v2), x, TO(e), e], 'K 13a'),
        ('Which animal did John say that Mary knows a man who wrote _, and a woman who published _, an encyclopedia about _',
         WHO + [SAY(), m, T(m, 2), V('o', 2), A(closed('k')), n, ('i', ('n', 'n')), BOTH, A(closed('l')), n, ('i', ('n', 'n')), A('i'), N, P(x)], 'K 19'),
        ('John gave _ _ and Peter lent _ _ Mary some books', [b, TT(b), fin('y', x, v1), AND, m, TT(m, 2), fin('y', x, v2), 'y', x], 'M 3a'),
        ('John gave Mary _ and Peter lent George _ some books', [b, TT(b), fin(e, x, v1), e, AND, m, TT(m, 2), fin('f', x, v2), 'f', x], 'M 3b'),
        ('John gave Mary some _ and Peter lent George many _ books', [b, TT(b), fin(e, 'k', v1), e, A('k'), AND, m, TT(m, 2), fin('f', 'l', v2), 'f', A('l'), n], 'M 3c'),
        ('John gave Mary some _ and lent Peter many _ books', [b, T(b), fin(e, 'k', closed(v2)), e, A('k'), OR(v2, v3, v1), fin('f', 'l', closed(v3)), 'f', A('l'), n], 'M 4a'),
        ('John gave Mary _ and lent Peter _ many books', [b, T(b), fin(e, x, closed(v2)), e, OR(v2, v3, v1), fin('f', x, closed(v3)), 'f', x], 'M 4b'),
        ('*John will _ and Mary built the _ drive', [b, TT(b), AND, m, TT(m, 2), V('k', 2), A('k'), n], 'M 7'),
        ('The man who buys _ and the woman who sells _ rattlesnakes met outside', [*NP('k'), BOTH, *NP('l'), x, T('o'), v1], 'M 11a'),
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
    'Norwegian': [                                                                       # the objects lack something that they do not get, as in section 6 of the paper. uten is W() or UTEN
        ('*Jeg kysset henne aldri uten å danse med _ først', [b, T(b), LIGHT(), V(HENNE), HENNE, W(), ('p', 'g'), P(HENNE), FIRST], 'N 161a, 162'),
        ('Jeg kysset henne aldri uten å danse med henne først', [b, T(b), LIGHT(), V(HENNE), HENNE, W(), ('p', 'g'), P(HER), HER, FIRST], 'N 161b'),
        ('Kysset _ uten å danse med _ først har jeg henne aldri', [b, T(b), LIGHT(), V(HENNE), W(), ('p', 'g'), P(HENNE), FIRST, HENNE], 'N 163a, ON'),
        ('*Kysset _ uten å danse med henne først har jeg henne aldri', [b, T(b), LIGHT(), SHIFT, UTEN, ('p', 'g'), P(HER), HER, FIRST, NO_VERB], 'N 163b, ON'),
        ('Kysset _ uten å danse med Kari først har jeg henne aldri', [b, T(b), LIGHT(), SHIFT, UTEN, ('p', 'g'), P(m), m, FIRST, NO_VERB], 'ON'),
        ('Kysset _ uten å nøle har jeg henne aldri', [b, T(b), LIGHT(), SHIFT, UTEN, 'g', NO_VERB], 'ON'),
        ('Han kysset aldri uten å danse med Kari først, den jenta han traff i Valdres', [b, KISSED, SHORT, UTEN, ('p', 'g'), P(m), m, FIRST, NO_VERB], 'ON'),
        ('*Han kysset aldri uten å danse med Kari først Marit', [b, KISSED, SHORT, UTEN, ('p', 'g'), P(m), m, FIRST, NO_VERB], 'ON')]}
ROWS = [(kind, *row) for kind, rows in SENTENCES.items() for row in rows]

# NI is Nissenbaum (2000: 59-64), and O is Overfelt (2015: 55-61, 88-92). These are all the examples there, except for those about readings and those without a clear judgment. For heavy NP shift
# across short phrases, a verb can take to the party before its object, and a short adverbial can take a verb phrase in which the verb is missing. English adjunct clauses only take a finished
# verb phrase. In fact, Overfelt (93-97) argues that they are higher up. y and k are objects of their own: it or him, and your e-mail or my aunt.
FILE, INVITE = [b, T(b), V(x)], [b, T(b), fin('q', x, v1), TO(e), e]                     # John filed _, We invited _ to the party
some = lambda o: [] if o == x else [o]
without = lambda o: [W(), G(o), *some(o)]
because = lambda o, *more: [q.B(), m, T(m, 2), V(o, 2), *more, *some(o)]
LATER = [('later', *row) for row in [
    ('John filed _ without reading _ a recent article about global warming', [*FILE, *without(x), x], 'NI 56a, 57a, O 10a'),
    ('*John filed _ without reading it a recent article about global warming', [*FILE, *without('y'), x], 'NI 56b, 57b'),
    ('*John filed _ without reading your e-mail a recent article about global warming', [*FILE, *without('k'), x], 'NI 56c, 57c, O 10b'),
    ('I offended _ by not recognizing _ immediately my favorite uncle from Cleveland', [*FILE, W(), G(x), FIRST, x], 'NI 58a, O 7a'),
    ('*I offended _ by not recognizing him immediately my favorite uncle from Cleveland', [*FILE, W(), G('y'), 'y', FIRST, x], 'NI 58b'),
    ('*I offended _ by not recognizing my aunt immediately my favorite uncle from Cleveland', [*FILE, W(), G('k'), 'k', FIRST, x], 'NI 58c, O 7b'),
    ('We invited _ to the party in order to impress _ the guy who criticized us in public', [*INVITE, *without(x), x], 'NI 59a'),
    ('*We invited _ to the party in order to impress him the guy who criticized us in public', [*INVITE, *without('y'), x], 'NI 59b'),
    ('*We invited _ to the party in order to impress you the guy who criticized us in public', [*INVITE, *without('k'), x], 'NI 59c'),
    ('We invited _ to the party the guy who criticized us in public in order to impress him', [*INVITE, x, *without('y')], 'NI 60a, d'),
    ('I hired _ with no hesitation a person with fancy shoes without even interviewing him', [b, T(b), SHIFT, SHORT, NO_VERB, *without('y')], 'NI 60b, c'),
    ("I'll hire _ after interviewing _ if you recommend _ strongly the guy with fancy shoes", [*FILE, *without(x), *because(x, LIGHT(2)), x], 'NI 65a, O 12a'),
    ("*I'll hire _ after interviewing _ if you talk to the Dean the guy with fancy shoes", [*FILE, *without(x), *because('k'), x], 'NI 65b, O 12c'),
    ("*I'll hire _ after talking to the dean if you recommend _ strongly the guy with fancy shoes", [*FILE, *without('k'), *because(x, LIGHT(2)), x], 'NI 65c, O 12b'),
    ('*Kim promoted _ without calling management because she wanted to give someone a raise the guy with great references', [*FILE, *without('k'), *because('l'), x], 'O 12d'),
    ("I'll hire _ after interviewing _ the guy with fancy shoes if you recommend him", [*FILE, *without(x), x, *because('y')], 'NI 66a'),
    ("*I'll hire _ after talking to the dean the guy with fancy shoes if you recommend him", [*FILE, *without('k'), x, *because('y')], 'NI 66b'),
    ("I'll praise _ to the sky the guy with fancy shoes after visiting him if you recommend him", [*INVITE, x, *without('y'), *because('l')], 'NI 67'),
    ('Sam bought _ because he enjoyed _ the documentary about tigers', [*FILE, *because(x), x], 'O 8a'),
    ('*Sam bought _ because he enjoyed the cinematography the documentary about tigers', [*FILE, *because('k'), x], 'O 8b'),
    ('Tim brought _ in order to show Pam _ some pictures from his vacation', [*FILE, W(), fin('h', x, 'g'), 'h', x], 'O 9a'),
    ('*Tim brought _ in order to show Pam the quality of his camera some pictures from his vacation', [*FILE, W(), fin('h', 'k', 'g'), 'h', 'k', x], 'O 9b'),
    ('Sam thinks that you promoted _ without interviewing _ because he saw you give _ a raise the guy with great references',
     [b, T(b), SAY(), e, T(e, 3), V(x, 3), W(3), G(x), q.B(), m, T(m, 2), fin(x, 'h', v2), 'h', x], 'O fn. 2a'),
    ('*Sam thinks that you promoted _ without interviewing Kim because he saw you give _ a raise the guy with great references',
     [b, T(b), SAY(), e, T(e, 3), V(x, 3), W(3), G('k'), 'k', q.B(), m, T(m, 2), fin(x, 'h', v2), 'h', x], 'O fn. 2b'),
    ('Which film did Sam buy _ because he enjoyed _', [*WHO, V(x), *because(x)], 'O 13a, 14a, 15a, 16a'),
    ('Which film did Sam buy _ because he enjoyed the cinematography', [*WHO, V(x), *because('k')], 'O 13b, 14b, 15b, 16b'),
    ("Who did Kim steal an autographed picture of _ because she couldn't afford an autographed picture of _",
     [*WHO, V('k'), A('k'), N, P(x), *because('l')[:-1], A('l'), N, P(x)], 'O fn. 25'),
    ('Who did Sam steal an autographed picture of _ yesterday', [*WHO, V('k'), A('k'), N, P(x), LIGHT()], 'O 75a'),
    ('*Who did Sam steal _ yesterday an autographed picture of _', [*WHO, SHIFT, SHORT, (n, NO_VERB), N, P(x)], 'O 75b'),
    ('Who did Kim steal _ and Pam buy _ an autographed picture of _', [x, C, b, TT(b), V('k'), AND, m, TT(m, 2), V('k', 2), A('k'), N, P(x)], 'O 76'),
    ("*Who did Kim steal _ because she couldn't afford _ an autographed picture of _", [*WHO, V('k'), *because('k')[:-1], A('k'), N, P(x)], 'O 77, 78, 79'),
    ('Tim met _ and gave a present to _ his best friend', [b, T(b), (x, closed(v2)), OR(v2, v3, v1), fin('h', 'q', closed(v3)), 'h', TO(x), x], 'O 87a'),
    ('*Tim met _ and gave _ a present his best friend', [b, T(b), (x, closed(v2)), OR(v2, v3, v1), fin(x, 'h', closed(v3)), 'h', x], 'O 87b, 89a, 90a'),
    ('Tim met _ in order to give a present to _ his best friend', [*FILE, W(), fin('h', 'q', 'g'), 'h', TO(x), x], 'O 88a'),
    ('Tim met _ in order to give _ a present his best friend', [*FILE, W(), fin(x, 'h', 'g'), 'h', x], 'O 88b, 89b, 90b'),
    ('*Sam gave _ a present yesterday his best friend', [b, T(b), fin(x, 'h', v1), 'h', LIGHT(), x], 'O 91'),
    ('The nurse touched _ deliberately his injured but still functional right arm', [b, T(b), SHIFT, SHORT, NO_VERB], 'O fn. 29 iia'),
    ('*The nurse touched him on _ deliberately his injured but still functional right arm', [b, T(b), fin(m, 'p', v1), m, P(x), LIGHT(), x], 'O fn. 29 iib'),
    ('The doctor might have touched _ accidentally and the nurse certainly did touch _ deliberately his injured but still functional right arm',
     [b, TT(b), SHIFT, SHORT, AND, m, TT(m), SHIFT, SHORT, NO_VERB], 'O fn. 29 iii')]]

# BK is Bachrach and Katzir (2009), in the manuscript of 2007. These are all the examples there, except for those about readings, those with the same types and the same judgment as one above, and
# (20), which is about superiority. i and h are question words, and j is a reporter.
QUESTION = lambda o: [o, (o, (('has', None, 's'), closed('c')))]                         # who, in a conjunct
REPORTER = [V('h'), ('j', closed('h')), 'j', ('o', ('j', 'j'))]                          # know a reporter who made famous
WROTE = ('i', ('n', 'n'))                                                                # who wrote, if what comes next is a noun phrase with a gap in it
LATEST = [('latest', *row) for row in [
    ('*Who did a man who loves _ dance, and a woman who hates _ go home', [x, C, *NP('k'), TT('k'), v1, AND, *NP('l'), TT('l', 2), v2], 'BK 1, 5, 17b'),
    ('Which book did John meet the man who wrote _, and Mary meet the man who published _',
     [x, C, b, TT(b), V('k'), *NP('k'), AND, m, TT(m, 2), V('l', 2), *NP('l')], 'BK 2, 15, 21, 44, 71'),
    ('*Which book did John meet the man who wrote _', [*WHO, V('k'), *NP('k')], 'BK 16, 41'),
    ('Which book did John say that he met the man who wrote _, and the woman who published _', [*WHO, SAY(), e, T(e, 3), V('o', 3), *NP('k'), BOTH, *NP('l')], 'BK 45a'),
    ('*Which book does John know a reporter who made famous a man who published _, and a woman who published _', [*WHO, *REPORTER, *NP('k'), BOTH, *NP('l')], 'BK 45b'),
    ('*Which animal does John know a reporter who made famous a man who published _ and a woman who illustrated _ a book about _',
     [*WHO, *REPORTER, A(closed('k')), n, WROTE, BOTH, A(closed('l')), n, WROTE, A('i'), N, P(x)], 'BK 23'),
    ('*John claimed that Sam loves _ yesterday the new headmaster', [b, T(b), SAY(), m, T(m, 2), V(x, 2), LIGHT(), x], 'BK 7'),
    ('John claims that Sam loves _, and Mary claims that Sam hates _, the new headmaster',
     [b, TT(b), SAY(), 'h', T('h', 3), V(x, 3), AND, m, TT(m, 2), SAY(2), e, T(e, 4), V(x, 4), x], 'BK 8'),
    ('John borrowed _ _, and Mary stole _ _, large sums of money from the Chase Manhattan Bank',
     [b, TT(b), fin(x, 'q', v1), AND, m, TT(m, 2), fin(x, 'q', v2), x, TO(e), e], 'BK 9, 13a'),
    ('Who cooked _ and who ate _ the black beans', [*QUESTION('i'), T('i'), V(x), AND, *QUESTION('h'), T('h', 2), V(x, 2), x], 'BK 19'),
    ('*A man who loves _ sang a song, and a woman who hates _ read a book, the new headmaster',
     [*NP('k'), TT('k'), V('h'), 'h', AND, *NP('l'), TT('l', 2), V('i', 2), 'i', x], 'BK 49'),
    ('*John should give _ the book and congratulate _ that girl', [b, T(b), fin(x, 'h', closed(v2)), 'h', OR(v2, v3, v1), (x, closed(v3)), x], 'BK 63'),
    ('*Joss will donate _ to the library today, and Maria will donate several old novels to the library tomorrow',
     [b, TT(b), fin(x, 'q', v1), TO(e), e, LIGHT(), AND, m, TT(m, 2), fin(x, 'q', v2), x, TO('f'), 'f', LIGHT(2)], 'BK 64a'),
    ('Joss will donate _ to the library today, and Maria will donate _ to the library tomorrow several old novels',
     [b, TT(b), fin('q', NO_VERB, v1), TO(e), e, SHORT, AND, m, TT(m), fin('q', NO_VERB, v1), TO('f'), 'f', SHORT, NO_VERB], 'BK 64b'),
    ('*John congratulated _ and Mary gave the winner the prize', [b, TT(b), V(x), AND, m, TT(m, 2), fin(x, 'h', v2), x, 'h'], 'BK 68')]]

# Four of the bad examples, if the short phrase after the first gap can come before what is shared, as for Mary can in a simple sentence with heavy NP shift
BEFORE = [('before', *row) for row in [
    ('*John bought for Mary _ and Bill wrapped _, a book about opera', [b, TT(b), fin('q', x, v1), TO(e), e, AND, m, TT(m, 2), V(x, 2), x], 'B 99b'),
    ('*Mary will this year _, and Sue may publish a book next year', [b, TT(b), LIGHT(), AND, m, TT(m), v1, LIGHT()], 'B fn. 3b'),
    ('*A man who likes a lot _, married a woman who dislikes _, opera',
     [A(closed('k')), n, WHOLE, (NO_VERB, 'w'), SHORT, T('k', 3), V('l', 3), A(closed('l')), n, WHOLE, (NO_VERB, 'w'), NO_VERB], 'B 108b'),
    ('*Joss will donate to the library today _, and Maria will donate several old novels to the library tomorrow',
     [b, TT(b), fin('q', NO_VERB, v1), TO(e), e, SHORT, AND, m, TT(m), fin(NO_VERB, 'q', v1), NO_VERB, TO('f'), 'f', LIGHT()], 'BK 64a')]]


def results(on=ALL, rows=ROWS):
    """The rows that come out wrong."""
    return [row for row in rows if derives(row[2], on) == row[1].startswith('*')]


def same_orders():
    """The lexicons of finding 108, the grammars of finding 114, Dutch and Norwegian. How many are there, and does each of them have the same orders if things can be shared?"""
    sharing = lambda words, goal: bool(structures(words, goal))
    lexicons = [*p.LEXICONS.values(), *(objects_and_adverbs.grammar(*k) for k in objects_and_adverbs.grammars())]
    dutch, norwegian = objects_and_adverbs.dutch, lambda **k: objects_and_adverbs.norwegian(('IO', 'DO'), **k)
    return len(lexicons) + 2, all(p.orders(*k) == p.orders(*k, derives=sharing) for k in lexicons) and dutch() == dutch(derives=sharing) and norwegian() == norwegian(derives=sharing)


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
    for name, on in (('all conditions', ALL), *((f'without {c}', tuple(d for d in ALL if d != c)) for c in ALL[1:]), ('with anew', (*ALL, 'anew')), ('nothing comes last', ())):
        sets = ROWS, LATER, LATEST, q.ROWS
        wrong = [results(on, rows) for rows in sets]
        right = [f'{len(rows) - len(bad)} of {len(rows)}' for rows, bad in zip(sets, wrong)]
        print('%s: %s right, %s that I read later, %s from Bachrach and Katzir, and %s of finding 111' % (name, *right),
              *(f'{r[1]} ({r[3]})' for r in sum(wrong[:3], []) if on), sep='\n    ')
    print('derived if the short phrase after the first gap can come before what is shared:', *(f'{r[1]} ({r[3]})' for r in results(rows=BEFORE)), sep='\n    ')
    print('the lexicons of findings 108 and 114: %d, all with the same orders as before: %s' % same_orders())
    print('the same as axioms 7 and 8 if nothing is shared: %d random strings, %d structures, %d of them right' % nothing_shared(seconds, seed))
