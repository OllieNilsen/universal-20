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

Averages of 2,000 runs (`cd sim && cargo run --release --example compare`). Correlations are rank correlations with Dryer's adjusted frequency. p is the share of shuffled frequencies that fit at least as well over the 14 orders.

| Code | Over 14 orders | p | Over all 24 | Share of N A Num Dem | Share of Dem Num A N |
|---|---|---|---|---|---|
| Real languages | | | | 20% | 16% |
| L | 0.71 | 0.003 | 0.87 | 15% | 13% |
| M1 | 0.67 | 0.005 | 0.89 | 16% | 14% |
| M2 | 0.53 | 0.03 | 0.86 | 21% | 7% |
| M3 | 0.57 | 0.02 | 0.87 | 33% | 15% |
| A | 0.79 | 0.0008 | 0.92 | 7% | 20% |
| C1 | 0.57 | 0.02 | 0.87 | 6% | 32% |
| C2 | 0.55 | 0.02 | 0.87 | 33% | 15% |
| N1 | 0.57 | 0.02 | 0.26 | 6% | 5% |
| N2 | 0.78 | 0.0006 | 0.65 | 11% | 10% |
| 14 orders, no own ingredient | 0.59 | 0.02 | 0.87 | | |

The first version used 600 runs. That was too few for steady figures: M2, for example, scored 0.44.

What they show:

- **Frequencies do not single out lifting and detours.** Abels and Neeleman's system with undone movement does slightly better, and so do nesting preferences with no grammar at all.
- **Differences this small mean little with 14 orders.** L and M1 undo the same things on the 14 shared orders, yet score 0.71 and 0.67 only because L also allows two more orders.
- **Limiting the orders matters over all 24.** Every account with a limit scores 0.86 to 0.92. Without one, the best is 0.65.
- **The accounts fail in different places.** A and C1 make N A Num Dem, the commonest order, rare. L and M1 get the two commonest orders in the right sequence.

One change was made after the plan was written and before any results were seen: some of Abels and Neeleman's orders turned out to have two possible bases, so both are used.

## How good could any fit be?

*Added after the results above.* Dryer's counts are a sample, so even a model that knew the true share of every order would not reach 1. `python3 python/ceiling.py` estimates what it would reach.

| | Over 16 orders, median and 95% range |
|---|---|
| A perfect model | 0.94 (0.86 to 0.98) |
| The same, if languages are half as independent as Dryer's adjusted frequency implies | 0.90 (0.76 to 0.97) |
| Lifting and detours | 0.65 (0.50 to 0.77); 0.67 against the observed frequencies |

So the size of the sample does not explain why lifting and detours stops at 0.67. The model itself misses something.

Over the 14 shared orders, sampling error also leaves some differences standing. Compared with L, N2 does better in 99% of draws and A in 86%. M2 does worse in all of them, C1 and N1 in 97%, M1 and C2 in 93% and M3 in 79%. This covers only the uncertainty about how common each order is. It does not cover the choice of assumptions, or the fact that there are only 14 orders to test on.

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

M3 is left out because its own ingredient is harmony, and N1 because it has none. Without an own ingredient, all accounts with the same 14 orders are the same, so they are run once. 2,000 runs per combination (first 200, later repeated), with the same random settings throughout.

Measure: how much the rank correlation over the 14 shared orders changes when an assumption is switched on, averaged over the 16 combinations of the others.

### Results

**1. As a ranking, harmony levels the field** (`python3 python/harmony.py`). With harmony > N before A, every account scores 0.85 to 0.95, and an account with no cost of its own already reaches 0.89. Lifting and detours, Abels and Neeleman, stack-sorting (waiting after N) and plain closest-first order all reach exactly 0.95, because over these 14 orders a detour, a movement, a wait after N and a word out of closest-first order are the same six orders. So the frequencies cannot tell these four apart.

In lifting and detours, harmony has a simple statement: all three modifiers have the same form.

