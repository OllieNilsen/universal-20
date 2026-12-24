"""Norwegian clauses with a type for every word, and a proof for every sentence that is derived.

Entities n (subject), d (indirect object), e (object). Levels are numbers, and a lower level can stand where a higher one is wanted.
A verb wants its arguments in order, innermost first: n -o (d -o (e -o o)).
A full noun phrase is lifted in the lexicon, (e -o T) -o T. So is a weak pronoun, but the verb it wants is marked, and a marked argument cannot be passed on by a lift (One lift).
A lifted phrase takes one step of the hierarchy at a time: a single word that wants a level. A verb that wants its object is no step, since e is no level,
and a prepositional phrase is not a single word.
A topic has its ordinary type, but it waits: it combines anywhere (functors follow), and lands at the front of a finite clause, f => c.
A weak pronoun is no topic. If a verb is fronted instead, nothing waits.
A finite main verb can also wait, like an Italian infinitive (romance.py). Its weak pronouns then have the simple types e and d, so they come in the reverse order:
fortalte du det meg ikke. The verb lands above an adverb. A pronoun is lifted, or the verb waits, but not both.
G is an adverbial clause with a parasitic gap (uten å danse med _ først): it wants a verb phrase that still wants an object, and so does the result.
U is one without a gap, and wants a verb phrase that has its object. See GAPS in judgements.py.
Types are (x, y) for x -o y. The mark is ('weak', x). See CONDITIONS for what is assumed on top of the types.

python3 typed_clauses.py          the score, and what each condition does
python3 typed_clauses.py show     all 61 sentences with their derivations, and five on parasitic gaps
python3 typed_clauses.py compare  all orders of some words, against weak_pronouns.py"""
import sys
from functools import cache
from itertools import combinations, permutations

O, P2, F, CL = 10, 11, 39, 40                                 # verb phrase with its objects, with a particle phrase, finite clause, finished clause
CONDITIONS = {
    'steps': 'a lifted phrase takes one step of the hierarchy at a time: a single word that wants a level',
    'modifiers': 'a phrase that contains a modifier, or a verb that is not a finite main verb, is lifted to take a modifier',
    'second': 'a finite main verb comes before the adverbs, unless a focus particle precedes it',
    'one lift': 'the open argument of a weak pronoun is not passed on by a lift',
    'in order': 'the arguments of a verb are supplied in order',
    'particle': 'an object does not follow a verb and its particle phrase',
    'stranded': 'a fronted verb does not leave a full object behind',
    'landing': 'a waiting verb lands just above an adverb',
}
ALL = frozenset(CONDITIONS)
APPLIED = ALL - {'one lift'} | {'applied'}                    # a broader statement instead of 'one lift': see deficiency.py
ENTITY = {'S': 'n', 'I': 'd', 'O': 'e'}
bare = lambda x: x[1] if isinstance(x, tuple) and x[0] == 'weak' else x
strip = lambda t: (strip(bare(t[0])), strip(t[1])) if isinstance(t, tuple) else t
verbal = lambda x: isinstance(x, tuple)                       # wants a verb that still wants something


def chain(args, end=O):
    for a in reversed(args):
        end = (a, end)
    return end


FRAMES = [tuple(a for a in 'nde' if a in keep) for keep in ('', 'n', 'd', 'e', 'nd', 'ne', 'de', 'nde')]
FRONT = FRAMES + [('d', 'n'), ('d', 'n', 'e')]                # after a fronted verb the subject may be above the indirect object
VERBS = sorted({chain(f[i:]) for f in FRONT for i in range(len(f))}, key=str)


def wants_object(t):
    return isinstance(t, tuple) and (t[0] == 'e' or wants_object(t[1]))


