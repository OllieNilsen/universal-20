"""The clause grammar of holmberg.py with right adjoints only, as in lifting.py.

Every need looks to the left:
  arguments   A verb offers places (l w s), and each argument needs one on its left (w^r).
  modifiers   An adverb, auxiliary, focus particle or complementiser has one type and follows (h^r h).
              It comes first because the phrase is lifted to take it: h -> h^r h^rr h.
  verb second The rest of the clause needs the front piece on its left, and then a topic.
Norwegian lifts every phrase that takes a modifier, up to the complementiser.
"""
import sys
from functools import cache

from holmberg import LET, T, con, isr, le, lex as old_lex, lex_pp as old_lex_pp

PLACES = set('o w od ot i z id it s sd st sw k p'.split())
RANKS = range(1, 10)


def E(*pieces):
    return tuple(sorted((T(t) if isinstance(t, str) else t, tuple(s.split()) if isinstance(s, str) else s) for t, s in pieces))


def mirror(e):
    """Arguments and verbs: a place is offered (k) instead of needed (k^l), and an argument needs it (k^r)."""
    return tuple(sorted((tuple((b, 1) if i == 0 and n == 0 and b in PLACES else (b, 0) for i, (b, n) in enumerate(t)), s) for t, s in e))


def lexicon(w, pp=False):
    b = w[0]
    if w == 'C':
        return [E(('g1^r e', w))]                                        # needs a joined clause
    if b in 'af':
        i = int(w[1:])
        j = min(i + 1, 9)
        return [E((f'{L}{j}^r {L}{i}', w)) for L in LET] + ([E((f'g{j}^r s{i}', w))] if b == 'f' else [])
    if b == 'v':
        out = []
        for e in (old_lex_pp if pp else old_lex)(w):
            if (T('h h^l'), (w,)) in e:
                out.append(E(('h^r h', w)))                              # auxiliary: follows a verb phrase
            elif (T('i9 h^l'), ()) in e:
                out.append(tuple(sorted(mirror([p for p in e if p[1]]) + E(('h^r i9', '')))))
            else:
                out.append(mirror(e))
        return out
    return [mirror(e) for e in (old_lex_pp if pp else old_lex)(w)]


SILENT = [E((f'{lo}{i}^r f{hi}^r {hi}{i}', '')) for hi, lo in (('o', 'r'), ('i', 'o'), ('s', 'i')) for i in RANKS]   # host of a detour
SILENT += [E((f's{i}^r l^r g{i}', '')) for i in RANKS]                   # the rest needs the front piece on its left
SILENT += [E(('g1^r x^r c', '')), E(('s1^r x^r c', ''))]                 # and then a topic
SILENT += [E(('l s', ''), ('h^r i9', ''))]                               # silent auxiliary of embedded clauses


@cache
def lift(t, m):
    """Lift a finished phrase so that it takes the modifier m on its left: h -> h^r h^rr h."""
    (low, _), (high, _) = m
    return ((high, 1), (low, 2), (high, 0)) if len(t) == 1 and t[0][1] == 0 and le(t[0][0], low) else None


@cache
def meet(t, u):
    """Join two types, cancelling outwards from where they meet."""
    k = 0
    while k < min(len(t), len(u)) and con((t[-1 - k], u[k])) is not None:
        k += 1
    return t[:len(t) - k] + u[k:] if k else None


def is_modifier(t, s):
    """A pronounced word that follows a verb phrase, the rest or a joined clause."""
    return len(s) > 0 and [n for _, n in t] == [1, 0] and (t[0][0][0] in 'hg' or isr(t[0][0]))


def joins(e):
    for i, (t, s) in enumerate(e):
        for j, (u, v) in enumerate(e):
            if i == j or is_modifier(u, v):                  # Norwegian: no modifier follows an unlifted phrase
                continue
            if is_modifier(t, s):
                u = lift(u, t)
            if u and (new := meet(t, u)) is not None:
                yield tuple(sorted([x for k, x in enumerate(e) if k not in (i, j)] + [(new, s + v)]))


atomic = lambda e: all(len(t) == 1 for t, _ in e)
FREE = False          # True: any two expressions may combine, not only when one of them has no needs or places left to fill


@cache
def merge(e, x):
    """Put the pieces together and join until nothing more cancels."""
    if not (FREE or atomic(e) or atomic(x)):
        return set()
    todo, seen, out = [tuple(sorted(e + x))], set(), set()
    while todo:
        y = todo.pop()
        if y not in seen:
            seen.add(y)
            more = list(joins(y))
            todo += more
            heads = [t[0] for t, _ in y]
            if not more and len(set(heads)) == len(heads):   # no two pieces that do the same job
                out.add(y)
    return out - {tuple(sorted(e + x))} if FREE else out


def strings(words, target=None, pp=False):
    """Every order the grammar gives for these words, or only the target."""
    n, chart, todo = len(words), {}, []
    ok = (lambda s: True) if target is None else (lambda s: not s or any(target[i:i + len(s)] == s for i in range(n)))

    def add(m, e):
        if e not in chart.setdefault(m, set()) and all(ok(s) for _, s in e):
            chart[m].add(e)
            todo.append((m, e))
    for i, w in enumerate(words):
        for e in lexicon(w, pp):
            add(1 << i, e)
    while todo:
        m, e = todo.pop()
        have = {t[0][0] for t, _ in e if len(t) == 1}
        for f in SILENT:
            t = f[0][0]
            if atomic(e) and (len(f) > 1 or all(any(le(h, b) for h in have) for b, n in t if n == 1)):
                for y in merge(e, f):
                    add(m, y)
        for m2 in [k for k in chart if not k & m]:
            for x in list(chart[m2]):
                for y in merge(e, x):
                    add(m | m2, y)
    return {e[0][1] for e in chart.get((1 << n) - 1, ()) if len(e) == 1 and e[0][0] in (T('c'), T('e'))}


