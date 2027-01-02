"""Research for the paper on shared parts: two kinds of A-bar movement. See ARROWS.md, finding 121. This tests it.

WHICH      which problem is complete, so it can be shared: C takes it, and then a clause that has it in it (finding 111). The words in between do not matter, only closed domains do
HOW        how stands for a manner, and a manner lacks a verb phrase. What lacks something has to be taken at once when it comes first (axiom 7), so it cannot be shared. What how lacks is
           a clause that lacks a manner, and each word in between has to pass this on. Some words do (at 'that'), and others do not (om 'whether', the preposition på)
CERTAIN    a manner that has just been mentioned is like an individual. Then hvordan is complete, and behaves like hvilket problem

Each word has the same types in all the sentences. Embedded questions are open here, and only adjuncts are closed. All sentences are simplified: no auxiliaries and no inversion.

python3 which_and_how.py"""
from itertools import product

import shared_last
import shared_parts as q
from shared_parts import C as REL, closed, fin

M, HAS = ('v', 'v'), ('has', None, 's')                                                 # a manner
# s is a main clause and t an embedded one. If they had the same type, fordi 'because' could take the main clause as the reason
on = lambda t, x=M: ((x, t[0]), (x, t[1]))                                              # the type of a word that passes on that an x is lacking
verb = lambda c: [(c, ('b', 's')), ((M, c), ('b', (M, 's')))]                           # takes a c and the subject b, and passes on a manner
A = ('y', 'a')                                                                          # a property, as in syk 'sick'. It lacks a subject
LEXICON = {
    'hvor-syk': [((A, 's'), 'q')], 'man': ['b'], 'må': [fin('b', 'v', 's'), fin('b', (A, 'v'), (A, 's'))], 'se-ut': [(A, 'v')], 'se-ut*': [fin(((A, 'v'), (A, 'v')), (A, 'v'))],
    '[føle-seg]': [closed((A, 'v'))], 'føle-seg': [(A, 'g')], 'og-v': [fin((A, 'v'), (A, 'v'), (A, 'v'))], 'uten': [('g', closed(('v', 'v')))],
    'hvordan': [((M, 's'), 'q')], 'certain-manner': ['m'], 'hvilket': ['x'], 'Cx': [('x', (HAS, 'q'))], 'Cm': [('m', (HAS, 'q'))],
    'du': ['b'], 'Jon': ['e'], 'dårlig': [M],
    'oppførte': [fin('e', M, 't'), fin('m', 'e', 't')], 'løse': [fin('x', 'e', 't')],
    'sang': [fin('b', M, 's'), fin('m', 'b', 's')], 'danset': [fin('e', M, 't'), fin('m', 'e', 't')], 'løste': [fin('x', 'b', 's')],      # main clauses, for MORE
    'sang*': [fin('b', ((M, 's'), (M, 's')), M, 's')],                                    # lacks what og 'and' makes up with the second conjunct, as så lacks ikke Ola
    '[danset]': [fin('e', closed((M, 's')))], '[løste]': [fin('x', 'b', closed('s'))], '[løse]': [fin('x', 'e', closed('s'))],
    'tro': verb('c'), 'glemme': verb('c'), 'håpe': verb('c') + verb('p'), 'angre': verb('p'), 'regne': verb('p'), 'vite': verb('w') + verb('c'),
    'at': [('t', 'c'), on(('t', 'c'))], 'om': [('t', 'w')], 'på': [('c', 'p')], 'med': [('c', 'p')],
    'gå': [('b', 's')], 'fordi': [('t', closed(('s', 's')))], 'mens': [('t', closed(('s', 's')))],
    'og': [fin('s', 's', 's'), fin((M, 's'), (M, 's'), (M, 's'))],                       # takes two of the same kind, whatever they are
}
DATA = [                                                                                # ON: judgements by Øystein Nilsen, 27 December 2026. * is for bad, weird and odd
    ('hvordan du tro at Jon oppførte', True, 'ON'), ('hvordan du glemme at Jon oppførte', True, 'ON'), ('hvordan du håpe at Jon oppførte', True, 'ON'),
    ('hvordan du håpe på at Jon oppførte', False, 'ON'), ('hvordan du angre på at Jon oppførte', False, 'ON'), ('hvordan du regne med at Jon oppførte', False, 'ON'),
    ('hvordan du vite om Jon oppførte', False, 'ON'), ('hvordan du gå fordi Jon oppførte', False, 'ON'),
    ('hvilket Cx du vite om Jon løse', True, 'ON'), ('hvilket Cx du angre på at Jon løse', True, 'ON'), ('hvilket Cx du håpe på at Jon løse', True, 'ON'),
    ('certain-manner Cm du angre på at Jon oppførte', True, 'ON, sort of'), ('certain-manner Cm du regne med at Jon oppførte', True, 'ON, sort of'),
    ('certain-manner Cm du gå fordi Jon oppførte', False, 'ON, "I think"'), ('du gå fordi Jon oppførte dårlig', True, 'ON, with HVORDAN as an echo')]