def lexicon(words, on=ALL):
    """[(type, kind)] for each word. kind: arg, weak, adverb, focus, aux, low, fin, high, comp, verb, particle, topic."""
    aux = sorted(w for w in words if w[0] == 'v' and w != 'v9')
    embedded, finite = words[0] == 'C', not aux and words[0] != 'C'
    fronted = words[0] == 'v9' and bool(aux)
    out = []
    for i, w in enumerate(words):
        b, here = w[0], []
        if b == 'x':
            here = [((F, F), 'topic')]
        elif b == 'C':
            here = [((F - .5, CL), 'comp')]
        elif b in 'af':
            k = 30 - int(w[1:])
            here = [((k - .5, k), 'focus' if b == 'f' else 'adverb')]
        elif w == 'v9':
            frames = [f for f in (FRONT if fronted else FRAMES) if 'n' not in f or finite or fronted]
            here = [(chain(f), 'verb') for f in frames]
        elif b == 'v':
            k = 20 - int(w[1:])
            here = [((F - .5, F), 'fin')] if not embedded and w == aux[0] else [((k - .5, k), 'aux')] + [((v, v), 'low') for v in VERBS]
        elif b in 'GU':
            here = [((v, v), 'particle') for v in VERBS if wants_object(v) == (b == 'G')] + [((O, P2), 'particle')] * (b == 'U')
        elif b == 'P':
            here = [((O, P2), 'particle')] + [((v, v), 'particle') for v in VERBS]
        else:
            e = ENTITY[b]
            here = [((v, v[1]), 'weak' if w[-1] == 'w' else 'arg') for v in VERBS if v[0] == e]
            if b == 'S' and (not finite or i == 0):
                here += [((h, h + .5), 'high') for h in range(20, 31)]
            if 'stranded' in on and fronted and w in ('I', 'O') and i > words.index(aux[0]):
                here = []
        out.append(here)
    return out, finite, fronted


def fits(have, want):
    have, want = strip(have), strip(bare(want))
    if isinstance(have, tuple) and isinstance(want, tuple):
        return have[0] == want[0] and fits(have[1], want[1])
    return have == want or isinstance(have, (int, float)) and isinstance(want, (int, float)) and have <= want


def tails(t):
    s = ()
    while True:
        yield s, t
        if not isinstance(t, tuple):
            return
        s, t = s + (t[0],), t[1]


