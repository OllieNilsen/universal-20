# The coding behind the order of clitics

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
| Italian | D A V | me lo va a prendere | MP 37a | clitics | |
|  | V D A | va-mme-lo a prendere | MP 37b |  | |
| French, first person | D A V | il me le donne | MP 40a | lifted | |
|  | V A D | donne-le-moi | MP 40b |  | |
|  | V D A | donne-me-le | MP 40c |  | |
| Greek | D A V | mou to diavase | O 16 | lifted | |
|  | V D A | diavase mou to | O 17a |  | |
|  | V A D | diavase to mou | O 17b |  | |
| Occitan (Teulat) | A D V | la te dirai | O 44 | lifted | |
|  | V D A | daussa-m lo | O 45a |  | |
|  | V A D | daussa-lo me | O 45b |  | |
| Lo Cheso | A D V | lo me quiés dar | O 48 | clitics | |
|  | V A D | dálomé | O 49 |  | |
| Mallorcan | A D V | la me vols donar | O 51a | clitics | |
|  | V A D | dóna-la-mé | O 50 |  | |
| Auvergne (Ambert) | A D V | la te baile | SM p. 372 | lifted | |
|  | V D A | bailo-me-la | SM p. 372 |  | |
| Trecate | V D A | a da-m-r-u (mia) | SB 3b | clitics | |
|  | V X D A | i byt-a suta-v-r-u (X: below) | SB 5a |  | |
|  | V D A X | i byt-a-v-r-u mia suta (X: not, below) | SB 5a' |  | |
| Galliate | V D A | i da-t-r-u | SB 4b | clitics, one order only | |
| Gjirokastër | D A V | i a ðatʃ | BS 3g' | clitics | |
|  | V D A | jɛp-i-a | BS 3c |  | |
|  | V D A X | jɛp-i-a-ni (X: plural) | BS 3d |  | |
| Firmo | D A V | i a japjin | BS 4g' | clitics | |
|  | V D A | jip-i-a | BS 4c |  | |
|  | V D X A | ɔ-m-ni-ɛ (X: plural) | BS 4d' |  | |
|  | V X D A | jip-ni-i-a (X: plural) | BS 4d |  | |
| San Costantino | D A V | mɔs m ɛ siɛl | BS 8 | clitics | |
|  | V D A | siɛl-m-ɛ | BS 5c |  | |
|  | V D X A | sil-m-ni-ɛ (X: plural) | BS 5c' |  | |
|  | V X D A | cɛl-n-i-a (X: plural) | BS 5d' |  | |
| Greci | V D X A | ne-m-ni-a (X: plural) | BS 6c | clitics, one order only | |
| Shkodër | D A V | m-a nɛp | BS 7c' | clitics | |
|  | V D A | nɛp-i-a | BS 7c |  | |
|  | V X D A | nɛp-ni-i-a (X: plural) | BS 7d |  | |
|  | V D A X | nɛp-i-a-ni (X: plural) | BS 7d |  | |
| Franco-Provençal | D X V A | t'an të deut-lo (X: have, they) | O 28 | clitics, one order only | |
| Cairese | D X A V | u m-en le da 'nenta (X: not) | O 35 | clitics, one order only | |
| Macà | A D V | u ti dɔggu | SM 1c, 4b | lifted | |
|  | V D A | da-mmi-llu | SM 3b |  | |
| Munacia d'Auddè | A D V | u mi dani | SM 1c, 4b | lifted | |
|  | V D A | da-mmi-llu | SM 3b |  | |
|  | V A D | da-lu-ɖɖi, pɔrt-u-ɖɖi | SM 3b |  | |
| Olivetta S. Michele | A D V | el u mə duna | SM 1'c | lifted | |
|  | V A D | duna-u-me | SM 3b |  | |
|  | V D A | duna-i-ɾu | SM 3b |  | |
| S. Niculau | A D V | u mi danu | SM 1c | not derived | |
|  | V D A | da-mmi-lu | SM 3b |  | |
|  | D A V | un ti lu portanu mikka | SM 4b, under negation |  | |
| Zonza | A D V | u mmi dani | SM 1c | not derived | |
|  | V D A | da-mmi-llu | SM 3b |  | |
|  | D A V | um mi llu dani mikka | SM 4b, under negation |  | |
| Quenza | A D V | u mmi dani | SM 1c | not derived | |
|  | V D A | da-mmi-llu | SM 3b |  | |
|  | D A V | un ɖi l ani datta | SM 4b, under negation |  | |
| Sartè | A D V | u mmi rani | SM 1c | not derived | |
|  | V D A | da-mmi-lu | SM 3b |  | |
|  | D X A V | um mi nn u rani mikka (X: nn) | SM 4b, under negation |  | |
| Valencian | D S V | li s'ha acabat | O 39 | lifted | |
|  | V S D | acabar-se-li | O 40 |  | |
| Murcian Spanish | S D V | se me escapa | O 18a | not derived | |
|  | D S V | me se escapa | O 18b |  | |
|  | V S D | escapárseme | O 19a |  | |
| Judeo-Spanish | S D V | se mos eskapa | O 20a | not derived | |
|  | D S V | mos se eskapa | O 20b |  | |
|  | V S D | kayersemos | O 21a |  | |
| Ebro Catalan | S D V | se m'escapa | O 22a | not derived | |
|  | D S V | me s'escapa | O 22a |  | |
|  | V S D | escaparse'm | O 23a |  | |

