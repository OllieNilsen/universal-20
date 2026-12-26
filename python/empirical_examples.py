"""The worked examples of the empirical paper (paper/empirical.tex), with the types that are printed there, and the tables in its appendices.

lk('p') is a phrase that lacks something, written p with a minus in the paper. It is not an atom, so it cannot wait.

python3 empirical_examples.py            check the examples
python3 empirical_examples.py tables     print the tables, for paper/empirical_tables.tex"""
import sys
from itertools import permutations

import clitic_orders
import gaps
import judgements
from strict_waiting import strict

lk = lambda p: ('x', p)
W = lambda a, b: (a, b)                                                                 # a -o b
lift = lambda a, b: W(W(a, b), b)

# clusters: ik Cecilia de nijlpaarden zag voeren. a, b, c: the three noun phrases
v1, v2 = lk('v1'), lk('v2')
need = lambda *xs: W(xs[0], need(*xs[1:])) if len(xs) > 1 else xs[0]
DUTCH = {'ik': lift('a', v1), 'Cecilia': W(need('b', 'a', v1), need('a', v1)), 'nijlpaarden': W(need('c', 'b', 'a', v1), need('b', 'a', v1)),
         'zag': W(need('c', 'b', v2), need('c', 'b', 'a', v1)), 'voeren': need('c', 'b', v2)}
GERMAN = {**DUTCH, 'voeren': W(DUTCH['zag'], DUTCH['zag'][1])}
ENGLISH = {'saw': need(lk('n'), v2, v1), 'John': lk('n'), 'help': need(lk('m'), v2), 'Mary': lk('m')}

# Hungarian: 1 fogok, 2 kezdeni, 3 akarni, 4 menni, 5 be
h = {i: lk(f'h{i}') for i in range(1, 6)}
usual = {i: W(h[i + 1], h[i]) for i in range(1, 5)}


def run(*vs):
    """be asks for verb 4, then 3, and so on: (h5 -o h4) -o ((h4 -o h3) -o h3)"""
    out = h[vs[-1]]
    for v in reversed(vs):
        out = W(usual[v], out)
    return out


HU = {1: usual[1], 2: usual[2], 3: usual[3], 4: usual[4]}
HU_NEUTRAL = {1: W(W('w', h[2]), W('w', h[1])), 2: W(W('w', h[3]), W('w', h[2])), 3: W(W('w', h[4]), W('w', h[3])), 4: W('w', h[4]), 5: lift('w', h[1])}

# Norwegian: p the verb phrase, q with the adverb. w: a missing verb that has its object, u: one that lacks it
p, q, r, o, t = lk('p'), lk('q'), lk('r'), lk('o'), lk('t')
SHIFT = {'så': need(o, W('w', q), q), "'n": o, 'ikke': W('w', q)}
FULL = {'så': lift('u', q), 'ikke': W(W('u', p), W('u', q)), 'Ola': W('u', p)}
AMONG = {'leste': lift('u', r), 'vanligvis': W(W('u', q), W('u', r)), 'boka': W(W('w', q), W('u', q)), 'ikke': W('w', q)}
FRENCH = {'embrasse': lift('v', q), 'souvent': W(W('v', p), W('v', q)), 'Marie': W('v', p)}
PERFECT = {'har': W(q, t), 'ikke': W(p, q), 'sett': W(o, p), "'n": o}

# clitics: e accusative, d dative, f finite, i infinitive
f, i = lk('f'), lk('i')
CLIMB = {'lo': lift('e', f), 'voglio': W(W('e', i), W('e', f)), 'vedere': W('e', i)}
ENCLITIC = {'voglio': W(i, f), 'vedere': lift('w', i), 'lo': W('w', i)}
BEFORE = {'me': lift('d', f), 'lo': W(need('e', 'd', f), need('d', f)), 'porta': need('e', 'd', f)}
AFTER = {'portare': lift('w', i), 'me': W(W('w', W('d', i)), W('w', i)), 'lo': W('w', W('d', i))}
l, m, k = lk('l'), lk('m'), lk('k')
WEAK = {'donne': need(l, m, k), 'le': l, 'moi': m}
LU = {'mi': need(l, need('d', 'e', f), f), 'lu': l, 'V': need('d', 'e', f)}

# noun phrases: what the noun, the phrase with the adjective and the phrase with the numeral do. l lacks something, k asks for its modifier, c is complete
NP = {'N A Num Dem': 'kkk', 'Dem Num A N': 'lll', 'Dem N A Num': 'kkl', 'Dem Num N A': 'kll', 'N A Dem Num': 'kcl', 'Num N A Dem': 'klk', 'Dem N Num A': 'cll', 'N Dem A Num': 'ckl',
      'N Num A Dem': 'clk', 'N Dem Num A': 'cll', 'Dem A N Num': 'lkl', 'Num A N Dem': 'llk', 'A N Num Dem': 'lkk', 'A N Dem Num': 'lcl'}