def derive(words, on=ALL, best=True):
    """{type: derivation} for the sentence. A derivation is (type, word, kind) or (type, rule, passed on, left, right);
    'waits' is basic with a waiting functor, and 'land' puts it in front."""
    words = tuple(words)
    if 'C' in words[1:] or 'x' in words[1:]:
        return {}
    lex, finite, fronted = lexicon(words, on)
    n = len(words)
    adverbs = [w[0] in 'af' for w in words]
    has_verb = lambda i, j: 'v9' in words[i:j]
    waiter = 0 if words[0] in ('x', 'S', 'I', 'O') else None                                   # otherwise a fronted verb or a complementiser
    if waiter is None and not fronted and words[0] != 'C':
        return {}
    MOD = {'adverb', 'focus', 'aux', 'fin', 'high', 'comp', 'topic', 'low'}

    @cache
    def build(i, j):
        """{(type, kinds, is there a waiting word?): derivation}"""
        cell = {}

        def put(t, d, ks, w=False):
            if (t, ks, w) in cell:
                return
            cell[t, ks, w] = d
            if waiter == 0 and not w:                                                          # the topic combines, and waits
                for f, kind in lex[0]:
                    for s, x in tails(t):
                        if fits(x, f[0]) and not skips(s, f[0]):
                            put(chain(s, f[1]), (chain(s, f[1]), 'waits', len(s), d, (f, words[0], 'waits')), ks, True)
        if j - i == 1:
            for t, kind in lex[i]:
                if kind == 'weak':
                    t = (('weak', t[0]), t[1])
                put(t, (t, words[i], kind), frozenset({kind}))
            return cell
        for k in range(i + 1, j):
            for (lt, lk, lw), l in build(i, k).items():
                for (rt, rk, rw), r in build(k, j).items():
                    if lw and rw:
                        continue
                    if isinstance(rt, tuple):                                                  # basic: argument, then functor
                        for s, x in tails(lt):
                            if fits(x, rt[0]) and basic(i, k, j, s, rt[0], lk, rk):
                                put(chain(s, rt[1]), (chain(s, rt[1]), 'basic', len(s), l, r), lk | rk, lw or rw)
                    if k == i + 1 and isinstance(lt, tuple):                                   # lifted: one word, then what it wants
                        for s, x in tails(rt):
                            if fits(x, lt[0]) and lifted(i, j, s, lt[0], lk, rk):
                                put(chain(s, lt[1]), (chain(s, lt[1]), 'lifted', len(s), l, r), lk | rk, lw or rw)
        if finite and words[i] == 'v9':
            for d in waiting_verb(i, j):
                put(d[0], d, frozenset({'verb', 'adverb'} if adverbs[j - 1] else {'verb'}))
        return cell

    def waiting_verb(i, j):
        """(v9 ; [subject] pronouns [adverb]), and then the verb lands. The pronouns are plain arguments, so each comes before what it combines with."""
        end = j - 1 if adverbs[j - 1] else j
        if end == j and 'landing' in on:
            return
        subject = words[i + 1:i + 2] == ('S',)
        pronouns = words[i + 1 + subject:end]
        frame = tuple(ENTITY[w[0]] for w in reversed(pronouns)) if pronouns and all(w in ('Iw', 'Ow') for w in pronouns) else None
        if frame not in (('e',), ('d',), ('d', 'e')):
            return
        d = (chain(frame), 'v9', 'waits')
        for w in reversed(pronouns):
            d = (d[0][1], 'basic', 0, (d[0][0], w, 'word'), d)
        for h in range(20, 31) if subject else [None]:                                         # the subject is among the adverbs
            e = (h + .5, 'lifted', 0, ((h, h + .5), 'S', 'high'), d) if subject else d
            if end == j:
                yield (e[0], 'land', e)
            for a, kind in lex[end] if end < j else ():
                if fits(e[0], a[0]):
                    yield (a[1], 'land', (a[1], 'basic', 0, e, (a, words[end], kind)))

    def skips(s, x):
        return 'in order' in on and verbal(bare(x)) and any(isinstance(a, str) for a in s)

    def basic(i, k, j, s, x, lk, rk):
        if skips(s, x):
            return False
        if 'applied' in on and any(isinstance(a, tuple) and a[0] == 'weak' for a in s):
            return False
        if words[k] == words_fin:
            return fronted and i == 0 and j == n and not s and has_verb(i, k) and not any(w[0] == 'S' for w in words[:k])     # the fronted verb
        if {'fin', 'comp'} & (lk | rk):
            return False
        if 'particle' in on and words[k - 1] in ('P', 'G', 'U') and words[k][0] in 'SIO':
            return False
        if 'modifiers' in on and rk & MOD:
            return not (rk & {'aux', 'high'} or lk & MOD or has_verb(i, k) and not finite)
        return True

    def lifted(i, j, s, x, lk, rk):
        kind = next(iter(lk))
        if skips(s, x):
            return False
        if {'one lift', 'applied'} & on and any(isinstance(a, tuple) and a[0] == 'weak' for a in s):
            return False
        if 'steps' in on and (kind == 'particle' or not isinstance(x, (int, float))):          # not a single word, or what it wants is no level
            return False
        if kind == 'fin':
            return has_verb(i, j) != fronted
        if 'second' in on and kind in ('adverb', 'focus') and finite and has_verb(i, j):
            return adverbs[i + 1] and (words[i + 1][0] == 'f' or not words[i + 1][0] == 'v') or kind == 'focus' and words[i + 1] == 'v9'
        return True
    words_fin = min((w for w in words if w[0] == 'v' and w != 'v9'), default=None) if words[0] != 'C' else None
    if waiter == 0:
        done = [d for (t, _, w), d in build(1, n).items() if w and fits(t, F)] if n > 1 else []
        return {CL: (CL, 'land', done[0])} if done else {}
    return {t: d for (t, _, _), d in build(0, n).items() if t == (F if fronted else CL)}


def derivable(words, on=ALL):
    return bool(derive(words, on))


# From the derivation to single inferences, and an independent check of each.
def proof(d):
    """(type, word) | (type, 'elim', argument, functor) | (type, 'comp', functor) | (type, 'lift', phrase)."""
    if d[1] == 'land':
        return (d[0], 'land', proof(d[2]))
    if len(d) == 3:
        t, w, kind = d
        t = strip(t)
        return (t, w, 'waits') if kind == 'waits' else (t, w)
    t, rule, k, left, right = d
    t, l, r = strip(t), proof(left), proof(right)
    if rule != 'lifted':
        for a in [x for x, _ in zip(_open(l[0]), range(k))][::-1]:
            (x, y) = r[0]
            r = (((a, x), (a, y)), 'comp', r)
        return (t, 'elim', l, r)
    return (t, 'elim', l, ((l[0], t), 'lift', r))


def _open(t):
    while isinstance(t, tuple):
        yield t[0]
        t = t[1]


def check(p):
    """Is every line an instance of its rule? Subsumption (a lower level for a higher one) is only used where a phrase meets what wants it."""
    if len(p) == 2 or p[2] == 'waits':
        return True
    t, rule, *q = p
    if rule == 'elim':
        a, f = q[0][0], q[1][0]
        good = isinstance(f, tuple) and fits(a, f[0]) and f[1] == t
    elif rule == 'land':
        good = t == q[0][0] or fits(q[0][0], F) and t == CL
    elif rule == 'comp':
        (s, x), (s2, y) = t
        good = s == s2 and q[0][0] == (x, y)
    else:                                                                                      # s -> x  gives  (x -o y) -o (s -> y)
        (x, y), rest = t
        good = any(fits(z, x) and chain(s, y) == rest for s, z in tails(q[0][0]))
    return good and all(map(check, q))


