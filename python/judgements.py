"""Norwegian judgements, coded as strings of word classes.

D: the 51 judgements from chapter 3 of Nilsen (2003), Eliminating Positions. The grammar in
holmberg.py was built to fit these.
NEW: ten from Nilsen (2005), Some notes on cyclic linearization. Prepositional phrases were
added to the grammar for these, with the judgements known.

Each entry is (example number, 1 good or 0 bad, words). Letters: a adverb, f focus particle,
v verb (v9 the main verb, lower numbers auxiliaries), S I O subject, indirect object, object,
P prepositional phrase, C complementiser, x a topic such as "therefore". Numbers give the
scope order; a final w marks a weak pronoun.
"""
X="""128a 1 S a2 f3 v9 a4|128b 0 S a2 v9 a4|129 0 S f3 v9 a2 a4|130a 1 S f3 v9 a4 O|130b 0 S f3 a4 v9 O|119a 1 S f3 v9|120a 1 S v9 f3
131a 1 x a2 f3 v9 Sw Ow a4|131b 1 x v9 Sw Ow a2 f3 a4|131c 0 x Sw Ow a2 f3 v9 a4|131d 0 x v9 a2 f3 Sw Ow a4
132a 1 x v9 S Ow a2 a4|132b 1 x v9 a2 a4 S Ow|132c 0 x v9 S a2 a4 Ow|132d 0 x v9 Ow a2 a4 S
133a 0 C S Ow a4 v9|133b 0 C S a4 O v9|134 0 C a4 v9 Sw Ow|140a 1 O a2 f3 v9 a4 S|140b 1 O a2 f3 v9 S a4|140c 0 O a2 f3 S v9 a4|140d 0 O a2 S f3 v9 a4|140e 0 O S a2 f3 v9 a4
143 1 S v9 Ow a2|144 1 S v9 a2 O|145a 0 x v9 Ow a2 S|145b 1 x v9 a2 S Ow|152 0 x v1 a4 v2 Sw v9 O|154a 1 S v9 Ow a4|154b 0 S v9 a4 Ow|155a 0 S v1 Ow a4 v9|155b 1 S v1 a4 v9 Ow|156 1 O v1 S a4 v9|157a 1 v9 v1 S Ow a4|157b 0 v9 v1 S a4 Ow
187 1 S v9 a6 I O|188 1 S v9 I a6 O|194 1 C S a6 v9 O
189a 1 x v9 S I O a1 a4 a5|189b 1 x v9 S I a1 O a4 a5|189c 1 x v9 S a1 I O a4 a5|189d 1 x v9 S a1 I a4 O a5|189e 1 x v9 S a1 I a4 a5 O|189f 1 x v9 S a1 a4 a5 I O|189g 1 x v9 a1 S a4 a5 I O|189h 1 x v9 a1 a4 S a5 I O|189i 1 x v9 a1 a4 a5 S I O|189j 0 x v9 S a4 a1 I a5 O|189k 0 x v9 S a1 a4 O a5 I
191a 1 C S a4 a5 a6 a7 v1 v2 v3 v9|191b 0 C S a4 v1 a5 v2 a6 v3 a7 v9"""
D=[(p.split()[0],int(p.split()[1]),p.split()[2:]) for l in X.split('\n') for p in l.split('|')]

N="""2a 1 x v9 S Iw Ow|2b+ikke 1 x v9 S Ow Iw a4|2b-ikke 0 x v9 S Ow Iw|4a 1 [ v9 P ] v1 S Ow a5|4b 1 S v1 a5 v9 Ow P|4c 0 S v1 a5 v9 P Ow
6 1 [ v9 P ] v1 S Iw Ow a4|7a 0 [ v9 Ow P ] v1 S Iw a4|7b 1 [ v9 Iw P ] v1 S Ow a4|fn7 0 [ v9 P ] v1 S O a4"""
NEW=[(p.split()[0],int(p.split()[1]),[w for w in p.split()[2:] if w not in'[]']) for l in N.split('\n') for p in l.split('|')]


