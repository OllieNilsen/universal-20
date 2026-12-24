"""French and Italian clitics with the rules of the paper. Clitics are plain arguments (e accusative, d dative), so they come before the verb.

A clitic is not lifted: e is no level of the hierarchy, so only the lexicon could lift it. Noun phrases, and French moi, are lifted there. A verb can keep an argument open past an auxiliary (climbing).
Italian infinitives and French imperatives wait: (verb ; main part). They land in front of their clitics, which keep their order.
Two assumptions are taken from the literature on clitics:
  one_host   all clitics of a verb are taken together, by a verb that can host them (Kayne 1991; Manzini and Pescarini 2022)
  blocking   negation, and in French also vouloir, does not pass on the argument of a clitic (Kayne 1989, Solà 2002)
A lifted phrase takes one step of the hierarchy at a time, so no phrase is lifted to take a noun phrase or a clitic. Condition 1 of the paper also holds: a phrase is lifted to take an auxiliary.
python3 romance.py show prints every sentence with its derivation, or what excludes it.
clitics='lift' is the alternative in which clitics are lifted over an infinitive or imperative, instead of the verb waiting."""
import sys
from functools import cache

import typed_clauses
from simple import tails, wants

V, G = ('e', 'o'), ('e', ('d', 'o'))                          # see, give: give wants the accusative first
FULL = [(V, 'o'), (G, ('d', 'o'))]
LEVELS = 'oanfcm'
ITALIAN = dict(
    types={'lo': ['e'], 'me': ['d'], 'mi': ['d'], 'vedo': [V], 'dà': [G], 'vedere': [V], 'dare': [G], 'visto': [V], 'dato': [G], 'Maria': FULL, 'libro': FULL,
           'più': [('o', 'a')], 'non': [('a', 'n'), ('f', 'm')], 'voglio': [('n', 'f')], 'vuole': [('n', 'f')], 'ho': [('n', 'f')], 'ha': [('n', 'f')]},
    hosts={'vedo', 'dà', 'voglio', 'vuole', 'ho', 'ha'}, waits={'vedere', 'dare'}, high={'non', 'voglio', 'vuole', 'ho', 'ha'}, blocks={'non'})
FRENCH = dict(
    types={'le': ['e'], 'me': ['d'], 'vois': [V], 'vu': [V], 'voir': [V], 'donne': [G], 'donne!': [G], 'Marie': FULL, 'moi': [(('d', 'o'), 'o')],
           'pas': [('o', 'a')], 'ai': [('a', 'f')], 'veux': [('a', 'f')], 'je': [('f', 'c')], 'il': [('f', 'c')]},
    hosts={'vois', 'voir', 'donne', 'ai', 'veux'}, waits={'donne!'}, high={'ai', 'veux', 'je', 'il'}, blocks={'veux'})

GOOD = {'it': ['vedo Maria', 'lo vedo', 'non lo vedo', 'non lo vedo più', 'non vedo Maria', 'lo ho visto', 'non lo ho visto', 'non lo ho più visto', 'ho visto Maria',
               'voglio vedere lo', 'lo voglio vedere', 'non voglio vedere lo', 'non lo voglio vedere', 'voglio non vedere lo', 'voglio vedere Maria', 'vedere lo',
               'non vedere lo più', 'me lo dà', 'non me lo dà', 'me lo ha dato', 'vuole dare me lo', 'me lo vuole dare', 'mi dà libro', 'vuole dare mi libro', 'mi vuole dare libro'],
        'fr': ['je vois Marie', 'je le vois', 'je vois pas Marie', 'je le vois pas', 'je ai vu Marie', 'je le ai vu', 'je le ai pas vu', 'je ai pas vu Marie',
               'je veux le voir', 'je veux pas le voir', 'je veux voir Marie', 'pas le voir', 'il me le donne', 'il me le donne pas', 'donne! le moi', 'donne! me le']}
BAD = {'it': ['vuole dare libro mi', 'vuole mi dare libro', 'vedo lo', 'non vedo lo', 'vedo non lo', 'vedo più lo', 'ho visto lo', 'voglio lo vedere', 'lo vedere', 'vedere più lo',
              'ho lo visto', 'Maria vedo', 'Maria ho visto', 'lo non vedo', 'lo non ho visto', 'lo voglio non vedere', 'lo me dà', 'lo me ha dato', 'vuole dare lo me',
              'vuole me lo dare', 'me vuole dare lo', 'lo vuole dare me', 'dà me lo', 'me dà lo'],
       'fr': ['je vois le', 'je vois pas le', 'je ai vu le', 'je ai pas vu le', 'je Marie vois', 'je Marie ai vu', 'je Marie ai pas vu', 'je ai Marie vu',
              'je le pas vois', 'je ai le vu', 'je ai pas le vu', 'le je vois', 'le je ai vu', 'je le veux voir', 'je veux voir le', 'il le me donne']}
EXTRA = ['je pas le vois']                                    # bad, but derived: a finite verb must precede the adverb, as in Norwegian


