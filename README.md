# Universal 20: lifting, detours and learning

Languages put demonstrative, numeral, adjective and noun in different orders. Some orders are common, some rare, and some unattested. This repository has a small grammar that allows 16 of the 24 orders, and a simulation of language learning that asks why some of the 16 are more common than others.

Code for work in progress by Øystein Nilsen, written with Claude (Anthropic).

## Try it in the browser

Open [`web/index.html`](web/index.html), choose "Download raw file", and open the downloaded file in a browser. (GitHub itself only shows the code.) It is one file, needs no installation, and runs on your own computer. It shows 1,000 languages changing generation by generation, and the types that children choose.

## What is here

| Folder | Contents |
|---|---|
| `web/` | The browser version |
| `sim/` | The simulation in Rust, compiled to WebAssembly for the page |
| `python/` | The grammar, the derivations, the costs, Holmberg's Generalization, and the first version of the simulation |
| `data/` | Counts for the 24 orders from Dryer (2018), Table 2 |

## The grammar

It is a restricted form of Stabler's tupled pregroup grammar. Every modifier has one type and follows the phrase it combines with, as in Yoruba. A phrase can be lifted to take a modifier on its left, and lifting the noun all the way up gives the English order. A modifier can also be detoured (it combines silently and is pronounced later). It allows Cinque's 14 orders plus Num N Dem A and N Num Dem A. These cover 571 of Dryer's 576 languages.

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

## Lifting without detours

`python/open_lifting.py` replaces detours by a second case of lifting. It gives exactly Cinque's 14 orders, with one derivation each and no tuples. [ONE_RULE.md](ONE_RULE.md) has the rule and the proof, and discusses cross-serial dependencies: their order is derived if the verbs form a cluster before they take their arguments.

## Holmberg's Generalization

`python/clauses.py` is a grammar for Norwegian clauses, after the remnant movement analysis in Nilsen (2003). Like the noun phrase grammar, it uses right adjoints only. `python/holmberg.py` is an earlier version with left adjoints, which gives the same orders. The grammar gets all 51 judgements coded from that chapter right, but it was built to fit them. Of ten from Nilsen (2005) it gets eight right, after prepositional phrases were added for them. `python/one_rule_clauses.py` does the same with lifting alone, without tuples. There the core of the generalization follows from the ban on 2-1-3 (see [ONE_RULE.md](ONE_RULE.md)).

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
