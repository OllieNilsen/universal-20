"""Hungarian verbal complexes: the judgements in Koopman and Szabolcsi (2000), Verbal Complexes, MIT Press (K&S), chapters 3 and 5 and appendix B.

Verb 1 is finite, verb 2 is the highest infinitive, and so on. The last number is the prefix (or other verbal modifier) of the lowest verb:
    1 fogok 'will'   2 kezdeni 'begin'   3 akarni 'want'   4 menni 'go'   5 be 'in'
The two rules are those of the paper. Types: a verb wants the verb phrase below it, a prefix has type p, which is no level of the hierarchy, so it is
not lifted (a lifted phrase takes one step of the hierarchy at a time, section 2.5; the same holds for participles that are really adjectives, section 3.1). What is assumed for Hungarian:

  unit      a basic step joins two units. A unit is a word, or the result of a basic step, with nothing waiting in it.
            So a phrase made by a lifted step, or by a lifted noun phrase, is never the argument or the functor of a basic step.
  finite    the finite verb is always the first word of the main part (it does not wait: the phrase below it is always lifted to take it. With one verb, it waits for its prefix).
  front     at most one unit waits, and it lands in front of the finite verb. It waits as an argument, or as the word that a lifted phrase takes.
            In a focused clause any unit can do this. In a neutral clause it has to be the verbal modifier: the lowest word.
  closed    a verb like 'hate' (K&S: nonauxiliary) wants a finished phrase, in which nothing waits, and which is lifted.

python3 hungarian.py"""
from itertools import permutations

from open_lifting import avoids_213
from simple import tails, wants

CLAUSES = ('nonneutral', 'neutral', 'focus')


def orders(verbs, prefixes=(), objects=(), clause='nonneutral', closed=(), unit=True, waits=None):
    """All orders. verbs: names from the finite verb down; prefixes, objects: verbs that have one ('be' of 4 is '4p', its object is '4o'); closed: verbs like 'hate'.
    An item is (state, unit, waiting, main); state is (how many verbs are built, still wants a prefix, open objects)."""
    n = len(verbs)
    lowest = max([i for i in range(1, n + 1) if i in closed], default=0) or n
    top = min([i for i in range(2, n + 1) if i in closed], default=n)                       # the first verb whose modifier can reach the front
    modifier = f'{top}p' if top in prefixes else verbs[top - 1]
    front = lambda s: clause == 'focus' or clause == 'neutral' and s == (modifier,)
    out, seen, todo = set(), set(), []

    def put(i, is_unit, w, m, opened):
        item = (i, is_unit, w, m, opened)
        if item not in seen:
            seen.add(item)
            todo.append(item)

    def start(i):
        """Verb i with its own prefix, before it meets the verb phrase below it: (is it one word, waiting, main)."""
        v = verbs[i - 1]
        if i not in prefixes:
            return [((v,), ())]
        p = f'{i}p'
        return [((p, v), ())] + ([((v,), (p,))] if front((p,)) else [])

    def finite(w, m, opened):
        for o in sorted(opened):                                                             # objects that are still open come last
            m = m + (o,)
        if bool(w) == (clause != 'nonneutral'):
            out.add(w + m)

    def object_steps(i, is_unit, w, m, opened):
        for o in opened:                                                                     # a full noun phrase is lifted: it follows, and the result is no unit
            put(i, False, w, m + (o,), opened - {o})

    for m, w in start(n) if n > 1 else []:
        opened = frozenset({f'{n}o'} if n in objects else ())
        put(n, not w, w, m, opened)
    if n == 1:                                                                               # one finite verb, with or without a prefix
        p = ('1p',) if 1 in prefixes else ()
        finite((), (verbs[0],) + p, frozenset())
        if p and clause != 'nonneutral':
            finite(p, (verbs[0],), frozenset())
        return out
    while todo:
        i, is_unit, w, m, opened = todo.pop()
        object_steps(i, is_unit, w, m, opened)
        whole = is_unit or not unit
        choices = [(w, m, is_unit)]
        if is_unit and not w and front(m):
            choices.append((m, (), False))                                                   # the whole unit waits
        for w1, m1, u1 in choices:
            if i == 2:
                finite(w1, (verbs[0],) + m1, opened)
                continue
            j, shut = i - 1, (i - 1) in closed
            if shut and w1:
                continue
            mine = frozenset({f'{j}o'} if j in objects else ()) | opened
            for f, pw in start(j):
                if pw and w1:
                    continue
                put(j, False, pw + w1, f + m1, mine)                                          # lifted
                if len(f) == 1 and not pw and not w1 and front(f):
                    put(j, False, f, m1, mine)                                                # lifted, and the verb waits
                if not shut and not pw and (whole or not unit) and not (w1 and unit):
                    put(j, u1, w1, m1 + f, mine)                                              # basic
    return out


