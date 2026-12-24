# Three kinds of pronouns, and the order of clitics

Notes on what the grammar in [FORMAL.md](FORMAL.md) says about pronouns. The scripts are `python/deficiency.py`, `python/clitic_orders.py`, `python/corsican.py` and `python/me_se.py`. They build on `python/objects.py`, where Holmberg's Generalization is a corollary for objects that are lifted.

**In short.** A pronoun can be lifted in the lexicon, lifted with a mark on its argument, or not lifted at all. This looks like Cardinaletti and Starke's strong, weak and clitic pronouns, but Italian *loro* does not fit. It gives one order of two clitics before the verb, and up to two after it. That holds in 20 of 27 varieties. The other seven can be derived if Corsican *lu* can take the dative as its argument and inherent *se* is a modifier. These two analyses were made with the data known, so they are not tests.

## The three kinds

| Kind | Type | Example |
|---|---|---|
| Strong | *(e ⊸ o) ⊸ o* in the lexicon | full noun phrases, stressed pronouns |
| Weak | *(e ⊸ o)° ⊸ o* in the lexicon. The marked argument ° has to be supplied first | Norwegian *'n* |
| Clitic | *e*, only an argument | French *le* |

**One condition for weak pronouns.** *A phrase whose marked argument is still open is never itself an argument.* This replaces the condition "one lift", which only said that an adverb cannot take such a phrase. All 61 Norwegian judgements still come out right. If *og* (and) and *bare* (only) want full noun phrases, *(e ⊸ o) ⊸ o*, the condition also gives:

- \**Jeg så 'n og Ola* (I saw him and Ola)
- \**Jeg så bare 'n* (I saw only him)

Both were judged by Øystein Nilsen after the program had excluded them. The type of *og* and *bare* is an assumption. It was chosen with Cardinaletti and Starke's pattern in mind.

**A counterexample: Italian *loro*.** Cardinaletti and Starke classify it as weak. It cannot be coordinated, but it follows an adverb after the verb:

- *Non dirò mai loro tutto* (not I.will.say never to.them everything)
- \**Non metterò mai loro e loro il cappuccio* (not I.will.put never to.them and to.them the cap)

The first order needs a pronoun without the mark, and then the second is wrongly allowed. So the types do not explain in general why deficient pronouns cannot be coordinated. They do so for *'n*.

## Universal 25

Greenberg: if a pronominal object follows the verb, so does a nominal object. Only a word can be lifted over a verb that wants its object, because a lifted phrase takes one step of the hierarchy at a time, and an object is no level. So a lifted object always follows the verb, and a plain one precedes it, unless something waits.

- **If the pronoun is lifted**, it follows the verb. Assume that no language has lifted pronouns and plain noun phrases. Then the noun phrase is lifted too, and has to follow. This also holds for dominant orders.
- **If the verb waits**, the assumption is not needed. A waiting verb lands in front of noun phrases and pronouns alike, unless a language lets it wait with pronouns only.

The assumption is mostly a restatement of the universal. The order *noun phrase – verb – pronoun* has been reported for Äiwoo, but the analysis is disputed.

**Persian** also has noun phrases before the verb and a pronoun after it: *did-im-aš* (saw-we-him). Samvelian and Tseng (2010) argue that *-aš* is a suffix, and the full pronoun precedes the verb, *u-râ did-im*. If *-aš* counts as a pronominal object, Universal 25 is false for Persian, but the order is still derived.

## Two clitics

Let a verb want its two pronouns in one order, the same in every context. The verb may wait, as in Italian infinitives. Then:

| | Before the verb | After the verb |
|---|---|---|
| Clitics | one order | the same order (the verb waits) |
| Weak pronouns | – | the opposite order |

So the order before the verb cannot vary, and the order after it can. Of 27 varieties of Romance, Greek and Albanian:

- **12 need only clitics.** Italian has *me lo dà* and *darmelo*. In Firmo Albanian the plural ending can split the clitics, but they keep their order: *m-ni-ɛ* (me-PL-it).
- **8 need a lifted pronoun**, since the order is reversed after the verb. In French the reversed form is *moi*, not *me*, and Cardinaletti and Starke also take this *moi* to be weak. Greek has both orders in imperatives, and no difference in form is reported.
- **7 are not derived.** All seven have two orders before the verb.

Four of the 12 have only one order in the data, so they test nothing. Of the 23 varieties with more than one order, 16 are derived.

**Borgomanero.** Clitics follow the finite verb, and some adverbs come between: *i porti mi-lla* (I bring not-it). This is derived if finite verbs wait there too, and land last. The grammar does not say why the clitic follows *mija*, *già* and *piö*, but precedes *sempri*.

## Corsican

The accusative has two forms, *u* and *lu*. Savoia and Manzini (2015) analyse *l-* as the definite base that is also in the article. Suppose that it makes a functor of the clitic, as determiners are functors:

- *u* is a plain argument.
- *lu* can be one too, but it can also want the dative. Then it follows the dative, as functors do, and *mi lu* is a pair that the verb takes as one argument.

