# Build log — Grandma's Funniest One-Liner

Gate: `/output/entry.txt` is UTF-8 text of 1 to 120 characters, not only
white space; one line a grandma would send. Judge weighs a real grandma
text first, then the laugh, her voice, one-read clarity, and freshness.

## Candidates drafted (10)

1. Soup-and-grandfather's-ghost line — first idea, discarded as stock
   (soup is a saturated cluster in this field).
2. Smart doorbell reports a 2 a.m. arrival; Grandma grounds the adult
   until forty.
3. Washer reports a shrunken blue silk Sunday blouse; Grandma shrinks
   the inheritance by $40. "We're even, dear." — **chosen**.
4. Doorbell reports home 1:47 a.m., no kiss; five dollars a month,
   worth every penny.
5. Doorbell sends a rehearsed "hi" for a date; forwarded to Aunt Rosa,
   who has notes.
6. Smart speaker bribed with batteries to announce nine hours of
   screen time at Sunday dinner.
7. Thermostat reports 78 degrees; Grandma resets it from her phone
   and negotiates.
8. Baby monitor hears the meatloaf called "a weapon"; the recipe is
   mailed back and the critic cooks Sunday.
9. Neighbour paid $20 to report the ex parking outside, raises it to
   $30; "You're expensive, dear."
10. Left on read, so the family chat is renamed and a baby photo
    pinned. "Checkmate, dear."

## Why the chosen line

Grandma acts and retaliates rather than being cute and passive: the
appliance reports the domestic misdeed, she answers with a priced
consequence, and one parallel verb ("shrank" / "shrank") carries the
whole joke in a single read. Layered specificity (blue silk Sunday
blouse, exact $40) beats generic detail, and the three-word closer
"We're even, dear." is warm on the surface and a threat underneath.
Avoided saturated clusters: soup, casserole, bingo, fridge, pie,
caps-lock, church, password, robot vacuum.

## Tests

- Two runs to separate output dirs with `python3 -P -s main.py`:
  byte-identical `entry.txt`, no trailing newline, length within gate.
- Negative tests: the guard rejects a blank line, a two-line text,
  and a 121-character line.
