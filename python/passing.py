"""Research: what lets AK derive inverse cross-serial orders, and what excludes them. See ABAR.md, section 9.

Verbs V1 > V2 > ..., verb i with its own argument Ai. No phrase can be kept, so a word is directly followed by its arguments, from the first to the last
(main theorem). The strings of a type are therefore generated from the top. Instead of listing types, we start from basic ones and close them under

  RAISE   a noun phrase a, or a verb phrase P, also has the type  (a -o X) -o X
  PASS    a word  A -o B  also has the type  (x -o A) -o (x -o B)       (composition with what the argument lacks; Geach's rule)

Options:
  listed      a verb may put its own argument anywhere among those that it passes on, as a list of types allows
  raised_pass a raised word may pass on as well
  own_first   the basic type of a verb wants its own argument before its verb phrase

python3 passing.py"""
from functools import lru_cache
from itertools import combinations, permutations


def lacks(xs, then):
    return (xs[0], lacks(xs[1:], then)) if xs else then


def lexicon(n, listed=False, raised_pass=False, own_first=False):
    """word -> set of types. The atoms v1 ... stand for phrases that cannot be kept."""
    v = [f'v{i}' for i in range(n + 1)]
    a = [f'a{i}' for i in range(n + 1)]
    lack = {n: {(a[n],)}}                                                        # what a phrase with the verbs i ... n can lack
    basic, wants_vp = {n: {(None, (a[n],))}}, {n: set()}                         # (what the verb asks for, what it then lacks); phrases that lack a verb phrase
    for i in range(n - 1, 0, -1):
        lack[i], basic[i], pairs = set(), set(), set()
        for s in {t[k:] for t in lack[i + 1] for k in range(len(t) + 1)}:        # the phrase below may have got some of its arguments
            P = lacks(s, v[i + 1])
            for k in range(len(s) + 1) if listed else [len(s)]:                  # PASS puts its own argument last
                new = s[:k] + (a[i],) + s[k:]
                lack[i].add(new)
                basic[i].add((P, new))
                pairs.add((P, lacks(new, v[i])))
            if own_first:
                lack[i].add(s)
                basic[i].add((a[i], (P,) + s))
                pairs.add((P, lacks(s, v[i])))
        wants_vp[i] = pairs | {(x, r2) for x, r in wants_vp[i + 1] for q, r2 in pairs if q == r}      # PASS of a missing verb phrase, for 3-1-2

    def results(i, P):
        """RAISE: a phrase P of verb i, or what asks for the verbs above it."""
        yield P
        for j in range(i - 1, 0, -1):
            for x, q in wants_vp[j]:
                if x == P:
                    for r in results(j, q):
                        yield (P, q), r
    lex = {}
    for i in range(1, n + 1):
        types = set()
        for want, s in basic[i]:
            front = () if want is None else (want,)
            for k in range(len(s) + 1):
                for r in results(i, lacks(s[k:], v[i])):
                    types.add(lacks(front + s[:k], r))
        if i < n:                                                                # a missing verb phrase is passed on
            types |= {((x, r), (x, r2)) for x, r in wants_vp[i + 1] for q, r2 in wants_vp[i] if q == r}
        lex[f'V{i}'] = types
    every = set()

    def sub(t):
        if t not in every:
            every.add(t)
            if isinstance(t, tuple):
                sub(t[0]), sub(t[1])
    for ts in list(lex.values()):
        for t in ts:
            sub(t)
    nouns = {i: set() for i in range(1, n + 1)}
    size = -1
    while size != len(every):
        size = len(every)
        for t in list(every):
            xs, r = (), t
            while isinstance(r, tuple) and isinstance(r[0], str) and r[0][0] == 'a':
                i = int(r[0][1:])
                nouns[i].add((t, lacks(xs, r[1])))                               # RAISE, and after that PASS if xs is not empty
                sub(lacks(xs, r[1]))
                if not raised_pass:
                    break
                xs, r = xs + (r[0],), r[1]
    lex.update({f'A{i}': ts for i, ts in nouns.items()})
    return lex


