# Notes: Good Girl, Inspired: A Kitchen Perfumery Recipe

## Deliverable and rubric (from kit RULES.txt / competition.yaml)

- Program writes one text to `/output/entry.txt`: UTF-8, 1-1000 characters.
- Inspired-by recipe using ONLY the public notes: almond, coffee, tuberose,
  jasmine sambac, tonka bean, cacao, vanilla. No invented notes (so no
  cinnamon, citrus, musk, etc., however tempting). A scentless carrier is
  named as adding no note; dilution is required for skin safety.
- Grams for every ingredient; beginner mixing + maceration steps; curing
  time stated; patch-test safety covered.
- Judge criteria, most important first: (1) only the public notes,
  (2) note accuracy / believable strength per note (bright floral heart,
  coffee-cacao middle, sweet almond-tonka-vanilla base),
  (3) sensible grams that add up and can be weighed on a kitchen scale,
  (4) safe beginner steps in clear order with curing + patch test,
  (5) clarity, plain and compact, no vague measures.
- Entry fee: none (requirements `entry_fee: null`, no `entry_fee` in
  competition.yaml). Opens 2026-12-21T00:00:00Z, already past.

## Candidate concepts, scored 1-5 against each criterion

| # | Concept | 1 Notes only | 2 Accuracy | 3 Grams | 4 Safety/steps | 5 Clarity | Total |
|---|---------|:-:|:-:|:-:|:-:|:-:|:-:|
| A | Floral-led 50 g perfume oil, 15% aroma in fractionated coconut oil: jasmine 1.5, tuberose 1.3, coffee 1.0, cacao 0.9, almond 0.8, tonka 1.0, vanilla 1.0, carrier 42.5 | 5 | 5 | 5 | 5 | 5 | 25 |
| B | Coffee-forward alcohol spray, 30 g, coffee/almond doubled, florals halved | 5 | 3 | 4 | 3 | 4 | 19 |
| C | Raw kitchen infusion: fresh jasmine/tuberose, ground coffee, cacao nibs, vanilla pod steeped in oil | 5 | 2 | 2 | 2 | 3 | 14 |
| D | Sweet bakery version: vanilla/tonka/almond dominate, florals a whisper | 5 | 2 | 4 | 4 | 4 | 19 |
| E | Equal parts: each of the 7 notes at the same grams | 5 | 2 | 5 | 4 | 5 | 21 |
| F | Solid balm with beeswax carrier, floral-led ratios | 3 | 4 | 4 | 4 | 3 | 18 |

Why the losers lose:
- B: coffee bullies the floral heart the judge wants bright; alcohol adds
  flammability/storage warnings that eat characters; small 30 g batch forces
  0.05 g weighings a kitchen scale cannot do reliably.
- C: fresh flowers in oil risk spoilage/mould, strength is unrepeatable,
  grams of petals do not equal scent strength; beginner-unsafe.
- D: reads as dessert, not Good Girl; the bright tuberose/jasmine heart,
  criterion 2's headline, disappears.
- E: tidy grams but flat and wrong: coffee and almond at floral strength
  shout, tonka/vanilla never get to be the sweet base.
- F: beeswax is an extra scented ingredient a strict judge can read as an
  invented note; melting steps add burn risk and jargon.

## Winner: A, and why its numbers are believable

- Hierarchy matches the judge brief exactly: floral heart is the largest
  aroma share (2.8 g of 7.5 g aroma), coffee-cacao middle next (1.9 g),
  sweet almond-tonka-vanilla base (2.8 g) anchors without cloying.
  Jasmine sambac slightly above tuberose keeps it bright rather than
  creamy-heavy; almond is the smallest dose because almond aroma is
  piercing at equal weight; tonka and vanilla at 1.0 g each give the warm
  sweet dry-down.
- 50.0 g total, every amount a clean 0.1 g step: weighable on an ordinary
  0.1 g kitchen scale, sums exactly (7.5 g aroma + 42.5 g carrier),
  15% aroma is a normal perfume-oil strength, not an undiluted concentrate.
- Safety is specific, not boilerplate: 24-hour inner-elbow patch test with
  stop symptoms, broken skin/eyes/children excluded, bitter-almond
  essential oil explicitly banned as a substitute, tonka not to be
  increased, supplier skin limits override the recipe.
- Process order is beginner-proof: tare, base -> middle -> heart, carrier
  in pours, roll not shake, 14-day maceration with a day-7/day-14 paper
  test and a conditional extra 7-day cure. Curing time is unambiguous.
- Final text: 997 characters (+ newline = 998), inside the 1000 gate,
  verified by an assertion in main.py along with note presence and the
  50.0 g sum.
