"""Finding 67. Pronouns without competition, after Jacobson (2007): a meaning that is not defined when two arguments are the same.

Where is the condition?
WORD      Jacobson: a word that takes a pronoun has a meaning that leaves out the cases where two of its own arguments are the same
PRONOUN   the pronoun has it. A reflexive takes a relation R and gives the property of y that R(y)(y).
          A pronoun for z takes R and gives the property of y that R(z)(y), if y is not z
BOTH

The meanings are put together by hand here, in the way that the types of findings 64 and 66 do. Nothing is passed on for pronouns.
z is what the pronoun refers to. A sentence is out with z if its meaning is not defined.

python3 irreflexive.py"""


class Undefined(Exception):
    pass


def distinct(*xs):
    if len(set(xs)) < len(xs):
        raise Undefined
    return True


def word(n, on, own=None):
    """A word with n arguments, of which those in own are its own (default: all). It is called with all of them at once"""
    return lambda *xs: distinct(*[xs[i] for i in (own or range(n))]) if on else True


def sentences(on_word, on_pronoun):
    """name -> (meaning as a function of z, the antecedents that are asked about)"""
    pro = lambda z: lambda R: lambda y: (distinct(y, z) if on_pronoun else True) and R(z)(y)      # as the reflexive: it takes a relation and gives a property
    two = word(2, on_word)
    place = lambda x: lambda y: two(x, 'the thing')                                             # y saw or put something behind x: bak relates x to the thing, not to y
    return {
        'Jon omtaler _': (lambda z: pro(z)(lambda x: lambda y: two(x, y))('Jon'), ['Jon']),
        'Per så en slange bak _': (lambda z: pro(z)(place)('Per'), ['Per']),
        'Jon ba Per snakke om _': (lambda z: pro(z)(lambda x: lambda y: two(x, y))('Per'), ['Jon', 'Per']),     # Per talks, Jon asks
        'Jon sa at Per snakket om _': (lambda z: pro(z)(lambda x: lambda y: two(x, y))('Per'), ['Jon', 'Per']),
        'Jon leste noen omtaler av _': (lambda z: two(z, 'the reviews'), ['Jon']),                             # the noun has no subject, so there is no y
        'Jon leser boken _s': (lambda z: pro(z)(lambda x: lambda y: two('the book', y))('Jon'), ['Jon']),        # the possessor is not an argument of leser
        'Vi fortalte Jon om _': (lambda z: pro(z)(lambda x: lambda y: word(3, on_word)(x, 'Jon', y))('vi'), ['Jon']),
        'Vi sparket Jon inne i haven _s': (lambda z: pro(z)(lambda x: lambda y: two('Jon', y))('vi'), ['Jon']),
        'Vi hørte Jon snakke om pengene _s': (lambda z: pro(z)(lambda x: lambda y: two('the money', y))('Jon'), ['Jon']),
    }


def possible(meaning, z):
    try:
        return bool(meaning(z))
    except Undefined:
        return False


def antecedents(on_word, on_pronoun):
    return {s: [a for a in asked if possible(m, a)] for s, (m, asked) in sentences(on_word, on_pronoun).items()}


# As reported. Norwegian: Hellan (2005), Lødrup (2008). English, for the translations: Reinhart and Reuland (1993) for the first two, and the usual judgements
NORWEGIAN = {'Jon omtaler _': [], 'Per så en slange bak _': [], 'Jon ba Per snakke om _': ['Jon'], 'Jon sa at Per snakket om _': ['Jon'], 'Jon leste noen omtaler av _': ['Jon'],
             'Jon leser boken _s': [], 'Vi fortalte Jon om _': [], 'Vi sparket Jon inne i haven _s': ['Jon'], 'Vi hørte Jon snakke om pengene _s': []}
ENGLISH = {**NORWEGIAN, 'Per så en slange bak _': ['Per'], 'Jon leser boken _s': ['Jon'], 'Vi hørte Jon snakke om pengene _s': ['Jon']}
DUTCH = {'Jon omtaler _': [], 'Per så en slange bak _': ['Per']}                              # haat zichzelf/*hem; naast zich/'m: Barbiers (2000), Broekhuis (2021)
WHERE = {'word': (True, False), 'pronoun': (False, True), 'both': (True, True)}


def wrong(where, reported):
    got = antecedents(*WHERE[where])
    return [s for s in reported if got[s] != reported[s]]


def failures():
    return wrong('both', NORWEGIAN) + wrong('word', ENGLISH) + wrong('word', DUTCH)


if __name__ == '__main__':
    show = lambda r: ', '.join(r) or 'none'
    got = {w: antecedents(*c) for w, c in WHERE.items()}
    print(f"{'condition in the':36}" + ''.join(f'{w:10}' for w in WHERE) + f"{'Norwegian':11}English")
    for s in NORWEGIAN:
        print(f'{s:36}' + ''.join(f'{show(got[w][s]):10}' for w in WHERE) + f'{show(NORWEGIAN[s]):11}{show(ENGLISH[s])}')
    for w in WHERE:
        print(f'{w}: wrong for Norwegian: {wrong(w, NORWEGIAN)}; for English: {wrong(w, ENGLISH)}; for Dutch: {wrong(w, DUTCH)}')