# The sentences themselves. "%": good for some speakers only, marked so in Nilsen (2005). In (189) the last word, kald (cold), is not coded.
SENTENCES = dict(zip([n for n, _, _ in D + NEW], """Jens vanligvis bare svarer ikke|Jens vanligvis svarer ikke|Jens bare svarer vanligvis ikke|Jens bare liker ikke fiskekaker|Jens bare ikke liker fiskekaker|Jens bare gikk|Jens gikk bare
Derfor vanligvis bare svarte 'n 'a ikke|Derfor svarte 'n 'a vanligvis bare ikke|Derfor 'n 'a vanligvis bare svarte ikke|Derfor svarte vanligvis bare 'n 'a ikke
Derfor svarte Jens 'a vanligvis ikke|Derfor svarte vanligvis ikke Jens 'a|Derfor svarte Jens vanligvis ikke 'a|Derfor svarte 'a vanligvis ikke Jens
at Jens 'a ikke svarer|at Jens ikke fiskekaker liker|at ikke svarte 'n 'a|Meg vanligvis bare svarte ikke Jens|Meg vanligvis bare svarte Jens ikke|Meg vanligvis bare Jens svarte ikke|Meg vanligvis Jens bare svarte ikke|Meg Jens vanligvis bare svarte ikke
Jens svarte meg vanligvis|Jens leste vanligvis en bok|Derfor gjenkjente meg vanligvis en student|Derfor gjenkjente vanligvis en student meg|Derfor kan ikke ha 'n sett Jens|Jeg så 'n ikke|Jeg så ikke 'n|Jeg har 'n ikke sett|Jeg har ikke sett 'n|Han har jeg ikke sett|Sett har jeg 'n ikke|Sett har jeg ikke 'n
Jeg ga alltid Jens en kylling|Jeg ga Jens alltid en kylling|at Jens ofte spiser tran
Derfor ga Jens Kari kyllingen tydeligvis ikke lenger (kald)|Derfor ga Jens Kari tydeligvis kyllingen ikke lenger (kald)|Derfor ga Jens tydeligvis Kari kyllingen ikke lenger (kald)|Derfor ga Jens tydeligvis Kari ikke kyllingen lenger (kald)|Derfor ga Jens tydeligvis Kari ikke lenger kyllingen (kald)|Derfor ga Jens tydeligvis ikke lenger Kari kyllingen (kald)|Derfor ga tydeligvis Jens ikke lenger Kari kyllingen (kald)|Derfor ga tydeligvis ikke Jens lenger Kari kyllingen (kald)|Derfor ga tydeligvis ikke lenger Jens Kari kyllingen (kald)|Derfor ga Jens ikke tydeligvis Kari lenger kyllingen (kald)|Derfor ga Jens tydeligvis ikke kyllingen lenger Kari (kald)
at det ikke lenger alltid helt kunne ha blitt ordnet|at det ikke kunne lenger ha alltid blitt helt ordnet
Hvorfor fortalte du meg det|Hvorfor fortalte du det meg ikke|Hvorfor fortalte du det meg|Lagt på bordet har jeg dem aldri|Jeg har aldri lagt dem på bordet|Jeg har aldri lagt på bordet dem|Gitt tilbake har han henne den nok_ikke|Gitt den gratis har jeg henne ikke|Gitt henne gratis har jeg den ikke|Lagt på bordet har jeg den_boka ikke""".replace('\n', '|').split('|')))
SOME = {'4a', '6', '7b'}

# Parasitic gaps, (161)-(163) in Nilsen (2003). G: an adverbial clause with a gap (pg). U: without one. Not among the 61: the types of G and U were chosen with these in view.
GAPS = [('161a', 0, 'S v9 Ow a4 G'.split()), ('161b', 1, 'S v9 Ow a4 U'.split()), ('162', 0, 'v9 v1 S Ow a4 G'.split()), ('163a', 1, 'v9 G v1 S Ow a4'.split()), ('163b', 0, 'v9 U v1 S Ow a4'.split())]
SENTENCES |= dict(zip([n for n, _, _ in GAPS], """Jeg kysset henne aldri uten_å_danse_med_pg_først|Jeg kysset henne aldri uten_å_danse_med_henne_først|Kysset har jeg henne aldri uten_å_danse_med_pg_først
Kysset uten_å_danse_med_pg_først har jeg henne aldri|Kysset uten_å_danse_med_henne_først har jeg henne aldri""".replace('\n', '|').split('|')))

# Judged by Øystein Nilsen after the grammar had given its verdict, so not among the 61: 'n har jeg ikke sett, Gitt henne har jeg boka ikke, Kysset vil jeg ikke ha Marit, Gitt Ola har jeg den ikke, Hvorfor fortalte ikke du det meg.
# Hvorfor fortalte ikke Jens det meg has the same coding as the last one, and is bad, too
PREDICTED = [("*'n har jeg ikke sett", 0, 'Ow v1 S a4 v9'.split()), ('*Gitt henne har jeg boka ikke', 0, 'v9 Iw v1 S O a4'.split()),
             ('*Kysset vil jeg ikke ha Marit', 0, 'v9 v1 S a4 v2 O'.split()), ('Gitt Ola har jeg den ikke', 1, 'v9 I v1 S Ow a4'.split()),
             ('*Hvorfor fortalte ikke du det meg', 0, 'x v9 a4 S Ow Iw'.split())]

# Discussed in sections 4.5 and 4.6 of the paper, and not among the 61. Most were looked at with the grammar already in place.
DISCUSSED = [(n, g, w.split()) for n, g, w in (
    ('*at jeg så Ola ikke', 0, 'C S v9 O a4'), ("*at 'n jeg så", 0, 'C Ow S v9'), ("*Kysset vil jeg ha 'a ikke", 0, 'v9 v1 S v2 Ow a4'),
    ("Kysset vil jeg ikke ha 'a", 1, 'v9 v1 S a4 v2 Ow'), ('Jeg ga den henne ikke', 1, 'S v9 Ow Iw a4'), ('*Jeg har ikke gitt den henne', 0, 'S v1 a4 v9 Ow Iw'),
    ('*Hvorfor fortalte du historien meg ikke', 0, 'x v9 S O Iw a4'), ('*Gitt har jeg den henne ikke', 0, 'v9 v1 S Ow Iw a4'), ('*Jeg ga boka ikke Ola', 0, 'S v9 O a4 I'))]
