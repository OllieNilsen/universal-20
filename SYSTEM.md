# The Ask-or-Keep calculus, on one page

As of finding 52 in [ARROWS.md](ARROWS.md), where the proofs and programs are. Numbers in brackets refer to findings.

## Types

A type is an atom, A ⊸ B (wants an A, gives a B), □A (a finished domain that gives an A), or F♠ (a functor that can wait). The spade is called a mark. There is one arrow, and it has no side. An atom is a *complete* phrase. A ⊸ B is a *functor*.

## Rules

Δ ; Ω ⊢ B says that what has been kept (Δ, in no order) and the words to come (Ω, in their order) make a B. What is in square brackets is in use.

| | To prove | prove |
|---|---|---|
| End | A ; · ⊢ A | |
| Hear | Δ ; w, Ω ⊢ B | Δ ; [w] Ω ⊢ B |
| Ask | Δ, Δ′ ; [A ⊸ C] Ω, Ω′ ⊢ B | Δ ; Ω ⊢ A and Δ′ ; [C] Ω′ ⊢ B |
| Fit | · ; [F] · ⊢ F | |
| Keep | Δ ; [A] Ω ⊢ B, where A is an atom, a □ or marked | Δ, A ; Ω ⊢ B |
| Act | Δ ; [F♠] Ω ⊢ B | Δ ; [F] Ω ⊢ B |
| Domain | Δ ; Ω, Ω′ ⊢ B | · ; Ω ⊢ □A and Δ ; [A] Ω′ ⊢ B |

There is no rule for keeping a functor without a mark. So *nothing waits that can act.*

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

3. Which verbs can wait. A word with a mark, (A ⊸ B)♠, can be kept although it is a functor. Once it is kept, it cannot ask for its A. It can only be used by a word that asks for it, of type (A ⊸ B)♠ ⊸ C (49). The Norwegian lexicon in finding 49 also requires that word to come later. This is not part of the rules, and the formal paper does not assume it. Findings 55 and 56 have a stricter version, where the next word takes the verb.
4. The hierarchy itself: Dem takes what Num gives, and so on.

## What follows

**The main theorem** (50, 52). A derivation gives a tree, with the arguments of a word as its daughters. An order can be derived with a tree if and only if, for every word w and each argument of w, (i) all words between w and the last word of the argument belong to that argument or an earlier one of w, and (ii) if the argument cannot wait, its last word comes after w. What cannot wait is a functor without a mark. The results below are corollaries.

| | Status |
|---|---|
| Universal 20: if all phrases are complete, the orders are exactly those without 2-1-3, 14 for Dem, Num, A and N, also if levels are missing | proved (38, 39, 50) |
| With the other two kinds of phrase, there is still no 2-1-3 | proved (46) |
| If no phrase is complete, there is one order for each grammar. These are the eight that others derive without movement | proved (46) |
| Displacement goes to the left, and only complete phrases are displaced | from Hear and Keep (38, 39) |
| If one word can wait, and the next one can ask for it, it is the 2 of every 2-1-3 | proved (50) |
| Weak pronouns do not follow an adverb after a finite verb, \**Jeg så ikke 'n*, since they cannot ask for the verb | proved (49) |
| If every phrase is complete, all orders of that kind are derived | proved (50) |
| Holmberg's Generalization, if objects are not complete | proved (46) |
| Orders of this kind within domains, and no mixing across them | proved (50) |
| The sequents and the two stores derive the same | proved (45) |
| A phrase can stand wherever a word of the same type can (cut) | proved (48) |

## What is assumed

- *About the form of the system:* the words are used in the order in which they are heard. This is what the system adds to ordered linear logic, and the only place where left and right differ (51). What has been heard can be kept, what is to come has an order, and functors without a mark cannot be kept. The last of these does not follow from the logic. If they can, all orders are derived.
- *About words:* the four points above.
- There are no structural rules, no sides, no conditions on levels, and no list of what can move.

## Predictions to test

- The six orders of the noun phrase that need a complete phrase are never the only order in a language (42). Not settled: one description of Qiang has N A Dem Num alone (47).
- A numeral can be split only if it is not a domain, and then other words can come in between as well (41).

## Left out

Topics, questions and other A-bar movement, and with them hypothetical reasoning.

## Open

- Why some finite verbs can wait, and numerals cannot (39, 41).
- What it is that a phrase lacks. The types only say that something is lacking (42).
- Which words can ask for a waiting verb. Full noun phrases and participles can, weak pronouns cannot. This is listed (49).
- Why such a word has to find the verb there already (49).
- Whether what is kept has an order. This only matters for words with two arguments, and so for scrambling (45, 50).
- Which hierarchy there is, and why.
