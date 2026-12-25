"""Nanosyntax (De Clercq, Caha, Starke and Vanden Wyngaerd) as types (ARROWS.md, finding 30).

A stored tree is a stretch of the hierarchy. A root begins at the bottom: its type is n_k.
A suffix does not: its type is n_i -o n_k. Matching (their (4)): a stored tree can be used for
any constituent in it, so the bottom is fixed and the top can be lower. That is a choice (&) of tops.
Elsewhere (their (7)): the entry with the fewest unused features wins.
"""
from itertools import combinations, product

# Their (24)-(29), listed from the bottom to the top
FRENCH = {
    'KNOW': {'sɛ': ('ASP', 'MOOD', 'IND', 'T', 'PHI'), 'sav': ('ASP', 'MOOD', 'IND', 'T'), 'saʃ': ('ASP', 'MOOD')},
    'FOUND': {'fõd': ('ASP', 'MOOD', 'IND')},
    'endings': {'ə': ('T', 'PHI'), 'ɛ': ('PST', 'PHI')},
}
# Their Table 1 is different from their (27): there, T belongs to the ending of the past, and not to the root sav
FRENCH_TABLE = {
    'KNOW': {**FRENCH['KNOW'], 'sav': ('ASP', 'MOOD', 'IND')},
    'FOUND': FRENCH['FOUND'],
    'endings': {'ə': ('T', 'PHI'), 'ɛ': ('T', 'PST', 'PHI')},
}
CELLS = {
    'present': ('ASP', 'MOOD', 'IND', 'T', 'PHI'),
    'past': ('ASP', 'MOOD', 'IND', 'T', 'PST', 'PHI'),
    'subjunctive': ('ASP', 'MOOD', 'T', 'PHI'),
}
TABLE = {('KNOW', 'present'): 'sɛ', ('KNOW', 'past'): 'sav-ɛ', ('KNOW', 'subjunctive'): 'saʃ-ə',
         ('FOUND', 'present'): 'fõd-ə', ('FOUND', 'past'): 'fõd-ɛ', ('FOUND', 'subjunctive'): 'fõd-ə'}


def best(stretch, entries):
    """The smallest entry that has the stretch as a constituent, that is, from its bottom up."""
    fits = [e for e, tree in entries.items() if tree[:len(stretch)] == stretch]
    return min(fits, key=lambda e: len(entries[e]), default=None)


def spell_out(features, roots, endings):
    """Every division into one root and endings in which each piece has an entry; the one with the fewest pieces.

    Their algorithm goes feature by feature, with movement and backtracking. This is a simplification.
    """
    n, found = len(features), []
    for cuts in range(n):
        for places in combinations(range(1, n), cuts):
            edges = (0, *places, n)
            pieces = [best(features[i:j], endings if i else roots) for i, j in zip(edges, edges[1:])]
            if all(pieces):
                found.append('-'.join(pieces))
        if found:
            return found
    return found


def paradigm(heights, cells):
    """Roots only, each with a height. Which root is found in cells 1, 2, ..., n, where each contains the one before?"""
    return tuple(min((h, i) for i, h in enumerate(heights) if h >= c)[1] for c in range(1, cells + 1))


def aba(row):
    return any(row[i] == row[k] != row[j] for i in range(len(row)) for j in range(i + 1, len(row)) for k in range(j + 1, len(row)))


def no_aba(cells=5):
    lexicons = [h for size in range(1, cells + 1) for h in product(range(1, cells + 1), repeat=size) if max(h) == cells]
    return len(lexicons), not any(aba(paradigm(h, cells)) for h in lexicons)


if __name__ == '__main__':
    for name, lexicon in (('entries in (24)-(29)', FRENCH), ('entries as in Table 1', FRENCH_TABLE)):
        print(name)
        for (root, cell), given in TABLE.items():
            found = spell_out(CELLS[cell], lexicon[root], lexicon['endings'])
            print(f'  {root:<6} {cell:<12} {", ".join(found):<8} in the paper: {given:<8} {found == [given]}')
    print('no ABA, in how many lexicons:', *no_aba())
