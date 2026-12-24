"""The examples behind clitic_orders.py and corsican.py, in a table for checking the coding.

python3 coding.py > ../CODING.md"""
import clitic_orders
import corsican

EXAMPLES = {  # (variety, order): example. Spelling and phonetic symbols are simplified; only the order and the form of the pronouns matter here
    ('Italian', 'D A V'): 'me lo va a prendere', ('Italian', 'V D A'): 'va-mme-lo a prendere',
    ('French, first person', 'D A V'): 'il me le donne', ('French, first person', 'V A D'): 'donne-le-moi', ('French, first person', 'V D A'): 'donne-me-le',
    ('Greek', 'D A V'): 'mou to diavase', ('Greek', 'V D A'): 'diavase mou to', ('Greek', 'V A D'): 'diavase to mou',
    ('Occitan (Teulat)', 'A D V'): 'la te dirai', ('Occitan (Teulat)', 'V D A'): 'daussa-m lo', ('Occitan (Teulat)', 'V A D'): 'daussa-lo me',
    ('Lo Cheso', 'A D V'): 'lo me quiés dar', ('Lo Cheso', 'V A D'): 'dálomé',
    ('Mallorcan', 'A D V'): 'la me vols donar', ('Mallorcan', 'V A D'): 'dóna-la-mé',
    ('Auvergne (Ambert)', 'A D V'): 'la te baile', ('Auvergne (Ambert)', 'V D A'): 'bailo-me-la',
    ('Trecate', 'V D A'): 'a da-m-r-u (mia)', ('Trecate', 'V X D A'): 'i byt-a suta-v-r-u (X: below)', ('Trecate', 'V D A X'): 'i byt-a-v-r-u mia suta (X: not, below)',
    ('Galliate', 'V D A'): 'i da-t-r-u',
    ('Gjirokastër', 'D A V'): 'i a ðatʃ', ('Gjirokastër', 'V D A'): 'jɛp-i-a', ('Gjirokastër', 'V D A X'): 'jɛp-i-a-ni (X: plural)',
    ('Firmo', 'D A V'): 'i a japjin', ('Firmo', 'V D A'): 'jip-i-a', ('Firmo', 'V D X A'): 'ɔ-m-ni-ɛ (X: plural)', ('Firmo', 'V X D A'): 'jip-ni-i-a (X: plural)',
    ('San Costantino', 'D A V'): 'mɔs m ɛ siɛl', ('San Costantino', 'V D A'): 'siɛl-m-ɛ', ('San Costantino', 'V D X A'): 'sil-m-ni-ɛ (X: plural)',
    ('San Costantino', 'V X D A'): 'cɛl-n-i-a (X: plural)',
    ('Greci', 'V D X A'): 'ne-m-ni-a (X: plural)',
    ('Shkodër', 'D A V'): 'm-a nɛp', ('Shkodër', 'V D A'): 'nɛp-i-a', ('Shkodër', 'V X D A'): 'nɛp-ni-i-a (X: plural)', ('Shkodër', 'V D A X'): 'nɛp-i-a-ni (X: plural)',
    ('Franco-Provençal', 'D X V A'): "t'an të deut-lo (X: have, they)", ('Cairese', 'D X A V'): "u m-en le da 'nenta (X: not)",
    ('Macà', 'A D V'): 'u ti dɔggu', ('Macà', 'V D A'): 'da-mmi-llu',
    ("Munacia d'Auddè", 'A D V'): 'u mi dani', ("Munacia d'Auddè", 'V D A'): 'da-mmi-llu', ("Munacia d'Auddè", 'V A D'): 'da-lu-ɖɖi, pɔrt-u-ɖɖi',
    ('Olivetta S. Michele', 'A D V'): 'el u mə duna', ('Olivetta S. Michele', 'V A D'): 'duna-u-me', ('Olivetta S. Michele', 'V D A'): 'duna-i-ɾu',
    ('S. Niculau', 'A D V'): 'u mi danu', ('S. Niculau', 'V D A'): 'da-mmi-lu', ('S. Niculau', 'D A V'): 'un ti lu portanu mikka',
    ('Zonza', 'A D V'): 'u mmi dani', ('Zonza', 'V D A'): 'da-mmi-llu', ('Zonza', 'D A V'): 'um mi llu dani mikka',
    ('Quenza', 'A D V'): 'u mmi dani', ('Quenza', 'V D A'): 'da-mmi-llu', ('Quenza', 'D A V'): 'un ɖi l ani datta',
    ('Sartè', 'A D V'): 'u mmi rani', ('Sartè', 'V D A'): 'da-mmi-lu', ('Sartè', 'D X A V'): 'um mi nn u rani mikka (X: nn)',
    ('Valencian', 'D S V'): "li s'ha acabat", ('Valencian', 'V S D'): 'acabar-se-li',
    ('Murcian Spanish', 'S D V'): 'se me escapa', ('Murcian Spanish', 'D S V'): 'me se escapa', ('Murcian Spanish', 'V S D'): 'escapárseme',
    ('Judeo-Spanish', 'S D V'): 'se mos eskapa', ('Judeo-Spanish', 'D S V'): 'mos se eskapa', ('Judeo-Spanish', 'V S D'): 'kayersemos',
    ('Ebro Catalan', 'S D V'): "se m'escapa", ('Ebro Catalan', 'D S V'): "me s'escapa", ('Ebro Catalan', 'V S D'): "escaparse'm",
}
CORSICAN = {  # (variety, context, form of the accusative, order): example
    ('S. Niculau', 'decl', 'u', 'A D V'): 'u mi danu', ('S. Niculau', 'imp', 'lu', 'V D A'): 'da-mmi-lu', ('S. Niculau', 'neg', 'lu', 'A D V'): 'un lu mi dai mikka',
    ('S. Niculau', 'neg', 'lu', 'D A V'): 'un ti lu portanu mikka',
    ('Zonza', 'decl', 'u', 'A D V'): 'u mmi dani', ('Zonza', 'imp', 'lu', 'V D A'): 'da-mmi-llu', ('Zonza', 'inf', 'lu', 'V D A'): 'da-ɖɖi-llu',
    ('Zonza', 'neg', 'lu', 'D A V'): 'um mi llu dani mikka',
    ('Quenza', 'decl', 'u', 'A D V'): 'u mmi dani', ('Quenza', 'imp', 'lu', 'V D A'): 'da-mmi-llu', ('Quenza', 'inf', 'lu', 'V D A'): 'da-ɖɖi-llu',
    ('Quenza', 'neg', 'lu', 'A D V'): 'un lu mi da mmikka', ('Quenza', 'neg', 'lu', 'D A V'): '**un ɖi l ani datta: elided, so *lu* or *u***',
    ('Macà', 'decl', 'u', 'A D V'): 'u ti dɔggu', ('Macà', 'imp', 'lu', 'V D A'): 'da-mmi-llu', ('Macà', 'inf', 'lu', 'V D A'): 'da-mmi-llu',
    ('Macà', 'neg', 'nn', 'A D V'): 'unn u mmi da mmikka',
    ('Sartè', 'decl', 'u', 'A D V'): 'u mmi rani', ('Sartè', 'imp', 'lu', 'V D A'): 'da-mmi-lu', ('Sartè', 'inf', 'lu', 'V D A'): 'da-ddi-lu',
    ('Sartè', 'neg', 'nn', 'A D V'): 'unn u mmi rani mikka', ('Sartè', 'neg', 'nn', 'D A V'): '**um mi nn u rani mikka: *nn u*, not *lu***',
    ("Munacia d'Auddè", 'decl', 'u', 'A D V'): 'u mi dani', ("Munacia d'Auddè", 'imp', 'lu', 'V D A'): 'da-mmi-llu', ("Munacia d'Auddè", 'imp', 'lu', 'V A D'): 'da-lu-ɖɖi',
    ("Munacia d'Auddè", 'imp', 'u', 'V A D'): 'pɔrt-u-ɖɖi', ("Munacia d'Auddè", 'inf', 'lu', 'V D A'): 'da-ɖɖi-lu', ("Munacia d'Auddè", 'inf', 'lu', 'V A D'): 'da-lu-ɖɖi',
    ("Munacia d'Auddè", 'neg', 'lu', 'A D V'): 'un lu mmi dani mikka',
    ('Olivetta S. Michele', 'decl', 'u', 'A D V'): 'el u mə duna', ('Olivetta S. Michele', 'imp', 'u', 'V A D'): 'duna-u-me',
    ('Olivetta S. Michele', 'imp', 'lu', 'V D A'): 'duna-i-ɾu', ('Olivetta S. Michele', 'inf', 'u', 'A D V'): 'd y i duna',
    ('Terranova Pollino', 'decl', 'u', 'D A V'): "m u ðɔnaðə", ('Terranova Pollino', 'imp', 'lu', 'V D A'): 'dɔna-m-illə',
    ('Oriolo', 'decl', 'u', 'D A V'): 'm u ðanə', ('Oriolo', 'imp', 'lu', 'V D A'): 'damə-nnu-llə',
    ('Modica', 'decl', 'u', 'D A V'): 'm u runa', ('Modica', 'imp', 'lu', 'V D A'): 'ra-mmi-llu',
}
CONTEXT = dict(decl='declarative', imp='imperative', inf='infinitive', neg='negated')
TOP = '''# The coding behind the order of clitics

Made by `python/coding.py`, from the data in `clitic_orders.py` and `corsican.py`. It is for checking section 5.4 of the paper. The numbers are those of the examples in the sources.

D is the dative, A the accusative, S the reflexive *se*, V the verb, and X a word or ending between or around them. Spelling and phonetic symbols are simplified, and may differ from the originals.

- **MP**: Manzini and Pescarini (2022), accepted manuscript
- **SM**: Savoia and Manzini (2015), accepted manuscript
- **BS**: Baldi and Savoia (2020)
- **SB**: Savoia and Baldi (2024)
- **O**: Ordóñez (2002), who cites other works for most of these data

**Result** says what the grammar needs. *Clitics*: neither pronoun is lifted. *Lifted*: one or both are lifted by an inference. *Not derived*: both orders are found before the verb.

## The 27 varieties

| Variety | Order | Example | Source | Result | Correct? |
|---|---|---|---|---|---|
'''


def markdown():
    done, out = clitic_orders.results(), TOP
    for name, _, orders, _ in clitic_orders.DATA:
        result = 'not derived' if isinstance(done[name], list) else {'clitics': 'clitics', 'weak': 'lifted'}[done[name]] + (', one order only' if len(orders) == 1 else '')
        for i, (order, where) in enumerate(orders.items()):
            out += f"| {'' if i else name} | {order} | {EXAMPLES[name, order]} | {where} | {'' if i else result} | |\n"
    out += '''
## The forms *u* and *lu*

All of these are from Savoia and Manzini (2015). In two rows, in bold, the form is not clearly *lu*, although the analysis needs it to be. The Ligurian form in Olivetta is *ɾu*, and is counted as *lu*.

| Variety | Context | Form | Order | Example | Source | Correct? |
|---|---|---|---|---|---|---|
'''
    last = None
    for name, _, context, form, order, where in corsican.DATA:
        out += f"| {'' if name == last else name} | {CONTEXT[context]} | {'nn u' if form == 'nn' else form} | {order} | {CORSICAN[name, context, form, order]} | {where} | |\n"
        last = name
    return out


if __name__ == '__main__':
    print(markdown(), end='')
