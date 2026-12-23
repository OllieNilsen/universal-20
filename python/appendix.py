"""Every sentence and order behind the numbers in the paper, with its derivation or what excludes it.

python3 appendix.py            the three tables of the appendices, as LaTeX
data() gives the same, with the derivations, for the web page."""
import re
from itertools import permutations, zip_longest

import clusters
import romance
import typed_clauses as typed
from judgements import D, GAPS, NEW, SENTENCES, SOME

SHORT = {'arguments': 'condition 1', 'modifiers': 'condition 2', 'second': 'condition 3', 'particle': 'condition 4', 'one lift': 'one lift', 'in order': 'arguments in order', 'stranded': 'condition 5', 'landing': 'condition 6',
         'one host': 'one host', 'blocking': 'blocking'}


def reason(sets, alone):
    return ' or '.join(' and '.join(SHORT[c] for c in s) or alone for s in sets)


def tokens(label):
    s = SENTENCES[label].replace(' (kald)', '')
    for x in ('en kylling', 'en bok', 'en student', 'på bordet'):
        s = s.replace(x, x.replace(' ', '_'))
    return s.split()


def tree(p, name, say):
    """A proof for the picture on the page: [type, word, from the lexicon and lifted?] or [type, rule, premises]."""
    if len(p) == 2 or p[2] == 'waits':
        t = p[0]
        return [name(t), say(p[1]).replace('_', ' ') + (' (waits)' if len(p) == 3 else ''), isinstance(t, tuple) and isinstance(t[0], tuple) and t[0][1] == t[1]]
    return [name(p[0]), p[1], *(tree(q, name, say) for q in p[2:])]


def checked(d, words, proof=typed.proof):
    p = proof(d)
    assert typed.check(p) and typed.pair(p) == ([], list(words)), words
    return p


def norwegian(sentences):
    out = []
    for label, good, w in sentences:
        d, words = next(iter(typed.derive(w).values()), None), dict(zip(w, tokens(label)))
        out.append({'label': label, 'text': SENTENCES[label].replace('_', ' '), 'mark': '' if good and label not in SOME else '%' if good else '*', 'right': bool(d) == bool(good),
                    'tree': d and tree(checked(d, w), typed.name, words.get), 'why': '' if d else reason(typed.excluded_by(w), 'types')})
    return out


def romance_rows(language):
    out = []
    for mark, group in (('', romance.GOOD[language]), ('*', romance.BAD[language] + romance.EXTRA * (language == 'fr'))):
        for s in group:
            d = romance.derive(s, language)
            out.append({'label': '', 'text': s.replace('!', ''), 'mark': mark, 'right': bool(d) != bool(mark), 'tree': d and tree(checked(d, s.split(), romance.proof), romance.name, lambda w: w.replace('!', '')),
                        'why': '' if d else reason(romance.excluded_by(s, language), 'types')})
    return out


def cluster_rows(n):
    out = []
    for order in permutations(range(1, n + 1)):
        got = clusters.least(order)
        words = [f'A{i}' for i in range(1, n + 1)] + [f'V{i}' for i in order]
        out.append({'label': '-'.join(map(str, order)), 'text': ' '.join(words), 'mark': '', 'right': True, 'open': got and got[0],
                    'tree': got and tree(checked(got[1], words), clusters.name, str), 'why': '' if got else 'the 2-1-3 pattern ' + '-'.join(map(str, clusters.pattern(order)))})
    return out


def data():
    return {'Norwegian': norwegian(D + NEW), 'Parasitic gaps': norwegian(GAPS), 'Italian': romance_rows('it'), 'French': romance_rows('fr'), 'Three verbs': cluster_rows(3), 'Four verbs': cluster_rows(4)}


def latex():
    tex = lambda s: s.replace('%', '\\%').replace("'", '’').replace('*', '*')
    result = lambda r: ('derived' if r['tree'] else r['why']) + ('' if r['right'] else ' \\textbf{(wrong)}')

    def table(name, head, columns, rows):
        return f'\\newcommand{{\\{name}}}{{\\begingroup\\small\\begin{{longtable}}{{@{{}}{columns}@{{}}}}\n\\toprule\n{head}\\\\\n\\midrule\n\\endhead\n\\bottomrule\n\\endfoot\n' + '\n'.join(r + '\\\\' for r in rows) + '\n\\end{longtable}\\endgroup}'
    rows = data()
    number = lambda r: (r['label'][0] != '1', int(re.sub(r'\D', '', r['label'])), r['label'])
    sentence = lambda r: f"\\makebox[.8em][r]{{{tex(r['mark'])}}}\\word{{{tex(r['text'].replace(' (kald)', ''))}}}"
    out = ['% Written by python/appendix.py. Do not edit by hand.',
           table('tablenorwegian', 'No. & \\hspace*{.8em}Sentence & Grammar', 'lp{9.7cm}p{4.3cm}', [f"{r['label'].split('+')[0].split('-')[0].replace('fn7', 'n. 7')} & {sentence(r)} & {result(r)}" for r in sorted(rows['Norwegian'], key=number)])]
    out.append(table('tablegaps', 'No. & \\hspace*{.8em}Sentence & Grammar', 'lp{9.7cm}p{4.3cm}', [f"{r['label']} & {sentence(r)} & {result(r)}" for r in rows['Parasitic gaps']]))
    for key, name in (('Italian', 'tableitalian'), ('French', 'tablefrench')):
        good, bad = [[r for r in rows[key] if bool(r['mark']) == b] for b in (False, True)]
        assert all(r['tree'] for r in good)
        out.append(table(name, '\\hspace*{.8em}Good, all derived & \\hspace*{.8em}Bad & Grammar', 'p{4.8cm}p{4.8cm}p{4cm}',
                         [f"{sentence(a) if a else ''} & {sentence(b) + ' & ' + result(b) if b else '&'}" for a, b in zip_longest(good, bad)]))
    three, four = rows['Three verbs'], rows['Four verbs']
    cell = lambda r: f"{r['label']} & " + (f"derived & {r['open']}" if r['tree'] else r['why'].replace('the 2-1-3 pattern', 'pattern') + ' &')
    both = three + four
    half = (len(both) + 1) // 2
    out.append(table('tableclusters', 'Verbs & Grammar & Open & Verbs & Grammar & Open', 'llr@{\\hspace{3em}}llr', [cell(a) + ' & ' + cell(b) for a, b in zip(both[:half], both[half:])]))
    return '\n'.join(out) + '\n'


if __name__ == '__main__':
    print(latex(), end='')
