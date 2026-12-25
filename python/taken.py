"""Research for the second paper: no word is marked. What is taken by a functor can be displaced. See ARROWS.md, finding 37.

A word that takes something wants a <>:  Num is <>n0 -o n1.  <>A is what a phrase of type A is when there is a bracket around it. Rules, written A |- B:
  Displace     <>A * (B * C) |- B * (<>A * C)
  Rebracket    <>A * (B * C) |- (<>A * B) * C
  Dissolve     <>A * B |- <>(<>A * B)              if something at the left edge has a bracket of its own, the outer one can go. This is Inherit in heads.py, on
                                                   one side. It does not hold for the bracket of a domain
There is no rule <>A |- A: a bracket is there if and only if something takes the phrase in it.
Full noun phrases can be lifted: <>(d -o l) -o l. Such a noun phrase takes the verb, so the verb can be displaced.

The program works like heads.py. A tree is a word (a string), (left, right), or ('<>', tree) for what is taken, and ('[]', tree) if it is also a domain.

python3 taken.py"""
import base_orders
import boxes
import heads
from boxes import same

wrapped = lambda t: t[0] in ('<>', '[]')


def steps(t, remnants=False):
    """remnants: what is left keeps its bracket, so it can be displaced on its own.  <>A * <>B |- <>(<>A * B)"""
    if isinstance(t, str):
        return
    if wrapped(t):
        for r in steps(t[1], remnants):
            yield t[0], r
        inner = t[1]
        if t[0] == '<>' and not isinstance(inner, str) and not wrapped(inner) and wrapped(inner[0]):    # Dissolve
            yield (inner[0], ('<>', inner[1])) if remnants else inner
        return
    left, right = t
    if not isinstance(right, str) and not wrapped(right) and wrapped(right[0]):                 # Displace
        yield right[0], (left, right[1])
    if not isinstance(left, str) and not wrapped(left) and wrapped(left[0]):                    # Rebracket
        yield left[0], (left[1], right)
    for r in steps(left, remnants):
        yield r, right
    for r in steps(right, remnants):
        yield left, r


def string(t):
    return (t,) if isinstance(t, str) else string(t[1]) if wrapped(t) else string(t[0]) + string(t[1])


def lacks_level(t):
    return boxes.functor(t) and (t[0] not in base_orders.ARGUMENTS or lacks_level(t[1]))


def base(words, lift):
    memo = {}

    def go(part):
        if part not in memo:
            out = {(words[w], w) for w in part} if len(part) == 1 else set()
            items = sorted(part)
            for bits in range(1, 2 ** len(items) - 1):
                one = frozenset(w for i, w in enumerate(items) if bits >> i & 1)
                for f, x in ((f, x) for f in go(one) for x in go(part - one)):
                    closed = boxes.is_box(x[0])
                    if boxes.functor(f[0]) and same(x[0][1] if closed else x[0], f[0][0]):
                        t, taken = f[0][1], ('[]' if closed else '<>', x[1])
                        out |= {(t, (f[1], taken)), (t, (taken, f[1]))}
                        if lift and f[0][0] in base_orders.ARGUMENTS and not lacks_level(t):    # the noun phrase takes the verb. A domain stays closed
                            d = ('[]', x[1]) if closed else x[1]
                            out |= {(t, (d, ('<>', f[1]))), (t, (('<>', f[1]), d))}
            memo[part] = out
        return memo[part]
    return go(frozenset(words))


def orders(lexicon, goal, lift=True, remnants=False):
    todo = [tree for t, tree in base(heads.named(lexicon), lift) if same(t, goal)]
    seen = set(todo)
    while todo:
        for r in steps(todo.pop(), remnants):
            if r not in seen:
                seen.add(r)
                todo.append(r)
    return {string(t) for t in seen}


if __name__ == '__main__':
    for name, (lexicon, goal, marked) in {**heads.CASES, 'adverb, let, object, verb': (heads.LET, 'l2', {'V'})}.items():
        before = heads.orders(heads.named(lexicon), goal, marked)
        for lift in (True, False):
            got = orders(lexicon, goal, lift)
            print(f'{name}, {"lifted" if lift else "not lifted"}:', len(got), 'heads.py:', len(before), got == before, 'more', [' '.join(o) for o in sorted(got - before)][:8], 'fewer', [' '.join(o) for o in sorted(before - got)][:8])
