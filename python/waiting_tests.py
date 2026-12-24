"""The two conditions on waiting (waiting.py) on Hungarian verb clusters and on the Norwegian verb that waits.

HUNGARIAN. The same data as hungarian.py, by a different route: a chart over sets of words with open arguments, where landing puts all that waits in front.
  units     a basic step joins two units: words, or results of basic steps in which nothing waits. A unit that waits as a whole can be an argument
  whole     the result of a basic step is only a unit if it is complete, that is, if it wants nothing
  front     at most one unit waits: as an argument, or as the word that a lifted phrase takes. In a neutral clause it is the lowest word
  finite    'lifted': the finite verb is always taken by a lifted phrase, and does not wait. 'waits': it always waits, as the paper first had it
NORWEGIAN. fortalte 'told' waits, wants d and then e, and its pronouns are plain arguments. A phrase in which
the verb waits is not lifted. Without this, fortalte ikke du (or Jens) det meg is derived, and it is bad.

Found: all seven Hungarian groups come out right if the finite verb is lifted over and does not wait, and a unit is complete. If it waits, it lands together
with the fronted unit, and 5-1-2-3-4 is lost. With one verb, the finite verb is the innermost word, and waits for its prefix (nem megy be).
Hungarian does not test the condition on steps, only that the clause edge is the one landing place.

python3 waiting_tests.py"""
from functools import cache
from itertools import permutations

import hungarian
from simple import tails, wants
from waiting import orders


@cache
def cluster(n, prefix, clause, finite='lifted', places='edge', steps=True, whole=True):
    """Orders as strings of numbers. places: 'edge' (only the finished clause) or 'all' (every verb phrase). steps: a step only waits for the edge."""
    last = n + 1 if prefix else n
    word = {i: (f'v{i + 1}', f'v{i}') for i in range(1, n)} | {n: ('p', f'v{n}') if prefix else f'v{n}'} | ({n + 1: 'p'} if prefix else {})
    step = lambda i: i < n
    table, full = {}, (1 << last) - 1
    may = lambda m: clause == 'focus' and 1 not in m or clause == 'neutral' and m == (last,)

    def add(mask, t, unit, w, m):
        cell = table.setdefault(mask, set())
        if (t, unit, w, m) in cell:
            return
        cell.add((t, unit, w, m))
        if unit and not w and may(m):
            add(mask, t, unit, m, ())
        if places == 'all' and w and m and isinstance(t, str) and t[0] == 'v' and t != 'v1' and not (steps and any(map(step, w))):
            add(mask, t, False, (), w + m)                                                       # lands below the edge
    for i, t in word.items():
        if i == 1 and finite == 'waits':
            table.setdefault(1, set()).add((t, True, (1,), ()))
        else:
            add(1 << i - 1, t, True, (), (i,))
    for mask in range(1, full + 1):
        sub = (mask - 1) & mask
        while sub:
            for ft, fu, fw, fm in list(table.get(sub, ())):
                for gt, gu, gw, gm in list(table.get(mask ^ sub, ())):
                    if not isinstance(ft, tuple) or len([x for x in (fw, gw) if x and x != (1,)]) > 1:
                        continue
                    one = sub.bit_count() == 1
                    for s, x in tails(gt):
                        if x != ft[0]:
                            continue
                        t = wants(s, ft[1])
                        if fu and gu and not fw and not (gw and gm) and not (sub == 1):          # basic. The finite verb is taken by a lifted phrase
                            add(mask, t, not gw and (isinstance(t, str) or not whole), gw, gm + fm)
                        if one and x != 'p':                                                     # lifted
                            add(mask, t, False, fw + gw, fm + gm)
            sub = (sub - 1) & mask
    done = {(w, m) for t, u, w, m in table.get(full, ()) if t == 'v1'}
    if n == 1:                                                                                   # the finite verb is the innermost word, and no step. It waits for its prefix
        done = {((1,), (2,))} if clause == 'nonneutral' else {((2,), (1,))}
    front = lambda w: bool(set(w) - {1})
    return {''.join(map(str, w + m)) for w, m in done if n == 1 or front(w) == (clause != 'nonneutral')}


def compare(**options):
    """{(clause, kind, words): (missing, too many)}, against what Koopman and Szabolcsi allow."""
    out = {}
    for (clause, kind), book in hungarian.BOOK.items():
        for size in sorted({len(o) for o in book}):
            n = size - (kind == 'prefix')
            got, listed = cluster(n, kind == 'prefix', clause, **options), {hungarian.renumber(o) for o in book if len(o) == size}
            out[clause, kind, size] = sorted(listed - got), sorted(got - listed)
    return out


# Levels: o verb phrase, s subject (low, as in the paper's derivation), a adverb
CHAIN = ('o', 's', 'a')
TOLD = {'fortalte': ('d', ('e', 'o')), 'du': ('o', 's'), 'Jens': ('o', 's'), 'det': 'e', 'meg': 'd', 'ikke': ('s', 'a')}


def told(words, places, complete=True, leaning=False, subject='argument', lift=False):
    """All orders that begin with the verb, which waits. leaning: a weak pronoun directly follows a verb or a noun phrase (the appendix on sides in the paper).
    subject: 'argument' (the verb wants it last, and it is plain too) or 'high' (a word that takes the verb phrase)."""
    lex = {w: TOLD[w] for w in words.split()}
    if subject == 'argument':
        lex |= {'fortalte': ('d', ('e', ('n', 'o')))} | {w: 'n' for w in ('du', 'Jens') if w in lex}
    got = orders(lex, 'a', {p: p for p in places}, CHAIN, ('complete', 'steps') if complete else ('steps',), waits=(), must={'fortalte'}, exact=True, lift=lift)
    lean = lambda o: all(o[i - 1] in ('fortalte', 'du', 'Jens', 'det', 'meg') for i, w in enumerate(o) if w in ('du', 'det', 'meg'))
    return {' '.join(o) for o in got if not leaning or lean(o)}


if __name__ == '__main__':
    for options in (dict(), dict(whole=False), dict(finite='waits'), dict(places='all'), dict(places='all', steps=False)):
        rows = compare(**options)
        print('Hungarian', options or 'the two conditions, the finite verb does not wait', '| groups that fit:', sum(r == ([], []) for r in rows.values()), 'of', len(rows))
        for key, (missing, extra) in rows.items():
            if missing or extra:
                print('   ', key, 'missing', missing, 'too many', extra)
    for options in (dict(), dict(subject='high'), dict(lift=True), dict(lift=True, leaning=True), dict(complete=False), dict(places=CHAIN)):
        o = {'places': ('a',)} | options
        print('Norwegian', options or 'lands at a, complete, not lifted while the verb waits, subject an argument')
        for words in ('fortalte du det meg ikke', 'fortalte du det meg', 'fortalte Jens det meg ikke'):
            print('   ', words, '->', sorted(told(words, **o)))
