# Do prepositions stop manners, but not individuals?

A draft. **The sentences were written by Claude and have to be checked by a native speaker before use.**

**The claim** (`ABAR.md`, section 13, one speaker so far): *på* stops *hvordan*, but not *hvilket problem*.

| | without preposition | with preposition |
|---|---|---|
| *Hvordan håper du (på) at de behandler gjestene? – Høflig.* | good | **bad** |
| *Hvilke gjester håper du (på) at de behandler høflig? – De fra Bergen.* | good | good |

**What would count**

- *For the split:* the preposition makes the *hvordan* questions worse, and does so much more than for the *hvilke* questions.
- *Against it:* the drop is the same for both (then the preposition is just a barrier), or there is no drop.

**How**

- Every question has an answer, so that *hvordan* can only be about the embedded verb and not about hoping. The two questions have the same words, as far as possible.
- Eight items with *på, om, for* and *av*. In three of them it is *på*. If only these show the effect, it is about *på* and not about prepositions.
- Each speaker sees every item once, in one of the four forms, with eight fillers, and rates them from 1 to 7. There are four lists (`lists.csv`).
- Then each speaker rates the eight items as plain statements, half of them with the preposition. This is needed because not everyone may accept *Jeg er sikker at* or *Jeg er redd at*. An item where a statement is bad says nothing about the questions.
- The questions should be shown without any context. With an antecedent, *hvordan* can be about a certain manner, and then it may be fine.
- Ask for age, and where people grew up, and no names. Check with your institution whether it has to be reported.

**How many speakers?** By simulation (`python3 preposition.py power`), for the difference between the two drops, on the scale from 1 to 7:

| True difference | 16 speakers | 24 | 32 | 48 |
|---|---|---|---|---|
| 1 point | 45% | 61% | 71% | 86% |
| 1.5 points | 79% | 90% | 96% | 99% |

The noise is assumed, not measured. With no effect, 7 to 10% come out as an effect rather than 5%, since items differ. So the final analysis has to take both speakers and items into account (a mixed model).

**First step.** Ask four or five linguist friends for judgements on the *håpe* items. It is quick, and it shows whether the full version is worth it.