## The forms *u* and *lu*

All of these are from Savoia and Manzini (2015). In two rows, in bold, the form is not clearly *lu*, although the analysis needs it to be. The Ligurian form in Olivetta is *ɾu*, and is counted as *lu*.

| Variety | Context | Form | Order | Example | Source | Correct? |
|---|---|---|---|---|---|---|
| S. Niculau | declarative | u | A D V | u mi danu | 1c | |
|  | imperative | lu | V D A | da-mmi-lu | 3b | |
|  | negated | lu | A D V | un lu mi dai mikka | 4b | |
|  | negated | lu | D A V | un ti lu portanu mikka | 4b | |
| Zonza | declarative | u | A D V | u mmi dani | 1c | |
|  | imperative | lu | V D A | da-mmi-llu | 3b | |
|  | infinitive | lu | V D A | da-ɖɖi-llu | 3d | |
|  | negated | lu | D A V | um mi llu dani mikka | 4b | |
| Quenza | declarative | u | A D V | u mmi dani | 1c | |
|  | imperative | lu | V D A | da-mmi-llu | 3b | |
|  | infinitive | lu | V D A | da-ɖɖi-llu | 3d | |
|  | negated | lu | A D V | un lu mi da mmikka | 3c, 4b | |
|  | negated | lu | D A V | **un ɖi l ani datta: elided, so *lu* or *u*** | 4b | |
| Macà | declarative | u | A D V | u ti dɔggu | 1c | |
|  | imperative | lu | V D A | da-mmi-llu | 3b | |
|  | infinitive | lu | V D A | da-mmi-llu | 3d | |
|  | negated | nn u | A D V | unn u mmi da mmikka | 3c, 4b | |
| Sartè | declarative | u | A D V | u mmi rani | 1c | |
|  | imperative | lu | V D A | da-mmi-lu | 3b | |
|  | infinitive | lu | V D A | da-ddi-lu | 3d | |
|  | negated | nn u | A D V | unn u mmi rani mikka | 4b, 4c | |
|  | negated | nn u | D A V | **um mi nn u rani mikka: *nn u*, not *lu*** | 4b, 4c | |
| Munacia d'Auddè | declarative | u | A D V | u mi dani | 1c | |
|  | imperative | lu | V D A | da-mmi-llu | 3b | |
|  | imperative | lu | V A D | da-lu-ɖɖi | 3b | |
|  | imperative | u | V A D | pɔrt-u-ɖɖi | 3b | |
|  | infinitive | lu | V D A | da-ɖɖi-lu | 3d | |
|  | infinitive | lu | V A D | da-lu-ɖɖi | 3d | |
|  | negated | lu | A D V | un lu mmi dani mikka | 4b | |
| Olivetta S. Michele | declarative | u | A D V | el u mə duna | 1'c | |
|  | imperative | u | V A D | duna-u-me | 3b | |
|  | imperative | lu | V D A | duna-i-ɾu | 3b | |
|  | infinitive | u | A D V | d y i duna | 3d | |
| Terranova Pollino | declarative | u | D A V | m u ðɔnaðə | 13d | |
|  | imperative | lu | V D A | dɔna-m-illə | 13d | |
| Oriolo | declarative | u | D A V | m u ðanə | 13d | |
|  | imperative | lu | V D A | damə-nnu-llə | 13d | |
| Modica | declarative | u | D A V | m u runa | 13d | |
|  | imperative | lu | V D A | ra-mmi-llu | 13d | |
