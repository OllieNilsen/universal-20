"""Norwegian clauses with the one lifting rule of open_lifting.py (see ONE_RULE.md): no tuples, no detours.

Hierarchy, outermost first:
    topic > finite auxiliary > adverbs a1 ... a9 > other auxiliaries > object > indirect object > subject > verb
A subject next to an auxiliary or complementiser is higher, at any height among the adverbs. A topic fills a gap.
A phrase covers an unbroken stretch and is one word; X Y, where Y still needs X; or i X, where X is lifted to take i.
So a 2-1-3 pattern is never possible. The CONDITIONS below are extra, for Norwegian. Each can be switched off.
"""
import sys
from functools import cache
from itertools import combinations, permutations

CONDITIONS = {
    'arguments': 'a phrase is not lifted to take an argument (verb before object)',
    'modifiers': 'a phrase is lifted to take an adverb, auxiliary or high subject, except after a fronted verb',
    'second': 'a finite main verb comes before the adverbs, unless a focus particle precedes it',
    'weak': 'a phrase that starts with a weak pronoun is not lifted to take an adverb',
}
TOP, C, FIN, AUX, OBJ, IND, SUBJ, PP, V = 0, 0, 1, 20, 30, 31, 32, 33, 40


def analyses(words, topic_gap=True):
    """Ways to give each word a level. Yields (words with level, finite main verb?, order after the topic must start with ...)."""
    if 'C' in words[1:] or 'x' in words[1:]:                     # both come first
        return
    base = {'O': OBJ, 'I': IND, 'P': PP}
    has_aux = any(w[0] == 'v' and w != 'v9' for w in words)
    embedded = words[0] == 'C'
    auxes = sorted(w for w in words if w[0] == 'v' and w != 'v9')
    fin = auxes[0] if has_aux and not embedded else None
    starts = [None]
    if not embedded:
        starts = ([0] if words[0] == 'x' or words[0][0] in 'SIO' else [None] if words[0] == 'v9' and fin else [])
    for topic in starts:
        rest = [w for i, w in enumerate(words) if i != topic]
        heights = [None]
        if any(w[0] == 'S' for w in rest) and (fin or embedded):
            heights = [h + .5 for h in range(FIN, 20)]
        elif embedded:
            continue
        for h in heights:
            for p in ((PP, OBJ - 1) if 'P' in words else (PP,)):
                out = []
                for w in rest:
                    k = (C if w == 'C' else FIN if w == fin else V if w == 'v9' else AUX + int(w[1:]) if w[0] == 'v' else
                         10 + int(w[1:]) if w[0] in 'af' else p if w == 'P' else h if w[0] == 'S' and h else SUBJ if w[0] == 'S' else base[w[0]])
                    out.append((k, w))
                yield tuple(out), not has_aux and not embedded, topic is None and not embedded


adverb = lambda x: 10 < x[0] < 20 and x[1][0] in 'af'
argument = lambda x: OBJ - 1 <= x[0] < V
helper = lambda x: 1 < x[0] < 30           # adverbs, auxiliaries and high subjects


def derivable(seq, finite, fronted, on):
    levels = sorted(k for k, _ in seq)
    if len(set(levels)) < len(levels):
        return False
    rank = {k: i for i, k in enumerate(levels)}
    span = lambda s: (min(rank[k] for k, _ in s), max(rank[k] for k, _ in s))

    @cache
    def build(s):
        lo, hi = span(s)
        if hi - lo + 1 != len(s):
            return False
        if len(s) == 1:
            return True
        i, x = s[0], s[1:]
        if rank[i[0]] == lo and may_take(i, x) and build(x):
            return True
        return any(span(s[:c])[0] == span(s[c:])[1] + 1 and may_join(s[:c], s[c:]) and build(s[:c]) and build(s[c:]) for c in range(1, len(s)))

    def may_take(i, x):
        whole = any(k == V for k, _ in x)
        if 'arguments' in on and argument(i) and not x[0][0] == PP:
            return False
        if 'second' in on and adverb(i) and finite and whole and not (x[0][1][0] == 'f' or adverb(x[0]) or i[1][0] == 'f' and x[0][0] == V):
            return False
        if 'weak' in on and adverb(i) and x[0][1][-1] == 'w':
            return False
        return i[0] != FIN or whole != fronted

    def may_join(x, y):
        if y[0][0] == FIN:
            return fronted
        if 'arguments' in on and x[-1][0] == PP and argument(y[0]):
            return False
        if 'modifiers' in on:
            if any(k == V for k, _ in x) and not finite and any(map(helper, y)):
                return False
            if any(map(helper, x)) and helper(max(y)) or any(helper(w) and not adverb(w) for w in y):
                return False
        return max(y)[0] != C and max(y)[0] != FIN
    return build(seq)


def grammatical(words, on=frozenset(CONDITIONS)):
    return any((not seq or seq[0][0] != 0 or seq[0][1] == 'C') and derivable(seq, fin, fr, on) for seq, fin, fr in analyses(tuple(words)))


def report(on=frozenset(CONDITIONS)):
    from judgements import D, NEW
    return [[(name, bool(good), ' '.join(w)) for name, good, w in data if grammatical(w, on) != bool(good)] for data in (D, NEW)]


if __name__ == '__main__':
    old, new = report()
    print('all conditions: Nilsen 2003 wrong:', old, '\n   Nilsen 2005 wrong:', new)
    for c in CONDITIONS:
        old, new = report(frozenset(CONDITIONS) - {c})
        print(f'without "{c}": wrong {[n for n, _, _ in old]} + {[n for n, _, _ in new]}')
    old, new = report(frozenset())
    print('no conditions: wrong', len(old), [n for n, _, _ in old], '+', [n for n, _, _ in new])
