# One-Line Recipe for the Perfect Bowl of Ramen

[![make.fun bounty](https://make.fun/badge/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![rank](https://make.fun/badge/estrada6189/ramen-recipe-line/rank.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)
[![reward](https://make.fun/badge/estrada6189/ramen-recipe-line/reward.svg)](https://make.fun/bounty/u-zbgdsb-one-line-recipe-for-the-perfect-bowl-of-ramen-1a64c636)

## The entry (197 characters, verified)

> Fry garlic and ginger 30 seconds, add 750ml dashi, 2 tbsp miso and 1 tsp gochujang, cook fresh noodles 90 seconds, top with corn, scallions and a 6.5-minute egg, then crack pepper 12 times—no more.

One sentence, cookable tonight: the broth is built by frying garlic
and ginger, then adding dashi seasoned with miso and gochujang as the
tare; fresh noodles cook for exactly 90 seconds; corn, scallions and
a 6.5-minute egg go on top; the memorable trick is the counted
pepper. No title, no list and no explanation in `entry.txt` itself.

## Candidates and pairwise selection (specificity-first)

Question at each pairing: "which is most specific and feels most
real?" Generic "rich broth, springy noodles, enjoy" lines that could
describe any bowl were discarded before this list. Candidates that
broke the 200-character gate were kept in the pool for comparison but
could not win unchanged.

1. Boil chicken stock with garlic and ginger, add soy, sesame oil, noodles for three minutes, egg, spring onions and nori, then eat it immediately before it goes cold.
2. Whisk 2 tbsp miso and 1 tsp gochujang into 750ml simmering dashi, cook fresh noodles 90 seconds, add corn, butter, scallions and a jammy egg, and finish with black pepper cracked 12 times.
3. Simmer 900ml water with a parmesan rind, garlic and dried shiitake for 15 minutes, stir in 1 tbsp soy and 2 tsp miso, boil noodles 2 minutes, then top with chili crisp, scallions and the shiitake sliced thin. (over gate)
4. Fry 1 tbsp chili crisp and grated garlic 30 seconds, pour in 800ml chicken stock and 1 tbsp soy, cook noodles 2 minutes 45 seconds, add spinach and a 6-minute egg, and squeeze lime over the bowl your ex left behind. (over gate)
5. Steep bonito flakes and kombu in 1L hot water 10 minutes, season with 3 tbsp soy and 1 tbsp mirin, cook noodles 2 minutes, top with pork belly, nori and scallions, and serve in the chipped blue bowl.
6. Simmer pork bones, garlic, ginger and onion 8 hours, season with salt and sesame oil, boil thin noodles 45 seconds, add chashu, egg and scallions, and never let anyone stir your tare.
7. Whisk tahini, soy, rice vinegar and chili oil into 700ml hot mushroom stock, cook noodles 3 minutes, add bok choy, tofu and sesame, and toast the sesame until it pops like tiny applause.
8. Boil 1L water with 2 stock cubes, garlic powder and ginger, add noodles 2 minutes 30 seconds, stir in peanut butter, soy and sriracha, top with a fried egg and crushed peanuts from the packet you hid from your flatmate. (over gate)
9. Simmer ginger and garlic in 750ml dashi 8 minutes, whisk in 2 tbsp miso and 1 tsp gochujang, cook fresh noodles 90 seconds, top with corn, scallions and a 6.5-minute egg, and crack pepper exactly 12 times. (over gate by 5)
10. **Fry garlic and ginger 30 seconds, add 750ml dashi, 2 tbsp miso and 1 tsp gochujang, cook fresh noodles 90 seconds, top with corn, scallions and a 6.5-minute egg, then crack pepper 12 times—no more (winner, tightened from 9; the final "—no more" was added in revision).**

Pairwise rounds: 1 lost to 7 (700ml and popping sesame beat an
unmeasured stock); 7 lost to 5 (bonito, kombu and the chipped blue
bowl are ramen-native, tahini drifts); 5 lost to 2 (the chipped bowl
is charming but the 12 pepper cracks are a trick you can actually
copy tonight); 6 lost to 2 (8 hours fails "cookable tonight" for most
people, however real the tare warning feels); 3 lost to 2 (parmesan
rind is a great receipt, but it was over the gate and the bowl reads
fusion-confused); 4 lost to 10 (the ex's bowl escalates, but over
gate, and spinach/lime muddy the tare); 8 lost to 10 (hidden peanuts
are personal, but stock cubes and peanut butter make a lesser bowl,
also over gate); 9 lost to its own tightening, 10 — same receipts,
broth built faster by frying first, and it fits the gate with room
for a final twist.

## Receipt + escalation check

- Receipt: exact, proof-like numbers at every step — 30 seconds,
  750ml, 2 tbsp, 1 tsp, 90 seconds, a 6.5-minute egg, 12 cracks.
  Nothing is "to taste"; a stranger could reproduce the bowl from
  this sentence alone.
- Escalation: the closing counted pepper raises the stakes past a
  plain seasoning step — it is a precise, slightly obsessive ritual
  the reader either obeys or argues with, and "—no more" lands last
  as a small prohibition with a consequence implied.
- Revision note: candidate 9 simmered the aromatics for 8 minutes and
  ran 5 characters over; frying for 30 seconds builds the same base
  faster, reads more tonight-cookable, and freed the characters for
  the final "—no more" (189 → 197 of 200).

## How it works

`main.py` (stdlib only) writes the line to
`$MAKEFUN_OUTPUT_DIR/entry.txt` (default `/output/entry.txt`) after
asserting it is one line of 1–200 characters.

Test:

```sh
MAKEFUN_OUTPUT_DIR=/tmp/out-ramen-recipe python3 -P -s main.py
cat /tmp/out-ramen-recipe/entry.txt
```