TWO = [                                                                                 # judgements by Øystein Nilsen, 2 January 2027. se-ut* lacks what og makes up with the second conjunct
    ('hvor-syk må man se-ut', True, '(a control)'), ('hvor-syk må man se-ut* og-v [føle-seg]', True, 'ON'), ('hvor-syk må man se-ut uten føle-seg', False, 'ON'),
    ('hvor-syk må man se-ut* uten føle-seg', False, 'ON, the same')]
MORE = [                                                                                # what the types lead one to expect
    ('hvilket Cx du løste mens Jon løse', True), ('hvilket Cx du [løste] og Jon [løse]', True), ('hvordan du sang mens Jon danset', False), ('hvordan du sang og Jon [danset]', False), ('hvordan du sang* og Jon [danset]', True), ('hvordan du sang* mens Jon danset', False),
    ('certain-manner Cm du sang mens Jon danset', True)]


def derives(sentence, lexicon=LEXICON):
    words = [lexicon[w] for w in sentence.split()]
    goal = 'q' if sentence.split()[0] in ('hvordan', 'hvilket', 'certain-manner', 'hvor-syk') else 's'
    return any(q.structures(ws, goal) for ws in product(*words))


AN_ADVERB = [(name, (LEXICON['hvordan'][0], 'b', *ws)) for name, *ws in (               # How did Jon behave yesterday. today is an s -o s
    ('it takes the clause', fin('b', M, 's'), ('s', 's')), ('it takes the clause, and passes on the manner', fin('b', M, 's'), on(('s', 's'))),
    ('the verb takes it, as with ikke in Jeg så ikke Ola', fin('b', ('s', 's'), M, 's'), ('s', 's')))]
AS_IT_IS = [                                                                            # M itself is shared. Whether this is possible is left to axiom 7, with the conditions of shared_last.py
    ('how C Jon behaved', (M, (M, (HAS, 'q')), 'b', fin('b', M, 's')), 'q'),
    ('Right Node Raising of a manner, across om', ('b', ('w', ('b', closed('s'))), ('t', 'w'), 'e', fin('e', M, 't'), fin('s', 's', 's'), 'g', ('w', ('g', closed('s'))), ('t', 'w'),
                                                   'f', fin('f', M, 't'), M), 's')]


def closed_questions():
    """The rows of shared_parts.py that change if embedded questions are closed, as they were at first."""
    rows = [(k, name, [('s', closed('k')) if t == ('s', 'k') and ' why ' in name else t for t in ws], source) for k, name, ws, source in q.ROWS]
    return sorted({r[1] for r in q.results(rows=rows)} ^ {r[1] for r in q.results()})


if __name__ == '__main__':
    for s, want, source in DATA + TWO:
        got = derives(s)
        print('%-55s %-9s %-6s %s' % (s, 'derived' if got else '-', 'ok' if got == want else 'WRONG', source))
    print('\nA second gap:')
    for s, want in MORE:
        assert derives(s) == want, s
        print('%-55s %s' % (s, 'derived' if want else '-'))
    print('\nIf hvordan were always complete:')
    share = {**LEXICON, 'hvordan': ['m'], 'hvordan-C': LEXICON['Cm']}
    print('  wrong: %d of the 8 with hvordan' % sum(derives(s.replace('hvordan', 'hvordan hvordan-C'), share) != w for s, w, _ in DATA[:8]))
    print('\nAn adverb after the verb, as in How did Jon behave yesterday:')
    for name, ws in AN_ADVERB:
        print('  %-55s %s' % (name, 'derived' if q.structures(ws, 'q') else '-'))
    print('\nA manner that is shared as it is:')
    for name, ws, goal in AS_IT_IS:
        print('  %-55s %s' % (name, 'derived' if shared_last.structures(ws, goal) else '-'))
    print('\nThe sentences of finding 111 that come out right only if embedded questions are closed:', closed_questions())
