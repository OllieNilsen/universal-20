# Comparing accounts under the same learning assumptions

*Written before the comparison was run. Results are added at the end.*

Every account gets the same child, the same random settings, and the same two assumptions: habit (modifiers stand on the same side) and the link between adjectives and relative clauses. What differs is the set of orders it allows, and one ingredient of its own:

| Code | Account | Orders | Own ingredient |
|---|---|---|---|
| L | Lifting and detours | 16 | A detour is sometimes undone: words after N return to closest-first order |
| M1 | Medeiros, stack-sorting | 14 | A word that must wait on the stack after N is sometimes said when it can be used. On these 14 orders this is the same as undoing a detour |
| M2 | Medeiros, stack-sorting | 14 | Any word that must wait, before or after N, is sometimes said when it can be used, giving N A Num Dem |
| M3 | Medeiros, stack-sorting | 14 | His own proposal: N A Num Dem and Dem Num A N are easier to learn, because the child need not know the hierarchy |
| A | Abels and Neeleman, movement from a free base | 14 | Movement is sometimes undone, giving the base order it started from. Where two bases are possible, each is used half the time |
| C1 | Cinque, movement from one base | 14 | Movement is sometimes undone, giving Dem Num A N |
| C2 | Cinque, movement from one base | 14 | His own proposal: marked movements are dispreferred, here by the child, once for each marked step (counts from Dryer 2018, Table 11; a very marked step counts 1.5) |
| N1 | No grammar | 24 | None |
| N2 | No grammar | 24 | Words are sometimes put back in closest-first order, on both sides of N |

Undoing happens in 1 to 20% of phrases. A learning preference (M3, C2) multiplies the child's prior by a factor of 1 to 10, log scale, per step. Neither is tuned.

Main measure: rank correlation with Dryer's adjusted frequency over the 14 orders that every account allows. Second measure: the same over all 24, with 0 for orders an account excludes.

Abels and Neeleman and Medeiros's "undoing" versions are our additions, not theirs.

## Results

Averages of 600 runs (`cd sim && cargo run --release --example compare`). Correlations are rank correlations with Dryer's adjusted frequency. p is the share of shuffled frequencies that fit at least as well over the 14 orders.

| Code | Over 14 orders | p | Over all 24 | Share of N A Num Dem | Share of Dem Num A N |
|---|---|---|---|---|---|
| Real languages | | | | 20% | 16% |
| L | 0.71 | 0.003 | 0.87 | 15% | 13% |
| M1 | 0.64 | 0.008 | 0.89 | 16% | 14% |
| M2 | 0.44 | 0.06 | 0.84 | 21% | 7% |
| M3 | 0.52 | 0.03 | 0.86 | 33% | 14% |
| A | 0.76 | 0.001 | 0.91 | 7% | 21% |
| C1 | 0.52 | 0.03 | 0.86 | 6% | 32% |
| C2 | 0.53 | 0.03 | 0.86 | 33% | 15% |
| N1 | 0.53 | 0.03 | 0.27 | 6% | 5% |
| N2 | 0.78 | 0.0005 | 0.63 | 11% | 10% |
| 14 orders, no own ingredient | 0.57 | 0.02 | 0.87 | | |

What they show:

- **Frequencies do not single out lifting and detours.** Abels and Neeleman's system with undone movement does slightly better, and so do nesting preferences with no grammar at all.
- **Differences this small mean little with 14 orders.** L and M1 undo the same things on the 14 shared orders, yet score 0.71 and 0.64 only because L also allows two more orders.
- **Limiting the orders matters over all 24.** Every account with a limit scores 0.84 to 0.91. Without one, the best is 0.63.
- **The accounts fail in different places.** A and C1 make N A Num Dem, the commonest order, rare. L and M1 get the two commonest orders in the right sequence.

One change was made after the plan was written and before any results were seen: some of Abels and Neeleman's orders turned out to have two possible bases, so both are used.

## How good could any fit be?

*Added after the results above.* Dryer's counts are a sample, so even a model that knew the true share of every order would not reach 1. `python3 python/ceiling.py` estimates what it would reach.