The accusative is wanted last. So *u* always comes first, but *lu* comes second if it has taken the dative:

| | Before the verb | After the verb |
|---|---|---|
| *u* | *u mi* | *u mi* |
| *lu* | *lu mi*, *mi lu* | *lu mi*, *mi lu* |

| Account of *lu* | Patterns derived, of 39 |
|---|---|
| can take the dative | 39 |
| lifted over the verb | 28 |
| a clitic, but the verb wants its pronouns in another order in imperatives, infinitives and after negation | 29 |

- **Form and order go together.** The order is reversed in 16 patterns, always with *lu* and never with *u*. Two of the 16 are unclear. In Sartè the form is *nn u*. It counts as *lu* only if the second *n* comes from *l-*, as Savoia and Manzini suggest. In Quenza it is elided to *l* before a vowel, and *u* is elided in the same way.
- **The south of Italy.** Terranova, Oriolo and Modica have the same two forms, but the order never changes. This follows, because the accusative is wanted first there.

## *Me se* and *se me*

Some varieties of Spanish and Catalan have both *me se* and *se me* before the verb, but only *se me* after it. Here a clitic that takes the other one is wrong, since it would allow both orders after the verb. Suppose instead that inherent *se* is no argument, but a modifier of the verb, *o ⊸ o*. Then it may combine before or after the dative. After the verb there is one order, because of two conditions that the grammar already has: a waiting verb lands as soon as a modifier is added, and a clitic does not precede an infinitive that has landed.

| *Se* passes on an open dative | Before the verb | After the verb | |
|---|---|---|---|
| never | *se me* | *se me* | Standard Spanish |
| may | *se me*, *me se* | *se me* | Murcian, Judeo-Spanish, Ebro Catalan |
| must | *me se* | none | Italian |

This gives 9 of 9 patterns. With *se* as an argument it is 6, and if one clitic can take the other, 2.

**Which datives?** Person is not enough. In the atlas data in Heap (2008), 47 of 234 points have *te se* but *se me*, and none has *me se* but *se te*. *Nos se* and *os se* are rare. So passing on is stated for each clitic, on the scale *te* > *me* > the others. The scale is not derived.

## What is still stipulated

- **Type and size are not the same.** *Loro* needs the type of a full noun phrase, but cannot be coordinated. So the three types cannot be all there is to Cardinaletti and Starke's distinction.
- **The pair *mi lu*.** The verb has to take it as one argument. This is valid in linear logic, but it is not needed elsewhere in the grammar.
- **Too many orders.** *Lu* allows both orders everywhere, and several Corsican varieties are reported with only one. Valencian is predicted to have *se me* before the verb too, and this is not mentioned.
- **Reversal without a special form.** In Greek, Occitan, the Auvergne and Valencian, nothing but the order shows that a pronoun is lifted.
- **The Final-over-Final Condition** is not derived. *Verb – object – auxiliary* has no 2-1-3 pattern.

## Predictions that have not been tested

1. **No variety has *me se* after the verb** (\**caérmese*). Heap (2008) has no data on this.
2. **Speakers with only *me se* before the verb** should have no combination after it, not even *caérseme*. If they accept *caérseme*, they should also accept *se me* before the verb.
3. **Reversal affects the outer clitic.** The clitic that comes first before the verb is the one that is lifted, or that takes the other one. So if a special form goes with the reversed order, that clitic should have it. French *moi* and Corsican *lu* fit, but they were known.
4. **Bare *u* is never second** in a variety where the accusative comes first in declaratives.

## Sources, and how they were used

The examples were taken from the works below and coded by Claude. The coding has not been checked by anyone else. [CODING.md](CODING.md) lists every example.

- Baldi and Savoia (2020), Clitics in imperative: proclisis, enclisis and mesoclisis in Albanian and in Italo-Romance varieties of Lausberg area
- Cardinaletti and Starke (1994), The typology of structural deficiency (manuscript). Only the passages on *loro*, *moi* and coordination were read
- Heap (2008), Morphosyntactic theory needs Iberian linguistic geography (and vice-versa)
- Manzini and Pescarini (2022), The clitic string as a Pair Merge sequence (accepted manuscript)
- Ordóñez (2002), Some clitic combinations in the syntax of Romance. The Greek, Occitan, Murcian, Judeo-Spanish, Catalan and Valencian data are cited from there, not from the original works
- Savoia and Baldi (2024), Mesoclisis and enclisis of object clitics in some Northern Italian dialects
- Savoia and Manzini (2015), L'ordre des clitiques objets dans les variétés corses (accepted manuscript)
- Samvelian and Tseng (2010), Persian object clitics and the syntax-morphology interface. Only the description of the data was read
- Tortora (2002), Romance enclisis, prepositions, and aspect

Not read for these notes: Cardinaletti and Starke (1999, the published version), Greenberg (1963), and Partee and Rooth (1983), who are followed on what can be coordinated. The report on Äiwoo (Næss 2010) is known only from a conference abstract by Tokizaki.