def noun_phrase(kinds):
    """The types of N, A, Num and Dem. A phrase that asks for its modifier has the type that this modifier gives it."""
    words, phrase = ['N', 'A', 'Num', 'Dem'], [lk(f'n{j}') if k == 'l' else f'n{j}' for j, k in enumerate(kinds)] + ['n3']
    gives = lambda j: W(W(phrase[j], gives(j + 1)), gives(j + 1)) if j < 3 and kinds[j] == 'k' else phrase[j]
    return {w: gives(0) if j == 0 else W(phrase[j - 1], gives(j)) for j, w in enumerate(words)}


# (what, types, goal, the only orders)
EXAMPLES = [
    ('Dutch', DUTCH, v1, ['ik Cecilia nijlpaarden zag voeren']), ('German', GERMAN, v1, ['ik Cecilia nijlpaarden voeren zag']),
    ('English', ENGLISH, v1, ['saw John help Mary']),
    ('Hungarian a', {**HU, 5: run(4)}, h[1], ['1 2 3 5 4']), ('Hungarian b', {**HU, 5: run(4, 3)}, h[1], ['1 2 5 4 3']), ('Hungarian c', {**HU, 5: run(4, 3, 2)}, h[1], ['1 5 4 3 2']),
    ('Hungarian neutral', HU_NEUTRAL, h[1], ['5 1 2 3 4']),
    ('shift', SHIFT, q, ["så 'n ikke"]), ('full object', FULL, q, ['så ikke Ola']), ('object among adverbs', AMONG, r, ['leste vanligvis boka ikke']),
    ('perfect', PERFECT, t, ["har ikke sett 'n"]),
    ('raised verb', FRENCH, q, ['embrasse souvent Marie']), ('climbing', CLIMB, f, ['lo voglio vedere']), ('enclitic', ENCLITIC, f, ['voglio vedere lo']), ('me lo porta', BEFORE, f, ['me lo porta']), ('portarmelo', AFTER, i, ['portare me lo']),
    ('weak', WEAK, k, ['donne le moi']), ('mi lu', LU, f, ['mi lu V'])]


def orders(types, goal):
    return sorted(' '.join(map(str, x)) for x in permutations(types) if strict(tuple(types[w] for w in x), goal))


def failures():
    bad = [(name, orders(t, g), want) for name, t, g, want in EXAMPLES if orders(t, g) != want]
    for order, kinds in NP.items():
        found = orders(noun_phrase(kinds), 'n3')
        if order not in found or 'c' not in kinds and len(found) > 1:
            bad.append((order, kinds, found))
    return bad


def norwegian_table():
    rows = []
    for name, good, words in gaps.norwegian_data():
        assert gaps.norwegian(words) == good
        rows.append((name, good, judgements.SENTENCES.get(name) or name.lstrip('*')))
    return rows


def tables():
    esc = lambda s: s.replace('_', ' ').replace('%', '').replace("'", '’')
    rows = norwegian_table()
    label = lambda n: n.replace('2b+ikke', '2b').replace('2b-ikke', '2b, no \\word{ikke}') if n in judgements.SENTENCES else '--'
    cell = lambda r: f"{label(r[0])} & \\makebox[.6em][r]{{{'' if r[1] else '*'}}}\\word{{{esc(r[2])}}}"
    out = ['% Written by python/empirical_examples.py tables. Do not edit by hand.',
           r'\newcommand{\tablenorwegian}{\begingroup\footnotesize\begin{longtable}{@{}ll@{}}', r'\toprule', r'No. & Sentence\\', r'\midrule', r'\endhead', r'\bottomrule', r'\endfoot']
    out += [cell(r) + r'\\' for r in rows] + [r'\end{longtable}\endgroup}']
    out += [r'\newcommand{\tablevarieties}{\begingroup\footnotesize\begin{longtable}{@{}lp{9.6cm}@{}}', r'\toprule', r'Variety & Orders, with the source of the example\\', r'\midrule', r'\endhead', r'\bottomrule', r'\endfoot']
    for name, _, orders_, _ in clitic_orders.DATA:
        out.append(f"{name.replace(chr(39), '’')} & " + '; '.join(f"{o} ({w.replace(chr(39), '$' + chr(39) + '$')})" for o, w in orders_.items()) + r'\\')
    out += [r'\end{longtable}\endgroup}']
    return '\n'.join(out)


if __name__ == '__main__':
    if sys.argv[1:] == ['tables']:
        print(tables())
    else:
        for name, t, g, want in EXAMPLES:
            print(name, orders(t, g), 'right' if orders(t, g) == want else f'WRONG, should be {want}')
        print('noun phrases, and everything else that is wrong:', failures())
        print(len(norwegian_table()), 'Norwegian judgements')
