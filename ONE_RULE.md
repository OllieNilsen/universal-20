# Lifting without detours

`python/open_lifting.py`. One device instead of two: no tuples, no detours, no silent words.

## The grammar

- **Types** are strings of simple types *a*, *aʳ*, *aʳʳ*, … The only operation on them is contraction: *a aʳ → 1*, *aʳ aʳʳ → 1*, and so on. Only right adjoints are used.
- **Hierarchy.** Words are numbered 1 (outermost) to *n* (the head). Below, *s(k)* is the type of a phrase whose outermost word is *k*. The head has type *s(n)*. Every other word *i* has one basic type, *s(i+1)ʳ s(i)*: it follows its phrase.
- **Lifting.** Let a phrase have type *Γ s(k)*, where *Γ* is empty or one open need *s(j)ʳ*. Then it can be lifted to *s(k−1)ʳ s(k)ʳʳ Γ s(k−1)*. It now takes word *k−1* on its left, before *Γ* is met.

The rule used in the paper so far is the case where *Γ* is empty.

Lifting can be written on the last word of the phrase. If the last word has type *δ s(k)*, it becomes *δ Γʳ s(k−1)ʳ s(k)ʳʳ Γ s(k−1)*. *Γʳ* cancels the open need, and *Γ* puts it back after the new one.

## Theorem

The orders of 1 … *n* are exactly those with no 2-1-3 pattern: no three words *b … a … c*, in that order, with *a < b < c*.

**What phrases there are.** Every phrase covers an unbroken stretch *i … j* of the hierarchy, and is built in one of three ways:

1. one word;
2. *X Y*, where *Y* has an open need that *X* meets. *X* then covers the inner part *k+1 … j*, and *Y* the outer part *i … k*;
3. *i X*, where *X* covers *i+1 … j* and is lifted to take *i*. The new need is *s(i)ʳ s(i+1)ʳʳ*, and only the basic type of word *i* meets it.

**No other order.** By induction, no phrase has the pattern.

- In *X Y*, every number in *X* is larger than every number in *Y*. If *c* is in *Y*, then *b* must also be in *Y*, since *b < c*. If *c* is in *X*, so are *a* and *b*, which come before it. So the pattern would lie inside *X* or inside *Y*.
- In *i X*, the word *i* is the smallest and comes first. It cannot be *b*, which has a smaller word after it, nor *a* or *c*, which have a word before them. So the pattern would lie inside *X*.

**All of these orders.** Take an order of *i … j* without the pattern, and find *i*: it is *L i R*.

- If *L* is empty, *R* is an order of *i+1 … j*. Build *R*, and lift it to take *i*.
- If not, every word of *R* is smaller than every word of *L*, since otherwise some *b* in *L*, then *i*, then some *c* in *R* would form the pattern. So *L* is an order of *k+1 … j* and *i R* is an order of *i … k*. Build both, and join them by 2.

There are 1, 2, 5, 14, 42, … such orders (the Catalan numbers). With four words they are Cinque's 14.

The theorem is about phrases. When lifting is written on words, the program finds the same orders for three, four and five words, with one derivation each.

## Corollary: no cross-serial dependencies

Take two alternating series, A1 = 1, V1 = 2, A2 = 3, V2 = 4, A3 = 5, V3 = 6. All four cross-serial orders have the pattern from three pairs on:

| | order | pattern |
|---|---|---|
| straight, A first | 1 3 5 2 4 6 | 3 2 4 |
| straight, V first | 2 4 6 1 3 5 | 2 1 3 |
| inverse, A first | 5 3 1 6 4 2 | 5 3 6 |
| inverse, V first | 6 4 2 5 3 1 | 4 2 5 |

So lifting alone gives neither the unattested inverse pattern nor the attested straight one.

This does not depend on the details of the lifting rule. A pregroup grammar with a finite lexicon generates a context-free language (Buszkowski 2001), and Swiss German is not context-free (Shieber 1985). So no choice of types without tuples can work for Swiss German. Something more is needed there, such as the tuples of Stabler (2008).

## Is this just a monoid?

Almost. Types form a free monoid, but contraction must go one way only. If it were an equation, then *a = a (aʳ aʳʳ) = (a aʳ) aʳʳ = aʳʳ*, and the levels that lifting depends on would collapse. So it is a monoid with an order.

## Costs and coverage

- The 14 orders need an open lift exactly where they needed a detour. So the two costs, stopping and detouring, become stopping and open lifting, and every figure for the 14 orders is unchanged.
- Num N Dem A (5 languages) and N Num Dem A (1 language) are no longer derived. Nor is Dem A Num N (3 languages), as before.
- The clause grammar still uses tuples.