```
In L, harmony means one form throughout: True

                          ranked   counted   own cost   with our mixing    ranked, against possible true shares
L   detour                 0.95     0.86       0.29           0.63       0.91 [0.79, 0.97]
M1  waiting after N        0.95     0.86       0.29           0.63       0.91 [0.79, 0.97]
M2  any waiting            0.89     0.85       0.45           0.60       0.83 [0.68, 0.89]
A   movement, free base    0.95     0.86       0.29           0.63       0.91 [0.79, 0.97]
C1  movement, one base     0.89     0.89       0.38           0.55       0.83 [0.68, 0.89]
C2  marked steps           0.85     0.85       0.71           0.61       0.79 [0.63, 0.90]
N2  not closest-first      0.95     0.86       0.29           0.63       0.91 [0.79, 0.97]
--  no own cost            0.89     0.85       0.00           0.55       0.83 [0.68, 0.89]

L, M1, A and N2 penalise the same orders: True
```

**2. As a learning preference, harmony does not improve the ranking** (`cargo run --release --example harmony`). Correlations over the 14 orders, 2,000 runs, with habit, the relative clause link and the own ingredient:

| | L | M1 | M2 | M3 | A | C1 | C2 | N1 | N2 |
|---|---|---|---|---|---|---|---|---|---|
| Without harmony | 0.71 | 0.67 | 0.53 | 0.57 | 0.79 | 0.57 | 0.55 | 0.57 | 0.78 |
| With harmony | 0.49 | 0.46 | 0.49 | 0.56 | 0.50 | 0.46 | 0.54 | 0.56 | 0.52 |

It draws learners away from the next most common orders while the rarest hold steady. It does bring the shares closer to the real ones in most accounts.

**3. Every assumption, every account** (`python3 python/assumptions.py`):

```
Change in rank correlation over 14 orders
               habit         harmony      noun_first        relative             own       none    all
L       +0.12 (11/16)    -0.05 ( 5/16)    +0.18 (14/16)    +0.12 (14/16)    +0.08 (10/16)    -0.17   0.49
A       +0.18 (12/16)    +0.02 ( 8/16)    +0.13 (13/16)    +0.06 (13/16)    +0.06 (10/16)    -0.11   0.54
M1      +0.11 (12/16)    -0.01 ( 6/16)    +0.11 (12/16)    +0.07 (11/16)    +0.05 ( 9/16)    -0.11   0.46
M2      +0.13 (14/16)    +0.06 ( 7/16)    +0.12 (13/16)    +0.06 (11/16)    +0.00 ( 7/16)    -0.11   0.56
C1      +0.17 (13/16)    +0.11 ( 8/16)    +0.19 (13/16)    +0.11 (12/16)    -0.05 ( 6/16)    -0.11   0.60
C2      +0.08 (13/16)    +0.04 ( 7/16)    +0.09 (13/16)    +0.07 (11/16)    +0.06 ( 9/16)    -0.11   0.57
N2      +0.09 (12/16)    -0.03 ( 7/16)    +0.12 (11/16)    +0.11 (12/16)    +0.15 (10/16)    -0.26   0.54

Change in % of languages misplaced (lower is better)
               habit         harmony      noun_first        relative             own       none    all
L       -1.55 ( 5/16)    -1.11 ( 8/16)    +0.11 (11/16)    +0.35 (14/16)    -3.66 ( 8/16)    38.23  31.81
A       -2.38 ( 5/16)    -5.99 ( 1/16)    -0.21 ( 9/16)    +0.00 (10/16)    -2.67 ( 1/16)    35.55  24.87
M1      -1.54 ( 5/16)    -1.34 ( 7/16)    -0.19 ( 9/16)    +0.23 (13/16)    -2.94 ( 8/16)    35.55  29.53
M2      -0.30 ( 9/16)    +1.48 ( 8/16)    -0.15 ( 7/16)    +0.14 (11/16)    +3.61 ( 8/16)    35.55  38.47
C1      +0.70 ( 8/16)    -5.50 ( 0/16)    -1.85 ( 5/16)    -1.07 ( 8/16)    -1.04 ( 7/16)    35.55  24.95
C2      -0.30 ( 9/16)    -2.89 ( 8/16)    +0.22 (12/16)    +0.27 (14/16)    -3.47 ( 4/16)    35.55  27.60
N2      +2.09 (15/16)   -10.42 ( 0/16)    -2.39 ( 1/16)    -1.26 ( 3/16)    -5.52 ( 6/16)    49.54  32.00

Best three combinations by rank correlation, with % misplaced
L   0.78  26% habit+noun_first+relative+own | 0.73  25% habit+noun_first+own | 0.71  25% habit+relative+own
A   0.83  24% habit+noun_first+relative+own | 0.82  26% habit+noun_first+own | 0.79  27% habit+relative+own
M1  0.77  23% habit+noun_first+relative+own | 0.69  23% habit+noun_first+own | 0.67  23% habit+relative+own
M2  0.59  32% habit+noun_first+relative | 0.59  30% habit+noun_first+relative+own | 0.59  31% habit+relative
C1  0.67  30% habit+noun_first+relative+own | 0.65  33% habit+noun_first+own | 0.60  25% habit+harmony+noun_first+relative+own
C2  0.59  32% habit+noun_first+relative | 0.59  31% habit+relative | 0.58  31% habit+noun_first
N2  0.83  35% habit+noun_first+relative+own | 0.80  36% habit+noun_first+own | 0.78  37% habit+relative+own

How often each account at its best fits best, over possible true shares: L 2%, A 53%, M1 1%, M2 0%, C1 0%, C2 0%, N2 44%
```

