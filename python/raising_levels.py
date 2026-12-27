"""Finding 99. Raising and the Level Embedding Conjecture (Williams 2003, ch. 3).

a0, a1, a2, a3 are the levels of a clause, as in embedding.py. A word f_j takes level j - 1 and gives level j: f1 to, f2 the finite verb's ending, f3 that.
seem_k takes a phrase of size k that lacks a subject, and gives level 0, lacking a subject. So it passes on, and starts a new clause.
In finding 73, everything is let out if verbs pass on. Here all sizes of seem are allowed, and the only question is which f_j pass on a lacking subject:
ALL     every one
UP TO   those up to the level m where a subject is asked for in a simple clause. In a simple clause, nothing above m ever lacks a subject

python3 raising_levels.py"""
from itertools import product

from ak_raising import prove
from raising import W

TOP = 3
A = [f'a{j}' for j in range(TOP + 1)]
lacks = lambda j, x='s': W(x, A[j])


def f(j, m):
    """m: the highest level where a word passes on a lacking subject"""
    return [W(A[j - 1], A[j])] + [W(lacks(j - 1), lacks(j))] * (j <= m)


seem = lambda k: [W(lacks(k), lacks(0))]
say = [W(A[3], lacks(0))]                                                                # takes a complete that-clause
win = [lacks(0)]
she = ['s']


def derived(words, goal=A[TOP]):
    return any(prove((), ws, goal) for ws in product(*words))


def upper(m, rest):
    """(that) she -s ... : the subject before f2"""
    return [f(3, m), she, f(2, m), f(1, m)] + rest


def lower(k, m):
    return [f(j, m) for j in range(k, 0, -1)] + [win]


def raises(k, m):
    """She seems [size k: ... win]"""
    return derived(upper(m, [seem(k)] + lower(k, m)))


def twice(k1, k2, m):
    """She seems [size k1: to be likely [size k2: ... win]]"""
    return derived(upper(m, [seem(k1)] + [f(j, m) for j in range(k1, 0, -1)] + [seem(k2)] + lower(k2, m)))


def simple(m):
    return derived(upper(m, [win]))


def with_that(m):
    """She says that she wins"""
    return derived(upper(m, [say] + upper(m, [win])))


if __name__ == '__main__':
    print('size of the complement:', *range(TOP + 1))
    for m, name in ((TOP, 'ALL'), (2, 'UP TO 2')):
        print(f'{name:22}', *['+' if raises(k, m) else '*' for k in range(TOP + 1)], '  simple:', simple(m), ' that:', with_that(m))
    print('two raising verbs, up to 2:', {(a, b): twice(a, b, 2) for a in range(TOP + 1) for b in range(TOP + 1)})