def pair(p):
    """(waiting words, main words) of a proof."""
    if len(p) == 2:
        return [], [p[1]]
    if p[2] == 'waits':
        return [p[1]], []
    w, m = (sum(x, []) for x in zip(*map(pair, p[2:])))
    return ([], w + m) if p[1] == 'land' else (w, m)


def name(t):
    """o: verb phrase with its objects. a4: up to adverb 4. <a4: anything lower than a4. f, c: finite and finished clause."""
    if isinstance(t, tuple):
        return (f'({name(t[0])})' if isinstance(t[0], tuple) else name(t[0])) + ' ⊸ ' + name(t[1])
    if isinstance(t, str):
        return t
    if t % 1 and t != 30.5:
        return '<' + name(int(t + .5))
    return {O: 'o', P2: 'p', F: 'f', CL: 'c', 20: 'v', 30: 'a', 30.5: 's'}.get(t) or (f'v{20 - t}' if t < 20 else f'a{30 - t}')


def show(p, depth=0, name=name):
    """The proof as text: each line follows from the lines indented below it."""
    pad = '    ' + '  ' * depth
    if len(p) == 2 or p[2] == 'waits':
        return [f"{pad}{name(p[0])}    {p[1]}{' (waits)' if len(p) == 3 else ''}"]
    rule = {'elim': '⊸E', 'lift': 'LIFT', 'comp': 'COMP', 'land': 'LAND'}[p[1]]
    return [f'{pad}{name(p[0])}    [{rule}]'] + [line for q in p[2:] for line in show(q, depth + 1, name)]


def excluded_by(words):
    """The smallest sets of conditions that exclude a sentence; [()] if the types and the verb-second frame do; [] if it is derived."""
    out = []
    for k in range(len(CONDITIONS) + 1):
        for c in combinations(CONDITIONS, k):
            if not any(set(x) <= set(c) for x in out) and not derivable(words, frozenset(c)):
                out.append(c)
    return out


if __name__ == '__main__':
    import weak_pronouns
    from judgements import D, GAPS, NEW
    if 'show' in sys.argv:                                                                     # every sentence with its derivation, or what excludes it
        for label, good, w in D + NEW + GAPS:
            ds = list(derive(w).values())
            print(f"\n{label}  {'' if good else '*'}{' '.join(w)}{'' if bool(ds) == bool(good) else '    <-- WRONG'}")
            why = [' + '.join(c) or 'the types and the verb-second frame' for c in excluded_by(w)]
            print('\n'.join(show(proof(ds[0]))) if ds else '    not derived. Excluded by: ' + ', or '.join(why))
        sys.exit()
    wrong = []
    for name, good, w in D + NEW:
        ds = derive(w)
        for d in ds.values():
            assert check(proof(d)) and pair(proof(d)) == ([], list(w)), name
        if bool(ds) != bool(good):
            wrong.append((name, good, ' '.join(w)))
    print(61 - len(wrong), 'of 61; wrong:', wrong)
    for c in CONDITIONS:
        on = ALL - {c}
        print('without', c, [(n, g, ' '.join(w)) for n, g, w in D + NEW if derivable(w, on) != derivable(w)])
    print('no conditions: wrong', [n for n, g, w in D + NEW if derivable(w, frozenset()) != bool(g)])
    if 'compare' in sys.argv:
        for bag in ('S v9 Ow a4', 'S v9 O a4', 'S v1 v9 Ow a4', 'S v1 v9 O a4', 'C S v9 Ow a4', 'C S v9 O a4', 'x v9 S O a4', 'x v9 S Ow a4', 'S v1 v2 v9 Ow a4', 'x v9 S I O a4', 'x v9 Sw Iw Ow', 'S v1 v9 I O', 'x v1 S v9 O a4', 'O v1 S P v9 a4', 'S v9 f3 O a4'):
            new, old = [{p for p in permutations(bag.split()) if f(p)} for f in (derivable, weak_pronouns.gram)]
            print(bag, '| both', len(new & old), '| only typed', [' '.join(p) for p in sorted(new - old)], '| only old', [' '.join(p) for p in sorted(old - new)])