- Noun before adjective helps every account (0.09 to 0.19). So do habit (0.08 to 0.18) and the relative clause link (0.06 to 0.12).
- The own ingredient helps the version with no grammar and lifting and detours most. It does nothing for M2 and hurts C1 a little.
- Everything except harmony gives the best combinations: 0.83 for Abels and Neeleman's grammar and for no grammar, and 0.78 for lifting and detours. In resamples of Dryer's counts they fit best in 53%, 44% and 2%. The combinations were picked for their fit, so this flatters all of them.
- Harmony and habit are rivals: habit works well without harmony, and stops helping once harmony is added.

## Dryer's two extra orders

These checks were made after the results above, without a plan written in advance.

**Can the rivals get them too?** (`python3 python/rivals.py`) Lifting and detours allows Num N Dem A (5 languages) and N Num Dem A (1), which the other accounts exclude. Each of the others gets exactly the same 16 orders with one change:

| Account | Change | Orders |
|---|---|---|
| Cinque | the adjective alone may move right | 14 → 16 |
| Abels and Neeleman | the adjective alone may move right | 14 → 16 |
| Medeiros | the adjective may be anticipated once the noun is heard | 14 → 16 |
| Lifting and detours | Dem may not host the adjective alone | 16 → 14 |

- Looser changes let in unattested orders, in our grammar as in theirs. Cinque's version needs two movements per modifier; with one it reaches only 15.
- Abels and Neeleman (2007) already say that dropping their c-command condition adds exactly these two orders, which they treat as unattested. They report (2023) that Cinque (2023) finds none of Dryer's apparent exceptions convincing. We have not read Cinque (2023).
- So the two orders are not an advantage for lifting and detours.

**One condition gives exactly 14** (`python3 python/adjective_detours.py`): a waiting word must be picked up by the first pronounced modifier added after it. In verb clusters this leaves the 14 orders that Abels (2016) expects. The grammar for Holmberg's Generalization has a similar condition.

**A cost on detouring the adjective.** One cost for any adjective that is not basic (lifted or detoured) can replace the cost on lifted adjectives:

| Costs, over the 16 orders | Correlation | Each order predicted from the rest | Misfit |
|---|---|---|---|
| mixing, lifted A, detour | 0.78 | 0.31 | 47.7 |
| mixing, A not basic, detour | 0.75 | 0.63 | 43.7 |

It does not explain the two orders: N Num Dem A is predicted at 7.4, against 1.0. Adding a separate cost for detoured adjectives, next to the three costs, helps no more than splitting the detoured orders at random (9 of 28 splits do at least as well).

## Why harmony favours one of its two orders

Harmony treats N A Num Dem and Dem Num A N alike, but with harmony alone the simulation makes the first more than twice as common (`cargo run --release --example asymmetry`, 600 runs):