| | Over 16 orders, median and 95% range |
|---|---|
| A perfect model | 0.94 (0.86 to 0.98) |
| The same, if languages are half as independent as Dryer's adjusted frequency implies | 0.90 (0.76 to 0.97) |
| Lifting and detours | 0.64 (0.49 to 0.76); 0.66 against the observed frequencies |

So the size of the sample does not explain why lifting and detours stops at 0.66. The model itself misses something.

Over the 14 shared orders, sampling error also leaves some differences standing. Compared with L, N2 does better in 99% of draws and A in 84%. M1, M2, C1 and N1 do worse in at least 99%, C2 in 95% and M3 in 86%. This covers only the uncertainty about how common each order is. It does not cover the choice of assumptions, or the fact that there are only 14 orders to test on.

## Rankings the other papers propose themselves

*Added after reading the papers; the sections above used summaries.* `python3 python/published_rankings.py`, over the 14 shared orders:

| Ranking | Correlation with adjusted frequency |
|---|---|
| Abels and Neeleman (2023): harmony, then N before A, then no movement | 0.95 |
| Our three costs (mixing, lifted A, detour), weights fitted | 0.86 |
| Cinque (2005), marked steps read from his December 2004 manuscript | 0.62 to 0.74, depending on how much "more marked" counts |
| Cinque (2005), marked steps as counted in Dryer (2018, Table 11) | 0.79 |

- **Abels and Neeleman's ranking fits about as well as the sample allows** (a perfect model would reach about 0.94 on these 14 orders). Their three preferences are close to our three costs, and they came first.
- They also propose, following Kirby (1999), that structures that are hard to parse are lost because children take in fewer of them. Our "undoing" assumption is a relative of that idea, not a new one.
- All these rankings, ours included, were proposed by people who already knew the frequencies.
- Account A in the tables above is Abels and Neeleman's grammar with our assumptions, not their own ranking.

## Giving every account harmony

*Plan, written before the results.* Abels and Neeleman's harmony is stricter than our "mixing": an order is harmonic only if all modifiers branch the same way *and* nothing has moved. Only N A Num Dem and Dem Num A N qualify. The other accounts can state the same thing: in lifting and detours, all three modifiers have the same form; in stack-sorting, either nothing waits or everything waits until N; in Cinque's account it has to be stipulated.

1. **Ranking, nothing fitted.** Every account gets Abels and Neeleman's scheme, harmony > N before A > own cost, and only the own cost differs: a detour (L), waiting after N (M1), any waiting (M2), movement from a free base (A), movement from one base (C1), marked steps (C2), words out of closest-first order (N2), or none. Main measure: rank correlation over the 14 shared orders. As a check, the same with violations counted equally.
2. **Simulation.** Harmony is added as a learning preference: the child's prior for the two harmonic orders is multiplied by a factor of 1 to 10 (log scale), on top of habit and the relative clause link. 600 runs per account, as before. For M3 harmony is its own ingredient, so M3 with harmony is the same as harmony with no own ingredient.

Harmony was chosen knowing the frequencies, so better fits are expected. The question is whether it separates the accounts.

### Every assumption, every account

*Plan, written before the results.* Five assumptions are switched on and off in all 32 combinations:

- **Habit**: modifiers stand on the same side.
- **Harmony**: as above, a factor of 1 to 10 for the two harmonic orders.
- **Noun before adjective**: a factor of 1 to 10 for orders with N before A. This is Abels and Neeleman's second preference, stated directly.
- **Relative clause link**: as before. It is another way to favour N before A, but only in communities whose relative clauses follow the noun.
- **Own ingredient**: undoing, or marked steps, depending on the account.

M3 is left out because its own ingredient is harmony, and N1 because it has none. Without an own ingredient, all accounts with the same 14 orders are the same, so they are run once. 200 runs per combination, with the same random settings throughout.

Measure: how much the rank correlation over the 14 shared orders changes when an assumption is switched on, averaged over the 16 combinations of the others.