def derive(sentence, language, one_host=True, blocking=True, clitics='wait'):
    """A derivation of the sentence, in the format of typed_clauses.py, or None."""
    x, words = {'it': ITALIAN, 'fr': FRENCH}[language], tuple(sentence.split())
    types, clitic, noun = x['types'], lambda w: x['types'][w][0] in ('e', 'd'), lambda w: w in ('Maria', 'libro', 'Marie', 'moi')
    fits = lambda a, b: a == b or isinstance(a, str) and isinstance(b, str) and a in LEVELS and b in LEVELS and LEVELS.index(a) <= LEVELS.index(b)

    def basic(t, d, f, e):                                                            # t, then the functor f
        return {wants(s, f[1]): (wants(s, f[1]), 'basic', len(s), d, e) for s, y in tails(t) if fits(y, f[0])}

    @cache
    def waiting(verb, main):
        """{type: derivation} of (verb ; main)."""
        out = {} if main else {t: (t, verb, 'waits') for t in types[verb]}
        if main and clitic(main[0]) and clitics == 'wait':                            # an argument comes first in the main part
            c = types[main[0]][0]
            out |= {t[1]: (t[1], 'basic', 0, (c, main[0], 'word'), d) for t, d in waiting(verb, main[1:]).items() if isinstance(t, tuple) and t[0] == c}
        if main and clitic(main[-1]) and clitics == 'lift':
            c = types[main[-1]][0]
            out |= {t[1]: (t[1], 'basic', 0, d, ((t, t[1]), main[-1], 'weak')) for t, d in waiting(verb, main[:-1]).items() if isinstance(t, tuple) and t[0] == c}
        if main and noun(main[-1]):
            for t, d in waiting(verb, main[:-1]).items():
                for f in types[main[-1]]:
                    out |= basic(t, d, f, (f, main[-1], 'word'))
        return out

    @cache
    def build(i, j):
        if j - i == 1:
            return {t: (t, words[i], 'word') for t in types[words[i]]}
        out = {t: (t, 'land', d) for t, d in waiting(words[i], words[i + 1:j]).items()} if words[i] in x['waits'] else {}   # the verb lands
        for k in range(i + 1, j):
            rest = next((w for w in words[k:j] if not clitic(w)), None)
            for left, dl in build(i, k).items():
                for right, dr in build(k, j).items():
                    if isinstance(right, tuple) and not (j - k == 1 and words[k] in x['high']):                       # basic
                        if left not in ('e', 'd'):
                            out |= basic(left, dl, right, dr)
                        elif right[0] == left and not (j - k == 1 and rest in x['waits']) and (rest in x['hosts'] or not one_host):
                            out[right[1]] = (right[1], 'basic', 0, dl, dr)
                    open_clitic = isinstance(right, tuple) and right[0] in ('e', 'd')
                    if one_host and open_clitic and any(map(clitic, words[k:j])) or blocking and open_clitic and words[i] in x['blocks']:
                        continue
                    if k == i + 1 and isinstance(left, tuple) and not noun(words[i]) and words[i] in x['high'] | {'più', 'pas'} and right not in ('e', 'd'):
                        for s, y in tails(right):                                                                       # lifted
                            if fits(y, left[0]):
                                out[wants(s, left[1])] = (wants(s, left[1]), 'lifted', len(s), dl, dr)
        return out
    return next((d for t, d in build(0, len(words)).items() if isinstance(t, str) and t in LEVELS), None)


def derivable(sentence, language, **options):
    return derive(sentence, language, **options) is not None


def level(t):
    """The levels as numbers, for the check in typed_clauses.py."""
    return (level(t[0]), level(t[1])) if isinstance(t, tuple) else 10 + LEVELS.index(t) if t in LEVELS else t


def proof(d):
    walk = lambda d: (level(d[0]), *(walk(p) if isinstance(p, tuple) else p for p in d[1:]))
    return typed_clauses.proof(walk(d))


def name(t):
    return (f'({name(t[0])})' if isinstance(t[0], tuple) else name(t[0])) + ' ⊸ ' + name(t[1]) if isinstance(t, tuple) else t if isinstance(t, str) else LEVELS[t - 10]


def excluded_by(sentence, language):
    """The smallest sets of the two assumptions that exclude it; [()] if neither is needed; [] if it is derived."""
    out = []
    for c in ((), ('one host',), ('blocking',), ('one host', 'blocking')):
        if not any(set(o) <= set(c) for o in out) and not derivable(sentence, language, one_host='one host' in c, blocking='blocking' in c):
            out.append(c)
    return out


def report(language, **options):
    return [s for s in GOOD[language] if not derivable(s, language, **options)], [s for s in BAD[language] if derivable(s, language, **options)]


if __name__ == '__main__':
    if 'show' in sys.argv:
        for language in ('it', 'fr'):
            for star, group in (('', GOOD[language]), ('*', BAD[language] + EXTRA * (language == 'fr'))):
                for s in group:
                    d = derive(s, language)
                    print(f"\n{star}{s}{'' if bool(d) != bool(star) else '    <-- WRONG'}")
                    print('\n'.join(typed_clauses.show(proof(d), name=name)) if d else
                          '    not derived. Excluded by: ' + ', or '.join(' + '.join(c) or 'the types, the limit on lifting and condition 1' for c in excluded_by(s, language)))
        sys.exit()
    for language in ('it', 'fr'):
        print(language, len(GOOD[language]), 'good,', len(BAD[language]), 'bad')
        for clitics in ('wait', 'lift'):
            for one_host in (False, True):
                for blocking in (False, True):
                    lost, wrong = report(language, one_host=one_host, blocking=blocking, clitics=clitics)
                    print(f'  {clitics}, one host {one_host}, blocking {blocking}: good but lost {lost}, bad but derived {wrong}')