def bare(n, unit=True):
    """The nonneutral orders of n verbs and a prefix (number n + 1) from the bare rules of the paper, with composition past open arguments:
    the prefix can be supplied at any point, and the finite verb is a verb like the others. This checks that orders() hides nothing."""
    word = {i: (f'v{i + 1}', f'v{i}') for i in range(1, n)} | {n: ('p', f'v{n}'), n + 1: 'p'}
    good = set()
    for order in permutations(word):
        chart = {(i, i + 1): {(word[x], True)} for i, x in enumerate(order)}
        for size in range(2, n + 2):
            for i in range(n + 2 - size):
                cell = chart[i, i + size] = set()
                for j in range(i + 1, i + size):
                    for lt, lu in chart[i, j]:
                        for rt, ru in chart[j, i + size]:
                            if isinstance(rt, tuple) and (lu and ru or not unit):             # basic
                                cell |= {(wants(s, rt[1]), True) for s, x in tails(lt) if x == rt[0]}
                            if lt in word.values() and isinstance(lt, tuple) and rt != 'p':    # lifted: not a prefix
                                cell |= {(wants(s, lt[1]), False) for s, x in tails(rt) if x == lt[0]}
        if any(t == 'v1' for t, u in chart[0, n + 1]):
            good.add(''.join(map(str, order)))
    return good


BOOK = {                                                                                     # what K&S say is possible. For focus they give examples, not a list
    ('nonneutral', 'prefix'): {'154', '1354', '1543', '12354', '12543', '15432'},            # (45)-(47) of appendix B, 'the only acceptable surface orders'
    ('nonneutral', 'none'): {'1234', '1243', '1432'},                                        # (57)
    ('neutral', 'prefix'): {'51234'}, ('neutral', 'none'): {'4123'},                          # (37)-(40), (21)-(27) of chapter 5
    ('focus', 'prefix'): {'51234', '54123', '54312', '54321', '21354', '21543', '31254'},    # (30) of chapter 3, (71)-(72) of appendix B
}
BAD = {'nonneutral': ['12345', '12534', '13542', '13254'], 'neutral': ['51243', '51432', '54123'], 'focus': ['35412', '41235', '54132']}


def chain(n, prefix, clause, **kw):
    """Orders as strings of numbers, for n verbs."""
    names = [str(i) for i in range(1, n + 1)]
    return {''.join(o).replace(f'{n}p', str(n + 1)) for o in orders(names, (n,) if prefix else (), clause=clause, **kw)}


def renumber(order):
    """K&S keep the number of a verb when others are left out: 154 is 132."""
    return ''.join(str(sorted(order).index(x) + 1) for x in order)


def costless(n):
    """Orders of n words that need neither of the paper's two costs: basic steps first, then only lifted ones."""
    out = set()
    for k in range(1, n + 1):
        out.add(''.join(map(str, list(range(1, k)) + list(range(n, k - 1, -1)))))
    return out


if __name__ == '__main__':
    every = lambda n: {''.join(p) for p in permutations('12345'[:n])}
    for clause in CLAUSES:
        got = chain(4, True, clause)
        book = {o for o in BOOK[clause, 'prefix'] if len(o) == 5}
        print(f'{clause:10} 4 verbs and a prefix, {len(every(5))} orders: derived {sorted(got)}')
        print(f'{"":10} K&S {sorted(book)}: {"the same" if got == book else ("missing " + str(sorted(book - got)) + " extra " + str(sorted(got - book)))}')
        for n in (2, 3):
            print(f'{"":10} {n} verbs and a prefix:', sorted(chain(n, True, clause)))
        for o in BAD[clause]:
            print(f'{"":10} *{o}', 'DERIVED' if o in got else 'not derived;', '' if avoids_213(tuple(map(int, o))) else '2-1-3 pattern')
    print('no prefix, nonneutral', sorted(chain(4, False, 'nonneutral')), '; neutral', sorted(chain(4, False, 'neutral')), '; focus', sorted(chain(4, False, 'focus')))
    print('one verb:', {c: [' '.join(o) for o in orders(['megy'], (1,), clause=c)] for c in CLAUSES})
    words = ['fogok', 'akarni', 'utalni', 'menni']
    for c in ('nonneutral', 'neutral'):
        print("'hate'", c, [' '.join(o) for o in orders(words, (4,), clause=c, closed=(3,))])
        print("'away-begin'", c, [' '.join(o) for o in orders(['fogok', 'akarni', 'kezdeni', 'menni'], (3, 4), clause=c, closed=(3,))])
    print('object:', sorted(' '.join(o) for o in orders(['fogom', 'akarni', 'szedni'], (3,), (3,))))
    print('costless orders of four words:', sorted(costless(4)), '; of 1-5:', sorted(costless(5)))
    print('bare rules, 1-5:', sorted(bare(4)), '; without "unit":', len(bare(4, False)), 'orders, of which verb 1 is first in',
          sorted(o for o in bare(4, False) if o[0] == '1'))
