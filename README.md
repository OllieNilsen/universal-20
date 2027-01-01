# From Universal 20 to Holmberg's Generalization

Languages put demonstrative, numeral, adjective and noun in different orders. Some orders are common, some rare, and some unattested. This repository has a small grammar that allows exactly Cinque's 14 of the 24 orders. The same grammar is used for verb clusters, cross-serial dependencies, Holmberg's Generalization and Romance clitics. Several other accounts derive the same 14 orders, and `python/razor.py` compares what each of them has to assume. There is also a simulation of language learning that asks why some of the 14 are more common than others.

Code for work in progress by Øystein Nilsen, written with Claude (Anthropic).

## Try it in the browser

Open the [web page](https://ollienilsen.github.io/universal-20/web/). It runs on your own computer, and `web/index.html` also works as a downloaded file. It shows 1,000 languages changing generation by generation, how each order is derived, which orders are excluded, and how words can wait.

## What is here

| Folder | Contents |
|---|---|
| `web/` | The browser version |
| `paper/` | The paper. Edit `new.txt`, not `main.tex`, which is generated: `python3 build.py && latexmk -pdf main.tex`. The section on Hungarian is in `hungarian.txt`, and is also a note of its own: `latexmk -pdf hungarian.tex`, after `main.tex`. `arrows.tex` is a second paper, work in progress, on deriving the assumptions of the first one. `formal.tex` is the draft of the formal paper. `out/` has the compiled PDFs; copy them there again after a change | The new empirical paper, `empirical.tex`, is written by hand: `latexmk -pdf empirical.tex`. It replaces `new.txt`, which is in the old system. The formal paper is `formal.tex`. `raising.tex` is a first draft of a paper on raising without movement, in the Ask-or-Keep calculus. `raising_parts.tex` is the same paper in terms of parts and time. `parts.tex` is a draft of a paper that derives base word order from axioms about parts and time. `shared.tex` is a draft of a paper that builds on it, about gaps and Right Node Raising as shared parts. Both can be read without the others. The table of sentences in `shared.tex`, `shared_sentences.tex`, is generated: `python3 ../python/shared_parts.py tex > shared_sentences.tex`.
| `sim/` | The simulation in Rust, compiled to WebAssembly for the page |
| `python/` | The grammar, the derivations, the costs, Holmberg's Generalization, and the first version of the simulation |
| `data/` | Counts for the 24 orders from Dryer (2018), Table 2 |

## The grammar

Types say what a word wants and what it then gives, but nothing about left and right. **Functors follow:** whatever wants an argument comes after that argument, in every language and in every phrase. There are two rules: a phrase is taken by its next modifier, or it is lifted and takes the modifier. A lifted word has its lifted type from the lexicon, as nouns do in English. A phrase is lifted by a step in the derivation. A lifted phrase takes one step of the hierarchy at a time: a single word that wants a level. The orders derived are exactly those without a 2-1-3 pattern (No 213). They cover 565 of Dryer's 576 languages. A phrase can also have a waiting part, which is pronounced later. That gives Dutch cross-serial order and Norwegian topics. [FORMAL.md](FORMAL.md) has the grammar and the proofs.

```sh
cd python
python3 simple.py                   # the two rules: which orders they derive
python3 typed_clauses.py show       # the 61 Norwegian sentences, each with its derivation or what excludes it
python3 romance.py show             # the same for 82 Italian and French strings with clitics
python3 hungarian.py               # Hungarian verbal complexes: every order of four verbs and a prefix, compared with Koopman and Szabolcsi (2000)
python3 objects.py                  # Holmberg's Generalization as a corollary of No 213, and the order of clitics: all orders, for objects that are lifted or not
python3 deficiency.py               # three kinds of objects as strong, weak and clitic pronouns, and Greenberg's Universal 25
python3 clitic_orders.py            # the order of two clitics in 27 varieties of Romance, Greek and Albanian: what is derived and what is not
python3 corsican.py                 # Corsican u and lu: why the order of clitics changes in imperatives and after negation
python3 coding.py > ../CODING.md   # the examples behind the 27 varieties and the Corsican patterns, in a table for checking
python3 pronoun_order.py            # do pronouns precede the verb or noun more often than nouns do? Counts from Universal Dependencies 2.15 (data/pronoun_order.csv)
python3 plain.py                    # which generalizations follow from plain lifting, and which half of One step gives the others (ASSUMPTIONS.md)
python3 waiting.py                  # one statement about waiting, tested on its uses, and clusters whose arguments do not wait (ASSUMPTIONS.md)
python3 waiting_tests.py            # the same conditions on Hungarian and on the Norwegian verb that waits (ASSUMPTIONS.md)
python3 ledger.py                   # what each Norwegian condition is needed for (ASSUMPTIONS.md)
python3 me_se.py                    # Spanish and Catalan me se and se me: se as an argument, a lifter or a modifier
python3 razor.py                    # what each account assumes, and what happens if an assumption is dropped
python3 directions.py               # what does the work: the direction or the limit on lifting?
python3 arrows.py                   # for the second paper: a small multimodal prover, with two arrows and two structural rules instead of the limit on lifting
python3 arrows_rules.py             # which small sets of structural rules give which orders (ARROWS.md)
python3 arrows_clusters.py          # verb clusters and Hungarian with two arrows (ARROWS.md)
python3 arrows_keys.py              # one arrow and one pair of unary operators: no set of rules gives No 213 (ARROWS.md)
python3 incremental.py              # linear logic, one word at a time: No 213, objects and clusters without structural rules (ARROWS.md)
python3 polarity.py                 # the same system: which types can be goals, with pronouns, topics and embedded clauses (ARROWS.md)
python3 pronouns.py                 # can polarity replace the mark on weak pronouns, or verbs that wait? Mostly not (ARROWS.md)
python3 topics.py                   # topics in Norwegian by hypothetical reasoning, with fronted verbs and long distance (ARROWS.md)
python3 keeping.py                  # a general prover with one property, what can be kept: Norwegian, and noun phrases (ARROWS.md)
python3 levels.py                   # extended projections, and what a word that lowers would do (ARROWS.md)
python3 narrowing.py                # noun phrase meanings: what adjectives, numerals and demonstratives do to a set (ARROWS.md)
python3 individuation.py            # nouns with a criterion of identity, and what a numeral, a demonstrative or aspect loses (ARROWS.md)
python3 nominal_order.py            # why Dem > Num > A > N, and the 14 orders from kinds of meaning, without levels (ARROWS.md)
python3 no_lowering.py              # a check of the proof that a numeral cannot lower (ARROWS.md)
python3 counting_groups.py          # why 'three two cats' is not three pairs, and 'three hundred cats' is fine (ARROWS.md)
python3 demonstratives.py           # why nothing applies after a demonstrative (ARROWS.md)
python3 complete.py                # arguments as the end of a projection: clusters stop at finite clauses (ARROWS.md)
python3 finite.py                  # a refuted attempt to derive that clusters stop at finite clauses (ARROWS.md, finding 26)
python3 domains.py                 # Universal 20 orders within domains and never across them: the system as a whole (ARROWS.md, finding 27)
python3 brackets.py                # the same system with domains as types with a diamond. Prints proofs (ARROWS.md, finding 28)
python3 williams_cat.py            # Williams's (2003) CAT gives the separable orders. Checks the figures in the book (ARROWS.md, finding 29)
python3 nanosyntax.py              # stored trees as types: no ABA, and the French example (ARROWS.md, finding 30)
python3 heights.py                 # topics leave a finite clause, clusters do not: domains with a height (ARROWS.md, finding 31)
python3 fronted.py                 # fronted verbs, which can lack arguments, in the same system (ARROWS.md, finding 33)
python3 boxes.py                   # the domain is stated on the word that completes it, with a box (ARROWS.md, finding 34)
python3 base_orders.py             # the assumptions behind the base orders, each switched off (finding 34)
python3 displacement.py            # the base orders in a known logic: Lambek with Moortgat's displacement (ARROWS.md, finding 35)
python3 heads.py                   # only the noun and the verb are marked, and a phrase inherits the mark (ARROWS.md, finding 36)
python3 taken.py                   # no word is marked: what is taken by a functor can be displaced (ARROWS.md, finding 37)
python3 zones.py                   # the same orders without structural rules: what has been heard, and what is to come (ARROWS.md, finding 38)
python3 at_once.py                 # nothing waits that can act: head movement is a word that can wait (ARROWS.md, finding 39)
python3 holmberg_at_once.py        # Holmberg's Generalization when nothing waits that can act (ARROWS.md, finding 40)
python3 own_domain.py              # a numeral is a domain of its own (ARROWS.md, finding 41)
python3 who_lacks.py               # order comes from which of a functor and its argument lacks something (ARROWS.md, finding 42)
python3 memory.py                  # one stack, two stacks or no order in what a listener remembers (ARROWS.md, finding 43)
python3 two_stacks.py              # two stacks, with domains and with phrases that lack something (ARROWS.md, finding 44; 20 s)
python3 equivalence.py             # the two stores and the sequents derive the same: a test with random types (ARROWS.md, finding 45; 30 s)
python3 no_213.py                  # tests of the proofs that no grammar has 2-1-3 (ARROWS.md, finding 46)
python3 alternations.py            # languages reported with two orders, and the smallest grammar for them (ARROWS.md, finding 47)
python3 cut.py                     # a phrase can stand wherever a word of its type can: a test with random types (ARROWS.md, finding 48; 30 s)
python3 taken_only.py              # a word that waits can only be taken, so *Jeg så ikke 'n is out (ARROWS.md, finding 49)
python3 one_theorem.py             # one condition on trees behind Universal 20, waiting words and domains (ARROWS.md, finding 50; 30 s)
python3 first_look.py              # clusters, Hungarian and clitics in the new system, a first look (ARROWS.md, finding 53)
python3 next_word.py               # Norwegian when a verb that waits is taken by the next word (ARROWS.md, finding 56)
python3 climbing.py                # Italian and French clitics that climb (ARROWS.md, finding 55)
python3 strict_waiting.py          # what finding 56's rule does to the theorems, and how to do without the spade (ARROWS.md, findings 57 and 58; 1 min)
python3 fronted_verbs.py           # Hungarian verbal complexes without words that wait (ARROWS.md, finding 59)
python3 gaps.py                    # Other clitic varieties, clusters with more arguments, Hungarian objects, Norwegian focus particles (ARROWS.md, finding 60)
python3 empirical_examples.py      # The types printed in the new empirical paper, paper/empirical.tex, and its tables
python3 reciprocals.py             # Each other, and which antecedents it can have (findings 62 and 63)
python3 reflexives.py              # Norwegian seg and seg selv (findings 64 and 65)
python3 antecedents.py             # When a pronoun can be used instead of a reflexive (finding 66)
python3 irreflexive.py             # The same without competition, after Jacobson (finding 67)
python3 meanings.py                # Meanings from the types, for reflexives and pronouns (finding 68)
python3 bound.py                   # Pronouns that are bound by quantifiers, and crossover (finding 69)
python3 raising.py                 # Raising without movement: scope, binding and reconstruction (finding 90)
python3 derived_subjects.py        # Idioms, floated quantifiers, dative si, and Reinhart and Reuland (findings 91 and 92)
python3 choice.py                  # Raising with choice functions for indefinites (finding 93)
python3 names.py                   # Condition C from redundancy, and when a noun is interpreted (findings 95 and 96)
python3 ak_raising.py              # The types of the paper on raising, proved in the Ask-or-Keep calculus (finding 97)
python3 raising_levels.py          # Raising and the Level Embedding Conjecture (finding 99)
python3 raising_parts.py           # Raising in terms of parts and time, and what would follow if the subject were a shared part (finding 120)
python3 raising_time.py            # Scope, binding and names in raising sentences, from parts and from when they are heard (finding 120)
python3 one_level.py               # Level embedding with verbs that pass everything on: clitics, quantifiers, objects, topics (finding 100)
python3 icelandic.py               # Quantifier movement in Icelandic (finding 102)
python3 voice.py                   # Passives, reflexives and causatives, and the Mirror Principle (findings 70 and 71)
python3 long_passives.py           # Long passives, clitic climbing and crossed control (finding 72)
python3 embedding.py               # Williams's Level Embedding Conjecture from the type of a clause (finding 73)
python3 object_levels.py           # The level of an object: word order, Holmberg's Generalization and restructuring (finding 75)
python3 leaving.py                 # What can leave an infinitive when verbs pass on (finding 101)
python3 icelandic_orders.py        # Quantifier movement in Icelandic (finding 103)
python3 one_type.py                # The same from types alone, without the condition (findings 104 and 105)
python3 icelandic_scope.py         # Its scope, with meanings (finding 106)
python3 formal_checks.py           # The results of the formal paper, paper/formal.tex, one by one, with fixed samples and only the rules of the paper (20 s)
python3 parts_and_time.py          # The Ask-or-Keep calculus as a theory of parts and time, without a stack or a store (finding 108)
python3 right_rule.py              # Hypothetical reasoning and cut, with what is supposed first or last (finding 109)
python3 proofs_and_parts.py        # The calculus, the axioms of finding 108 and Adger's (2025) parts compared (finding 110)
python3 shared_parts.py            # Movement as shared parts, tested on sentences from the literature (finding 111)
python3 shared_last.py             # Right Node Raising and gaps in adjuncts, if what is still lacking can be shared as well (finding 112)
python3 shared_in_symbols.py       # The conditions on sharing as they are stated in the paper, against the two programs above (findings 111 and 112)
python3 scope_islands.py           # One scale for what leaves which clauses (finding 113)
python3 objects_and_adverbs.py     # Adverbs between a verb and its object: the opposite of Universal 20 from the same axiom (finding 114). Nouns with arguments (finding 119)
python3 precedence.py              # Brody's precedence syntax compared to the axioms on parts and time (finding 115)
python3 discontinuous.py           # Discontinuous constituents from the literature, and where the axioms allow a phrase to be interrupted (finding 116)
python3 scattered.py               # What would have to change for a noun phrase to be split after its modifier, and what else that lets in (finding 117)
python3 verb_first.py              # Levels of objects and a finite verb in front: Jeg så ikke Ola (finding 77)
python3 try_first.py               # An infinitive below a finite verb in front, and what can leave it (finding 78)
python3 ingenting.py               # Ingenting as ikke and an object in one word (finding 79)
python3 lacking.py                 # Why 'n and an infinitive without its object cannot ask (finding 80)
python3 subjunctives.py           # Quantifiers leave clauses that clitics do not (finding 84)
python3 own_time.py               # The same from levels: clitics low, quantifiers below time (finding 85)
python3 dutch.py                   # verb clusters with arguments that ask for the verb (ARROWS.md, finding 54; 30 s)
python3 incremental_norwegian.py    # the Norwegian judgements in that system, with six conditions (ARROWS.md)
python3 systems.py                  # what is left to assume if functors follow, if they precede, or if words have sides, and what each assumption is needed for
python3 movement.py                 # a simpler statement about weak pronouns, and an experiment with movement in Norwegian clauses that is not part of the paper
python3 words.py                    # the Norwegian clauses again, with a direction for every word and no lifting for order
python3 words_romance.py            # the same for Italian and French clitics
python3 flip.py                     # every derivation again, with functors first
python3 clusters.py show            # the same for all orders of three and four verbs, with their arguments
python3 pairs.py                    # waiting words: noun phrases, Dutch and German verbs, Norwegian topics
python3 power.py                    # why open arguments without a limit are too strong
python3 one_rule_web.py             # every derivation, as on the web page
python3 one_rule_costs.py           # the two costs: stopping a lift, and lifting past an open argument
cd ../sim
cargo run --release --example one_rule   # the learning simulation with this grammar
```

[CLITICS.md](CLITICS.md) is about strong, weak and clitic pronouns, and the order of two clitics.

[SYSTEM.md](SYSTEM.md) states the formal system on one page. [paper/formal.tex](paper/formal.tex) is a draft of the paper about it, and [paper/formal_outline.md](paper/formal_outline.md) its outline. [paper/parts.tex](paper/parts.tex) is a paper of its own. It derives Universal 20, and what looks like its opposite with verbs, objects and adverbs, from axioms about parts and time, and compares them to Brody's precedence syntax and to Adger's (2025) mereological syntax. [paper/shared.tex](paper/shared.tex) asks what happens if two things can share a part. This gives parasitic gaps, across-the-board gaps and Right Node Raising. [paper/empirical_outline.md](paper/empirical_outline.md) is the outline of the revised first paper. [ARROWS.md](ARROWS.md) has the research notes for a second paper: the assumptions that are not lexical, and how far they can be derived with two arrows.

[ONE_RULE.md](ONE_RULE.md) has the step before this one, with pregroup types and one lifting rule (`python/open_lifting.py`). It derives the same 14 orders, and has the results for Holmberg's Generalization.

## The earlier grammar

An earlier version was a restricted form of Stabler's tupled pregroup grammar. Instead of lifting past an open argument, a modifier could be detoured (it combines silently and is pronounced later). It allows Num N Dem A and N Num Dem A as well: 16 orders, and 571 languages.

```sh
cd python
python3 lifting.py                  # one type per modifier: the orders, and every derivation step by step
python3 stops.py                    # the two costs: stopping a lift, and detouring

# The first version of the grammar, with a lifted type for each modifier. Same 16 orders.
python3 grammar.py                  # the orders and the forms behind them
python3 lambek.py                   # plain pregroups, without detours: 8 orders
python3 derivations.py              # every derivation, step by step
python3 derivations.py --clusters   # the same for verb clusters
```

## The simulation

*This section describes the first results, with the earlier grammar. [ONE_RULE.md](ONE_RULE.md) has the results for the one rule, which the web page uses.*

A child hears random phrases from one of the 16 languages, picks the grammar that best explains them, and passes it on. The prediction is each order's long-run share. Three assumptions can be switched on:

- **Habit:** the child expects modifiers to stand on the same side of the noun.
- **Waiting:** speakers sometimes put a detoured word back next to the word it combines with. The child does not know this.
- **Relative clauses:** the child expects adjectives to stand on the same side of the noun as relative clauses, which follow the noun in 579 of 720 languages (Dryer 2013).

Every other setting is drawn at random for each run:

| Setting | Range |
|---|---|
| Phrases each child hears | 5 to 300, log scale |
| Phrases with two modifiers | 5 to 30% |
| Phrases with three modifiers | 0.5 to 5% |
| How often each modifier is used | any split, all equally likely |
| Speech errors | 1 to 10% |
| Detours undone | 1 to 20% |
| Strength of habit (Beta parameter) | 0.1 to 1, log scale |
| Strength of the relative clause link | 1 to 10, log scale |

Rank correlation with Dryer's adjusted frequencies, over 400 runs in the Python version:

| Assumptions | Correlation |
|---|---|
| None | −0.09 |
| Habit | 0.19 |
| Waiting | 0.52 |
| Habit and waiting | 0.60 |
| All three | 0.65 |

The Rust version uses different random numbers, and gives 0.61 to 0.67 for all three, depending on the number of runs.

**How far to trust it.** The strengths were not fitted, but the three assumptions were chosen with the frequencies already known, so this is not a blind test. Waiting does most of the work and has not been shown independently. The predicted shares are too even. The simulation starts from the 16 orders, so it does not explain why the other eight are rare or missing.

## Other accounts

The same learning assumptions can be added to the accounts of Cinque, Abels and Neeleman, and Medeiros. [COMPARISON.md](COMPARISON.md) has the plan and the results. In short: over the 14 orders they share, the accounts fit too similarly to pick a winner, and lifting and detours is not the best of them. The best ranking so far is Abels and Neeleman's own (2023), which correlates 0.95 with the real frequencies. Given the same ranking rules, three other accounts do exactly as well, ours included. With one small change each, they also reach the same 16 orders. The notes also show what each learning assumption contributes to each account.

## Cross-serial dependencies

`python/crossing.py` extends the noun phrase grammar to longer hierarchies and looks for the inverse cross-serial pattern, which Abels (2007) says is unattested without a bound. If a host has at most *k* places, the inverse pattern stops at *k* + 1 pairs. The attested straight pattern has no such bound if a waiting word can itself host and the timing rule is dropped. Dropping the timing rule adds the order Dem A Num N.

## Holmberg's Generalization

`python/clauses.py` is a grammar for Norwegian clauses, after the remnant movement analysis in Nilsen (2003). Like the noun phrase grammar, it uses right adjoints only. `python/holmberg.py` is an earlier version with left adjoints, which gives the same orders. The grammar gets all 51 judgements coded from that chapter right, but it was built to fit them. Of ten from Nilsen (2005) it gets eight right, after prepositional phrases were added for them. `python/one_rule_clauses.py` does the same with lifting alone, without tuples. There the core of the generalization follows from No 213 (see [ONE_RULE.md](ONE_RULE.md)). `python/weak_pronouns.py` replaces the condition on weak pronouns: noun phrases are lifted in the lexicon, pronouns only in the derivation. After a fronted verb, the subject can be low, and so can an auxiliary that is not in second position. It gets 59 of the 61 judgements right. `python/typed_clauses.py` does the same with a full type for every word. With two more conditions, it gets all 61 right, but these were added to correct the last two errors. It also derives when a parasitic gap is possible after a fronted verb. The command `python3 typed_clauses.py show` prints a checked derivation of every sentence, or what excludes it. `python/romance.py` does French and Italian clitics, which are not lifted at all and so precede the verb, unless the verb waits. Two assumptions from the literature say how high they go: one host for all clitics, and words that block climbing. It gets all 49 Italian strings and 32 of 33 French ones right, but the assumptions were chosen to fit them.

## Run and test everything

You need Python 3.10 or later with numpy, and Rust.

```sh
pip install -r python/requirements.txt
cd python && python3 -m unittest -v    # about a minute
python3 learn.py                       # the full Python simulation, about a minute
cd ../sim && cargo test --release

rustup target add wasm32-unknown-unknown
python3 ../web/build.py                # rebuilds web/index.html
```

## Sources

- Abels and Neeleman (2012), Linear asymmetries and the LCA
- Abels and Neeleman (2023), *e* (manuscript, lingbuzz/007739)
- Cinque (2005), Deriving Greenberg's Universal 20 and its exceptions
- Dryer (2013), Order of relative clause and noun, in the World Atlas of Language Structures
- Dryer (2018), On the order of demonstrative, numeral, adjective, and noun
- Medeiros (2017), Stack-sorting: Universal 20 and beyond (manuscript)
- Nilsen (2003), Eliminating Positions
- Nilsen (2005), Some notes on cyclic linearization
- Stabler (2008), Tupled pregroup grammars

## Licence

MIT, see [LICENSE](LICENSE).