| Harmony, with | N A Num Dem | Dem Num A N |
|---|---|---|
| 16 orders | 29.9% | 13.5% |
| 16 orders, and the relative clause link | 30.0% | 10.9% |
| Cinque's 14 orders | 29.8% | 14.9% |
| All 24 orders | 21.2% | 21.5% |

Children mostly hear one modifier at a time. The six orders that begin with N sound the same in those phrases, so harmony tips children who cannot tell them apart towards N A Num Dem. Only one of the possible orders ends in N, so Dem Num A N has no such neighbours. When all 24 orders are allowed, the two sides mirror each other and the difference disappears.

**The baseline is even.** With every assumption off, the possible orders come out almost equally common (`cargo run --release --example baseline`, 600 runs): 5.9 to 6.7% each for 16 orders (equal would be 6.2%), 6.7 to 7.7% for Cinque's 14 (7.1%) and 3.9 to 4.4% for all 24 (4.2%). So the set of possible orders does not favour any order by itself. It matters only once an assumption tips the children who are undecided.

## Does the starting order matter?

*Added after the other results.* Not in the long run, because a child picks an order at random once in 500 times. It is forgotten slowly, though. `cargo run --release --example start` starts 1,000 languages on the same order, for four starting orders. On average, the starting order's share is above its long-run share by 32 percentage points after 100 generations, 18 after 300 and 3.5 after 1,000.

## How many phrases do children hear?

*Added after the other results.* In the simulation, each community has its own number of phrases, between 5 and 300, with small numbers more likely. `cargo run --release --example phrases` gives every child the same number instead, with every assumption except harmony. Correlations over the 14 orders, 400 runs each:

| Phrases | L | A | N2 |
|---|---|---|---|
| 5 | 0.75 | 0.81 | 0.60 |
| 10 | 0.75 | 0.81 | 0.67 |
| 20 | 0.80 | 0.76 | 0.90 |
| 50 | 0.63 | 0.70 | 0.66 |
| 100 | 0.54 | 0.61 | 0.67 |
| 300 | 0.45 | 0.43 | 0.50 |
| 5 to 300 | 0.73 | 0.83 | 0.77 |

The assumptions matter most when children hear little. With 300 phrases, children mostly learn what they hear, and the fit drops for all three accounts. Picking the number that fits best would be tuning, so the range stays as it was.

## One type for every modifier

*Added after the other results, with the frequencies known.* `python3 python/lifting.py` restates the grammar. Every modifier has one type and follows the phrase, for example `n0ʳ n1` for the adjective. A modifier comes first when the phrase is lifted to take it: `n0` becomes `n1ʳ n0ʳʳ n1`. The result can be lifted again. No left adjoints are needed.

| Conditions on detours | Orders |
|---|---|
| None | 17: the 16, and Dem A Num N |
| A modifier combines with the phrase before it picks up a waiting word | The same 16 as before |
| The same, and the first pronounced modifier must pick up the waiting word | Cinque's 14 |

**What does lifting cost?** `python3 python/stops.py` fits costs to the frequencies. "Stopping" means that a lift starts but does not carry on to the top.

| Costs | Correlation, 16 orders | Each order predicted from the others | 14 orders | Each predicted from the others |
|---|---|---|---|---|
| Mixing, adjective first, detour | 0.78 | 0.31 | 0.86 | 0.49 |
| Stopping, detour | 0.78 | 0.52 | 0.87 | 0.71 |

**In the simulation** (`cargo run --release --example lifts 1000`), a cost of 1 to 10 (log scale) is put on lifting. Correlations over the 14 orders, with each account's own ingredient:

| | L | A | N2 |
|---|---|---|---|
| No cost | 0.32 | 0.14 | 0.47 |
| Every lift | 0.16 | 0.26 | 0.37 |
| Every lifted word | 0.52 | 0.62 | 0.57 |
| Every stop | 0.85 | 0.73 | 0.74 |
| Habit and relative clauses, no cost | 0.71 | 0.79 | 0.76 |
| Habit, relative clauses, every stop | 0.77 | 0.83 | 0.73 |
| Best tried | 0.87 | 0.87 | 0.88 |

The best for L and N2 is every stop with noun before adjective. The best for A adds habit and relative clauses. So the cost on stopping suits lifting and detours, but it does not single it out.
