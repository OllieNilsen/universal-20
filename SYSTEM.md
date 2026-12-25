# The system, on one page

As of finding 45 in [ARROWS.md](ARROWS.md), where the proofs and programs are. Numbers in brackets refer to findings.

## Types

A type is an atom, A ⊸ B (wants an A, gives a B), or □A (a finished domain that gives an A). There is one arrow, and it has no side. An atom is a *complete* phrase. A ⊸ B is a *functor*.

## Rules

Δ ; Ω ⊢ B says that what has been kept (Δ, in no order) and the words to come (Ω, in their order) make a B. What is in square brackets is in use.

| | To prove | prove |
|---|---|---|
| End | A ; · ⊢ A | |
| Hear | Δ ; w, Ω ⊢ B | Δ ; [w] Ω ⊢ B |
| Ask | Δ, Δ′ ; [A ⊸ C] Ω, Ω′ ⊢ B | Δ ; Ω ⊢ A and Δ′ ; [C] Ω′ ⊢ B |
| Fit | · ; [F] · ⊢ F | |
| Keep | Δ ; [A] Ω ⊢ B, A complete | Δ, A ; Ω ⊢ B |
| Domain | Δ ; Ω, Ω′ ⊢ B | · ; Ω ⊢ □A and Δ ; [A] Ω′ ⊢ B |

There is no rule for keeping a functor. So *nothing waits that can act.*

The same system can be seen as a listener with a stack of needs and a store of haves (43 to 45). A need is met last in, first out. A domain is a listener who starts afresh.

## The lexicon

Languages, and words, differ in four ways:

1. Which word completes a domain (gives a □).
2. How a functor and its phrase F, P go together (42):

   | P | Order |
   |---|---|
   | is complete | either |
   | lacks something, and F takes it like that | F P |
   | asks for F | P F |

3. Which verbs can wait: a word with a mark can be kept although it is a functor (39).
4. The hierarchy itself: Dem takes what Num gives, and so on.

## What follows

| | Status |
|---|---|
| Universal 20: if all phrases are complete, the orders are exactly those without 2-1-3, 14 for Dem, Num, A and N | proved (38, 39) |
| With the other two kinds of phrase, there is still no 2-1-3 | checked to five words, proof sketched (42) |
| If no phrase is complete, there is one order for each grammar. These are the eight that others derive without movement | checked to six words (42) |
| Displacement goes to the left, and only complete phrases are displaced | from Hear and Keep (38, 39) |
| If one verb can wait, the new orders are those where it is the 2 of every 2-1-3 | checked to five words (39) |
| Holmberg's Generalization, if objects are not complete | proved for objects that ask for the verb (40), checked for those that lack something (42) |
| Orders of this kind within domains, and no mixing across them | from Domain (34, 44) |
| The sequents and the two stores derive the same | proved (45) |

## What is assumed

- *About the form of the system:* what has been heard can be kept, what is to come has an order, and functors cannot be kept. The last of these does not follow from the logic. If they can, all orders are derived.
- *About words:* the four points above.
- There are no structural rules, no sides, no conditions on levels, and no list of what can move.

## Predictions to test

- The six orders of the noun phrase that need a complete phrase are never the only order in a language (42).
- A numeral can be split only if it is not a domain, and then other words can come in between as well (41).

## Open

- Why some finite verbs can wait, and numerals cannot (39, 41).
- What it is that a phrase lacks. The types only say that something is lacking (42).
- Weak pronouns after a finite verb that waits: \**Jeg så ikke 'n* is derived (40).
- Whether what is kept has an order. This only matters for words with two arguments, and so for scrambling (45).
- Hypothetical reasoning, which topics need, and cut (45).
- Which hierarchy there is, and why.