def strings(lex, goal):
    @lru_cache(None)
    def gen(T, words):
        out = set()
        for w in words:
            for t in lex[w]:
                out |= {(w,) + s for s in after(t, T, words - {w})}
        return frozenset(out)

    @lru_cache(None)
    def after(t, T, words):
        out = set()
        if t == T and not words:
            out.add(())
        if isinstance(t, tuple):
            for r in range(1, len(words) + 1):
                for c in combinations(sorted(words), r):
                    c = frozenset(c)
                    left = gen(t[0], c)
                    if left:
                        right = after(t[1], T, words - c)
                        out |= {x + y for x in left for y in right}
        return frozenset(out)
    return gen(goal, frozenset(lex))


def pick(s, letter):
    return tuple(int(w[1:]) for w in s if w[0] == letter)


def report(n, **how):
    found = strings(lexicon(n, **how), 'v1')
    clusters = sorted({(pick(s, 'A'), pick(s, 'V')) for s in found if all(w[0] == 'A' for w in s[:n])})
    return found, clusters


def permutation():
    """B and T together give C: C = B(T(BBT))(BBT). So RAISE and PASS, used freely, permute what a word wants."""
    B = lambda f: lambda g: lambda x: f(g(x))
    T = lambda x: lambda f: f(x)
    b = B(B)(T)
    C = B(T(b))(b)
    return C(lambda x: lambda y: (x, y))(1)(2) == (2, 1)


def one_choice(n):
    """With raised words that pass on: is the straight order derived for every order of the verbs that has another order of the arguments?"""
    clusters = set(report(n, raised_pass=True)[1])
    return all((tuple(range(1, n + 1)), v) in clusters for _, v in clusters)


def scopes():
    """Scope when a raised word passes on that x is lacking, or that a quantifier over x is. Base order A > B > C; the verb wants the lowest first."""
    def quantifier(name):
        return lambda f: name + f(name.lower())

    def use(q, P, k):
        """q takes a phrase that wants x first, and then k other arguments."""
        return q(P) if k == 0 else lambda y: use(q, lambda x: P(x)(y), k - 1)

    def high(q, P, k=0):
        return lambda x: use(q, P(x), k)

    def low(q, P, k=0):
        return lambda r: use(q, lambda y: use(r, lambda x: P(x)(y), k), k)
    A, B, C = map(quantifier, 'ABC')
    two, three = (lambda b: lambda a: ''), (lambda c: lambda b: lambda a: '')
    b_high, b_low = high(B, three, 1), low(B, three, 1)
    return {'A B': {use(A, use(B, two, 1), 0)},
            'B A': {use(B, high(A, two), 0), low(A, two)(B)},
            'A B C': {use(A, use(B, use(C, three, 2), 1), 0)},
            'C A B': {use(C, high(A, b_high), 0), low(A, b_high)(C), use(A, b_low(C), 0)}}


def inverted(found, n):
    return sum(pick(s, 'A') != tuple(range(1, n + 1)) for s in found)


if __name__ == '__main__':
    print('C from B and T:', permutation())
    for n in (2, 3, 4):
        for how in ({}, {'listed': True}, {'raised_pass': True}, {'own_first': True}):
            if n == 4 and how:
                continue
            found, clusters = report(n, **how)
            back = tuple(range(n, 0, -1))
            show = lambda k: ' '.join(sorted({''.join(map(str, c[k])) for c in clusters}))
            print(f"{n} pairs, {', '.join(how) or 'PASS and RAISE only'}: {len(found)} strings, {inverted(found, n)} with some argument before a higher one. "
                  f"Arguments first: verbs {show(1)}, arguments {show(0)}. Inverse cross-serial: {(back, back) in clusters}")
    print('Scrambling: the straight order is always there as well:', one_choice(2), one_choice(3))
    print('Scopes:', {k: sorted(v) for k, v in scopes().items()})