def grammatical(words, pp=False):
    return tuple(words) in strings(tuple(words), tuple(words), pp)


# The pictures in section 5 of the paper. Each entry: item, type, word shown, note. Items with the same name belong together.
# "+" lifts the type before it; "&" is drawn together with the entry before it.
CLOSE = [('J', 's1^r l^r g1', '(join)', 'silent'), ('T', 'g1^r x^r c', '&', '')]
PICTURES = {
    'jeg-saa-n-ikke': [('S', 'x', 'jeg', 'topic'), ('v9', 'l w st', 'så', 'offers places'), ('S', 'st^r', '(jeg)', ''), ('Ow', 'w^r', '’n', ''),
                       ('v9', 'r9', '(rest)', 'empty'), ('a1', 'r2^r r1', 'ikke', ''), *CLOSE],
    'jeg-har-ikke-sett-n': [('S', 'x', 'jeg', 'topic'), ('v1', 'l st', 'har', ''), ('S', 'st^r', '(jeg)', ''), ('a1', 'i2^r i1', 'ikke', ''), ('v9', 'h w', 'sett', ''),
                            ('Ow', 'w^r', '’n', ''), ('v1', 'h^r i9', '(rest)', 'lifted: takes ikke'), ('+', 'i1^r i2^rr i1', '&', ''), *CLOSE],
    'kysset-har-jeg-henne-ikke': [('v9', 'x', 'kysset', 'topic'), ('v1', 'l k s', 'har', ''), ('S', 's^r', 'jeg', ''), ('v9', 'k^r w', '(kysset)', ''), ('Ow', 'w^r', 'henne', ''),
                                  ('v1', 'r9', '(rest)', 'empty'), ('a1', 'r2^r r1', 'ikke', ''), *CLOSE],
    'jeg-saa-ikke-ola': [('S', 'x', 'jeg', 'topic'), ('v9', 'l od st', 'så', ''), ('S', 'st^r', '(jeg)', ''), ('O', 'od^r', '(Ola)', ''), ('a1', 'o2^r o1', 'ikke', ''),
                         ('O', 'fo', 'Ola', ''), ('v9', 'r9', '(rest)', 'needs Ola, takes ikke'), ('H', 'r9^r fo^r o9', '&', ''), ('+', 'o1^r o2^rr o1', '&', ''), *CLOSE],
    'at-jeg-ikke-saa-n': [('C', 'g1^r e', 'at', ''), ('A', 'l s', '(front)', 'empty'), ('S', 's^r', 'jeg', ''), ('a1', 'i2^r i1', 'ikke', ''), ('v9', 'h w', 'så', ''), ('Ow', 'w^r', '’n', ''),
                          ('A', 'h^r i9', '(rest)', 'lifted: takes ikke'), ('+', 'i1^r i2^rr i1', '&', ''), ('J', 's1^r l^r g1', '(join)', 'lifted: takes at'), ('+', 'e^r g1^rr e', '&', '')],
}


def picture(entries):
    """Check that every item is in the lexicon and that all needs are met. Returns the order and what to draw."""
    items, flat, words, shown = {}, (), [], []
    for item, t, label, note in entries:
        t, said = T(t), item if item[0] in 'SOIvaC' and label[0] not in '(&' else ''
        if item == '+':
            i = max(k for k, (_, n) in enumerate(flat) if n == 0)
            assert le(flat[i][0], next(b for b, n in t if n == 2)), t
            flat = flat[:i] + t
            shown[-1][2] = shown[-1][2][:-1] + list(t)
            continue
        items.setdefault(item, []).append((t, (said,) if said else ()))
        words += [said] if said else []
        flat += t
        if label == '&':                                      # the inner pair cancels, and is not drawn
            assert con(tuple(shown[-1][2][-1:]) + t[:1]) is not None
            shown[-1][2] = shown[-1][2][:-1] + list(t[1:])
            shown[-1][1] = shown[-1][1] or note
        else:
            shown.append([label, note, list(t)])
    for item, e in items.items():
        assert tuple(sorted(e)) in (SILENT if item in 'JTHA' else lexicon(item)), (item, e)
    while (new := con(flat)) is not None:
        flat = new
    assert flat in (T('c'), T('e')), flat
    simple = {'od': 'd', 'st': 's', 'fo': 'f', 'h': 'v', 'g1': 'g'}      # shorter names; the ranks are left out
    name = lambda b: simple.get(b, 'r' if isr(b) else b)
    return ' '.join(words), [[w, note, [name(b) + 'ʳ' * n for b, n in t]] for w, note, t in shown]


def check(item):
    name, good, words, new = item
    return name, bool(good), grammatical(words, new), words


if __name__ == '__main__' and '--pictures' in sys.argv:
    import json
    print(json.dumps({name: picture(p)[1] for name, p in PICTURES.items()}, ensure_ascii=False, indent=1))
elif __name__ == '__main__':
    from multiprocessing import Pool
    from judgements import D, NEW
    for title, data, new in (('Nilsen 2003', D, False), ('Nilsen 2005', NEW, True)):
        with Pool() as pool:
            done = pool.map(check, [(*d, new) for d in data], 1)
        print(title, sum(g == r for _, g, r, _ in done), 'of', len(done), 'right')
        for name, g, r, words in done:
            if g != r:
                print('  ', name, 'should be', 'good' if g else 'out', ':', ' '.join(words))
